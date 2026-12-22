# The separated Hamming-ball predicates and their explicit sensitive blocks (InitialPredicates.lean)

Declarations: OAI/Combinatorics/Sensitivity/InitialPredicates.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `mem_baseBlock`

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}. Let p be a pair in {0, …, M − 1} × {0, …, L − 1}.

Then p ∈ *first-coordinate slice*(L, j) if and only if (the first component of p) = j.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L20) · `OAI.Paper320.mem_baseBlock`

## `baseBlock_card`

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}.

Then #*first-coordinate slice*(L, j) = L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L24) · `OAI.Paper320.baseBlock_card`

## `baseBlock_nonempty`

Let M and L be natural numbers.

Suppose that 0 < L.

Let j ∈ {0, …, M − 1}.

Then *first-coordinate slice*(L, j) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L35) · `OAI.Paper320.baseBlock_nonempty`

## `baseBlock_disjoint`

Let M and L be natural numbers.

Then (i ∈ {0, …, M − 1} ↦ the property j ∈ {0, …, M − 1} ↦ *first-coordinate slice*(L, i) is *disjoint* from *first-coordinate slice*(L, j)) *holds pairwise*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L40) · `OAI.Paper320.baseBlock_disjoint`

## `flip_zero_baseBlock`

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}.

Then *flip*((the constant function *false*), *first-coordinate slice*(L, j)) = *slice indicator*(j).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L48) · `OAI.Paper320.flip_zero_baseBlock`

## `hammingDist_zero_blockCenter`

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}.

Then *Hamming distance*((the constant function *false*), (p ∈ ({0, …, M − 1} × {0, …, L − 1}) ↦ *slice indicator*(j, p))) = L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L53) · `OAI.Paper320.hammingDist_zero_blockCenter`

## `hammingDist_blockCenter`

Let M and L be natural numbers. Let i and j be elements of {0, …, M − 1}.

Suppose that i ≠ j.

Then *Hamming distance*((p ∈ ({0, …, M − 1} × {0, …, L − 1}) ↦ *slice indicator*(i, p)), (p ∈ ({0, …, M − 1} × {0, …, L − 1}) ↦ *slice indicator*(j, p))) = 2 · L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L61) · `OAI.Paper320.hammingDist_blockCenter`

## `initialFamily_nested`

Let d and M be natural numbers.

Then *initial family*(d, M) is *nested*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L75) · `OAI.Paper320.initialFamily_nested`

## `initialFamily_zero`

Let d and M be natural numbers. Let q ∈ {0, …, d}.

Then *initial family*(d, M, q, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L80) · `OAI.Paper320.initialFamily_zero`

## `initialFamily_baseBlock`

Let d and M be natural numbers. Let q ∈ {0, …, d}. Let j ∈ {0, …, M − 1}.

Then *initial family*(d, M, q, *flip*((the constant function *false*), *first-coordinate slice*(d + 2, j))) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L89) · `OAI.Paper320.initialFamily_baseBlock`

## `initialFamily_side_zero`

Let d and M be natural numbers.

Then *one-sided sensitivity*(*initial family*(d, M), *false*) ≤ d + 2.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L95) · `OAI.Paper320.initialFamily_side_zero`

## `initialFamily_side_one`

Let d and M be natural numbers.

Then *one-sided sensitivity*(*initial family*(d, M), *true*) ≤ (d + 2) · M.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L107) · `OAI.Paper320.initialFamily_side_one`

## `initialFamily_joint`

Let d and M be natural numbers. Let b be a Boolean.

Then *one-sided joint sensitivity*(*initial family*(d, M), b) = 0.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L113) · `OAI.Paper320.initialFamily_joint`

## `nearestDistance_blockCenter_zero`

Let M and L be natural numbers. Assume that M is a *nonzero number*.

Then *distance to nearest center*((j ∈ {0, …, M − 1} ↦ (p ∈ ({0, …, M − 1} × {0, …, L − 1}) ↦ *slice indicator*(j, p))), (the constant function *false*)) = L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L138) · `OAI.Paper320.nearestDistance_blockCenter_zero`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *Hamming distance* | `hammingDist` |
| *disjoint* | `Disjoint` |
| *distance to nearest center* | `OAI.Paper320.nearestDistance` |
| *false* | `Bool.false` |
| *first-coordinate slice* | `OAI.Paper320.baseBlock` |
| *flip* | `OAI.Paper320.flip` |
| *holds pairwise* | `Pairwise` |
| *initial family* | `OAI.Paper320.initialFamily` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *nonempty* | `Finset.Nonempty` |
| *nonzero number* | `NeZero` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *slice indicator* | `OAI.Paper320.blockCenter` |
| *true* | `Bool.true` |
