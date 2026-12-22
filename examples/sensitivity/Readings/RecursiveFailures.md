# Fixed initial-input lists of clauses with exactly one failed condition (RecursiveFailures.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveFailures.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool.

## `targetFailures_empty_iff`

Let k, r and h be natural numbers. Let I be a type. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

The following are equivalent:
- *failed target set*(F, x, i) = *empty set*.
- Let c ∈ {0, …, r − 1}. Then F(*top element*(h), *child input*(x, i, c)) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L44) · `OAI.Paper320.targetFailures_empty_iff`

## `gateFailures_empty_iff`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

The following are equivalent:
- *failed gate set*(T, label, F, q, x, i) = *empty set*.
- Let j ∈ {0, …, k − 1}. Suppose that the *underlying digraph* of T has an *edge* from i to j. Then F(*reversed index*(q), *child input*(x, j, label(i, j))) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L50) · `OAI.Paper320.gateFailures_empty_iff`

## `targetFailures_singleton`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that 0 < r.

Let i ∈ *target candidate set*(T, label, F, q, x).

Then *failed target set*(F, x, i) = {*chosen failed target*(F, x, i)}.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L57) · `OAI.Paper320.targetFailures_singleton`

## `gateFailures_singleton`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ *gate candidate set*(T, label, F, q, x).

Then *failed gate set*(T, label, F, q, x, i) = {*chosen failed gate*(T, label, F, q, x, i)}.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L71) · `OAI.Paper320.gateFailures_singleton`

## `targetCandidates_card`

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let A be an element of *good labeling*(T, r). Let F be a function from {0, …, h} and (I → Bool) to Bool.

Suppose that F is *nested*.

Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that 0 < r.

Then #*target candidate set*(T, the *labeling map* of A, F, q, x) < 16.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L85) · `OAI.Paper320.targetCandidates_card`

## `gateCandidates_neighbor`

*Setting A.*

Suppose that F is *nested*.

Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i and j be elements of {0, …, k − 1}.

Suppose that i ∈ *gate candidate set*(T, label, F, q, x). Suppose that j ∈ *gate candidate set*(T, label, F, q, x). Suppose that the *underlying digraph* of T has an *edge* from i to j.

Then j = *chosen failed gate*(T, label, F, q, x, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L97) · `OAI.Paper320.gateCandidates_neighbor`

## `gateCandidates_card`

*Setting A.*

Suppose that F is *nested*.

Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Then #*gate candidate set*(T, label, F, q, x) ≤ 3.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L108) · `OAI.Paper320.gateCandidates_card`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *chosen failed gate* | `OAI.Paper320.gateWitness` |
| *chosen failed target* | `OAI.Paper320.targetWitness` |
| *edge* | `Digraph.Adj` |
| *empty set* | `EmptyCollection.emptyCollection` |
| *failed gate set* | `OAI.Paper320.gateFailures` |
| *failed target set* | `OAI.Paper320.targetFailures` |
| *false* | `Bool.false` |
| *gate candidate set* | `OAI.Paper320.gateCandidates` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *target candidate set* | `OAI.Paper320.targetCandidates` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
