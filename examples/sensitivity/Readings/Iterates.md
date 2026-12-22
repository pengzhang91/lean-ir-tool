# Repeated disjoint composition with explicit finite raw-coordinate types (Iterates.lean)

Declarations: OAI/Combinatorics/Sensitivity/Iterates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

Suppose that f((the constant function *false*)) = *false*.

## `iterateCompose_one`

Let I be a type. Let f be a function from (I → Bool) to Bool. Let x be a function from *iterated coordinate type*(I, 1) to Bool.

Then *iterated composition*(f, 1, x) = f((i ↦ x((i, ())))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L29) · `OAI.Paper320.iterateCompose_one`

## `iterateCompose_zero`

Let I be a type. Let f be a function from (I → Bool) to Bool.

Suppose that f((the constant function *false*)) = *false*.

Let m ∈ ℕ.

Then *iterated composition*(f, m, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L33) · `OAI.Paper320.iterateCompose_zero`

## `iterateCoord_card`

Let I be a finite type. Let m ∈ ℕ.

Then (the number of elements of *iterated coordinate type*(I, m)) = (the number of elements of I)<sup>m</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L42) · `OAI.Paper320.iterateCoord_card`

## `sensitivity_iterateCompose_le`

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let m ∈ ℕ.

Then *sensitivity*(*iterated composition*(f, m)) ≤ *sensitivity*(f)<sup>m</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L50) · `OAI.Paper320.sensitivity_iterateCompose_le`

## `blockSensitivityAt_iterateCompose_zero`

*Setting A.*

Let m ∈ ℕ.

Then *local block sensitivity*(f, (the constant function *false*))<sup>m</sup> ≤ *local block sensitivity*(*iterated composition*(f, m), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L64) · `OAI.Paper320.blockSensitivityAt_iterateCompose_zero`

## `iterateFin_zero`

*Setting A.*

Let m ∈ ℕ.

Then *renumbered iterated composition*(f, m, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L95) · `OAI.Paper320.iterateFin_zero`

## `sensitivity_iterateFin_le`

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let m ∈ ℕ.

Then *sensitivity*(*renumbered iterated composition*(f, m)) ≤ *sensitivity*(f)<sup>m</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L100) · `OAI.Paper320.sensitivity_iterateFin_le`

## `blockSensitivityAt_iterateFin_zero`

*Setting A.*

Let m ∈ ℕ.

Then *local block sensitivity*(f, (the constant function *false*))<sup>m</sup> ≤ *local block sensitivity*(*renumbered iterated composition*(f, m), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L105) · `OAI.Paper320.blockSensitivityAt_iterateFin_zero`

## `nonconstant_of_blockSensitivityAt_pos`

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

Suppose that 0 < *local block sensitivity*(f, x).

Then there are functions y and z from I to Bool with the following property. f(y) ≠ f(z).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L112) · `OAI.Paper320.nonconstant_of_blockSensitivityAt_pos`

## `iterateFin_nonconstant`

*Setting A.* Suppose that 0 < *local block sensitivity*(f, (the constant function *false*)).

Let m ∈ ℕ.

There are functions x and y from {0, …, ((the number of elements of I)<sup>m</sup>) − 1} to Bool with the following property. *renumbered iterated composition*(f, m, x) ≠ *renumbered iterated composition*(f, m, y).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L119) · `OAI.Paper320.iterateFin_nonconstant`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *iterated composition* | `OAI.Paper320.iterateCompose` |
| *iterated coordinate type* | `OAI.Paper320.IterateCoord` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *renumbered iterated composition* | `OAI.Paper320.iterateFin` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
