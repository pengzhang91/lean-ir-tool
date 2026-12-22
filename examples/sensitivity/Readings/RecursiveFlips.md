# A raw bit belongs to one child and changes at most one condition of a clause (RecursiveFlips.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveFlips.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}.

## `recursiveChild_flip_same`

Let k and r be natural numbers. Let I be a type. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j ∈ {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Then *child input*(*flip*(x, {((j, c), a)}), j, c) = *flip*(*child input*(x, j, c), {a}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFlips.lean#L13) · `OAI.Paper320.recursiveChild_flip_same`

## `recursiveChild_flip_other`

Let k and r be natural numbers. Let I be a type. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j and j' be elements of {0, …, k − 1}. Let c and c' be elements of {0, …, r − 1}. Let a be an element of I.

Suppose that (j', c') ≠ (j, c).

Then *child input*(*flip*(x, {((j, c), a)}), j', c') = *child input*(x, j', c').

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFlips.lean#L18) · `OAI.Paper320.recursiveChild_flip_other`

## `rowClause_eq_of_conditions`

*Setting A.* Let x and y be functions from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

Suppose that F(*top element*(h), *child input*(x, i, c)) = F(*top element*(h), *child input*(y, i, c)) for every c ∈ {0, …, r − 1}. Suppose that for every j ∈ {0, …, k − 1}, if the *underlying digraph* of T has an *edge* from i to j, then F(*reversed index*(q), *child input*(x, j, label(i, j))) = F(*reversed index*(q), *child input*(y, j, label(i, j))).

Then *row condition*(T, label, F, q, x, i) = *row condition*(T, label, F, q, y, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFlips.lean#L24) · `OAI.Paper320.rowClause_eq_of_conditions`

## `rowClause_flip_eq`

*Setting A.* Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i and j be elements of {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Suppose that if j = i, then F(*top element*(h), *flip*(*child input*(x, j, c), {a})) = F(*top element*(h), *child input*(x, j, c)). Suppose that if the *underlying digraph* of T has an *edge* from i to j, then if c = label(i, j), then F(*reversed index*(q), *flip*(*child input*(x, j, c), {a})) = F(*reversed index*(q), *child input*(x, j, c)).

Then *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) = *row condition*(T, label, F, q, x, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFlips.lean#L42) · `OAI.Paper320.rowClause_flip_eq`

## `rowClause_flip_change`

*Setting A.* Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i and j be elements of {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Suppose that *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) ≠ *row condition*(T, label, F, q, x, i).

At least one of the following holds:
- j = i and F(*top element*(h), *flip*(*child input*(x, j, c), {a})) ≠ F(*top element*(h), *child input*(x, j, c)).
- the *underlying digraph* of T has an *edge* from i to j and c = label(i, j) and F(*reversed index*(q), *flip*(*child input*(x, j, c), {a})) ≠ F(*reversed index*(q), *child input*(x, j, c)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveFlips.lean#L65) · `OAI.Paper320.rowClause_flip_change`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *edge* | `Digraph.Adj` |
| *flip* | `OAI.Paper320.flip` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
