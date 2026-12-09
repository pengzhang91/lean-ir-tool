# The four raw recurrences imply the two normalized scalar recurrences (ProfileArithmetic.lean)

Declarations: OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `normalizedMax_nonneg`

Let M, s₀ and s₁ be real numbers. Let n ∈ ℕ.

Suppose that 0 < M. Suppose that 0 ≤ s₀.

Then 0 ≤ max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L14) · `OAI.Paper320.normalizedMax_nonneg`

## `le_normalizedMax_zero`

Let M, s₀ and s₁ be real numbers. Let n ∈ ℕ.

Suppose that 0 < M.

Then s₀ ≤ max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>) · M<sup>n</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L18) · `OAI.Paper320.le_normalizedMax_zero`

## `le_normalizedMax_one`

Let M, s₀ and s₁ be real numbers. Let n ∈ ℕ.

Suppose that 0 < M.

Then s₁ ≤ max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>) · M<sup>n + 1</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L22) · `OAI.Paper320.le_normalizedMax_one`

## `normalizedMax_le`

Let M, s₀, s₁ and u be real numbers. Let n ∈ ℕ.

Suppose that 0 < M. Suppose that s₀ ≤ u · M<sup>n</sup>. Suppose that s₁ ≤ u · M<sup>n + 1</sup>.

Then max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>) ≤ u.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L26) · `OAI.Paper320.normalizedMax_le`

## `raw_profiles_step`

Let M, r, ε, u, v and p be real numbers.

Suppose that 0 < M. Suppose that 0 ≤ p. Suppose that 0 ≤ u. Suppose that 0 ≤ v. Suppose that 0 ≤ r. Suppose that r ≤ ε · M. Suppose that 16 ≤ ε · M.

Let s₀, s₁, j₀, j₁, s₀', s₁', j₀' and j₁' be real numbers.

Suppose that s₀ ≤ u · p. Suppose that s₁ ≤ u · (p · M). Suppose that j₀ ≤ v · p. Suppose that j₁ ≤ v · (p · M). Suppose that s₀' ≤ 16 · s₀ + s₁ + 3 · j₁. Suppose that s₁' ≤ M<sup>2</sup> · s₀ + r · s₁. Suppose that j₀' ≤ 16 · s₀ + 3 · j₁. Suppose that j₁' ≤ M<sup>2</sup> · j₀ + r · s₁.

Then s₀' ≤ ((1 + ε) · u + 3 · v) · (p · M), s₁' ≤ ((1 + ε) · u + 3 · v) · (p · M · M), j₀' ≤ (ε · u + 3 · v) · (p · M) and j₁' ≤ (ε · u + 3 · v) · (p · M · M).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L32) · `OAI.Paper320.raw_profiles_step`

## `normalized_profiles_step`

Let M, r and ε be real numbers. Let n ∈ ℕ.

Suppose that 0 < M. Suppose that 0 ≤ r. Suppose that r / M ≤ ε. Suppose that 16 / M ≤ ε.

Let s₀, s₁, j₀, j₁, s₀', s₁', j₀' and j₁' be real numbers. Let N = max(s₀ / M<sup>n</sup>, s₁ / M<sup>n + 1</sup>). Let K = max(j₀ / M<sup>n</sup>, j₁ / M<sup>n + 1</sup>).

Suppose that 0 ≤ s₀. Suppose that 0 ≤ j₀. Suppose that s₀' ≤ 16 · s₀ + s₁ + 3 · j₁. Suppose that s₁' ≤ M<sup>2</sup> · s₀ + r · s₁. Suppose that j₀' ≤ 16 · s₀ + 3 · j₁. Suppose that j₁' ≤ M<sup>2</sup> · j₀ + r · s₁.

Then max(s₀' / M<sup>n + 1</sup>, s₁' / M<sup>n + 1 + 1</sup>) ≤ (1 + ε) · N + 3 · K and max(j₀' / M<sup>n + 1</sup>, j₁' / M<sup>n + 1 + 1</sup>) ≤ ε · N + 3 · K.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/ProfileArithmetic.lean#L62) · `OAI.Paper320.normalized_profiles_step`
