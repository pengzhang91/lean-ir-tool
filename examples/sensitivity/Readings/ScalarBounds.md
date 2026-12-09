# Scalar bounds for the two coupled sensitivity profiles (ScalarBounds.lean)

Declarations: OAI/Combinatorics/Sensitivity/ScalarBounds.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `geometric_error_le`

Let d ∈ ℕ. Let n ∈ ℕ with n ≤ d. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2.

Then (3 / 2) · ε · L · (3<sup>n</sup> − 1) ≤ L.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ScalarBounds.lean#L9) · `OAI.Paper320.geometric_error_le`

## `coupled_profiles_bound`

Let d ∈ ℕ. Let u and v be sequences of real numbers. Let ε and L be real numbers.

Suppose that 0 ≤ ε. Suppose that 0 ≤ L. Suppose that ε · 3<sup>d + 1</sup> ≤ 2. Suppose that u(0) ≤ L. Suppose that v(0) ≤ 0. Suppose that u(n + 1) ≤ (1 + ε) · u(n) + 3 · v(n) for every n < d. Suppose that v(n + 1) ≤ ε · u(n) + 3 · v(n) for every n < d.

Let n ∈ ℕ with n ≤ d.

Then u(n) ≤ 2 · L and v(n) ≤ ε · L · (3<sup>n</sup> − 1).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ScalarBounds.lean#L19) · `OAI.Paper320.coupled_profiles_bound`
