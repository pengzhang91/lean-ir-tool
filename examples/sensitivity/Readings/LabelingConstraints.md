# The labeling constraints are exactly fixed values on the internal edges (LabelingConstraints.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingConstraints.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `mem_internalEdges`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}. Let p be a pair in {0, …, k − 1} × {0, …, k − 1}.

The following are equivalent:
- p ∈ *internal edge set*(T, I).
- All of the following hold:
  - (the first component of p) ∈ I and (the second component of p) ∈ I.
  - the *underlying digraph* of T has an *edge* from (the first component of p) to (the second component of p).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingConstraints.lean#L13) · `OAI.Paper320.Tournament.mem_internalEdges`

## `labelingConstraint_iff`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let α and β be types. Assume that α is *nonempty*. Let s be a finite set of elements of α. Let v be a function from α to {0, …, k − 1}. Let m be a function from α to β.

Suppose that v is injective.

Let A be a function from {0, …, k − 1} × {0, …, k − 1} to β.

The following are equivalent:
- Let i ∈ s. Let j ∈ s. Suppose that the *underlying digraph* of T has an *edge* from v(i) to v(j). Then A((v(i), v(j))) = m(j).
- Let p ∈ *internal edge set*(T, *image*(v, s)). Then A(p) = m(*chosen inverse*(v, (the second component of p))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingConstraints.lean#L17) · `OAI.Paper320.Tournament.labelingConstraint_iff`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *chosen inverse* | `Function.invFun` |
| *edge* | `Digraph.Adj` |
| *image* | `Finset.image` |
| *internal edge set* | `OAI.Paper320.Tournament.internalEdges` |
| *nonempty* | `Nonempty` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
