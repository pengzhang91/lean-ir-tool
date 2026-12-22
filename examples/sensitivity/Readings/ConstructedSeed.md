# All construction parameters and labels are supplied unconditionally (ConstructedSeed.lean)

Declarations: OAI/Combinatorics/Sensitivity/ConstructedSeed.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `construction_label_count_pos`

Let M ∈ ℕ.

Suppose that 0 < M.

Then 0 < the *ceiling* of √M.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ConstructedSeed.lean#L15) · `OAI.Paper320.construction_label_count_pos`

## `exists_constructed_seed`

Let d and M be natural numbers.

Suppose that 1 ≤ d. Suppose that 9<sup>d + 1</sup> ≤ M.

Then there is a function f from ({0, …, ((d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>) − 1} → Bool) to Bool with the following properties:
- 0 < (d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>.
- f((the constant function *false*)) = *false*.
- There are functions x and y from {0, …, ((d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>) − 1} to Bool with the following property. f(x) ≠ f(y).
- *sensitivity*(f) ≤ 2 · (d + 2) · M<sup>d + 1</sup>.
- M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(f, (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ConstructedSeed.lean#L24) · `OAI.Paper320.exists_constructed_seed`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
| *false* | `Bool.false` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
