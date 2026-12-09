# The four individual inequalities before taking the normalized maxima (DividedProfiles.lean)

Declarations: OAI/Combinatorics/Sensitivity/DividedProfiles.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `divided_profiles_step`

Let M and r be real numbers. Let n ∈ ℕ.

Suppose that 0 < M. Suppose that 0 ≤ r.

Let s₀, s₁, j₀, j₁, s₀', s₁', j₀' and j₁' be real numbers. Let N = max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>). Let K = max(j₀ / M<sup>n</sup>, j₁ / M<sup>n + 1</sup>).

Suppose that s₀' ≤ 16 · s₀ + s₁ + 3 · j₁. Suppose that s₁' ≤ M<sup>2</sup> · s₀ + r · s₁. Suppose that j₀' ≤ 16 · s₀ + 3 · j₁. Suppose that j₁' ≤ M<sup>2</sup> · j₀ + r · s₁.

Then s₁' / M<sup>n + 2</sup> ≤ (1 + (r / M)) · N, s₀' / M<sup>n + 1</sup> ≤ (1 + (16 / M)) · N + 3 · K, j₁' / M<sup>n + 2</sup> ≤ (r / M) · N + K and j₀' / M<sup>n + 1</sup> ≤ (16 / M) · N + 3 · K.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/DividedProfiles.lean#L9) · `OAI.Paper320.divided_profiles_step`
