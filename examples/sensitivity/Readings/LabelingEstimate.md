# An explicit numerical union-bound estimate (LabelingEstimate.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingEstimate.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `labeling_union_bound_numerator`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (2 · M<sup>2</sup> + 1)<sup>16</sup> · M<sup>20</sup> ≤ 3<sup>16</sup> · r<sup>104</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L9) · `OAI.Paper320.labeling_union_bound_numerator`

## `labeling_union_bound_constant`

For every M ≥ 3, 3<sup>16</sup> < M<sup>20</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L22) · `OAI.Paper320.labeling_union_bound_constant`

## `labeling_power_bound`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (2 · M<sup>2</sup> + 1)<sup>16</sup> < r<sup>104</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L28) · `OAI.Paper320.labeling_power_bound`

## `labeling_union_bound_real`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Then (in ℝ, (2 · M<sup>2</sup> + 1)<sup>16</sup> / r<sup>104</sup> ≤ 3<sup>16</sup> / M<sup>20</sup>) and in ℝ, 3<sup>16</sup> / M<sup>20</sup> < 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L39) · `OAI.Paper320.labeling_union_bound_real`

## `labeling_sqrt_expression`

Let M ∈ ℕ.

Suppose that 0 < M.

Then (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup> = 3<sup>16</sup> / M<sup>20</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L53) · `OAI.Paper320.labeling_sqrt_expression`

## `labeling_source_estimate`

For every M ≥ 3, (in ℝ, (2 · M<sup>2</sup> + 1)<sup>16</sup> / (the *ceiling* of √M)<sup>104</sup> ≤ (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup>) and (in ℝ, (3 · M<sup>2</sup>)<sup>16</sup> / √M<sup>104</sup> = 3<sup>16</sup> / M<sup>20</sup>) and 3<sup>16</sup> / (M : ℝ)<sup>20</sup> < 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEstimate.lean#L61) · `OAI.Paper320.labeling_source_estimate`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
