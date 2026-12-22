# Each row clause uses exactly the stated number of distinct child blocks (RecursiveChildren.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveChildren.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `rowChildren_disjoint`

Let k and r be natural numbers. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let i ∈ {0, …, k − 1}.

Then *image*((c ↦ (i, c)), *full set*) is *disjoint* from *image*((j ↦ (j, label(i, j))), {x ∈ *full set* : the *underlying digraph* of T has an *edge* from i to x}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveChildren.lean#L17) · `OAI.Paper320.rowChildren_disjoint`

## `rowChildren_card`

Let k and r be natural numbers. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let i ∈ {0, …, k − 1}.

Then #*child block set*(T, label, i) = r + (the number of x ∈ {0, …, k − 1} such that the *underlying digraph* of T has an *edge* from i to x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveChildren.lean#L28) · `OAI.Paper320.rowChildren_card`

## `regular_rowChildren_card`

Let M and r be natural numbers. Let T be an element of *regular tournament*(M). Let label be a function from {0, …, (2 · M<sup>2</sup>)} and {0, …, (2 · M<sup>2</sup>)} to {0, …, r − 1}. Let i ∈ {0, …, (2 · M<sup>2</sup>)}.

Then #*child block set*(the *underlying tournament* of T, label, i) = r + M<sup>2</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveChildren.lean#L36) · `OAI.Paper320.regular_rowChildren_card`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child block set* | `OAI.Paper320.rowChildren` |
| *disjoint* | `Disjoint` |
| *edge* | `Digraph.Adj` |
| *full set* | `Finset.univ` |
| *image* | `Finset.image` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
