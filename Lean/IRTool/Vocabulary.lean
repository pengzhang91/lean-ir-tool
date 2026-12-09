import IRTool.Check

/-!
# Formal vocabulary of the IR statement reader

Two Lean devices give formal meaning to English that has no library constant: a phrase
("depending only on …") and the order of a label's arguments. They are reviewed once, here, and
then used by every reading. The file imports only Lean, so its
compiled form can be used from any project on the same Lean version.
The kernel comparison in `#check_statement` decides whether a reading that uses
it agrees with the declared theorem.
-/

namespace IRStatement
open Lean Elab Term Meta

/-- `depends_only% [x, y, …] P` elaborates `P` after checking that the displayed names are
exactly the variables then in scope, in order. Hypotheses, instance arguments and local
definitions are not counted: a choice cannot usefully depend on a proof, and a local
definition depends only on earlier variables. The check runs at elaboration time and
leaves no trace in the term, so it cannot affect the kernel comparison. It makes the
English phrase "depending only on x, y, …" part of what is checked. -/
syntax (name := dependsOnly) "depends_only% " "[" ident,* "]" term:max : term

@[term_elab dependsOnly] def elabDependsOnly : TermElab := fun stx expected? => do
  let listed := stx[2].getSepArgs.map (·.getId)
  let mut visible := #[]
  for d in (← getLCtx) do
    if d.isImplementationDetail || d.isLet || d.binderInfo.isInstImplicit then continue
    if ← isProp d.type then continue
    visible := visible.push d.userName
  unless visible == listed do
    throwErrorAt stx "the reading says the choice depends only on {listed}, \
      but the variables in scope are {visible}"
  elabTerm stx[4] expected?

/-- `ir_named% c [p₁, _, p₃] a₁ a₂ a₃ …` is the application `c (p₁ := a₁) a₂ (p₃ := a₃) …`. A label's arguments
are written in the order of the constant's parameters; an implicit parameter that Lean cannot recover from the
other arguments is shown too (`Export.lean`, `shownImplicits`), and Lean takes it by its name. The list gives,
for each argument in order, the parameter's name, or `_` for an explicit parameter; arguments past the list are
passed as they are, and so are named arguments `(h := …)` written after the list. The macro only rearranges
syntax, and the kernel compares the result with the declaration. -/
syntax (name := irNamed) "ir_named% " ident " [" (ident <|> hole),* "]" (ppSpace Lean.Parser.Term.argument)* : term

macro_rules
  | `(ir_named% $c [$ps,*] $args*) => do
    let ps := ps.getElems
    let mut out : Array Syntax := #[]
    let mut k := 0
    for a in args do
      if a.raw.getKind == ``Lean.Parser.Term.namedArgument then
        out := out.push a.raw
        continue
      if h : k < ps.size then
        let p := ps[k]
        k := k + 1
        if p.raw.isIdent then
          out := out.push (mkNode ``Lean.Parser.Term.namedArgument
            #[mkAtom "(", p.raw, mkAtom ":=", a.raw, mkAtom ")"])
          continue
      out := out.push a.raw
    return mkNode ``Lean.Parser.Term.app #[c.raw, mkNullNode out]

/-- (a − b)₊ and ⌊a / b⌋ on ℕ: Lean's subtraction and division of natural numbers, by a name of their own in a reading,
so that the check of the reading's arithmetic (`#check_statement` exports it) tells them from the exact − and /, which
a reading never writes on ℕ. The kernel unfolds them. -/
def natSub (a b : Nat) : Nat := a - b
def natDiv (a b : Nat) : Nat := a / b

end IRStatement
