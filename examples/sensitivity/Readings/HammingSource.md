# The two-sided distance change under one raw-bit flip (HammingSource.lean)

Declarations: OAI/Combinatorics/Sensitivity/HammingSource.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `nearestDistance_flip_le_add_one`

Let I and C be finite types. Assume that C is *nonempty*. Let centers be a function from C and I to Bool. Let x be a function from I to Bool. Let i be an element of I.

Then *distance to nearest center*(centers, *flip*(x, {i})) ≤ *distance to nearest center*(centers, x) + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingSource.lean#L13) · `OAI.Paper320.nearestDistance_flip_le_add_one`

## `nearestDistance_flip_abs_le_one`

Let I and C be finite types. Assume that C is *nonempty*. Let centers be a function from C and I to Bool. Let x be a function from I to Bool. Let i be an element of I.

Then |(*distance to nearest center*(centers, x) : ℤ) − (*distance to nearest center*(centers, *flip*(x, {i})) : ℤ)| ≤ 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingSource.lean#L18) · `OAI.Paper320.nearestDistance_flip_abs_le_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *distance to nearest center* | `OAI.Paper320.nearestDistance` |
| *flip* | `OAI.Paper320.flip` |
| *nonempty* | `Nonempty` |
