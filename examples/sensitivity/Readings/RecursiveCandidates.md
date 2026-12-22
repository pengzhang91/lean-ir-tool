# Unique failed children and the unique possible sink of the gate-clause list (RecursiveCandidates.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

## `targetWitness_false`

*Setting A.*

Suppose that 0 < r.

Let i ∈ *target candidate set*(T, label, F, q, x).

Then F(*top element*(h), *child input*(x, i, *chosen failed target*(F, x, i))) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L12) · `OAI.Paper320.targetWitness_false`

## `targetWitness_unique`

*Setting A.*

Suppose that 0 < r.

Let i ∈ *target candidate set*(T, label, F, q, x). Let c ∈ {0, …, r − 1}.

Suppose that F(*top element*(h), *child input*(x, i, c)) = *false*.

Then c = *chosen failed target*(F, x, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L22) · `OAI.Paper320.targetWitness_unique`

## `gateWitness_spec`

*Setting A.* Let i ∈ *gate candidate set*(T, label, F, q, x).

Then the *underlying digraph* of T has an *edge* from i to *chosen failed gate*(T, label, F, q, x, i) and F(*reversed index*(q), *child input*(x, *chosen failed gate*(T, label, F, q, x, i), label(i, *chosen failed gate*(T, label, F, q, x, i)))) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L30) · `OAI.Paper320.gateWitness_spec`

## `gateWitness_unique`

*Setting A.* Let i ∈ *gate candidate set*(T, label, F, q, x). Let j ∈ {0, …, k − 1}.

Suppose that the *underlying digraph* of T has an *edge* from i to j. Suppose that F(*reversed index*(q), *child input*(x, j, label(i, j))) = *true*.

Then j = *chosen failed gate*(T, label, F, q, x, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L42) · `OAI.Paper320.gateWitness_unique`

## `gateSinks_card`

*Setting A.* Let J = {i ∈ *gate candidate set*(T, label, F, q, x) : for every j ∈ *gate candidate set*(T, label, F, q, x), the *underlying digraph* of T does not have an *edge* from i to j}.

Then #J ≤ 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L57) · `OAI.Paper320.gateSinks_card`

## `nonsink_gateWitness_mem`

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool.

Suppose that F is *nested*.

Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let J = {i ∈ *gate candidate set*(T, label, F, q, x) : for every j ∈ *gate candidate set*(T, label, F, q, x), the *underlying digraph* of T does not have an *edge* from i to j}. Let i ∈ *gate candidate set*(T, label, F, q, x).

Suppose that i ∉ J.

Then *chosen failed gate*(T, label, F, q, x, i) ∈ *gate candidate set*(T, label, F, q, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveCandidates.lean#L66) · `OAI.Paper320.nonsink_gateWitness_mem`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *chosen failed gate* | `OAI.Paper320.gateWitness` |
| *chosen failed target* | `OAI.Paper320.targetWitness` |
| *edge* | `Digraph.Adj` |
| *false* | `Bool.false` |
| *gate candidate set* | `OAI.Paper320.gateCandidates` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *target candidate set* | `OAI.Paper320.targetCandidates` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
