# The exact probability of prescribed values under uniform independent labels (UniformCoordinates.lean)

Declarations: OAI/Combinatorics/Sensitivity/UniformCoordinates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `uniform_fixedCoordinates_probability`

Let α and β be finite types. Assume that equality on α is decidable. Assume that β is *nonempty*. Let s be a finite set of elements of α. Let v be a function from α to β.

Then the *real value* of *outer measure*(*uniform distribution*(the type (α → β)))((the set of functions f from α to β such that f(i) = v(i) for every i ∈ s)) = 1 / (the number of elements of β)<sup>#s</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/UniformCoordinates.lean#L13) · `OAI.Paper320.uniform_fixedCoordinates_probability`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *real value* of X” stands for *real value*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *nonempty* | `Nonempty` |
| *outer measure* | `PMF.toOuterMeasure` |
| *real value* | `ENNReal.toReal` |
| *uniform distribution* | `PMF.uniformOfFintype` |
