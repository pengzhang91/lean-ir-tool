# A finite union bound supplies a good edge labeling (Labeling.lean)

Declarations: OAI/Combinatorics/Sensitivity/Labeling.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `goodLabeling_exists_of_power_bound`

Let k and r be natural numbers. Let T be an element of *tournament*(k).

Suppose that 0 < r. Suppose that 120 ≤ k · k. Suppose that k<sup>16</sup> < r<sup>104</sup>.

Then *good labeling*(T, r) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Labeling.lean#L17) · `OAI.Paper320.Tournament.goodLabeling_exists_of_power_bound`

## `goodLabeling_exists`

Let M and r be natural numbers.

Suppose that 3 ≤ M. Suppose that M ≤ r<sup>2</sup>.

Let T be an element of *tournament*(2 · M<sup>2</sup> + 1).

Then *good labeling*(T, r) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Labeling.lean#L47) · `OAI.Paper320.goodLabeling_exists`

## `regular_goodLabeling_exists`

For every M ≥ 3, *good labeling*(the *underlying tournament* of *regular cyclic tournament*(M), the *ceiling* of √M) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Labeling.lean#L54) · `OAI.Paper320.regular_goodLabeling_exists`

## `good_on_subset`

Let k and r be natural numbers. Let T be an element of *tournament*(k). Let A be an element of *good labeling*(T, r). Let I be a finite set of elements of {0, …, k − 1}.

Suppose that #I = 16.

Let m be a function from I to {0, …, r − 1}.

There is i ∈ {0, …, k − 1} with the following properties:
- i ∈ I.
- There is j ∈ {0, …, k − 1} with the following property. j ∈ I; call this fact hj. Then the *underlying digraph* of T has an *edge* from i to j and *labeling map*(A, i, j) ≠ m(⟨j⟩).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Labeling.lean#L61) · `OAI.Paper320.GoodLabeling.good_on_subset`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *ceiling* of X” stands for *ceiling*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *ceiling* | `Nat.ceil` |
| *edge* | `Digraph.Adj` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nonempty* | `Nonempty` |
| *regular cyclic tournament* | `OAI.Paper320.regularCyclicTournament` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
