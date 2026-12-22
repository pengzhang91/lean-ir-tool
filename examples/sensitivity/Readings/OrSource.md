# The two explicit accepting-input cases for an OR of disjoint copies (OrSource.lean)

Declarations: OAI/Combinatorics/Sensitivity/OrSource.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `sensitivityAt_orCopies_eq_zero_of_two`

Let I and K be finite types. Let f be a function from (I → Bool) to Bool. Let x be a function from K × I to Bool. Let i and j be elements of K.

Suppose that i ≠ j. Suppose that f((a ↦ x((i, a)))) = *true*. Suppose that f((a ↦ x((j, a)))) = *true*.

Then *local sensitivity*(*disjunction of disjoint copies*(f), x) = 0.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/OrSource.lean#L14) · `OAI.Paper320.sensitivityAt_orCopies_eq_zero_of_two`

## `sensitivityAt_orCopies_eq_of_unique`

Let I and K be finite types. Let f be a function from (I → Bool) to Bool. Let x be a function from K × I to Bool. Let i be an element of K.

Suppose that f((a ↦ x((i, a)))) = *true*. Suppose that for every element j of K with j ≠ i, f((a ↦ x((j, a)))) = *false*.

Then *local sensitivity*(*disjunction of disjoint copies*(f), x) = *local sensitivity*(f, (a ↦ x((i, a)))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/OrSource.lean#L27) · `OAI.Paper320.sensitivityAt_orCopies_eq_of_unique`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *disjunction of disjoint copies* | `OAI.Paper320.orCopies` |
| *false* | `Bool.false` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *true* | `Bool.true` |
