# The two recurrences for inputs at which the parent predicates accept (RecursiveOne.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveOne.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a finite type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool.

## `recursive_sensitivity_one_at`

*Setting A.* Let o ∈ ℕ.

Suppose that (the number of x ∈ {0, …, k − 1} such that the *underlying digraph* of T has an *edge* from i to x) = o for every i ∈ {0, …, k − 1}.

Let q ∈ {0, …, h − 1}. Let R = *recursive family*(T, label, F, q). Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that R(x) = *true*.

Then *local sensitivity*(R, x) ≤ o · *one-sided sensitivity*(F, *false*) + r · *one-sided sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveOne.lean#L12) · `OAI.Paper320.recursive_sensitivity_one_at`

## `recursive_side_one`

*Setting A.* Let o ∈ ℕ.

Suppose that (the number of x ∈ {0, …, k − 1} such that the *underlying digraph* of T has an *edge* from i to x) = o for every i ∈ {0, …, k − 1}.

Then *one-sided sensitivity*(*recursive family*(T, label, F), *true*) ≤ o · *one-sided sensitivity*(F, *false*) + r · *one-sided sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveOne.lean#L63) · `OAI.Paper320.recursive_side_one`

## `recursive_joint_one_at`

*Setting A.*

Suppose that F is *nested*.

Let o ∈ ℕ.

Suppose that (the number of x ∈ {0, …, k − 1} such that the *underlying digraph* of T has an *edge* from i to x) = o for every i ∈ {0, …, k − 1}.

Let q and q' be elements of {0, …, h − 1}. Let R = *recursive family*(T, label, F, q'). Let K = *recursive family*(T, label, F, q).

Suppose that q < q'.

Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that K(x) = *true*. Suppose that R(x) = *true*.

Then *joint sensitivity at*(K, R, x) ≤ o · *one-sided joint sensitivity*(F, *false*) + r · *one-sided sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveOne.lean#L72) · `OAI.Paper320.recursive_joint_one_at`

## `recursive_joint_one`

*Setting A.*

Suppose that F is *nested*.

Let o ∈ ℕ.

Suppose that (the number of x ∈ {0, …, k − 1} such that the *underlying digraph* of T has an *edge* from i to x) = o for every i ∈ {0, …, k − 1}.

Then *one-sided joint sensitivity*(*recursive family*(T, label, F), *true*) ≤ o · *one-sided joint sensitivity*(F, *false*) + r · *one-sided sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveOne.lean#L137) · `OAI.Paper320.recursive_joint_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *edge* | `Digraph.Adj` |
| *false* | `Bool.false` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
