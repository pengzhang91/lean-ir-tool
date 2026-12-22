# Disjoint zero-input blocks lift to every column of a chosen row (RecursiveBlocks.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k and r be natural numbers. Let I be a type. Let i ∈ {0, …, k − 1}. Let B be a finite set of elements of I.

## `mem_rowLift`

*Setting A.* Let p be a pair in ({0, …, k − 1} × {0, …, r − 1}) × I.

The following are equivalent:
- p ∈ *lifted block*(r, i, B).
- (the first component of (the first component of p)) = i and (the second component of p) ∈ B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L19) · `OAI.Paper320.mem_rowLift`

## `rowLift_card`

*Setting A.*

Then #*lifted block*(r, i, B) = r · #B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L32) · `OAI.Paper320.rowLift_card`

## `rowLift_nonempty`

*Setting A.*

Suppose that 0 < r. Suppose that B is *nonempty*.

Then *lifted block*(r, i, B) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L36) · `OAI.Paper320.rowLift_nonempty`

## `rowLift_disjoint_of_ne`

Let k and r be natural numbers. Let I be a type. Let i and j be elements of {0, …, k − 1}. Let B and C be finite sets of elements of I.

Suppose that i ≠ j.

Then *lifted block*(r, i, B) is *disjoint* from *lifted block*(r, j, C).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L41) · `OAI.Paper320.rowLift_disjoint_of_ne`

## `rowLift_disjoint`

Let k and r be natural numbers. Let I be a type. Let i and j be elements of {0, …, k − 1}. Let B and C be finite sets of elements of I.

Suppose that B is *disjoint* from C.

Then *lifted block*(r, i, B) is *disjoint* from *lifted block*(r, j, C).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L47) · `OAI.Paper320.rowLift_disjoint`

## `rowLift_family_disjoint`

Let k and r be natural numbers. Let I and K be types. Let blocks be a function from K to finite sets of elements of I.

Suppose that (a ∈ K ↦ the property b ∈ K ↦ blocks(a) is *disjoint* from blocks(b)) *holds pairwise*.

Then (a ∈ ({0, …, k − 1} × K) ↦ the property b ∈ ({0, …, k − 1} × K) ↦ *lifted block*(r, (the first component of a), blocks((the second component of a))) is *disjoint* from *lifted block*(r, (the first component of b), blocks((the second component of b)))) *holds pairwise*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L54) · `OAI.Paper320.rowLift_family_disjoint`

## `recursiveChild_rowLift_same`

*Setting A.* Let c ∈ {0, …, r − 1}.

Then (a ↦ *flip*((the constant function *false*), *lifted block*(r, i, B), ((i, c), a))) = *flip*((the constant function *false*), B).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L66) · `OAI.Paper320.recursiveChild_rowLift_same`

## `recursiveChild_rowLift_other`

Let k and r be natural numbers. Let I be a type. Let i and j be elements of {0, …, k − 1}. Let B be a finite set of elements of I. Let c ∈ {0, …, r − 1}.

Suppose that j ≠ i.

Then (a ↦ *flip*((the constant function *false*), *lifted block*(r, i, B), ((j, c), a))) = (the constant function *false*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L73) · `OAI.Paper320.recursiveChild_rowLift_other`

## `recursiveFamily_rowLift`

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool.

Suppose that F(q, (the constant function *false*)) = *false* for every q ∈ {0, …, h}.

Let B be a finite set of elements of I.

Suppose that F(q, *flip*((the constant function *false*), B)) = *true* for every q ∈ {0, …, h}.

Let i ∈ {0, …, k − 1}. Let q ∈ {0, …, h − 1}.

Then *recursive family*(T, label, F, q, *flip*((the constant function *false*), *lifted block*(r, i, B))) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L80) · `OAI.Paper320.recursiveFamily_rowLift`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *disjoint* | `Disjoint` |
| *false* | `Bool.false` |
| *flip* | `OAI.Paper320.flip` |
| *holds pairwise* | `Pairwise` |
| *lifted block* | `OAI.Paper320.rowLift` |
| *nonempty* | `Finset.Nonempty` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
