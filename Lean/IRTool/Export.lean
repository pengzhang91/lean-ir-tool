import Lean

/-!
# Structural export for the IR statement reader

`#ir_export decl unfolding c₁ c₂ …` prints the full elaborated type of `decl` as a JSON
tree. It keeps the structure of every subterm, so that the Python selector can choose
GF constructions by the shape of the expression. Each listed definition is delta-expanded
where it occurs; the node `unfolded` records the constant and its explicit arguments next
to the body.

Node shapes (all JSON arrays):
* `["forall", name, binderInfo, domainIsProp, usesBinder, dom, body]`
* `["exists", name, domainIsProp, dom, body]`
* `["and" | "or" | "iff", a, b]`, `["not", a]`
* `["let", name, type, value, body]`, `["lam", name, dom, body, bodyIsProp]`
* `["var", name, [explicit args]]` — a local, possibly applied
* `["const", name, [explicit args]]` — a constant, possibly applied; a membership `Membership.mem` adds
  the head constant of its collection type as a fourth element, an arithmetic operation (`HAdd.hAdd`,
  `HSub.hSub`, `HMul.hMul`, `HDiv.hDiv`) the head constant of its type, and a sum `tsum` the tree of its value's type. An argument of a constant that is a
  proof is `["proof", parameter name, tree, provable]`, where `provable` says whether `hiddenTactic`
  proves the argument's type in its local context, so that a reading may leave the proof to Lean.
  An implicit argument that Lean cannot recover from the other arguments is `["named", parameter name,
  tree]` (see `shownImplicits`)
* `["nat", n]`, `["sort", text]`, `["unfolded", const, [explicit args], body]`
* `["match", [discriminants], [alternatives], plain, overlaps]` — a `match`: each alternative is
  `["alt", [["pvar", name, type, inPattern], …], [patterns], value]`, `plain` is the matcher's `const` node, and
  `overlaps` lists the pairs [i, j] of alternatives that a value may match both (see `disjoint`)
* a `const` node ends with `["uses", [names]]` when the application uses local variables (instances included)
  only in arguments that a reading does not show
-/

namespace IRStatement.Export
open Lean Meta Elab Command

private def arr (xs : List Json) : Json := Json.arr xs.toArray

/-- The coercions of a project's grammar extensions whose applications record their type, like the coercions
of `typed` below (selector.notation with cast=True): their full names, separated by spaces. -/
register_option ir.typed : String := {
  defValue := ""
  descr := "coercions of grammar extensions whose applications record their type" }

/-- The constants whose applications record their type: the core's coercions, pairs, and the coercions of the
option `ir.typed`. -/
private def typed : CoreM (List Name) := do
  let extra := (ir.typed.get (← getOptions)).splitOn " " |>.filter (· ≠ "") |>.map String.toName
  return [`Nat.cast, `Int.cast, `Complex.ofReal, `Fin.val, `Subtype.val, `Prod.mk] ++ extra

/-- How a reading proves a proof argument that it does not show and that is not a hypothesis in
scope. `reader.py` writes the same tactic into the readings' Lean form. -/
def hiddenTactic : String := "((try simp only [IRStatement.natSub, IRStatement.natDiv] at *); first | assumption | linarith | positivity | omega | simp_all +zetaDelta)"

/-- Whether `hiddenTactic` proves `ty` in the current local context. Nothing is kept: the state,
including any message the attempt logs, is restored. -/
private def tacticProves (ty : Expr) : TermElabM Bool := do
  let .ok stx := Parser.runParserCategory (← getEnv) `tactic hiddenTactic | return false
  let saved ← saveState
  let ok ← try
      let goal ← mkFreshExprMVar ty
      let rest ← Tactic.run goal.mvarId! (Tactic.evalTactic stx)
      pure (rest.isEmpty && !(← MonadLog.hasErrors))
    catch _ => pure false
  saved.restore
  return ok

private def text (e : Expr) : MetaM String := do
  if let .sort (.succ (.param _)) := e then return "Type _"
  return toString (← ppExpr e)

/-- How an argument is shown: as itself, as a proof of the named parameter, or by the name of an
implicit parameter that Lean cannot recover from the other arguments. -/
private inductive Shown where
  | arg
  | proof (param : Name)
  | named (param : Name) (module : String)
  | inst
  deriving Inhabited

/-- For each parameter of `f`'s type, whether it is an implicit parameter that a reading shows. The answer
depends on the constant only, not on how many arguments one occurrence gives, so that a label takes the same
arguments wherever it occurs. Lean recovers an implicit parameter from the arguments when the type of a later
shown argument mentions it (an explicit proof counts: its type fixes what it proves), or when an instance argument outputs
it (an `outParam` of the class). Any other implicit parameter is determined only by the expected type, if at
all, so the reading shows it, by name. A proof, an instance argument (also an implicit one) and a parameter
past the arguments are never shown this way. -/
private def shownAmong (xs : Array Expr) : MetaM (Array Bool) := do
    let mut shown := Array.replicate xs.size false
    let mut recovered : Std.HashSet FVarId := {}
    for k in [0:xs.size] do
      let i := xs.size - 1 - k
      let decl ← xs[i]!.fvarId!.getDecl
      let proof ← isProp decl.type
      match decl.binderInfo with
      | .default =>
        recovered := (Lean.collectFVars {} decl.type).fvarIds.foldl (init := recovered) fun s v => s.insert v
      | .instImplicit =>
        let cls := decl.type.getAppFn
        if let .const c _ := cls then
          let outs := getOutParamPositions? (← getEnv) c |>.getD #[]
          for p in outs do
            if let some a := decl.type.getAppArgs[p]? then
              recovered := (Lean.collectFVars {} a).fvarIds.foldl (init := recovered) fun s v => s.insert v
      | _ =>
        -- An implicit instance (as a class's projections take the class's instance parameters) is left to
        -- instance resolution.
        if !proof && !recovered.contains xs[i]!.fvarId! && (← isClass? decl.type).isNone then
          shown := shown.set! i true
          recovered := (Lean.collectFVars {} decl.type).fvarIds.foldl (init := recovered) fun s v => s.insert v
    return shown

private def shownImplicits (f : Expr) : MetaM (Array Bool) := do
  forallTelescope (← inferType f) fun xs _ => shownAmong xs

/-- An alternative's type `∀ fields, …` with the binder names of the alternative's value `fun c => …`. -/
def fieldNames : Expr → Expr → Expr
  | .forallE m d b bi, .lam n _ v _ => .forallE (if n.isAnonymous then m else n) d (fieldNames b v) bi
  | e, _ => e

/-- Classes that are not about arithmetic: an instance of one of them inside an instance term (`Fintype (Fin n)` for
a matrix product, `DecidableEq (Fin n)`) says nothing about how the operation computes. -/
def otherClasses : List Name := [``Decidable, ``DecidableEq, ``DecidablePred, ``DecidableRel, ``Nonempty, ``Inhabited,
  ``Subsingleton, ``LE, ``LT, ``Max, ``Min, ``BEq, ``LawfulBEq, ``Hashable, ``Repr, ``ToString, ``Membership, ``SizeOf,
  `Fintype, `Finite, `Unique, `IsEmpty, `LinearOrder, `PartialOrder, `Preorder, `Lattice, `SemilatticeSup,
  `SemilatticeInf, `NeZero, `Fact, `Countable, `Encodable, `Denumerable, `TopologicalSpace, `UniformSpace,
  `MetricSpace, `PseudoMetricSpace, `EMetricSpace, `PseudoEMetricSpace, `MeasurableSpace, `Norm, `Dist, `EDist,
  `Bornology, `OrderBot, `OrderTop, `BoundedOrder, `Bot, `Top, `CompleteLattice, `ConditionallyCompleteLattice,
  `FunLike, `DFunLike, `SetLike, `EquivLike,
  -- that a subobject is closed under operations (a property, not an operation)
  `SubmonoidClass, `AddSubmonoidClass, `SubgroupClass, `AddSubgroupClass, `SubringClass, `SubsemiringClass,
  `SubfieldClass, `SubalgebraClass, `MulMemClass, `AddMemClass, `InvMemClass, `NegMemClass, `OneMemClass,
  `ZeroMemClass, `SMulMemClass]

/-- The types a lift builds from others, pointwise or structurally: its instances on +, −, ·, ^, •, ∑ are those of
its components. (A function type has no head constant: Pi's instances are followed as generic ones.) `WithLp p V`
(EuclideanSpace, the L^p product) carries V's operations. -/
def liftHeads : List Name := [``Prod, `Finsupp, `Matrix, `Polynomial, `MvPolynomial, `AddMonoidAlgebra, `MonoidAlgebra,
  `WithLp]

