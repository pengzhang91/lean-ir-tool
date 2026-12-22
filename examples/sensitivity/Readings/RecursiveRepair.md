# A successful raw-bit flip repairs the unique initial failed condition (RecursiveRepair.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveRepair.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

## `repaired_target_location`

*Setting A.* Let i and j be elements of {0, …, k − 1}. Let c and c' be elements of {0, …, r − 1}. Let a be an element of I.

Suppose that *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) = *true*. Suppose that F(*top element*(h), *child input*(x, i, c')) = *false*.

Then (i, c') = (j, c).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveRepair.lean#L12) · `OAI.Paper320.repaired_target_location`

## `repaired_gate_location`

*Setting A.* Let i, j and j' be elements of {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Suppose that *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) = *true*. Suppose that the *underlying digraph* of T has an *edge* from i to j'. Suppose that F(*reversed index*(q), *child input*(x, j', label(i, j'))) = *true*.

Then (j', label(i, j')) = (j, c).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveRepair.lean#L23) · `OAI.Paper320.repaired_gate_location`

## `rowClause_repair_cases`

*Setting A.* Let i and j be elements of {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Suppose that *row condition*(T, label, F, q, x, i) = *false*. Suppose that *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) = *true*.

At least one of the following holds:
- i ∈ *target candidate set*(T, label, F, q, x) and j = i and F(*top element*(h), *child input*(x, j, c)) = *false* and F(*top element*(h), *flip*(*child input*(x, j, c), {a})) = *true*.
- i ∈ *gate candidate set*(T, label, F, q, x) and the *underlying digraph* of T has an *edge* from i to j and c = label(i, j) and F(*reversed index*(q), *child input*(x, j, c)) = *true* and F(*reversed index*(q), *flip*(*child input*(x, j, c), {a})) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveRepair.lean#L35) · `OAI.Paper320.rowClause_repair_cases`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *edge* | `Digraph.Adj` |
| *false* | `Bool.false` |
| *flip* | `OAI.Paper320.flip` |
| *gate candidate set* | `OAI.Paper320.gateCandidates` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *target candidate set* | `OAI.Paper320.targetCandidates` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
