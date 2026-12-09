# An explicit numerical union-bound estimate (LabelingEstimate.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingEstimate.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `labeling_union_bound_numerator`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (2 · M<sup>2</sup> + 1)<sup>16</sup> · M<sup>20</sup> ≤ 3<sup>16</sup> · r<sup>104</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L9) · `OAI.Paper320.labeling_union_bound_numerator`

## `labeling_union_bound_constant`

For every M ≥ 3, 3<sup>16</sup> < M<sup>20</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L22) · `OAI.Paper320.labeling_union_bound_constant`

## `labeling_power_bound`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (2 · M<sup>2</sup> + 1)<sup>16</sup> < r<sup>104</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L28) · `OAI.Paper320.labeling_power_bound`

## `labeling_union_bound_real`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (in ℝ, (2 · M<sup>2</sup> + 1)<sup>16</sup> / r<sup>104</sup> ≤ 3<sup>16</sup> / M<sup>20</sup>) and in ℝ, 3<sup>16</sup> / M<sup>20</sup> < 1.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L39) · `OAI.Paper320.labeling_union_bound_real`

## `labeling_sqrt_expression`

Let M ∈ ℕ.

Suppose that 0 < M.

Then (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup> = 3<sup>16</sup> / M<sup>20</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L53) · `OAI.Paper320.labeling_sqrt_expression`

## `labeling_source_estimate`

For every M ≥ 3, (in ℝ, (2 · M<sup>2</sup> + 1)<sup>16</sup> / (the *ceiling* of √M)<sup>104</sup> ≤ (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup>) and (in ℝ, (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup> = 3<sup>16</sup> / M<sup>20</sup>) and in ℝ, 3<sup>16</sup> / M<sup>20</sup> < 1.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L61) · `OAI.Paper320.labeling_source_estimate`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
