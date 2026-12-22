# Balancing the zero and one sensitivities by an OR of disjoint copies (Or.lean)

Declarations: OAI/Combinatorics/Sensitivity/Or.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `orBits_eq_true`

Let K be a finite type. Let x be a function from K to Bool.

The following are equivalent:
- *disjunction*(x) = *true*.
- There is an element k of K such that x(k) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L16) · `OAI.Paper320.orBits_eq_true`

## `orBits_eq_false`

Let K be a finite type. Let x be a function from K to Bool.

The following are equivalent:
- *disjunction*(x) = *false*.
- Let k be an element of K. Then x(k) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L19) · `OAI.Paper320.orBits_eq_false`

## `orBits_zero`

Let K be a finite type.

Then *disjunction*((k ∈ K ↦ *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L22) · `OAI.Paper320.orBits_zero`

## `orBits_flip_of_witness`

Let K be a finite type. Let x be a function from K to Bool. Let i and j be elements of K.

Suppose that j ≠ i. Suppose that x(j) = *true*.

Then *disjunction*(*flip*(x, {i})) = *disjunction*(x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L25) · `OAI.Paper320.orBits_flip_of_witness`

## `orCopies_zero`

Let I and K be types. Assume that K is *finite*. Let f be a function from (I → Bool) to Bool.

Suppose that f((x ∈ I ↦ *false*)) = *false*.

Then *disjunction of disjoint copies*(f, (p ∈ (K × I) ↦ *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L34) · `OAI.Paper320.orCopies_zero`

## `sensitivity_orCopies_le`

Let I and K be types. Assume that K and I are *finite*. Let f be a function from (I → Bool) to Bool. Let S₀ and S₁ be natural numbers.

Suppose that for every function x from I to Bool, if f(x) = *false*, then *local sensitivity*(f, x) ≤ S₀. Suppose that for every function x from I to Bool, if f(x) = *true*, then *local sensitivity*(f, x) ≤ S₁.

Then *sensitivity*((x ∈ ((K × I) → Bool) ↦ *disjunction of disjoint copies*(f, x))) ≤ max((the number of elements of K) · S₀, S₁).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L40) · `OAI.Paper320.sensitivity_orCopies_le`

## `card_le_blockSensitivityAt_orBits_zero`

Let K be a finite type.

Then (the number of elements of K) ≤ *local block sensitivity*((x ∈ (K → Bool) ↦ *disjunction*(x)), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L73) · `OAI.Paper320.card_le_blockSensitivityAt_orBits_zero`

## `blockSensitivityAt_orCopies_zero`

Let I and K be types. Assume that K and I are *finite*. Let f be a function from (I → Bool) to Bool.

Suppose that f((the constant function *false*)) = *false*.

Then (the number of elements of K) · *local block sensitivity*(f, (the constant function *false*)) ≤ *local block sensitivity*((x ∈ ((K × I) → Bool) ↦ *disjunction of disjoint copies*(f, x)), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L85) · `OAI.Paper320.blockSensitivityAt_orCopies_zero`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *disjunction* | `OAI.Paper320.orBits` |
| *disjunction of disjoint copies* | `OAI.Paper320.orCopies` |
| *false* | `Bool.false` |
| *finite* | `Fintype` |
| *flip* | `OAI.Paper320.flip` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
| *true* | `Bool.true` |
