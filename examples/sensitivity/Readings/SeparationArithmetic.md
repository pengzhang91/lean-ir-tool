# The exact final ratio, the depth-nine seed gap, and exponential divergence (SeparationArithmetic.lean)

Declarations: OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `seed_ratio_identity`

Let d ∈ ℕ. Let L, M and k be real numbers.

Suppose that L ≠ 0. Suppose that M ≠ 0.

Then M<sup>2</sup> · k<sup>d</sup> / (2 · L · M<sup>d + 1</sup>)<sup>2</sup> = (k / M<sup>2</sup>)<sup>d</sup> / (4 · L<sup>2</sup>).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L13) · `OAI.Paper320.seed_ratio_identity`

## `seed_ratio_lower`

Let d ∈ ℕ. Let M ∈ ℝ.

Suppose that 0 < M.

Then 2<sup>d</sup> / (4 · (d + 2)<sup>2</sup>) ≤ M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> / (2 · (d + 2) · M<sup>d + 1</sup>)<sup>2</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L22) · `OAI.Paper320.seed_ratio_lower`

## `ratio_of_bounds`

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let S = *sensitivity*(f). Let s and b be real numbers.

Suppose that 0 < S. Suppose that S ≤ s. Suppose that b ≤ *local block sensitivity*(f, (the constant function *false*)). Suppose that 0 ≤ b.

Then b / s<sup>2</sup> ≤ *block sensitivity*(f) / S<sup>2</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L32) · `OAI.Paper320.ratio_of_bounds`

## `quantitative_ratio_of_bounds`

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let d and M be natural numbers.

Suppose that 0 < M. Suppose that there are a function x from I to Bool and a function y from I to Bool such that f(x) ≠ f(y). Suppose that *sensitivity*(f) ≤ 2 · (d + 2) · M<sup>d + 1</sup>. Suppose that M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(f, (the constant function *false*)).

Then in ℝ, 2<sup>d</sup> / (4 · (d + 2)<sup>2</sup>) ≤ *block sensitivity*(f) / *sensitivity*(f)<sup>2</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L47) · `OAI.Paper320.quantitative_ratio_of_bounds`

## `depth_nine_ratio`

In ℝ, 2<sup>9</sup> / (4 · (9 + 2)<sup>2</sup>) = 128 / 121.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L62) · `OAI.Paper320.depth_nine_ratio`

## `depth_nine_ratio_gt_one`

In ℝ, 1 < 128 / 121.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L65) · `OAI.Paper320.depth_nine_ratio_gt_one`

## `depth_nine_seed_ratio`

Let M ∈ ℝ.

Suppose that 0 < M.

Then 128 / 121 ≤ M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>9</sup> / (22 · M<sup>10</sup>)<sup>2</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L67) · `OAI.Paper320.depth_nine_seed_ratio`

## `depth_nine_seed_gap`

Let M ∈ ℕ.

Suppose that 0 < M.

Then 1 < 22 · M<sup>10</sup> and (22 · M<sup>10</sup>)<sup>2</sup> < M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>9</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L73) · `OAI.Paper320.depth_nine_seed_gap`

## `quantitative_ratio_tendsto`

In ℝ, 2<sup>d</sup> / (4 · (d + 2)<sup>2</sup>) → ∞ as d → ∞ in ℕ.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeparationArithmetic.lean#L88) · `OAI.Paper320.quantitative_ratio_tendsto`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *false* | `Bool.false` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
