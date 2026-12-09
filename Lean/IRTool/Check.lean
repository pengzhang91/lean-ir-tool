import Lean.Elab.Command
import Lean.Elab.SyntheticMVars
import Lean.Elab.Tactic.NormCast
import Lean.Util.Sorry
import IRTool.Export

open Lean Elab Command

/-- The orders of a list (for the few universe parameters of a declaration). -/
private def IRStatement.orders {α : Type} : List α → List (List α)
  | [] => [[]]
  | x :: xs => (IRStatement.orders xs).flatMap fun p => (List.range (p.length + 1)).map fun i => p.take i ++ x :: p.drop i

/-- Whether `tactic` proves `goal`, by a closed proof that the kernel checks. -/
private def IRStatement.provesBy (goal : Expr) (tactic : Syntax) : TermElabM Bool := do
  let mvar ← Meta.mkFreshExprMVar goal
  -- A failure, or running out of heartbeats, means no.
  let closed ← tryCatchRuntimeEx (do pure (← Tactic.run mvar.mvarId! (Tactic.evalTactic tactic)).isEmpty)
    fun _ => pure false
  unless closed do return false
  let proof ← instantiateMVars mvar
  if proof.hasMVar || proof.hasFVar || proof.hasSorry then return false
  let env ← getEnv
  match Kernel.check env {} proof with
  | .ok type => return (Kernel.isDefEq env {} type goal).toOption.getD false
  | .error _ => return false

/--
Whether `push_cast` or `norm_cast` proves `a ↔ b`, by a proof that the kernel checks. An IR statement writes no
type conversion, as in exact arithmetic, and Lean places them where it can: `↑a + ↑b` where the declaration may
have `↑(a + b)`, or `2 * n + 1 ≤ 3 ^ n` in ℕ where the declaration states it in ℝ. These are different terms but
the same proposition once `push_cast` has moved every conversion to the leaves, or `norm_cast` has moved them up
and removed them; both use only Lean's and the project's lemmas about conversions.
-/
def IRStatement.castEquivalent (a b : Expr) : TermElabM Bool := do
  unless (← Meta.isProp a) && (← Meta.isProp b) do return false
  let goal := mkApp2 (mkConst ``Iff) a b
  let tactics := [← `(tactic| ((try simp only [IRStatement.natSub, IRStatement.natDiv]); push_cast; try exact Iff.rfl)),
    ← `(tactic| ((try simp only [IRStatement.natSub, IRStatement.natDiv]); norm_cast; try exact Iff.rfl))]
  for tactic in tactics do
    if ← withoutModifyingState (IRStatement.provesBy goal tactic) then return true
  return false

