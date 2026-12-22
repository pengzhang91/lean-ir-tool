# Disjoint Boolean composition, with each child retaining its own raw coordinates (Composition.lean)

Declarations: OAI/Combinatorics/Sensitivity/Composition.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `compose_flip_sensitive_iff`

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let x be a function from I × J to Bool. Let i be an element of I. Let j be an element of J.

The following are equivalent:
- *block composition*(f, g, *flip*(x, {(i, j)})) ≠ *block composition*(f, g, x).
- g(*flip*((a ↦ x((i, a))), {j})) ≠ g((a ↦ x((i, a)))) and f(*flip*((k ↦ g((a ↦ x((k, a))))), {i})) ≠ f((k ↦ g((a ↦ x((k, a)))))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L18) · `OAI.Paper320.compose_flip_sensitive_iff`

## `compose_zero`

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool.

Suppose that g((the constant function *false*)) = *false*.

Then *block composition*(f, g, (the constant function *false*)) = f((the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L45) · `OAI.Paper320.compose_zero`

## `compose_flip_product_zero`

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let C be a finite set of elements of I. Let D be a finite set of elements of J.

Suppose that g((the constant function *false*)) = *false*. Suppose that g(*flip*((the constant function *false*), D)) ≠ g((the constant function *false*)).

Then *block composition*(f, g, *flip*((the constant function *false*), *Cartesian product*(C, D))) = f(*flip*((the constant function *false*), C)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L50) · `OAI.Paper320.compose_flip_product_zero`

## `sensitivityAt_compose`

Let I and J be finite types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let x be a function from I × J to Bool.

Then *local sensitivity*(*block composition*(f, g), x) = (the sum of *local sensitivity*(g, (a ↦ x((i, a)))) over all i ∈ {i ∈ *full set* : f(*flip*((k ↦ g((a ↦ x((k, a))))), {i})) ≠ f((k ↦ g((a ↦ x((k, a))))))}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L75) · `OAI.Paper320.sensitivityAt_compose`

## `sensitivity_compose_le`

Let I and J be finite types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool.

Then *sensitivity*(*block composition*(f, g)) ≤ *sensitivity*(f) · *sensitivity*(g).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L91) · `OAI.Paper320.sensitivity_compose_le`

## `blockSensitivityAt_compose_zero_le`

Let I and J be finite types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool.

Suppose that g((the constant function *false*)) = *false*.

Then *local block sensitivity*(f, (the constant function *false*)) · *local block sensitivity*(g, (the constant function *false*)) ≤ *local block sensitivity*(*block composition*(f, g), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L106) · `OAI.Paper320.blockSensitivityAt_compose_zero_le`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *Cartesian product* | `SProd.sprod` |
| *block composition* | `OAI.Paper320.compose` |
| *false* | `Bool.false` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
