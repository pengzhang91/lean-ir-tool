# Comparison sequences, a telescoping sum, and geometric estimates (ComparisonSequences.lean)

Declarations: OAI/Combinatorics/Sensitivity/ComparisonSequences.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `comparisonU_zero`

Let ε and L be real numbers.

Then *first comparison sequence*(ε, L, 0) = L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L21) · `OAI.Paper320.comparisonU_zero`

## `comparisonV_zero`

Let ε and L be real numbers.

Then *second comparison sequence*(ε, L, 0) = 0.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L22) · `OAI.Paper320.comparisonV_zero`

## `comparisonU_succ`

Let ε and L be real numbers. Let n ∈ ℕ.

Then *first comparison sequence*(ε, L, n + 1) = (1 + ε) · *first comparison sequence*(ε, L, n) + 3 · *second comparison sequence*(ε, L, n).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L23) · `OAI.Paper320.comparisonU_succ`

## `comparisonV_succ`

Let ε and L be real numbers. Let n ∈ ℕ.

Then *second comparison sequence*(ε, L, n + 1) = ε · *first comparison sequence*(ε, L, n) + 3 · *second comparison sequence*(ε, L, n).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L25) · `OAI.Paper320.comparisonV_succ`

## `comparison_nonneg`

Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L.

Let n ∈ ℕ.

Then 0 ≤ *first comparison sequence*(ε, L, n) and 0 ≤ *second comparison sequence*(ε, L, n).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L28) · `OAI.Paper320.comparison_nonneg`

## `profiles_le_comparison`

Let d ∈ ℕ. Let u and v be sequences of real numbers. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that u(0) ≤ L. Suppose that v(0) ≤ 0. Suppose that u(n + 1) ≤ (1 + ε) · u(n) + 3 · v(n) for every n < d. Suppose that v(n + 1) ≤ ε · u(n) + 3 · v(n) for every n < d.

Let n ∈ ℕ with n ≤ d.

Then u(n) ≤ *first comparison sequence*(ε, L, n) and v(n) ≤ *second comparison sequence*(ε, L, n).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L37) · `OAI.Paper320.profiles_le_comparison`

## `comparison_bounds`

Let d ∈ ℕ. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Let n ∈ ℕ with n ≤ d.

Then *first comparison sequence*(ε, L, n) ≤ 2 · L and *second comparison sequence*(ε, L, n) ≤ ε · L · (3<sup>n</sup> − 1).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L57) · `OAI.Paper320.comparison_bounds`

## `comparisonU_sum`

Let ε and L be real numbers. Let n ∈ ℕ.

Then *first comparison sequence*(ε, L, n) = L + (the sum of (ε · *first comparison sequence*(ε, L, j) + 3 · *second comparison sequence*(ε, L, j)) over all j ∈ {0, 1, …, n − 1}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L67) · `OAI.Paper320.comparisonU_sum`

## `geometric_sum_sub_one`

Let n ∈ ℕ.

Then in ℝ, (the sum of (3<sup>j</sup> − 1) over all j ∈ {0, 1, …, n − 1}) = (3<sup>n</sup> − 1) / 2 − n.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L76) · `OAI.Paper320.geometric_sum_sub_one`

## `comparisonU_sum_bound`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then *first comparison sequence*(ε, L, n) ≤ L + 2 · ε · L · n + 3 · ε · L · (the sum of (3<sup>j</sup> − 1) over all j ∈ {0, 1, …, n − 1}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L85) · `OAI.Paper320.comparisonU_sum_bound`

## `comparisonU_refined`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then *first comparison sequence*(ε, L, n) ≤ L + ε · L · ((3 / 2) · (3<sup>n</sup> − 1) − n).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L106) · `OAI.Paper320.comparisonU_refined`

## `refined_error_lt_one`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε ∈ ℝ.

Suppose that 0 ≤ ε. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then ε · ((3 / 2) · (3<sup>n</sup> − 1) − n) < 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L113) · `OAI.Paper320.refined_error_lt_one`

## `comparisonU_lt_two`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 < L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then *first comparison sequence*(ε, L, n) < 2 · L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L125) · `OAI.Paper320.comparisonU_lt_two`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *first comparison sequence* | `OAI.Paper320.comparisonU` |
| *second comparison sequence* | `OAI.Paper320.comparisonV` |