/-- The positions of a lift's value arguments: `α × β` both, `ι →₀ M` M, `Matrix m n α` α, `R[X]` R,
`MvPolynomial σ R` R, `AddMonoidAlgebra k G` k, `WithLp p V` V. -/
def liftValues (h : Name) : List Nat :=
  if h == ``Prod then [0, 1] else if h == `Finsupp then [1] else if h == `Matrix then [2]
  else if h == `MvPolynomial || h == `WithLp then [1] else [0]

/-- Types whose operations from the libraries are those of another type: a subset with the operations of its type (a
subring, a subgroup, … as a subtype) and the units of a monoid (but their inverse and division, which are the unit
group's own). An instance on them from Mathlib or Lean is followed to the instances it is built from, like a generic
one; a project's own instance on a subtype is judged as it is (it may define another operation). -/
def transparentHeads : List Name := [``Subtype, `Units]

/-- The namespaces of the library instances on subtypes and units that give the type's own operation (a subobject's
operations are the ambient ones; `Units.instMul` is the monoid's product): only these are followed. Others are judged as
they are: Mathlib's `Nonneg.sub` on {x : ℝ // 0 ≤ x} is truncated, not ℝ's subtraction. -/
def ambientNamespaces : List Name := [`SubmonoidClass, `AddSubmonoidClass, `SubgroupClass, `AddSubgroupClass,
  `SubringClass, `SubsemiringClass, `SubfieldClass, `SubalgebraClass, `Submonoid, `AddSubmonoid, `Subgroup,
  `AddSubgroup, `Subring, `Subsemiring, `Subfield, `Subalgebra, `Submodule, `IntermediateField, `MulMemClass,
  `AddMemClass, `InvMemClass, `NegMemClass, `SMulMemClass, `OneMemClass, `ZeroMemClass, `Units]

/-- Whether a constant comes from the libraries (Mathlib, Lean, Std, Batteries) rather than a project. -/
def libraryConst (c : Name) : MetaM Bool := do
  let env ← getEnv
  let some i := env.getModuleIdxFor? c | return false
  let m := env.header.moduleNames[i.toNat]!
  return [`Mathlib, `Init, `Lean, `Std, `Batteries].contains m.getRoot

/-- The head of a type for the checks of numerals and conversions: its head after unfolding reducible definitions;
a project's own type name (`def Digit := Fin 10`) is unfolded further, a library's is kept (`ZMod 5` stays ZMod). -/
def typeHead (t : Expr) : MetaM String := do
  let r ← whnfR t
  let some h := r.getAppFn.constName? | return ""
  if ← libraryConst h then return h.toString
  return ((← whnf r).getAppFn.constName?.map toString).getD ""

/-- The parent structures of a class, or none for a class that is not a structure (`getAllParentStructures` panics on
those, and a panic is not an exception). -/
def parentClasses (k : Name) : MetaM (List Name) := do
  if isStructure (← getEnv) k then return (← getAllParentStructures k).toList else return []

/-- The roots of an instance term: where the operation it provides comes from, each with its class and the head
constants of its carriers. Follows projections (`Ring.toSub s`: the structure s), generic instances, whose carrier is a
variable (`instHSub [Sub α]`, `Monoid.Pow [Monoid M]`: their instance arguments), and lifts (`liftHeads`: their
instance arguments too, and the lift itself is a root); stops at an assumption (a local instance: root `assumption`
with the assumed class and all the classes it extends, `[Field F]`: Field, CommRing, DivisionRing, …, AddGroup, …)
or at another instance constant (`Real.instSub`, `instSubNat`, `Fin.instAdd…`), whose arguments are not followed (a
polynomial ring's exponents are not part of its subtraction). Instances of other classes (Fintype, DecidableEq, orders,
…) are skipped, assumed ones too (`[Fintype n]` of a matrix product), and so are proofs: an instance of a class that is
a proposition (`SMulCommClass`, `ContinuousConstSMul`, …) carries no data, so no operation comes from it. Each root also
names its instance constant (anonymous for an assumption), so that the selector can allow single library instances.
The selector decides from the roots whether the operation is exact arithmetic (an allow-list). -/
partial def instanceRoots (e : Expr) : MetaM (List (Name × List Name × Name)) := do
  let e := (← instantiateMVars e).headBeta
  if e.isLambda then
    return ← lambdaTelescope e fun _ b => instanceRoots b
  if ← isProof e then return []
  -- Whatever supplies it (an assumption, a projection of one, a constant): `MeasureSpace.toMeasurableSpace m`.
  if let some k := (← whnfR (← inferType e)).getAppFn.constName? then
    if otherClasses.contains k then return []
  if e.isFVar then
    let some k ← forallTelescopeReducing (← inferType e) fun _ b => pure b.getAppFn.constName?
      | return [(`assumption, [], .anonymous)]
    if otherClasses.contains k then return []
    return [(`assumption, k :: (← parentClasses k), .anonymous)]
  let some c := e.getAppFn.constName? | return [(`unknown, [], .anonymous)]
  let args := e.getAppArgs
  if let some info ← getProjectionFnInfo? c then
    if info.numParams < args.size then
      return ← instanceRoots args[info.numParams]!
  let (k, heads) ← forallTelescopeReducing (← getConstInfo c).type fun _ cls => do
    let mut hs : List Name := []
    for a in cls.getAppArgs do
      if (← whnf (← inferType a)).isSort then
        hs := hs ++ [(← whnfR a).getAppFn.constName?.getD .anonymous]
    return (cls.getAppFn.constName?.getD .anonymous, hs)
  if otherClasses.contains k then return []
  let concrete := heads.filter (!·.isAnonymous)
  -- Only an instance built from others (instance arguments to follow): ℕ+'s truncated subtraction, say, is its own.
  let builtFrom ← forallTelescopeReducing (← getConstInfo c).type fun xs _ =>
    xs.anyM fun x => return (← x.fvarId!.getBinderInfo).isInstImplicit
  let transparent := concrete.any transparentHeads.contains && builtFrom && (← libraryConst c)
    && ambientNamespaces.contains c.getRoot && !(concrete.contains `Units && (k == ``Inv || k == ``Div))
  let mut out := if concrete.isEmpty || transparent then [] else [(k, concrete, c)]
  -- A project's own instance with a carrier that is a variable (`[Ring α] : Sub α`, `[Monoid M] : Pow M ℕ`) is a root
  -- of its own: the operation it gives is the project's, whatever the instances it is built from.
  if concrete.length < heads.length && !transparent && !(← libraryConst c) then
    out := [(`projectInstance, [k], c)]
  let generic := concrete.length < heads.length || transparent
  let lift := concrete.any liftHeads.contains
  if generic || lift then
    -- A lift's own operation is that of its values (the entries of a matrix, the coefficients of a polynomial), not of
    -- its other types (the exponents of a polynomial ring): follow only the instances on its value arguments or on the
    -- lift itself (`Monoid.Pow [Monoid (Matrix n n α)]`, `Matrix.smul [SMul R α]`).
    let values ← if generic then pure none else do
      let mut vs : Array Expr := #[]
      for a in (← instantiateMVars (← inferType e)).getAppArgs do
        unless (← whnf (← inferType a)).isSort do continue
        let a ← whnfR a
        let some h := a.getAppFn.constName? | continue
        if liftHeads.contains h then
          vs := (vs.push a) ++ ((liftValues h).filterMap fun i => a.getAppArgs[i]?).toArray
      pure (some vs)
    for a in args do
      let some cls ← (try pure (some (← inferType a)) catch _ => pure none) | continue
      unless (← try pure (← isClass? cls).isSome catch _ => pure false) do continue
      if let some vs := values then
        let carriers ← forallTelescopeReducing cls fun _ b => b.getAppArgs.filterM fun x => do
          return (← whnf (← inferType x)).isSort
        unless ← vs.anyM (fun v => carriers.anyM (isDefEq v ·)) do continue
      out := out ++ (← instanceRoots a)
  return out

/-- The class applications that a local instance `e` makes available: its own, those of its parent structures and of its
fields that are instances themselves (`attribute [instance] C.act`), through projections, so with their arguments;
nothing below a module or an algebra, whose action agrees with the additive structure. -/
partial def suppliedClasses (e : Expr) (depth : Nat := 0) : MetaM (List Expr) := do
  let ty ← whnfR (← instantiateMVars (← inferType e))
  let some k := ty.getAppFn.constName? | return []
  if depth ≥ 8 || k == `Module || k == `Algebra then return [ty]
  let env ← getEnv
  unless isStructure env k do return [ty]
  let mut out := [ty]
  -- Parents that are not subobjects (a second parent whose fields overlap the first's) through their projections.
  for p in getStructureParentInfo env k do
    if p.subobject then continue
    -- The projection's last argument is the structure (an instance argument: mkAppM would not fill it).
    let pe? ← try
        let f ← mkConstWithFreshMVarLevels p.projFn
        let (ms, _, _) ← forallMetaTelescopeReducing (← inferType f)
        let some self := ms.back? | pure none
        if ← isDefEq (← inferType self) (← inferType e) then
          pure (some (← instantiateMVars (mkAppN f (ms.pop.push e))))
        else pure none
      catch _ => pure none
    let some pe := pe? | continue
    out := out ++ (← suppliedClasses pe (depth + 1))
  for f in getStructureFields env k do
    let parent := (isSubobjectField? env k f).isSome
    let instance_ := (env.contains (k ++ f)) && (← isInstance (k ++ f))
    unless parent || instance_ do continue
    let some p ← (try some <$> mkProjection e f catch _ => pure none) | continue
    unless (← isClass? (← inferType p)).isSome do continue
    out := out ++ (← suppliedClasses p (depth + 1))
  return out

/-- For n • a with n ∈ ℕ or ℤ: a local declaration whose type is a class (however it is bound, or a let: Lean makes each
a local instance) that supplies an action of ℕ or ℤ on any type, and is not a module or an algebra. Its n • a need not be
the repeated sum that an additive structure gives, and a reader may take either: `[AddCommGroup A] [MulAction ℤ A]`
with (2 : ℕ) • a, where Lean takes the repeated sum. Neither the carrier nor whether the scalars are the same matters
(an integer action also acts by natural numbers, and the numeral shows no type), nor how the action is reached (a
parent, an instance field, `[∀ i, MulAction ℤ (A i)]`, a lift). Over-refusing costs only a reading. Its class, or
none. -/
def otherIntegerAction (scalar : Expr) (power : Bool := false) : MetaM (Option Name) := do
  let s ← whnfR scalar
  unless s.isConstOf ``Nat || s.isConstOf ``Int do return none
  -- A multiple: an action (SMul, HSMul: the scalar first); a power: another power (Pow, HPow: the exponent second) than
  -- a monoid's or a group's, which supply theirs by instances, not as parents.
  let (classes, at_) := if power then ([``Pow, ``HPow], 1) else ([``SMul, ``HSMul], 0)
  for d in ← getLCtx do
    if d.isImplementationDetail then continue
    let found ← withNewMCtxDepth do
      let (ms, _, b) ← forallMetaTelescopeReducing d.type
      let some k := (← whnfR b).getAppFn.constName? | return none
      unless (← isClass? b).isSome do return none
      for c in ← suppliedClasses (mkAppN d.toExpr ms) do
        if classes.any c.isAppOf then
          let x := c.getArg! at_
          -- By unification: a scalar that is a metavariable (an instance for every type) could be ℕ or ℤ too.
          if (← isDefEq x (mkConst ``Nat)) || (← isDefEq x (mkConst ``Int)) then return some k
      return none
    if found.isSome then return found
  return none

/-- The roots of an operation's instance (`instanceRoots`) as JSON, `{"arith": [[class, [carriers], [parents],
instance], …]}`: an object,
which the selector's traversals skip; for a power or a multiple, also `"by"`: the head of the exponent's or the
scalar's type (Nat, Int, …), since x ^ (n : ℤ) and (n : ℤ) • a need inverses and negation; for a multiple by ℕ or ℤ,
also `"ambiguous"`: an assumed action that could supply it too (`otherIntegerAction`). -/
def arithJson (inst : Expr) (scalarType : Option Expr := none) (carrier : Option Expr := none) (power : Bool := false) :
    MetaM Json := do
  let roots ← instanceRoots inst
  let by_ ← match scalarType with
    | some t => pure [("by", toJson ((← whnfR t).getAppFn.constName?.map toString |>.getD ""))]
    | none => pure []
  let other : List (String × Json) ← match scalarType, carrier.isSome || power with
    | some t, true => do
      match ← otherIntegerAction t power with
      | some k => pure [("ambiguous", toJson k.toString)]
      | none => pure []
    | _, _ => pure []
  -- A root that is an instance of a structure (a concrete CommRing, Group, …) also lists the classes that structure
  -- extends, so that the selector can judge its operations as those of the structure, like an assumption's.
  let parts ← roots.mapM fun (k, hs, c) => do
    let ps ← if k == `assumption || k == `unknown || k == `projectInstance then pure [] else parentClasses k
    -- The instance's name only for a library constant: a project that does not import the module of Mathlib's
    -- `Equiv.Perm.instMul` could declare an instance of that name itself.
    let name ← if c.isAnonymous then pure "" else if ← libraryConst c then pure c.toString else pure ""
    pure (Json.arr #[toJson k.toString, Json.arr (hs.map (toJson ·.toString)).toArray,
      Json.arr (ps.map (toJson ·.toString)).toArray, toJson name])
  return Json.mkObj ([("arith", Json.arr parts.toArray)] ++ by_ ++ other)

/-- The number of missing parameters of a partial application of `f` to `n` arguments, when they are all explicit
and one of them is what recovers an implicit argument (as `Set.range f` for `f {B} (a : B.dualLattice)`, where
nothing gives `B`); none otherwise. -/
private def etaMissing (f : Expr) (n : Nat) : MetaM (Option Nat) := do
  forallTelescope (← inferType f) fun xs _ => do
    if n ≥ xs.size then return none
    let full ← shownAmong xs
    let part ← shownAmong (xs.extract 0 n)
    let rest ← (xs.extract n xs.size).allM fun x => return (← x.fvarId!.getDecl).binderInfo.isExplicit
    return if rest && (List.range n).any (fun i => part[i]! && !full[i]!) then some (xs.size - n) else none

/-- The implicit parameters of `f` (not shown by `shownImplicits`, not proofs or instances) whose arguments in
this application differ from what Lean infers from the explicit arguments' types: as `New.G (n := Y 0 ⊕ Unit) s`
where `s : GridIndex … → ℤˣ` would make Lean take `n := GridIndex …`, equal only after unfolding a definition. -/
private def mismatchedImplicits (f : Expr) (args : Array Expr) : TermElabM (Array Nat) := do
  let sig ← shownImplicits f
  let declared ← forallTelescope (← inferType f) fun xs _ => pure xs.size
  withNewMCtxDepth do
    let (ms, bis, _) ← forallMetaBoundedTelescope (← inferType f) (min args.size declared)
    for i in [0:ms.size] do
      if bis[i]!.isExplicit then
        discard <| withReducible <| isDefEq (← inferType ms[i]!) (← inferType args[i]!)
        ms[i]!.mvarId!.assign args[i]!
    let mut out := #[]
    for i in [0:ms.size] do
      if (bis[i]!.isImplicit || bis[i]!.isStrictImplicit) && !(sig[i]?.getD false) then
        let v ← instantiateMVars ms[i]!
        let ty ← inferType args[i]!
        if !v.hasExprMVar && !(← isProp ty) && (← isClass? ty).isNone then
          unless ← withReducible (isDefEq v args[i]!) do out := out.push i
    return out

/-- The implicit parameters of `f` (not shown by `shownImplicits`) that this application gives Lean only through
proof arguments a reading leaves out, a hypothesis or what `hiddenTactic` proves: as `m` in `placeClass {m}
(d : m ∣ q)`, where the tactic that proves `d` runs only once `m` is known. -/
private def hiddenProofImplicits (f : Expr) (args : Array Expr) : TermElabM (Array Nat) := do
  let sig ← shownImplicits f
  forallTelescope (← inferType f) fun xs _ => do
    let n := min xs.size args.size
    -- First, without tactics: the implicit parameters whose only users (later parameters whose types mention
    -- them) are explicit proofs.
    let mut candidates : Array (Nat × List Nat) := #[]
    for i in [0:n] do
      let d ← xs[i]!.fvarId!.getDecl
      if (d.binderInfo.isImplicit || d.binderInfo.isStrictImplicit) && !(sig[i]?.getD false) then
        let users ← (List.range n).filterM fun j => do
          if j ≤ i then return false
          let dj ← xs[j]!.fvarId!.getDecl
          return !dj.binderInfo.isInstImplicit && dj.type.containsFVar xs[i]!.fvarId!
        let proofs ← users.allM fun j => do
          return (← xs[j]!.fvarId!.getDecl).binderInfo.isExplicit && (← isProof args[j]!)
        if !users.isEmpty && proofs then candidates := candidates.push (i, users)
    if candidates.isEmpty then return #[]
    -- Then, only for those: whether a reading hides each user (a hypothesis, or what the tactic proves).
    let mut out := #[]
    for (i, users) in candidates do
      if ← users.allM fun j => do
          pure args[j]!.isFVar <||> tacticProves (← inferType args[j]!) then
        out := out.push i
    return out

/-- For each constant, the implicit parameters that some application of it in `e` shows because of
`mismatchedImplicits`; every application of the constant in `e` then shows them, so that its label takes the same
arguments throughout one statement. -/
partial def mismatches (e : Expr) (acc : Std.HashMap Name (Array Nat)) :
    TermElabM (Std.HashMap Name (Array Nat)) := do
  match e with
  | .mdata _ b => mismatches b acc
  | .forallE n d b bi =>
    let acc ← mismatches d acc
    withLocalDecl n bi d fun x => mismatches (b.instantiate1 x) acc
  | .lam n d b bi =>
    let acc ← mismatches d acc
    withLocalDecl n bi d fun x => mismatches (b.instantiate1 x) acc
  | .letE n t v b _ =>
    let acc ← mismatches t acc
    let acc ← mismatches v acc
    withLetDecl n t v fun x => mismatches (b.instantiate1 x) acc
  | .app .. =>
    let f := e.getAppFn
    let args := e.getAppArgs
    -- A reading never shows the inside of an instance argument or of a proof: only the other arguments are visited.
    let info ← getFunInfoNArgs f args.size
    let mut acc := acc
    for h : j in [0:args.size] do
      unless (info.paramInfo[j]?.map (·.binderInfo.isInstImplicit)).getD false || (← isProof args[j]) do
        acc ← mismatches args[j] acc
    if let .const c _ := f then
      -- Each comparison gets a small budget of its own; one that runs out shows nothing more.
      let found ← tryCatchRuntimeEx (withCurrHeartbeats <| withTheReader Core.Context
        (fun ctx => { ctx with maxHeartbeats := 20000 * 1000 }) (mismatchedImplicits f args)) fun _ => pure #[]
      let found := found ++ (← tryCatchRuntimeEx (withCurrHeartbeats <| withTheReader Core.Context
        (fun ctx => { ctx with maxHeartbeats := 20000 * 1000 }) (hiddenProofImplicits f args)) fun _ => pure #[])
      let old := acc.getD c #[]
      let new := found.filter (!old.contains ·)
      unless new.isEmpty do acc := acc.insert c (old ++ new)
    else
      acc ← mismatches f acc
    return acc
  | .proj _ _ b => mismatches b acc
  | _ => return acc

/-- What the export needs besides the expression: the definitions to unfold, and the implicit parameters to show
for each constant (`mismatches`). -/
structure Ctx where
  unfold : Array Name
  force : Std.HashMap Name (Array Nat) := {}

/-- Mark the first `k` nested λ nodes as typed: a reading writes their variables with their types. -/
private partial def markTyped : Nat → Json → Json
  | 0, j => j
  | k + 1, .arr xs =>
    if xs.size == 5 && xs[0]! == toJson "lam" then .arr ((xs.set! 3 (markTyped k xs[3]!)).push (toJson true))
    else .arr xs
  | _, j => j

/-- The arguments of an application that a reading shows, in order: the explicit ones and the implicit ones
of `shownImplicits` (for a constant). Lean recovers the other implicit arguments and the instance arguments
when the reading is elaborated again. An explicit argument that is a proof comes with the name of its
parameter, so that a reading may leave it to Lean as a named argument `(h := by assumption)`; a shown implicit
argument comes with its parameter's name, which the reading's Lean side passes it by (`ir_named%`). -/
private def explicitArgs (f : Expr) (args : Array Expr) (force : Array Nat := #[]) :
    MetaM (Array (Expr × Shown × Option Expr)) := do
  let info ← getFunInfoNArgs f args.size
  let implicits ← if f.isConst then shownImplicits f else pure #[]
  let implicits := force.foldl (init := implicits) fun a i => if i < a.size then a.set! i true else a
  -- The module that declares the constant: a reading shows the implicit arguments of the project's own constants,
  -- and those of other libraries only in a fallback mode (Tables/Fallbacks.tsv).
  let env ← getEnv
  let module := match f with
    | .const c _ => match env.getModuleIdxFor? c with
      | some i => env.header.moduleNames[i.toNat]!.toString
      | none => (env.mainModule).toString
    | _ => ""
  let mut ty ← inferType f
  let mut out := #[]
  for h : i in [0:args.size] do
    ty ← whnf ty
    -- An argument past the function's own parameters (as in `p.val V y`, where `p.val` is a function) has the
    -- binder of the function type it is applied to.
    let explicit := match info.paramInfo[i]? with
      | some p => p.binderInfo.isExplicit
      | none => if ty.isForall then ty.bindingInfo!.isExplicit else true
    let param := if ty.isForall then some ty.bindingName! else none
    let expected := if ty.isForall then some ty.bindingDomain! else none
    ty := if ty.isForall then ty.bindingBody!.instantiate1 args[i] else ty
    -- An instance argument that is a constructor's application (as `PadicPlace.ιₚ (self := PadicPlace.mk …)` in a
    -- definition statement) is not one that instance resolution finds: it is shown, by name.
    let made := match info.paramInfo[i]? with
      | some p => p.binderInfo.isInstImplicit && (args[i].getAppFn.constName?.map
          (fun n => (env.find? n).any (·.isCtor))).getD false
      | none => false
    -- Another instance argument that instance resolution does not find in its context (as `ι.place` under
    -- `letI := ι.place` in the source) is shown too; a reading makes it a local instance. Only for constants
    -- outside Lean's and Mathlib's libraries, whose instances a reading leaves to instance resolution.
    let library := ["Init", "Lean", "Std", "Mathlib", "Batteries"].contains (module.splitOn ".").head!
    -- An argument headed by a declared instance is one that instance resolution finds: only others are tried.
    let declaredInstance ← match args[i].getAppFn with
      | .const n _ => isInstance n
      | _ => pure true
    let unfound ← if (info.paramInfo[i]?.map (·.binderInfo.isInstImplicit)).getD false && !made && !library
        && !args[i].isFVar && args[i].hasFVar && !declaredInstance then do
        let instTy ← inferType args[i]
        -- A small budget of its own; a search that runs out shows nothing.
        tryCatchRuntimeEx (withCurrHeartbeats <| withTheReader Core.Context
          (fun ctx => { ctx with maxHeartbeats := 20000 * 1000 }) do
            match ← synthInstance? instTy with
            | some found => pure !(← withTransparency .instances (isDefEq found args[i]))
            | none => pure true) fun _ => pure false
      else pure false
    if explicit then
      let proof ← isProof args[i]
      out := out.push (args[i], (match param, proof with
        | some p, true => .proof p
        | _, _ => .arg), expected)
    else if implicits[i]?.getD false || made then
      out := out.push (args[i], .named (param.getD .anonymous) module, expected)
    else if unfound then
      out := out.push (args[i], .inst, expected)
  return out

/-- A shown argument: `["proof", parameter, tree, provable]` for a proof, `["named", parameter, tree, module]`
for an implicit argument shown by name (with the module that declares the constant), else its tree. A parameter whose name a reading cannot write (anonymous or
hygienic) is given as "". The tree is made with the type the function expects there. -/
private def argTree (tree : Expr → Option Expr → TermElabM Json) (module : String)
    (a : Expr × Shown × Option Expr) : TermElabM Json := do
  match a.2.1 with
  | .proof n => return Json.arr #[toJson "proof", toJson n.toString, ← tree a.1 a.2.2,
      toJson (← tacticProves (← inferType a.1))]
  | .named n module =>
    let name := if n.isAnonymous || n.hasMacroScopes || n.isInternal then "" else n.toString
    return Json.arr #[toJson "named", toJson name, ← tree a.1 a.2.2, toJson module]
  | .inst => return Json.arr #[toJson "instance", ← tree a.1 a.2.2, toJson module]
  | .arg => tree a.1 a.2.2

/-- A name for a binder: an unnamed binder is called h (a proof), inst (an instance) or x, or the first of h_1,
inst_1, x_1, … not used. -/
private def freshName (n : Name) (prop : Bool) (inst : Bool := false) (dom : Option Expr := none) :
    TermElabM Name := do
  let mut base := if n.isInternal || n.isAnonymous then (if prop then `h else if inst then `inst else `x)
    else n.eraseMacroScopes
  -- A nameless object of a named type takes the type's initial: p for a `Program`, g for a `Gate` (not a, c, i or n,
  -- which the grammar uses as words).
  if (n.isInternal || n.isAnonymous) && !prop && !inst then
    if let some d := dom then
      -- the type's name: a constant's last component, or a type variable's name (r for an element of Register)
      let head ← match (← whnfR d).getAppFn with
        | .const (.str _ s) _ => pure (some s)
        | .fvar v => pure (some (← v.getDecl).userName.eraseMacroScopes.toString)
        | _ => pure none
      if let some s := head then
        let l := s.front.toLower
        if l.isAlpha && !['a', 'c', 'i', 'n'].contains l then base := Name.mkSimple (String.singleton l)
  return (← getLCtx).getUnusedName base

/-- One alternative of a `match`: `["alt", [["pvar", name, type, inPattern] for each variable], [patterns], value]`.
`altTy` is the alternative's type `∀ xs, motive p₁ … pₙ` (n discriminants) and `value` its function of xs. A
variable that no pattern uses is the `Unit` argument Lean gives an alternative without variables. -/
private partial def altTree (tree : Expr → TermElabM Json) (n : Nat) (altTy value : Expr)
    (vars : Array Json := #[]) (xs : Array Expr := #[]) : TermElabM Json := do
  match altTy with
  | .forallE m dom body bi =>
    let name ← freshName m (← isProp dom) (dom := dom)
    let domJ ← tree dom
    withLocalDecl name bi dom fun x =>
      altTree tree n (body.instantiate1 x) (value.beta #[x]) (vars.push (arr [toJson name.toString, domJ])) (xs.push x)
  | _ =>
    let args := altTy.getAppArgs
    let pats := args.extract (args.size - n) args.size
    let vars := (vars.zip xs).map fun (v, x) => match v with
      | .arr a => .arr (#[toJson "pvar"] ++ a.push (toJson (pats.any (·.containsFVar x.fvarId!))))
      | j => j
    return arr [toJson "alt", Json.arr vars, Json.arr (← pats.mapM tree), ← tree value]

/-- The patterns of an alternative: `∀ xs, motive p₁ … pₙ` ↦ p₁ … pₙ, with xs as fresh variables. -/
private def patterns (n : Nat) (altTy : Expr) : MetaM (Array Expr) :=
  forallTelescope altTy fun _ body => do
    let args := body.getAppArgs
    return args.extract (args.size - n) args.size

/-- Whether no value matches both patterns: at some position they have different constructors or numerals. A
variable matches anything, and anything else than a constructor, a numeral, `x + k` and `Nat.succ x` counts as
possibly matching (so the answer may be false for disjoint patterns, never true for overlapping ones). -/
private partial def disjoint (p q : Expr) : MetaM Bool := do
  let p := p.consumeMData
  let q := q.consumeMData
  if p.isFVar || q.isFVar then return false
  -- `x + k` or `Nat.succ (… (Nat.succ x))` (k times) for a variable x: the numerals ≥ k.
  let rec atLeast (e : Expr) : Option Nat :=
    if e.isFVar then some 0
    else if e.isAppOfArity ``Nat.succ 1 then (atLeast e.appArg!).map (· + 1)
    else if e.isAppOfArity ``HAdd.hAdd 6 && e.appFn!.appArg!.isFVar then e.appArg!.nat? else none
  match p.nat?, q.nat?, atLeast p, atLeast q with
  | some m, some n, _, _ => return m != n
  | some m, _, _, some k => return m < k
  | _, some n, some k, _ => return n < k
  | _, _, some _, _ => return false
  | _, _, _, some _ => return false
  | _, _, _, _ => pure ()
  let env ← getEnv
  let (.const a _, .const b _) := (p.getAppFn, q.getAppFn) | return false
  let (some (.ctorInfo ca), some (.ctorInfo _)) := (env.find? a, env.find? b) | return false
  if a != b then return true
  let (ps, qs) := (p.getAppArgs, q.getAppArgs)
  if ps.size != qs.size then return false
  for i in [ca.numParams:ps.size] do
    if ← disjoint ps[i]! qs[i]! then return true
  return false

/-- The tree of `e`. `expected` is the type that the enclosing application expects for `e`, if it is an argument;
a pair records it as its type. -/
partial def tree (unfold : Ctx) (e : Expr) (expected : Option Expr := none) : TermElabM Json := do
  let e := e.consumeMData
  match e with
  | .forallE n dom body bi =>
    let prop ← isProp dom
    let name ← freshName n prop bi.isInstImplicit dom
    let domJ ← tree unfold dom
    withLocalDecl name bi dom fun x => do
      let bodyJ ← tree unfold (body.instantiate1 x)
      let info := if bi.isInstImplicit then "inst" else if bi.isImplicit then "implicit"
        else if bi.isStrictImplicit then "strict" else "default"
      return arr [toJson "forall", toJson name.toString, toJson info, toJson prop,
        toJson body.hasLooseBVars, domJ, bodyJ]
  | .lam n dom body bi =>
    let name ← freshName n (← isProp dom) (dom := dom)
    let domJ ← tree unfold dom
    withLocalDecl name bi dom fun x => do
      let b := body.instantiate1 x
      return arr [toJson "lam", toJson name.toString, domJ, ← tree unfold b, toJson (← isProp b)]
  | .letE n ty value body _ =>
    let name ← freshName n false
    let tyJ ← tree unfold ty
    let valJ ← tree unfold value
    withLetDecl name ty value fun x => do
      return arr [toJson "let", toJson name.toString, tyJ, valJ, ← tree unfold (body.instantiate1 x)]
  | .sort l =>
    -- A type in a universe parameter also records the parameter's name (mode "universes" writes it).
    if let .succ (.param u) := l then return arr [toJson "sort", toJson (← text e), toJson u.toString]
    return arr [toJson "sort", toJson (← text e)]
  | .lit (.natVal n) => return arr [toJson "nat", toJson n]
  | _ =>
    if e.isAppOfArity ``OfNat.ofNat 3 then
      if let some n := e.getAppArgs[1]!.rawNatLit? then
        -- A numeral of another type than ℕ records the type (an object, which the selector's traversals skip), so
        -- that a reading may state it (mode "numerals" of Tables/Fallbacks.tsv).
        let α := e.getAppArgs[0]!
        if α.isConstOf ``Nat then return arr [toJson "nat", toJson n]
        -- With the head of the type as `typeHead` finds it: `def Digit := Fin 10` wraps around.
        let head ← typeHead α
        return arr [toJson "nat", toJson n, Json.mkObj [("type", ← tree unfold α), ("head", toJson head)]]
    let f := e.getAppFn
    let args := e.getAppArgs
    -- An unfolded body may apply a λ-argument, as in `(fun i => …) i`; read its β-reduct.
    if f.isLambda then
      return ← tree unfold e.headBeta
    if let .const c _ := f then
      if c == ``Exists && args.size == 2 then
        if let .lam n dom body bi := args[1]! then
          let prop ← isProp dom
          let name ← freshName n prop
          let domJ ← tree unfold dom
          return ← withLocalDecl name bi dom fun x => do
            return arr [toJson "exists", toJson name.toString, toJson prop, domJ,
              ← tree unfold (body.instantiate1 x)]
      for (k, tag) in [(``And, "and"), (``Or, "or"), (``Iff, "iff")] do
        if c == k && args.size == 2 then
          return arr [toJson tag, ← tree unfold args[0]!, ← tree unfold args[1]!]
      if c == ``Not && args.size == 1 then
        return arr [toJson "not", ← tree unfold args[0]!]
      let given ← explicitArgs f args (unfold.force.getD c #[])
      -- An arithmetic operator's operands share a type: the second takes the first's, which a pair needs when it
      -- is written with its type (as in `x * (g, 1)`, where x has the type `New.G E s` that names the product).
      let given := if [``HAdd.hAdd, ``HSub.hSub, ``HMul.hMul, ``HDiv.hDiv].contains c && args.size == 6
          && given.size == 2 then given.set! 1 (given[1]!.1, given[1]!.2.1, some args[0]!) else given
      let env ← getEnv
      let module := match env.getModuleIdxFor? c with
        | some i => env.header.moduleNames[i.toNat]!.toString
        | none => ""
      let shown ← given.mapM (argTree (fun a t => tree unfold a t) module)
      -- The local variables (instances included) that the application uses only in arguments a reading does not
      -- show: a reading that names the term ("Let K = …") must come after them.
      let seen := given.foldl (init := (∅ : Std.HashSet FVarId)) fun s a =>
        (Lean.collectFVars {} a.1).fvarIds.foldl (init := s) fun s v => s.insert v
      let uses ← ((Lean.collectFVars {} e).fvarIds.filter (!seen.contains ·)).mapM fun v =>
        return toJson (← v.getDecl).userName.toString
      let withUses (j : Json) : Json := match j with
        | .arr xs => if uses.isEmpty then j else .arr (xs.push (arr [toJson "uses", Json.arr uses]))
        | _ => j
      -- The explicit arguments alone, without the implicit ones shown by name.
      let explicitCount := (given.filter fun a => match a.2.1 with
        | .named _ _ => false
        | .inst => false
        | _ => true).size
      -- A membership also records the head of its collection type (Set, Finset, List, …),
      -- so that the selector combines `x ∈ A ∧ x ∉ B` into `x ∈ A ∖ B` only for sets.
      if c == ``Membership.mem && args.size ≥ 2 then
        let head := (← whnfR args[1]!).getAppFn.constName?.map toString |>.getD ""
        return withUses (arr [toJson "const", toJson c.toString, Json.arr shown, toJson head])
      -- An addition, subtraction, multiplication, division or remainder also records the head of its type (Nat, …):
      -- on natural numbers a division rounds down and a subtraction stops at 0, which a reading writes ⌊a / b⌋
      -- and (a − b)₊. It also records the roots of its instance (`arithJson`), from which the selector decides whether
      -- it is exact arithmetic; if not, the statement has no reading yet.
      if [``HAdd.hAdd, ``HSub.hSub, ``HMul.hMul, ``HDiv.hDiv, ``HMod.hMod].contains c && args.size == 6 then
        let head := (← whnfR args[2]!).getAppFn.constName?.map toString |>.getD ""
        return withUses (arr [toJson "const", toJson c.toString, Json.arr shown, toJson head, ← arithJson args[3]!])
      -- A divisibility d ∣ q: the roots of its Dvd instance (in a ring that wraps around, Fin 5, 2 ∣ 1).
      if c == ``Dvd.dvd && args.size == 4 then
        return withUses (arr [toJson "const", toJson c.toString, Json.arr shown, ← arithJson args[1]!])
      -- A negation, inverse, power, multiple n • a, ∑ or ∏: the roots of its instance (for ∑ and ∏ the AddCommMonoid or
      -- CommMonoid).
      let instOf : Option Expr :=
        if (c == ``Neg.neg || c == ``Inv.inv) && args.size == 3 then some args[1]!
        else if (c == ``HPow.hPow || c == ``HSMul.hSMul) && args.size == 6 then some args[3]!
        else if (c == `Finset.sum || c == `Finset.prod) && args.size == 5 then some args[2]!
        else none
      if let some inst := instOf then
        if !(← isProp e) then
          let scalarType := if c == ``HPow.hPow then some args[1]! else if c == ``HSMul.hSMul then some args[0]! else none
          let carrier := if c == ``HSMul.hSMul then some args[1]! else none
          return withUses (arr [toJson "const", toJson c.toString, Json.arr shown,
            ← arithJson inst scalarType carrier (power := c == ``HPow.hPow)])
      -- A coercion or a pair also records its type. A reading states it only where Lean cannot infer it
      -- from the context (mode "typed" of Tables/Fallbacks.tsv). A pair records the type its position expects,
      -- which may be a name for a product (`New.G E s` for `GInf E s × Gf E n`), so that a product written out
      -- does not stand where the name is needed.
      if (← typed).contains c
          && (explicitCount == 1 || c == `Prod.mk) then
        let ty ← if c == `Prod.mk then pure (expected.getD (← inferType e)) else inferType e
        -- `Subtype.val x` where x's type is a subtype only after unfolding a definition (as `O.FormV`): Lean finds
        -- no coercion ↑x there, so a reading that states types writes the function itself (`*val*(x)`).
        let behindDef ← if c == `Subtype.val && explicitCount == 1 then do
            pure !(← whnfR (← inferType args.back!)).isAppOf ``Subtype
          else pure false
        let head ← typeHead ty
        return withUses (arr ([toJson "const", toJson c.toString, Json.arr shown, ← tree unfold ty]
          ++ (if behindDef then [toJson "opaque"] else []) ++ [Json.mkObj [("head", toJson head)]]))
      -- A norm records the constants of its instance, so that a reading can name a scoped norm on matrices
      -- (Matrix.Norms.Frobenius, …), which "‖x‖" alone leaves open.
      if c == `Norm.norm && args.size == 3 then
        let insts := (← instantiateMVars args[1]!).getUsedConstants.map (toJson ·.toString)
        return withUses (arr [toJson "const", toJson c.toString, Json.arr shown, Json.arr (#[toJson "insts"] ++ insts)])
      -- A sum ∑' also records the type of its value. A reading states it, since Lean cannot always
      -- infer the type of the summands (as in `∑' n : ℕ, 1 / (↑n + 1) ^ s`).
      if c == `tsum then
        return withUses (arr [toJson "const", toJson c.toString, Json.arr shown, ← tree unfold (← inferType e)])
      if unfold.unfold.contains c then
        if let some body ← delta? e (· == c) then
          return arr [toJson "unfolded", toJson c.toString, Json.arr shown, ← tree unfold body.headBeta]
      -- A partial application that leaves an implicit argument to the arguments it does not give also records its
      -- η-expansion, with typed variables, in an object the selector's traversals skip; a reading uses it in mode
      -- "implicit" of Tables/Fallbacks.tsv.
      let plain := withUses (arr [toJson "const", toJson c.toString, Json.arr shown])
      -- The constructor of a structure of data (a class too) applied to all its fields: also the projections onto its
      -- explicit data fields, in order, so that a reading names each value by its field ("*configuration mk*(*state*:
      -- …, *input pos*: …)"). Its proof fields are hidden like other proofs, its instance fields left to Lean.
      if let some (.ctorInfo k) := env.find? c then
        if isStructure env k.induct && args.size == k.numParams + k.numFields then
          let fields := getStructureFields env k.induct
          -- 0: explicit data, 1: explicit proof, 2: instance, 3: another implicit field (not read this way).
          let kinds ← forallTelescopeReducing (← inferType f) fun xs _ =>
            (xs.extract k.numParams xs.size).mapM fun x => do
              let bi ← x.fvarId!.getBinderInfo
              if bi.isInstImplicit then return 2
              if !bi.isExplicit then return 3
              return if ← isProp (← inferType x) then 1 else 0
          if let some projs := fields.mapM (getProjFnForField? env k.induct ·) then
            -- Shown arguments before the fields are parameters Lean cannot infer from the fields ("params": how many);
            -- a structure's entry leaves them to its type ("an element of *T*(A, B)"), other terms show them.
            let nFields := (kinds.filter (· < 2)).size
            if fields.size == k.numFields && kinds.contains 0 && !kinds.contains 3 && shown.size ≥ nFields then
              let data := (projs.zip kinds).filterMap fun (p, i) => if i == 0 then some p else none
              let params := shown.size - nFields
              return withUses (arr [toJson "const", toJson c.toString, Json.arr shown,
                Json.mkObj ([("fields", Json.arr (data.map (toJson ·.toString)))]
                  ++ (if params > 0 then [("params", toJson params)] else []))])
      -- A `match` is an application of its matcher, `f.match_n params motive discriminants alternatives`. With no
      -- `h :` annotation it also records the discriminants and the alternatives (see `altTree`), so that a reading
      -- can state the cases; `plain` is the application as it is.
      -- `T.casesOn t f₁ … fₖ` (an inductive type without indices, a motive that does not depend on t) is the match
      -- `match t with | k₁ xs => f₁ xs | …` on its constructors, which no value matches twice: the same tree as a
      -- `match`, so that a reading states the cases instead of the eliminator.
      if isCasesOnRecursor env c then
        if let some (.inductInfo ind) := env.find? (c.getPrefix) then
          let k := ind.numParams
          -- Not a proposition: by proof irrelevance two constructors may give the same proof.
          let isPropType ← forallTelescopeReducing ind.type fun _ s => return s.isProp
          if ind.numIndices == 0 && args.size == k + 2 + ind.ctors.length && !isPropType then
            let motive := args[k]!
            if motive.isLambda && !motive.bindingBody!.hasLooseBVars then
              let params := args.extract 0 k
              -- casesOn has a universe of its own for the motive first, unless T eliminates only into Prop.
              let all := f.constLevels!
              let levels := if all.length == ind.levelParams.length + 1 then all.drop 1 else all
              let altsJ ← (ind.ctors.zip (args.extract (k + 2) args.size).toList).mapM fun (ctor, minor) => do
                let info ← getConstInfo ctor
                let ctorTy ← instantiateForall (info.type.instantiateLevelParams info.levelParams levels) params
                -- ∀ fields, id T (k params fields): the shape `altTree` reads, its last argument the pattern.
                let altTy ← forallTelescope ctorTy fun xs _ => do
                  mkForallFVars xs (← mkAppM ``id #[mkAppN (mkConst ctor levels) (params ++ xs)])
                -- The fields take the names of the alternative's λ (`fun c => C c` names the field c).
                altTree (tree unfold ·) 1 (fieldNames altTy minor) minor
              return arr [toJson "match", Json.arr #[← tree unfold args[k + 1]!], Json.arr altsJ.toArray,
                plain, Json.arr #[]]
      if let some info ← getMatcherInfo? c then
        if args.size == info.arity && info.discrInfos.all (·.hName?.isNone) then
          let first := info.numParams + 1
          let alts := first + info.numDiscrs
          let ty ← instantiateForall (← inferType f) (args.extract 0 alts)
          let altTys ← forallBoundedTelescope ty (some info.numAlts) fun hs _ => hs.mapM (inferType ·)
          if altTys.size == info.numAlts then
            let discrs ← (args.extract first alts).mapM (tree unfold ·)
            let altsJ ← (altTys.zip (args.extract alts args.size)).mapM fun (t, v) =>
              altTree (tree unfold ·) info.numDiscrs t v
            -- The pairs of alternatives whose patterns may both match a value (no discriminant tells them apart).
            let pats ← altTys.mapM fun t => (patterns info.numDiscrs t : MetaM _)
            let mut overlaps := #[]
            for i in [0:pats.size] do
              for j in [i+1:pats.size] do
                let mut differ := false
                for (p, q) in pats[i]!.zip pats[j]! do
                  differ := differ || (← (disjoint p q : MetaM Bool))
                unless differ do overlaps := overlaps.push (arr [toJson i, toJson j])
            return arr [toJson "match", Json.arr discrs, Json.arr altsJ, plain, Json.arr overlaps]
      if let some k ← etaMissing f args.size then
        let lam ← forallBoundedTelescope (← inferType e) (some k) fun ys _ => mkLambdaFVars ys (mkAppN e ys)
        if let .arr xs := plain then
          return .arr (xs.push (Json.mkObj [("eta", markTyped k (← tree unfold lam))]))
      return plain
    if f.isFVar then
      let shown ← (← explicitArgs f args).mapM (fun a => tree unfold a.1 a.2.2)
      return arr [toJson "var", toJson (← text f), Json.arr shown]
    -- Anything else (projections, literals, metadata-free oddities) is kept as text, so the
    -- selector can report it rather than the export failing.
    return arr [toJson "other", toJson (← text e)]

/-- The positions of the parameters of `c` with the given names. -/
private def paramPositions (c : Name) (names : Array Name) : MetaM (Array Nat) := do
  forallTelescope (← getConstInfo c).type fun xs _ => do
    let mut out := #[]
    for h : i in [0:xs.size] do
      if names.contains (← xs[i].fvarId!.getDecl).userName then out := out.push i
    return out

syntax (name := irExport) "#ir_export " ident " unfolding " ident* (" showing " ("(" ident ident+ ")")+)? : command

/-- `#ir_export decl unfolding c₁ c₂ … showing (c p₁ p₂) …`: the export of `decl`'s type. The constants listed after
`showing` show the implicit parameters named (Tables/ShowImplicit.tsv). -/
@[command_elab irExport] def elabExport : CommandElab := fun stx => do
  let decl := stx[1]
  let cs := stx[3].getArgs
  let info ← getConstInfo (← resolveGlobalConstNoOverload decl)
  -- A listed definition that this declaration's imports do not contain is simply not unfolded.
  let unfold ← cs.filterMapM fun c => do
    try some <$> liftCoreM (realizeGlobalConstNoOverloadWithInfo c) catch _ => pure none
  let shows := if stx[4].isNone then #[] else stx[4][1].getArgs.map fun g => (g[1], g[2].getArgs)
  let json ← liftTermElabM do
    let mut force ← withTheReader Core.Context (fun ctx => { ctx with maxHeartbeats := 0 }) (mismatches info.type {})
    for (c, ps) in shows do
      try
        let c ← realizeGlobalConstNoOverloadWithInfo c
        let pos ← paramPositions c (ps.map (·.getId))
        force := force.insert c ((force.getD c #[]) ++ pos)
      catch _ => pure ()
    withTheReader Core.Context (fun ctx => { ctx with maxHeartbeats := 0 }) <|
      tree { unfold := unfold, force := force } info.type
  logInfo (Json.compress (arr [toJson info.name.toString, json]))

end IRStatement.Export
