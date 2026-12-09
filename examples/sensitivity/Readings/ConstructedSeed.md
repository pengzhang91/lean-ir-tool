# All construction parameters and labels are supplied unconditionally (ConstructedSeed.lean)

Declarations: OAI/Combinatorics/Sensitivity/ConstructedSeed.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `construction_label_count_pos`

Let M ∈ ℕ.

Suppose that 0 < M.

Then 0 < the *ceiling* of √M.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ConstructedSeed.lean#L15) · `OAI.Paper320.construction_label_count_pos`

## `exists_constructed_seed`

Let d and M be natural numbers.

Suppose that 1 ≤ d. Suppose that 9<sup>d + 1</sup> ≤ M.

Then there is a function f from ({0, …, ((d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>) − 1} → Bool) to Bool with the following properties:
- 0 < (d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>.
- f((the constant function *false*)) = *false*.
- There are functions x and y from {0, …, ((d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · (the *ceiling* of √M))<sup>d</sup>) − 1} to Bool with the following property. f(x) ≠ f(y).
- *sensitivity*(f) ≤ 2 · (d + 2) · M<sup>d + 1</sup>.
- M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(f, (the constant function *false*)).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ConstructedSeed.lean#L24) · `OAI.Paper320.exists_constructed_seed`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
| *false* | `Bool.false` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
