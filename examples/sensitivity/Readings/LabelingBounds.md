# Symbolic estimates for the sixteen-vertex labeling union bound (LabelingBounds.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingBounds.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `le_ceil_sqrt_sq`

Let M ∈ ℕ.

Then M ≤ (the *ceiling* of √M)<sup>2</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingBounds.lean#L11) · `OAI.Paper320.le_ceil_sqrt_sq`

## `labeling_space_large`

For every M ≥ 3, 120 ≤ (2 · M<sup>2</sup> + 1) · (2 · M<sup>2</sup> + 1).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingBounds.lean#L18) · `OAI.Paper320.labeling_space_large`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
