# The sharp unit-slack Feige inequality

Declarations: Challenge.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `sharp_unit_slack_feige_complete`

Let n ∈ ℕ.

Suppose that 0 < n.

Then (n / (n + 1))<sup>n</sup> is the *optimal unit-slack Feige lower bound* for n variables.

[Lean declaration](../local/Feige/Challenge.lean#L59) · `PalomarFeige.sharp_unit_slack_feige_complete`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some labels read as a short sentence instead: “Y is the *optimal unit-slack Feige lower bound* for X variables” stands for *optimal unit-slack Feige lower bound*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *optimal unit-slack Feige lower bound* | `PalomarFeige.IsOptimalFixedDimensionalFeigeBound` |
