# Uniform numerical estimates for the size parameter (ParameterBounds.lean)

Declarations: OAI/Combinatorics/Sensitivity/ParameterBounds.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let d and M be natural numbers.

Suppose that 1 ≤ d. Suppose that 9<sup>d + 1</sup> ≤ M.

## `parameter_ge_eighty_one`

*Setting A.*

Then 81 ≤ M.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L9) · `OAI.Paper320.parameter_ge_eighty_one`

## `ceil_sqrt_max_le_two_sqrt`

For every M ≥ 81, max(the *ceiling* of √M, 16) ≤ 2 · √M.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L15) · `OAI.Paper320.ceil_sqrt_max_le_two_sqrt`

## `parameter_sqrt_lower`

Let d ∈ ℕ.

For every M ≥ 9<sup>d + 1</sup>, 3<sup>d + 1</sup> ≤ √M.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L25) · `OAI.Paper320.parameter_sqrt_lower`

## `parameter_epsilon_budget`

*Setting A.*

Then in ℝ, (max(the *ceiling* of √M, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L34) · `OAI.Paper320.parameter_epsilon_budget`

## `parameter_epsilon_le`

*Setting A.*

Then in ℝ, max(the *ceiling* of √M, 16) / M ≤ 2 / 3<sup>d + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L47) · `OAI.Paper320.parameter_epsilon_le`

## `parameter_epsilon_sqrt`

*Setting A.*

Then max(the *ceiling* of √M, 16) / M ≤ 2 / √M and 2 / √M ≤ 2 / 3<sup>d + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/ParameterBounds.lean#L51) · `OAI.Paper320.parameter_epsilon_sqrt`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