/-- With `c` opaque: `∀ f, X[f/c]` for the candidate and for the declared type, where every occurrence of the definition
`c` (at the declaration's universe levels) becomes the bound variable f, so that the kernel cannot unfold `c` on either
side. A glossary entry states what `c` is; unfolding `c` would let "c(x) = c(x)" match `c x = body`. Only a definition
is abstracted (an inductive type, a constructor or a theorem cannot be unfolded). -/
partial def IRStatement.definedThrough (c : Name) (d : Name) (seen : NameSet := {}) : MetaM (Bool × NameSet) := do
  if d == c then return (true, seen)
  if seen.contains d || (← IRStatement.Export.libraryConst d) then return (false, seen)
  let some (.defnInfo v) := (← getEnv).find? d | return (false, seen.insert d)
  let mut seen := seen.insert d
  for e in v.value.getUsedConstants do
    let (found, s) ← IRStatement.definedThrough c e seen
    seen := s
    if found then return (true, seen)
  return (false, seen)

def IRStatement.withOpaque (c : Name) (levels : List Name) (candidate target : Expr) : MetaM (Expr × Expr) := do
  let some (.defnInfo d) := (← getEnv).find? c | return (candidate, target)
  -- Nor another of the project's definitions that is defined through c (an alias of c, say): the kernel would unfold
  -- it to c, so "c(n) = d(n)" with d := c would pass. A reading written from c's body never uses one.
  let mut seen : NameSet := {}
  for e in candidate.getUsedConstants do
    if e == c then continue
    let (found, s) ← IRStatement.definedThrough c e seen
    seen := s
    if found then throwError "the statement uses {e}, which is defined through {c}"
  unless d.levelParams.length == levels.length do return (candidate, target)
  let us := levels.map Level.param
  if (candidate.find? fun x => x.isConstOf c && x.constLevels! != us).isSome then
    throwError "the statement uses {c} at other universe levels than the declaration"
  let ty := d.type.instantiateLevelParams d.levelParams us
  Meta.withLocalDeclD `self ty fun f => do
    let abstract (e : Expr) : Expr := e.replace fun x => if x.isConstOf c then some f else none
    return (← Meta.mkForallFVars #[f] (abstract candidate), ← Meta.mkForallFVars #[f] (abstract target))

/--
`#check_statement name against P` checks that the kernel considers the full declared
type of `name` definitionally equal to `P`: a proposition for a theorem, or a type, as the type of
a constructor. A proposition may instead be equivalent to it by `push_cast` or `norm_cast`, which only move type
conversions (`IRStatement.castEquivalent`). Write all parameters as binders in `P`. The declaration's
universe names are in scope. With `opaque_`, that definition is not unfolded (`IRStatement.withOpaque`).
-/
def IRStatement.checkReading (info : ConstantInfo) (prop : Syntax) (opaque_ : Option Name := none) :
    CommandElabM Unit := do
  let name := info.name
  liftTermElabM do
    Term.withLevelNames info.levelParams do
      let candidate ← Term.elabType prop
      Term.synthesizeSyntheticMVarsNoPostponing
      let candidate ← instantiateMVars candidate
      if candidate.hasExprMVar || candidate.hasFVar || candidate.hasSorry then
        throwErrorAt prop "the statement must be closed and contain no holes or sorry"

      -- Only inferred universe levels in the candidate may be instantiated.
      -- The reference type is taken verbatim from the environment with rigid levels.
      if candidate.hasLevelMVar then
        discard <| tryCatchRuntimeEx (Meta.withTransparency .all <| Meta.isDefEq candidate info.type)
          fun _ => pure false
      let candidate ← instantiateMVars candidate
      -- If unification leaves universe levels open (it may give up on a large statement), try the declaration's
      -- universe parameters for them, in each order; the kernel comparison below still decides.
      let candidate ← if !candidate.hasLevelMVar then pure candidate else do
        let mvars := (Lean.collectLevelMVars {} candidate).result.toList
        let params := info.levelParams.map Level.param
        let env ← getEnv
        let tries := if mvars.length == params.length && params.length ≤ 4 then IRStatement.orders params else []
        let found := tries.findSome? fun order =>
          let c := candidate.replaceLevel fun l => match l with
            | .mvar m => (mvars.zip order).lookup m
            | _ => none
          match Kernel.isDefEq env {} c info.type with
          | .ok true => some c
          | _ => none
        -- None fits: keep the first, so that the kernel comparison reports the mismatch.
        let first := tries.head?.map fun order => candidate.replaceLevel fun l => match l with
          | .mvar m => (mvars.zip order).lookup m
          | _ => none
        pure (found.getD (first.getD candidate))
      if candidate.hasLevelMVar then
        let open_ := (Lean.collectLevelMVars {} candidate).result.size
        throwErrorAt prop m!"unresolved universe levels in statement for '{name}' ({open_} open, the declaration \
          has {info.levelParams.length} universe parameters); specify the universes"

      let env ← getEnv
      discard <| ofExceptKernelException (Kernel.check env {} candidate)
      let reading := candidate
      let (candidate, target) ← match opaque_ with
        | some c => IRStatement.withOpaque c info.levelParams candidate info.type
        | none => pure (candidate, info.type)
      unless ← ofExceptKernelException (Kernel.isDefEq env {} candidate target) do
        unless ← IRStatement.castEquivalent candidate target do
          withOptions (fun opts => opts.setBool `pp.universes true) do
            throwErrorAt prop m!"statement mismatch for '{name}'\n  IR:   {candidate}\n  Lean: {info.type}"
      -- The reading's own arithmetic, numerals and conversions, which the reader judges (selector.refusal) like a
      -- statement's: what the reading's symbols denote, however it was made (a project's rules included).
      let tree ← withTheReader Core.Context (fun ctx => { ctx with maxHeartbeats := 0 }) <|
        IRStatement.Export.tree { unfold := #[] } reading
      logInfo m!"IR-TREE {tree.compress}"

elab "#check_statement " decl:ident " against " prop:term : command => do
  let info ← getConstInfo (← resolveGlobalConstNoOverload decl)
  IRStatement.checkReading info prop

/-- `#check_definition c name against P`: `#check_statement name against P` with the definition `c` opaque on both
sides (`IRStatement.withOpaque`), for a glossary entry of `c` (name: the statement the glossary made of it). -/
elab "#check_definition " c:ident decl:ident " against " prop:term : command => do
  let info ← getConstInfo (← resolveGlobalConstNoOverload decl)
  IRStatement.checkReading info prop (some (← resolveGlobalConstNoOverload c))
