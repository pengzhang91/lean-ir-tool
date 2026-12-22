# The depth-nine seed gives a fixed exponent and explicit ratios (SeedAmplification.lean)

Declarations: OAI/Combinatorics/Sensitivity/SeedAmplification.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `constructed_power_family`

There is α ∈ ℝ with the following properties:
- 2 < α.
- There are a sequence n of natural numbers and a function F assigning to each m ∈ ℕ a function from ({0, …, n(m) − 1} → Bool) to Bool with the following properties:
  - Let m ∈ ℕ. All of the following hold:
    - 0 < n(m).
    - F(m, (the constant function *false*)) = *false*.
    - There are functions x and y from {0, …, n(m) − 1} to Bool with the following property. F(m, x) ≠ F(m, y).
    - In ℝ, *sensitivity*(F(m))<sup>α</sup> ≤ *local block sensitivity*(F(m), (the constant function *false*)).
    - In ℝ, (128 / 121)<sup>m</sup> ≤ *block sensitivity*(F(m)) / *sensitivity*(F(m))<sup>2</sup>.
  - In ℝ, *local block sensitivity*(F(m), (the constant function *false*)) → ∞ as m → ∞ in ℕ.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/SeedAmplification.lean#L14) · `OAI.Paper320.constructed_power_family`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *false* | `Bool.false` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
