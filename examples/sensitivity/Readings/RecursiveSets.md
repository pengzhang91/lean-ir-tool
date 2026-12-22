# Finite sets of changing raw coordinates inside an individual child (RecursiveSets.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveSets.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `mem_childLift`

Let J and I be types. Let j be an element of J. Let A be a finite set of elements of I. Let p be a pair in J × I.

The following are equivalent:
- p ∈ *child copy*(j, A).
- (the first component of p) = j and (the second component of p) ∈ A.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L15) · `OAI.Paper320.mem_childLift`

## `childLift_card`

Let J and I be types. Let j be an element of J. Let A be a finite set of elements of I.

Then #*child copy*(j, A) = #A.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L28) · `OAI.Paper320.childLift_card`

## `childChanges_card`

Let k, r and h be natural numbers. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j ∈ {0, …, k − 1}. Let c ∈ {0, …, r − 1}.

Then #*child sensitive set*(F, q, x, j, c) = *local sensitivity*(F(q), *child input*(x, j, c)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L46) · `OAI.Paper320.childChanges_card`

## `childJointChanges_card`

Let k, r and h be natural numbers. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let q and q' be elements of {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j ∈ {0, …, k − 1}. Let c ∈ {0, …, r − 1}.

Then #*child jointly sensitive set*(F, q, q', x, j, c) = *joint sensitivity at*(F(q), F(q'), *child input*(x, j, c)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L52) · `OAI.Paper320.childJointChanges_card`

## `card_biUnion_le_mul`

Let J and I be types. Assume that equality on I is decidable. Let A be a finite set of elements of J. Let B be a function from J to finite sets of elements of I. Let n ∈ ℕ.

Suppose that #B(j) ≤ n for every j ∈ A.

Then #*indexed union*(A, B) ≤ #A · n.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L59) · `OAI.Paper320.card_biUnion_le_mul`

## `rowClause_joint_flip_change`

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q and q' be elements of {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i and j be elements of {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

Suppose that *row condition*(T, label, F, q, *flip*(x, {((j, c), a)}), i) ≠ *row condition*(T, label, F, q, x, i). Suppose that *row condition*(T, label, F, q', *flip*(x, {((j, c), a)}), i) ≠ *row condition*(T, label, F, q', x, i).

At least one of the following holds:
- j = i and F(*top element*(h), *flip*(*child input*(x, j, c), {a})) ≠ F(*top element*(h), *child input*(x, j, c)).
- the *underlying digraph* of T has an *edge* from i to j and c = label(i, j) and F(*reversed index*(q), *flip*(*child input*(x, j, c), {a})) ≠ F(*reversed index*(q), *child input*(x, j, c)) and F(*reversed index*(q'), *flip*(*child input*(x, j, c), {a})) ≠ F(*reversed index*(q'), *child input*(x, j, c)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveSets.lean#L66) · `OAI.Paper320.rowClause_joint_flip_change`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *child copy* | `OAI.Paper320.childLift` |
| *child input* | `OAI.Paper320.recursiveChild` |
| *child jointly sensitive set* | `OAI.Paper320.childJointChanges` |
| *child sensitive set* | `OAI.Paper320.childChanges` |
| *edge* | `Digraph.Adj` |
| *flip* | `OAI.Paper320.flip` |
| *indexed union* | `Finset.biUnion` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
