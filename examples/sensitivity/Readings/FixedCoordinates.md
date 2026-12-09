# Exact finite counting when a specified set of coordinates is fixed (FixedCoordinates.lean)

Declarations: OAI/Combinatorics/Sensitivity/FixedCoordinates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `card_fixedCoordinates`

Let α and β be finite types. Assume that equality on α is decidable. Let s be a finite set of elements of α. Let v be a function from α to β. Assume that (the property f ∈ (α → β) ↦ f(i) = v(i) for every i ∈ s) is *decidable*.

Then (the number of functions f from α to β such that f(i) = v(i) for every i ∈ s) = (the number of elements of β)<sup>((the number of elements of α) − #s)₊</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/FixedCoordinates.lean#L31) · `OAI.Paper320.card_fixedCoordinates`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *decidable* | `DecidablePred` |
