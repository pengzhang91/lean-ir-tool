# Finite tournaments and the target-constant labeling condition (Tournament.lean)

Declarations: OAI/Combinatorics/Sensitivity/Tournament.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `ne_of_adj`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let i and j be elements of {0, …, k − 1}.

Suppose that the *underlying digraph* of T has an *edge* from i to j.

Then i ≠ j.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L31) · `OAI.Paper320.Tournament.ne_of_adj`

## `not_adj_reverse`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let i and j be elements of {0, …, k − 1}.

Suppose that the *underlying digraph* of T has an *edge* from i to j.

Then the *underlying digraph* of T does not have an *edge* from j to i.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L35) · `OAI.Paper320.Tournament.not_adj_reverse`

## `adj_or_reverse`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let i and j be elements of {0, …, k − 1}.

Suppose that i ≠ j.

Then the *underlying digraph* of T has an *edge* from i to j or the *underlying digraph* of T has an *edge* from j to i.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L38) · `OAI.Paper320.Tournament.adj_or_reverse`

## `internal_sink_unique`

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}. Let i and j be elements of {0, …, k − 1}.

Suppose that i ∈ I. Suppose that j ∈ I. Suppose that for every v ∈ I, the *underlying digraph* of T does not have an *edge* from i to v. Suppose that for every v ∈ I, the *underlying digraph* of T does not have an *edge* from j to v.

Then i = j.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L43) · `OAI.Paper320.Tournament.internal_sink_unique`

## `good_implies_card_lt_sixteen`

Let k and r be natural numbers. Let T be an element of *tournament*(k). Let A be an element of *good labeling*(T, r). Let I be a finite set of elements of {0, …, k − 1}. Let m be a function from {0, …, k − 1} to {0, …, r − 1}.

Suppose that for every i ∈ I, for every j ∈ I, if the *underlying digraph* of T has an *edge* from i to j, then *labeling map*(A, i, j) = m(j).

Then #I < 16.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L56) · `OAI.Paper320.GoodLabeling.good_implies_card_lt_sixteen`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *edge* | `Digraph.Adj` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
