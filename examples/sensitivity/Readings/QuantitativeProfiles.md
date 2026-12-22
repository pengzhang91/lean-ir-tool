# Quantitative bounds for any literal profiles satisfying the four recurrences (QuantitativeProfiles.lean)

Declarations: OAI/Combinatorics/Sensitivity/QuantitativeProfiles.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `quantitative_profile_bounds`

Let d, L, M and r be natural numbers.

Suppose that 0 < M. Suppose that in ℝ, (max(r, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

Let S and J be sequences of functions from Bool to ℕ.

Suppose that S(0, *false*) ≤ L. Suppose that S(0, *true*) ≤ L · M. Suppose that J(0, *false*) = 0. Suppose that J(0, *true*) = 0. Suppose that S(n + 1, *false*) ≤ 16 · S(n, *false*) + S(n, *true*) + 3 · J(n, *true*) for every n < d. Suppose that S(n + 1, *true*) ≤ M<sup>2</sup> · S(n, *false*) + r · S(n, *true*) for every n < d. Suppose that J(n + 1, *false*) ≤ 16 · S(n, *false*) + 3 · J(n, *true*) for every n < d. Suppose that J(n + 1, *true*) ≤ M<sup>2</sup> · J(n, *false*) + r · S(n, *true*) for every n < d.

Let n ∈ ℕ with n ≤ d.

Then S(n, *false*) ≤ 2 · L · M<sup>n</sup> and S(n, *true*) ≤ 2 · L · M<sup>n + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/QuantitativeProfiles.lean#L12) · `OAI.Paper320.quantitative_profile_bounds`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *true* | `Bool.true` |
