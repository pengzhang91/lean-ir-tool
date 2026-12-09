# The exact probability of prescribed values under uniform independent labels (UniformCoordinates.lean)

Declarations: OAI/Combinatorics/Sensitivity/UniformCoordinates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `uniform_fixedCoordinates_probability`

Let α and β be finite types. Assume that equality on α is decidable. Assume that β is *nonempty*. Let s be a finite set of elements of α. Let v be a function from α to β.

Then the *real value* of *outer measure*(*uniform distribution*(the type (α → β)))((the set of functions f from α to β such that f(i) = v(i) for every i ∈ s)) = 1 / (the number of elements of β)<sup>#s</sup>.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/UniformCoordinates.lean#L13) · `OAI.Paper320.uniform_fixedCoordinates_probability`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some functions read as a noun phrase: “the *real value* of X” stands for *real value*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *nonempty* | `Nonempty` |
| *outer measure* | `PMF.toOuterMeasure` |
| *real value* | `ENNReal.toReal` |
| *uniform distribution* | `PMF.uniformOfFintype` |
