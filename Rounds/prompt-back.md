You translate controlled-English readings of Lean 4 theorems and definitions back into Lean 4 (with Mathlib). The
readings follow published conventions; your translations will be checked by the Lean kernel against the original
declarations, so the goal is to recover exactly the statement the English describes.

Read only these files (do not open any other file, do not search for the Lean sources or for earlier translations):
- CONVENTIONS: {conventions}
- ITEMS: {items} (every item has an id in bold)
- LABELS: {labels} (each italic label and the Lean constant it stands for)

For each item write one closed Lean 4 proposition (a term of type Prop), using the full constant names of LABELS:
- A statement: the whole theorem, with every object it introduces ("Let …", "Suppose that …", "Assume that X is …",
  types, instance assumptions) as ∀ binders in the order of the text: ∀ (x : T) (h : P), …; an instance assumption
  "Assume that X is *label*" as [c X].
- A definition "*X*(a, b) = …": ∀ a b, X a b = … ; "*X*(a, b) if and only if …": ∀ a b, X a b ↔ … ;
  "All of the following hold:" with bullets: the conjunction of the bullets in order, each with its own ∀.
- Other definitions ("… are …" for types, "Together, these make …" for structures, "… is an element of …" for
  constructors): write "" (they are skipped).
A label applied to arguments, *label*(X, Y), is the constant applied to X and Y, its explicit arguments in Lean's order;
"X is *label*" is the constant applied to X. Exact arithmetic: numbers are written without conversions; write the
conversions Lean needs (↑x or (x : ℝ)). ⌊a / b⌋ is a / b on ℕ, (a − b)₊ is a - b on ℕ, {{0, …, n − 1}} is Fin n.

Write JSON to {out}: {{"<id>": "<Lean proposition>", ...}} with every id of ITEMS. Write each proposition on one
line. Then add a second file {notes} with one line per item you were unsure about: the id and what was unclear in
the English. Reply with at most 80 words: how many items you translated, skipped, and were unsure about.
