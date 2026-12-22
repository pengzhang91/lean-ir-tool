# A fixed seed with a strict quadratic gap gives a fixed power separation (PowerAmplification.lean)

Declarations: OAI/Combinatorics/Sensitivity/PowerAmplification.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `log_exponent_gt_two`

Let A and B be real numbers.

Suppose that 1 < A. Suppose that A<sup>2</sup> < B.

Then 2 < *log*(B) / *log*(A).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/PowerAmplification.lean#L12) · `OAI.Paper320.log_exponent_gt_two`

## `rpow_log_exponent`

Let A and B be real numbers.

Suppose that 1 < A. Suppose that 0 < B.

Then A<sup>*log*(B) / *log*(A)</sup> = B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/PowerAmplification.lean#L19) · `OAI.Paper320.rpow_log_exponent`

## `power_amplification`

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

Suppose that f((the constant function *false*)) = *false*.

Let A and B be natural numbers.

Suppose that *sensitivity*(f) ≤ A. Suppose that B ≤ *local block sensitivity*(f, (the constant function *false*)). Suppose that 1 < A. Suppose that A<sup>2</sup> < B.

Let α = *log*((B : ℝ)) / *log*((A : ℝ)).

All of the following hold:
- 2 < α.
- Let m ∈ ℕ. All of the following hold:
  - 0 < (the number of elements of I)<sup>m</sup>.
  - *renumbered iterated composition*(f, m, (the constant function *false*)) = *false*.
  - There are functions x and y from {0, …, ((the number of elements of I)<sup>m</sup>) − 1} to Bool with the following property. *renumbered iterated composition*(f, m, x) ≠ *renumbered iterated composition*(f, m, y).
  - In ℝ, *sensitivity*(*renumbered iterated composition*(f, m))<sup>α</sup> ≤ *local block sensitivity*(*renumbered iterated composition*(f, m), (the constant function *false*)).
  - In ℝ, (B / A<sup>2</sup>)<sup>m</sup> ≤ *block sensitivity*(*renumbered iterated composition*(f, m)) / *sensitivity*(*renumbered iterated composition*(f, m))<sup>2</sup>.
- In ℝ, *local block sensitivity*(*renumbered iterated composition*(f, m), (the constant function *false*)) → ∞ as m → ∞ in ℕ.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/PowerAmplification.lean#L24) · `OAI.Paper320.power_amplification`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *false* | `Bool.false` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *log* | `Real.log` |
| *renumbered iterated composition* | `OAI.Paper320.iterateFin` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
