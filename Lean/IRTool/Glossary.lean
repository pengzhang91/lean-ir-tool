import Lean
import IRTool.Export

/-!
# Definition statements for the glossary

`#ir_glossary c` states what the constant `c` of a label means, as something the kernel checks a reading against
(its *target*):
* a definition `c := fun x₁ … xₙ => body`: the theorem `IRGlossary.c : ∀ x₁ … xₙ, c x₁ … xₙ ↔ body` when
  `c x₁ … xₙ` is a proposition, and `∀ x₁ … xₙ, c x₁ … xₙ = body` otherwise, proved by `Iff.rfl` or `rfl` under
  the binders, so the kernel accepts it only if `body` is the definition of `c`, unfolded once;
* a structure whose values are propositions (such as a class `IsX`): the theorem
  `IRGlossary.c : ∀ ps, c ps ↔ F₁ ∧ … ∧ Fₖ`, whose conjuncts are its fields, proved from the constructor and
  the projections;
* a structure of data (not a class) with an explicit data field: the theorem `IRGlossary.S : ∀ ps fs, IsElement
  (S ps) (mk ps fs)` (a reading writes the constructor with its data fields' labels); the entries of its constructor
  and of its data fields point to it (kind "structure");
* any other structure, and an inductive type with one constructor: the constructor itself, whose type says what
  makes an element (its fields and their conditions);
* a projection onto a proof field: the projection itself, whose type is the field's statement;
* a projection onto a data field: the theorem `IRGlossary.c : ∀ ps fs, c ps (mk ps fs) = fᵢ`, proved by `rfl`.
* a definition by recursion or pattern matching: the theorem `IRGlossary.c`, the conjunction of its equation lemmas
  (which Lean generates; an equation between propositions as an equivalence), with the leading binders they all share
  (the definition's parameters) quantified once, proved by them;
* an inductive proposition with several constructors: the theorem `IRGlossary.c`, the conjunction of their
  statements, with the leading binders they all share (the type's parameters) quantified once, proved by the
  constructors;
* a constructor of an inductive type of data: the theorem `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes
  and what it makes; a constructor of an inductive proposition: its statement;
* an inductive type of data with several constructors: the theorem `IRGlossary.T`, under its parameters, what each
  constructor makes (an enumeration: the list of its elements, all different); a mutual or nested one has no
  statement of its own: its constructors are read, and `#ir_glossary` lists them;
* a theorem used as a label: the theorem itself (its statement).
`#ir_glossary_export c` prints the export (`#ir_export`) of the target's type.
-/

namespace IRStatement.Glossary
open Lean Meta Elab Command

/-- The name of the definition statement of `c`. -/
def statementName (c : Name) : Name := `IRGlossary ++ c

/-- What `#ir_glossary` found: the kind of reading ("prop", "data", "type", "constructor", "theorem", "structure", or
"inductive" for an inductive type of data with several constructors, which has no reading of its own), the constant a
reading is checked against, and the constructors of an "inductive" (for a "structure": its constructor and the
projections onto its data fields, whose entries point to it), and the constructors of an inductive type with several
constructors whose statement lists them one by one (`rules`: the entry names each item by its constructor, as shown,
not read). -/
structure Target where
  kind : String
  target : Name
  ctors : List Name := []
  rules : List Name := []

universe u

/-- `IsElement α a`: `a` is an element of `α`. A constructor `k` is read as `∀ xs, IsElement T (k xs)`; what the
kernel compares is the reading's `T` and `k xs`: the constructor, its arguments and the type of what it makes. An
inductive proposition, not a definition: the kernel does not unfold it, so two statements `IsElement T a` and
`IsElement T' a'` are definitionally equal only when `T ≡ T'` and `a ≡ a'` (a definition `:= True` would make them all
equal). -/
inductive IsElement (α : Sort u) : α → Prop
  | intro (a : α) : IsElement α a

private def addTheorem (c : Name) (levels : List Name) (type value : Expr) : CommandElabM Unit :=
  liftCoreM <| addDecl <| .thmDecl { name := statementName c, levelParams := levels, type, value }

/-- The theorem `∀ ps, S ps ↔ F₁ ∧ … ∧ Fₖ` of a structure `S` in `Prop` whose fields do not depend on each other. -/
private def propStructure (S : Name) (info : InductiveVal) (ctor : ConstructorVal) : CommandElabM Unit := do
  let us := info.levelParams.map Level.param
  let env ← getEnv
  let fields := getStructureFields env S
  let projs := fields.map fun f => (getProjFnForField? env S f).get!
  let (type, value) ← liftTermElabM do
    forallTelescope (info.type.instantiateLevelParams info.levelParams us) fun ps _ => do
      let lhs := mkAppN (.const S us) ps
      let ctorTy ← instantiateForall (ctor.type.instantiateLevelParams ctor.levelParams us) ps
      forallTelescope ctorTy fun fs _ => do
        let tys ← fs.mapM fun f => inferType f
        for i in [0:tys.size] do
          if tys[i]!.hasAnyFVar (fs.contains <| .fvar ·) then
            throwError "{S} has a field whose statement depends on another field"
        if tys.isEmpty then throwError "{S} has no fields"
        -- F₁ ∧ (F₂ ∧ … Fₖ), and its proof from h : S ps, and the constructor applied to a proof of it.
        let rhs := tys.pop.foldr mkAnd tys.back!
        let forward ← withLocalDeclD `h lhs fun h => do
          let parts := projs.map fun p => mkAppN (.const p us) (ps.push h)
          let mut pf := parts.back!
          let mut ty := tys.back!
          for i in (List.range (parts.size - 1)).reverse do
            pf := mkApp4 (.const ``And.intro []) tys[i]! ty parts[i]! pf
            ty := mkAnd tys[i]! ty
          mkLambdaFVars #[h] pf
        let backward ← withLocalDeclD `h rhs fun h => do
          let mut parts := #[]
          let mut rest := h
          let mut ty := rhs
          for i in [0:tys.size - 1] do
            let tail := tys.extract (i + 1) tys.size
            let tailTy := tail.pop.foldr mkAnd tail.back!
            parts := parts.push (mkApp3 (.const ``And.left []) tys[i]! tailTy rest)
            rest := mkApp3 (.const ``And.right []) tys[i]! tailTy rest
            ty := tailTy
          parts := parts.push rest
          mkLambdaFVars #[h] (mkAppN (.const ctor.name us) (ps ++ parts))
        let iff := mkApp4 (.const ``Iff.intro []) lhs rhs forward backward
        return (← mkForallFVars ps (mkIff lhs rhs), ← mkLambdaFVars ps iff)
  addTheorem S info.levelParams type value

/-- The theorem `∀ ps fs, c ps (mk ps fs) = fᵢ` of the projection `c` onto the data field `i`. -/
private def dataProjection (c : Name) (S : Name) (i : Nat) (ctor : ConstructorVal) (levels : List Name) :
    CommandElabM Unit := do
  let us := levels.map Level.param
  let (type, value) ← liftTermElabM do
    forallTelescope (ctor.type.instantiateLevelParams ctor.levelParams us) fun xs _ => do
      let ps := xs.extract 0 ctor.numParams
      let fs := xs.extract ctor.numParams xs.size
      let mk := mkAppN (.const ctor.name us) xs
      let lhs := mkAppN (.const c us) (ps.push mk)
      return (← mkForallFVars xs (← mkEq lhs fs[i]!), ← mkLambdaFVars xs (← mkEqRefl lhs))
  let _ := S
  addTheorem c levels type value

/-- Statements `∀ xs, Pᵢ` with their proofs as one statement `∀ ys, P₁′ ∧ … ∧ Pₖ′`, where ys are the leading binders
that all of them share (the same names and types, in order: a definition's parameters, which each of its equations
quantifies again; not pattern variables that happen to have a parameter's type), proved by applying each proof to ys.
A reading then states the shared variables once, before the list. -/
private partial def sharedConjunction (parts : List (Expr × Expr)) (ys : Array Expr := #[]) : MetaM (Expr × Expr) := do
  let some (t₀, _) := parts.head? | throwError "nothing to state"
  if let .forallE n d _ bi := t₀ then
    if parts.length > 1 then
      let same ← parts.allM fun (t, _) => match t with
        | .forallE n' d' _ bi' => if bi' == bi && n' == n then isDefEq d d' else pure false
        | _ => pure false
      if same then
        return ← withLocalDecl n bi d fun y =>
          sharedConjunction (parts.map fun (t, p) => (t.bindingBody!.instantiate1 y, mkApp p y)) (ys.push y)
  let some (lastTy, lastPf) := parts.getLast? | throwError "nothing to state"
  let (type, value) := parts.dropLast.foldr (init := (lastTy, lastPf)) fun (t, p) (ty, pf) =>
    (mkAnd t ty, mkApp4 (.const ``And.intro []) t ty p pf)
  return (← mkForallFVars ys type, (← mkLambdaFVars ys value).headBeta)

/-- A proof of `goal` by a tactic, or none (the kernel checks the proof term when the theorem is added). -/
private def proveBy (goal : Expr) (tactic : TSyntax `tactic) : TermElabM (Option Expr) := do
  let mvar ← mkFreshExprMVar goal
  let closed ← try pure (← Tactic.run mvar.mvarId! (Tactic.evalTactic tactic)).isEmpty catch _ => pure false
  unless closed do return none
  let proof ← instantiateMVars mvar
  return if proof.hasMVar || proof.hasSorry then none else some proof

/-- The parts of an enumeration's statement, for the parameters `ps`: `∀ x, x ∈ [k₁, …, kₙ]` and `kᵢ ≠ kⱼ` for i < j,
proved by cases and simp. -/
private def enumerationParts (c : Name) (us : List Level) (ctors : List ConstructorVal) (ps : Array Expr) :
    TermElabM (Option (List (Expr × Expr))) := do
  let T := mkAppN (.const c us) ps
  let elems := ctors.map fun k => mkAppN (.const k.name us) ps
  if elems.isEmpty then return none
  -- x ∈ [k₁, …, kₙ]: one line ("x ∈ [*left*, *stay*, *right*] for every *direction* x"), where k₁ ∨ … ∨ kₙ nests.
  let exhaust ← withLocalDeclD `x T fun x => do
    mkForallFVars #[x] (← mkAppM ``Membership.mem #[← mkListLit T elems, x])
  let mut pairs : Array Expr := #[]
  for a in [0:elems.length] do
    for b in [a+1:elems.length] do
      pairs := pairs.push (← mkAppM ``Ne #[elems[a]!, elems[b]!])
  if pairs.isEmpty then return none
  let distinct := pairs.pop.foldr (init := pairs.back!) mkAnd
  let some p₁ ← proveBy exhaust (← `(tactic| (intro x; cases x <;> simp))) | return none
  let some p₂ ← proveBy distinct (← `(tactic| simp)) | return none
  return some [(exhaust, p₁), (distinct, p₂)]

/-- The parts of another inductive type's statement, for the parameters `ps`: what each constructor makes (as a
constructor's own statement), one part per constructor. That these are the only ways to make an element, and that
different constructors or arguments make different elements, is what an inductive type is; the conventions say so (as
for a property defined inductively), and the entry does not spell out the induction principle (v0.1: a reader found
the recursor's statement, “Let P be a function from E to Prop …”, unreadable). -/
private def constructorParts (c : Name) (us : List Level) (ctors : List ConstructorVal) (ps : Array Expr) :
    TermElabM (List (Expr × Expr)) := do
  let mut parts := []
  for k in ctors do
    let ty ← instantiateForall (k.type.instantiateLevelParams k.levelParams us) ps
    parts := parts ++ [← forallTelescope ty fun xs res => do
      let made := mkAppN (.const k.name us) (ps ++ xs)
      let level ← getLevel res
      return (← mkForallFVars xs (mkApp2 (.const ``IsElement [level]) res made),
        ← mkLambdaFVars xs (mkApp2 (.const ``IsElement.intro [level]) res made))]
  return parts

/-- An inductive type of data with several constructors, stated as what makes its elements, under its parameters
(stated once): an enumeration (no indices, constructors without arguments) as the list of its elements, all
different; another type by what each constructor makes. None for a mutual or nested type, or one whose recursor
eliminates only into Prop. -/
private def inductiveStatement (c : Name) (i : InductiveVal) : TermElabM (Option (Expr × Expr)) := do
  unless i.all.length == 1 && i.numNested == 0 do return none
  -- Not a type in `Sort u` that may be Prop (u = 0), where two constructors may give the same proof.
  unless ← forallTelescopeReducing i.type fun _ s => return s.isSort && s.sortLevel!.isNeverZero do return none
  let us := i.levelParams.map Level.param
  let some (.recInfo r) := (← getEnv).find? (c ++ `rec) | return none
  unless r.levelParams.length == i.levelParams.length + 1 do return none
  let ctors ← i.ctors.mapM fun k => do
    let .ctorInfo v ← getConstInfo k | throwError "{k} is not a constructor"
    pure v
  forallBoundedTelescope (i.type.instantiateLevelParams i.levelParams us) i.numParams fun ps _ => do
    let parts? ← if i.numIndices == 0 && ctors.all (·.numFields == 0) then enumerationParts c us ctors ps
      else some <$> constructorParts c us ctors ps
    let some parts := parts? | return none
    let some (lastTy, lastPf) := parts.getLast? | return none
    let (type, value) := parts.dropLast.foldr (init := (lastTy, lastPf)) fun (t, p) (ty, pf) =>
      (mkAnd t ty, mkApp4 (.const ``And.intro []) t ty p pf)
    return some (← mkForallFVars ps type, ← mkLambdaFVars ps value)

/-- The statement `∀ ps fs, IsElement (S ps) (mk ps fs)` of a structure `S` of data (a class too), which a reading writes
with the labels of its explicit data fields ("Together, these make *mk*(*f₁*: x₁, …), an element of *S*(ps).", the
constructor applied by name in Lean; proofs passed by assumption, instances left to Lean): what makes an element and
the value of each field, all compared by the kernel (`IsElement` is not unfolded). Returns the constructor and the
projections onto the explicit data fields, whose entries point to it; none if the structure has no explicit data field
or has another implicit field. (A statement `let x := mk ps fs; f₁ x = fs₁ ∧ …` would reduce to `fs₁ = fs₁ ∧ …`, which
any reading with the same binders matches.) -/
private def dataStructure (S : Name) (info : InductiveVal) (ctor : ConstructorVal) :
    CommandElabM (Option (List Name)) := do
  let env ← getEnv
  let us := info.levelParams.map Level.param
  let some projs := (getStructureFields env S).mapM (getProjFnForField? env S ·) | return none
  let found ← liftTermElabM do
    forallTelescope (ctor.type.instantiateLevelParams ctor.levelParams us) fun xs T => do
      let fs := xs.extract ctor.numParams xs.size
      if fs.size != projs.size then return none
      let mut covered := [ctor.name]
      for i in [:fs.size] do
        let bi ← fs[i]!.fvarId!.getBinderInfo
        if bi.isInstImplicit then continue
        unless bi.isExplicit do return none
        unless ← isProp (← inferType fs[i]!) do covered := covered ++ [projs[i]!]
      if covered.length == 1 then return none
      let made := mkAppN (.const ctor.name us) xs
      let level ← getLevel T
      -- In a universe that may be Prop, two elements could be equal by proof irrelevance.
      unless level.isNeverZero do return none
      return some (← mkForallFVars xs (mkApp2 (.const ``IsElement [level]) T made),
        ← mkLambdaFVars xs (mkApp2 (.const ``IsElement.intro [level]) T made), covered)
  let some (type, value, covered) := found | return none
  addTheorem S info.levelParams type value
  return some covered

/-- Add the definition statement of `c` if it needs one, and say what a reading of `c` is checked against. -/
def glossary (c : Name) : CommandElabM Target := do
  let env ← getEnv
  match ← getConstInfo c with
  | .defnInfo d =>
    if let some p ← liftCoreM <| getProjectionFnInfo? c then
      let some (.ctorInfo ctor) := env.find? p.ctorName | throwError "{c}: no constructor"
      let S := ctor.induct
      -- The field's type: a proof field is read from the projection's type, a data field by its computation rule.
      let proof ← liftTermElabM <| forallTelescope d.type fun _ body => isProp body
      if proof then return { kind := "theorem", target := c }
      dataProjection c S p.i ctor d.levelParams
      return { kind := "data", target := statementName c }
    -- A compiled recursion or pattern match is not the definition as written.
    let compiled (n : Name) : Bool :=
      let last := n.components.getLast?.map (·.toString) |>.getD ""
      n == c || last.startsWith "match_" ||
        ["brecOn", "rec", "recOn", "casesOn", "below", "fix", "fixF"].contains last
    if (d.value.find? fun e => e.isConst && compiled e.constName!).isSome || env.contains (c ++ `_unsafe_rec) then
      -- A definition by recursion or pattern matching is read by its equations, which Lean generates.
      let some eqns ← liftTermElabM <| getEqnsFor? c
        | throwError "{c} is defined by recursion or pattern matching"
      let us := d.levelParams.map Level.param
      let parts ← eqns.toList.mapM fun e => do
        let info ← getConstInfo e
        let ty := info.type.instantiateLevelParams info.levelParams us
        -- An equation between propositions is stated as an equivalence, which a reading can say.
        liftTermElabM <| forallTelescope ty fun xs eq => do
          if let some (α, lhs, rhs) := eq.eq? then
            if α.isProp then
              return (← mkForallFVars xs (mkIff lhs rhs),
                      ← mkLambdaFVars xs (mkApp3 (.const ``Iff.of_eq []) lhs rhs (mkAppN (.const e us) xs)))
          return (ty, Expr.const e us)
      -- The parameters that every equation quantifies are stated once (sharedConjunction).
      let (type, value) ← liftTermElabM <| sharedConjunction parts
      addTheorem c d.levelParams type value
      return { kind := "theorem", target := statementName c }
    -- A proof inside the definition is stored as an auxiliary lemma `…._proof_n`; that is not recursion.
    -- Other internal constants (private definitions, for example) have no name a reading could use.
    let proofAux (n : Name) : Bool := match n with
      | .str _ s => s.startsWith "_proof_" || s.startsWith "proof_"
      | _ => false
    if let some e := d.value.find? fun e => e.isConst && e.constName!.isInternal && !proofAux e.constName! then
      throwError "{c} uses the internal constant {e.constName!}"
    let us := d.levelParams.map Level.param
    let (type, proof, kind) ← liftTermElabM do
      lambdaTelescope (d.value.instantiateLevelParams d.levelParams us) fun xs body => do
        let lhs := mkAppN (.const c us) xs
        if ← isProp lhs then
          return (← mkForallFVars xs (mkIff lhs body),
                  ← mkLambdaFVars xs (mkApp (.const ``Iff.refl []) lhs), "prop")
        else
          let kind := if (← whnf (← inferType lhs)).isSort then "type" else "data"
          return (← mkForallFVars xs (← mkEq lhs body), ← mkLambdaFVars xs (← mkEqRefl lhs), kind)
    addTheorem c d.levelParams type proof
    return { kind, target := statementName c }
  | .thmInfo _ => return { kind := "theorem", target := c }
  | .inductInfo i =>
    if i.ctors.length > 1 then
      -- An inductive proposition with several constructors: their statements, the ways to prove it.
      let isPropType ← liftTermElabM <| forallTelescope i.type fun _ body => return body.isProp
      unless isPropType do
        -- An inductive type of data: its constructors, each as what it takes and what it makes, in one statement;
        -- a mutual or nested type only lists its constructors.
        if let some (type, value) ← liftTermElabM (inductiveStatement c i) then
          addTheorem c i.levelParams type value
          return { kind := "theorem", target := statementName c, ctors := i.ctors, rules := i.ctors }
        return { kind := "inductive", target := c, ctors := i.ctors }
      let us := i.levelParams.map Level.param
      let parts ← i.ctors.mapM fun k => do
        let info ← getConstInfo k
        pure (info.type.instantiateLevelParams info.levelParams us, Expr.const k us)
      -- The parameters that every constructor quantifies alike are stated once (sharedConjunction), as for the
      -- equations of a definition: "Let S be a type. Let P be … All of the following hold: …".
      let (type, value) ← liftTermElabM <| sharedConjunction parts
      addTheorem c i.levelParams type value
      return { kind := "theorem", target := statementName c, rules := i.ctors }
    let [ctorName] := i.ctors | throwError "{c} is an inductive type with no constructors"
    let .ctorInfo ctor ← getConstInfo ctorName | throwError "{c}: no constructor"
    let isPropType ← liftTermElabM <| forallTelescope i.type fun _ body => return body.isProp
    if isPropType && isStructure env c then
      propStructure c i ctor
      return { kind := "prop", target := statementName c }
    -- A structure of data (a class too): its constructor and its data fields in one statement, which their entries
    -- point to.
    if isStructure env c then
      if let some covered ← dataStructure c i ctor then
        return { kind := "structure", target := statementName c, ctors := covered }
      -- Otherwise "Together, these make a T." would name its data fields by the binders alone, which the kernel does
      -- not compare: no entry when it has one (an implicit field, say).
      let data ← liftTermElabM <| forallTelescope (ctor.type.instantiateLevelParams ctor.levelParams
          (ctor.levelParams.map Level.param)) fun xs _ => (xs.extract ctor.numParams xs.size).anyM fun x => do
        return !(← x.fvarId!.getBinderInfo).isInstImplicit && !(← isProp (← inferType x))
      if data then throwError "{c}: a structure whose data fields cannot all be read by name"
    return { kind := "constructor", target := ctorName }
  -- A constructor is read with its type (above); an axiom or an opaque constant has no body to read.
  | .ctorInfo k =>
    let some (.inductInfo i) := env.find? k.induct | throwError "{c}: no inductive type"
    if ← liftTermElabM <| forallTelescope i.type fun _ body => return body.isProp then
      -- A constructor of an inductive proposition: one way to prove it, read like a theorem.
      return { kind := "theorem", target := c }
    let us := k.levelParams.map Level.param
    let (type, value) ← liftTermElabM do
      forallTelescope (k.type.instantiateLevelParams k.levelParams us) fun xs ty => do
        let made := mkAppN (.const c us) xs
        let level ← getLevel ty
        return (← mkForallFVars xs (mkApp2 (.const ``IsElement [level]) ty made),
          ← mkLambdaFVars xs (mkApp2 (.const ``IsElement.intro [level]) ty made))
    addTheorem c k.levelParams type value
    return { kind := "theorem", target := statementName c }
  | .recInfo _ => throwError "{c} is a recursor"
  | .axiomInfo _ => throwError "{c} is an axiom"
  | .opaqueInfo _ => throwError "{c} is opaque"
  | _ => throwError "{c} is not a definition"

elab "#ir_glossary " id:ident : command => do
  let c ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let env ← getEnv
  let t ← glossary c
  -- Where the definition is, and what it defines.
  let main ← getMainModule
  let file := match env.getModuleIdxFor? c with
    | some i => env.header.moduleNames[i.toNat]!.toString
    | none => main.toString
  let line := (← liftCoreM <| findDeclarationRanges? c).map (·.range.pos.line) |>.getD 0
  -- The type a constructor or a field belongs to, which a page shows them under: "constructor:T" or "field:S".
  let part := match env.find? c with
    | some (.ctorInfo v) => s!"constructor:{v.induct}"
    | _ => match env.getProjectionFnInfo? c with
      | some info => match env.find? info.ctorName with
        | some (.ctorInfo v) => s!"field:{v.induct}"
        | _ => ""
      | none => ""
  logInfo (Json.compress (Json.arr #["definition", toJson c.toString, toJson t.kind, toJson file, toJson line,
    toJson t.target.toString, toJson (t.ctors.map (·.toString)), toJson part, toJson (t.rules.map (·.toString))]))

/-- `#ir_glossary_export c`, after `#ir_glossary c`: the export of the type of what a reading of `c` is checked
against. -/
elab "#ir_glossary_export " id:ident : command => do
  let c ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let info ← getConstInfo c
  let target := if (← getEnv).contains (statementName c) then statementName c else
    match info with
    | .inductInfo i => i.ctors.headD c
    | _ => c
  let info ← getConstInfo target
  let json ← liftTermElabM do
    let force ← withTheReader Core.Context (fun ctx => { ctx with maxHeartbeats := 0 })
      (IRStatement.Export.mismatches info.type {})
    withTheReader Core.Context (fun ctx => { ctx with maxHeartbeats := 0 }) <|
      IRStatement.Export.tree { unfold := #[], force := force } info.type
  logInfo (Json.compress (Json.arr #[toJson info.name.toString, json]))

/-- `#ir_module c` logs where `c` is declared, `["module", c, module]`, so that the glossary keeps the
project's own constants. -/
elab "#ir_module " id:ident : command => do
  let c ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let env ← getEnv
  let main ← getMainModule
  let file := match env.getModuleIdxFor? c with
    | some i => env.header.moduleNames[i.toNat]!.toString
    | none => main.toString
  logInfo (Json.compress (Json.arr #["module", toJson c.toString, toJson file]))

end IRStatement.Glossary
