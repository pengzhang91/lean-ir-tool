# Exact finite counting when a specified set of coordinates is fixed (FixedCoordinates.lean)

Declarations: OAI/Combinatorics/Sensitivity/FixedCoordinates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `card_fixedCoordinates`

Let α and β be finite types. Assume that equality on α is decidable. Let s be a finite set of elements of α. Let v be a function from α to β. Assume that (the property f ∈ (α → β) ↦ f(i) = v(i) for every i ∈ s) is *decidable*.

Then (the number of functions f from α to β such that f(i) = v(i) for every i ∈ s) = (the number of elements of β)<sup>((the number of elements of α) − #s)₊</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/FixedCoordinates.lean#L31) · `OAI.Paper320.card_fixedCoordinates`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *decidable* | `DecidablePred` |
