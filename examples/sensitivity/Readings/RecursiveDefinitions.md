# The literal target-row and labeled-gate construction (RecursiveDefinitions.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool.

## `gateIndex_lt_last`

Let h ∈ ℕ. Let q ∈ {0, …, h − 1}.

Then *reversed index*(q) < *top element*(h).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L19) · `OAI.Paper320.gateIndex_lt_last`

## `gateIndex_antitone`

Let h ∈ ℕ. Let q ∈ {0, …, h − 1}. Let q' ∈ {0, …, h − 1} with q ≤ q'.

Then *reversed index*(q') ≤ *reversed index*(q).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L22) · `OAI.Paper320.gateIndex_antitone`

## `gateIndex_strictAnti`

Let h ∈ ℕ. Let q and q' be elements of {0, …, h − 1}.

Suppose that q < q'.

Then *reversed index*(q') < *reversed index*(q).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L26) · `OAI.Paper320.gateIndex_strictAnti`

## `rowClause_eq_true_iff`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

The following are equivalent:
- *row condition*(T, label, F, q, x, i) = *true*.
- All of the following hold:
  - F(*top element*(h), (a ↦ x(((i, c), a)))) = *true* for every c ∈ {0, …, r − 1}.
  - Let j ∈ {0, …, k − 1}. Suppose that the *underlying digraph* of T has an *edge* from i to j. Then F(*reversed index*(q), (a ↦ x(((j, label(i, j)), a)))) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L43) · `OAI.Paper320.rowClause_eq_true_iff`

## `recursiveFamily_eq_true_iff`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

The following are equivalent:
- *recursive family*(T, label, F, q, x) = *true*.
- There is i ∈ {0, …, k − 1} such that *row condition*(T, label, F, q, x, i) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L51) · `OAI.Paper320.recursiveFamily_eq_true_iff`

## `recursiveFamily_eq_false_iff`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

The following are equivalent:
- *recursive family*(T, label, F, q, x) = *false*.
- Let i ∈ {0, …, k − 1}. Then *row condition*(T, label, F, q, x, i) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L57) · `OAI.Paper320.recursiveFamily_eq_false_iff`

## `rowClause_nested`

*Setting A.*

Suppose that F is *nested*.

Let q ∈ {0, …, h − 1}. Let q' ∈ {0, …, h − 1} with q ≤ q'. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

Suppose that *row condition*(T, label, F, q', x, i) = *true*.

Then *row condition*(T, label, F, q, x, i) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L63) · `OAI.Paper320.rowClause_nested`

## `recursiveFamily_nested`

*Setting A.*

Suppose that F is *nested*.

Then *recursive family*(T, label, F) is *nested*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L72) · `OAI.Paper320.recursiveFamily_nested`

## `recursiveFamily_zero`

*Setting A.*

Suppose that 0 < r. Suppose that F(q, (the constant function *false*)) = *false* for every q ∈ {0, …, h}.

Let q ∈ {0, …, h − 1}.

Then *recursive family*(T, label, F, q, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L81) · `OAI.Paper320.recursiveFamily_zero`

## `recursive_coordinates_card`

Let k and r be natural numbers. Let I be a finite type.

Then (the number of elements of (({0, …, k − 1} × {0, …, r − 1}) × I)) = k · r · (the number of elements of I).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L95) · `OAI.Paper320.recursive_coordinates_card`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *edge* | `Digraph.Adj` |
| *false* | `Bool.false` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
