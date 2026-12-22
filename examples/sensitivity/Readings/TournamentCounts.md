# The exact internal edge count and the small gate-candidate bound (TournamentCounts.lean)

Declarations: OAI/Combinatorics/Sensitivity/TournamentCounts.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `card_internalEdges`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}.

Then #*internal edge set*(T, I) = (#I choose 2).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TournamentCounts.lean#L19) · `OAI.Paper320.Tournament.card_internalEdges`

## `sum_outdegree_eq`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}.

Then (the sum of #{x ∈ I : the *underlying digraph* of T has an *edge* from i to x} over all i ∈ I) = #*internal edge set*(T, I).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TournamentCounts.lean#L47) · `OAI.Paper320.Tournament.sum_outdegree_eq`

## `card_le_three_of_outdegree_le_one`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}.

Suppose that #{x ∈ I : the *underlying digraph* of T has an *edge* from i to x} ≤ 1 for every i ∈ I.

Then #I ≤ 3.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TournamentCounts.lean#L51) · `OAI.Paper320.Tournament.card_le_three_of_outdegree_le_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *edge* | `Digraph.Adj` |
| *internal edge set* | `OAI.Paper320.Tournament.internalEdges` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
