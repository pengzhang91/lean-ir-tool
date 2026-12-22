# Exact counts of target-constant label constraints on sixteen vertices (LabelingEvents.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingEvents.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and n be natural numbers. Let T be an element of *tournament*(k). Assume that n is a *nonzero number*. Let v be a function from {0, …, n − 1} to {0, …, k − 1}. Let m be a function from {0, …, n − 1} to {0, …, r − 1}.

## `mem_labelingEvent_iff`

Let k, r and n be natural numbers. Let T be an element of *tournament*(k). Let v be a function from {0, …, n − 1} to {0, …, k − 1}. Let m be a function from {0, …, n − 1} to {0, …, r − 1}. Let A be a function from {0, …, k − 1} × {0, …, k − 1} to {0, …, r − 1}.

Suppose that v is injective.

The following are equivalent:
- A ∈ *labeling event*(T, v, m).
- Let i and j be elements of {0, …, n − 1}. Suppose that the *underlying digraph* of T has an *edge* from v(i) to v(j). Then A((v(i), v(j))) = m(j).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L21) · `OAI.Paper320.Tournament.mem_labelingEvent_iff`

## `labelingEvent_eq`

*Setting A.*

Suppose that v is injective.

Then *labeling event*(T, v, m) = {A ∈ *full set* : A(p) = m(*chosen inverse*(v, (the second component of p))) for every p ∈ *internal edge set*(T, *image*(v, *full set*))}.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L26) · `OAI.Paper320.Tournament.labelingEvent_eq`

## `card_labelingEvent`

*Setting A.*

Suppose that v is injective.

Then #*labeling event*(T, v, m) = r<sup>(k · k − (n choose 2))₊</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L36) · `OAI.Paper320.Tournament.card_labelingEvent`

## `card_labelingEvent_le`

*Setting A.*

Then #*labeling event*(T, v, m) ≤ r<sup>(k · k − (n choose 2))₊</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L49) · `OAI.Paper320.Tournament.card_labelingEvent_le`

## `labelingEvent_subset_bad`

Let k, r and n be natural numbers. Let T be an element of *tournament*(k). Let v be a function from {0, …, n − 1} to {0, …, k − 1}. Let m be a function from {0, …, n − 1} to {0, …, r − 1}.

Then *labeling event*(T, v, m) ≤ *union of labeling events*(T, n, r).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L59) · `OAI.Paper320.Tournament.labelingEvent_subset_bad`

## `card_badLabelings_le`

Let k, r and n be natural numbers. Let T be an element of *tournament*(k). Assume that n is a *nonzero number*.

Then #*union of labeling events*(T, n, r) ≤ k<sup>n</sup> · r<sup>n</sup> · r<sup>(k · k − (n choose 2))₊</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L65) · `OAI.Paper320.Tournament.card_badLabelings_le`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *chosen inverse* | `Function.invFun` |
| *edge* | `Digraph.Adj` |
| *full set* | `Finset.univ` |
| *image* | `Finset.image` |
| *internal edge set* | `OAI.Paper320.Tournament.internalEdges` |
| *labeling event* | `OAI.Paper320.Tournament.labelingEvent` |
| *nonzero number* | `NeZero` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *union of labeling events* | `OAI.Paper320.Tournament.badLabelings` |
