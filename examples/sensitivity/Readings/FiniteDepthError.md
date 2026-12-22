# The explicit finite-depth error fraction (FiniteDepthError.lean)

Declarations: OAI/Combinatorics/Sensitivity/FiniteDepthError.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `three_pow_linear_lower`

Let n ∈ ℕ.

Then 2 · n + 1 ≤ 3<sup>n</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/FiniteDepthError.lean#L9) · `OAI.Paper320.three_pow_linear_lower`

## `finite_depth_error_fraction`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε ∈ ℝ with ε · 3<sup>d + 1</sup> ≤ 2.

Then (in ℝ, ε · ((3 / 2) · (3<sup>n</sup> − 1) − n) ≤ (3<sup>n + 1</sup> − 3 − 2 · n) / 3<sup>d + 1</sup>) and in ℝ, (3<sup>n + 1</sup> − 3 − 2 · n) / 3<sup>d + 1</sup> < 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/FiniteDepthError.lean#L17) · `OAI.Paper320.finite_depth_error_fraction`

## `comparisonV_step_bound`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then *second comparison sequence*(ε, L, n + 1) ≤ 2 · ε · L + 3 · ε · L · (3<sup>n</sup> − 1) and 2 · ε · L + 3 · ε · L · (3<sup>n</sup> − 1) = ε · L · (3<sup>n + 1</sup> − 1).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/FiniteDepthError.lean#L36) · `OAI.Paper320.comparisonV_step_bound`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *second comparison sequence* | `OAI.Paper320.comparisonV` |
