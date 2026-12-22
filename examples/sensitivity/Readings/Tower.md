# An indexed tower of the literal recursive construction and its common blocks (Tower.lean)

Declarations: OAI/Combinatorics/Sensitivity/Tower.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k and r be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool.

## `baseExtension_same`

Let I be a type. Let D ∈ ℕ. Let F be a function from {0, …, D − 1} and (I → Bool) to Bool.

Then *family placed at one height*(D, F, D) = F.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L50) · `OAI.Paper320.baseExtension_same`

## `tower_coordinates_card`

Let k and r be natural numbers. Let I be a finite type. Let n ∈ ℕ.

Then (the number of elements of *tower coordinates*(k, r, I, n)) = (k · r)<sup>n</sup> · (the number of elements of I).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L55) · `OAI.Paper320.tower_coordinates_card`

## `tower_block_index_card`

Let k ∈ ℕ. Let K be a finite type. Let n ∈ ℕ.

Then (the number of elements of *tower block index*(k, K, n)) = k<sup>n</sup> · (the number of elements of K).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L66) · `OAI.Paper320.tower_block_index_card`

## `towerBlocks_card`

Let k and r be natural numbers. Let I and K be types. Let blocks be a function from K to finite sets of elements of I. Let L ∈ ℕ.

Suppose that #blocks(b) = L for every element b of K.

Let n ∈ ℕ. Let b be an element of *tower block index*(k, K, n).

Then #*tower block*(r, blocks, n, b) = r<sup>n</sup> · L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L77) · `OAI.Paper320.towerBlocks_card`

## `towerBlocks_nonempty`

Let k and r be natural numbers. Let I and K be types. Let blocks be a function from K to finite sets of elements of I.

Suppose that 0 < r. Suppose that blocks(b) is *nonempty* for every element b of K.

Let n ∈ ℕ. Let b be an element of *tower block index*(k, K, n).

Then *tower block*(r, blocks, n, b) is *nonempty*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L89) · `OAI.Paper320.towerBlocks_nonempty`

## `towerBlocks_pairwise`

Let k and r be natural numbers. Let I and K be types. Let blocks be a function from K to finite sets of elements of I.

Suppose that (a ∈ K ↦ the property b ∈ K ↦ blocks(a) is *disjoint* from blocks(b)) *holds pairwise*.

Let n ∈ ℕ.

Then (a ∈ *tower block index*(k, K, n) ↦ the property b ∈ *tower block index*(k, K, n) ↦ *tower block*(r, blocks, n, a) is *disjoint* from *tower block*(r, blocks, n, b)) *holds pairwise*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L96) · `OAI.Paper320.towerBlocks_pairwise`

## `towerFamily_nested`

*Setting A.* Let n and h be natural numbers.

Suppose that base(h + n) is *nested*.

Then *tower family*(T, label, base, n, h) is *nested*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L103) · `OAI.Paper320.towerFamily_nested`

## `towerFamily_zero`

*Setting A.*

Suppose that 0 < r.

Let n and h be natural numbers.

Suppose that base(h + n, q, (the constant function *false*)) = *false* for every q ∈ {0, …, (h + n) − 1}.

Let q ∈ {0, …, h − 1}.

Then *tower family*(T, label, base, n, h, q, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L118) · `OAI.Paper320.towerFamily_zero`

## `towerFamily_blocks`

Let k and r be natural numbers. Let I and K be types. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool. Let blocks be a function from K to finite sets of elements of I.

Suppose that 0 < r.

Let n and h be natural numbers.

Suppose that base(h + n, q, (the constant function *false*)) = *false* for every q ∈ {0, …, (h + n) − 1}. Suppose that for every element b of K, base(h + n, q, *flip*((the constant function *false*), blocks(b))) = *true* for every q ∈ {0, …, (h + n) − 1}.

Let b be an element of *tower block index*(k, K, n). Let q ∈ {0, …, h − 1}.

Then *tower family*(T, label, base, n, h, q, *flip*((the constant function *false*), *tower block*(r, blocks, n, b))) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Tower.lean#L133) · `OAI.Paper320.towerFamily_blocks`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *disjoint* | `Disjoint` |
| *false* | `Bool.false` |
| *family placed at one height* | `OAI.Paper320.baseExtension` |
| *flip* | `OAI.Paper320.flip` |
| *holds pairwise* | `Pairwise` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *nonempty* | `Finset.Nonempty` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower coordinates* | `OAI.Paper320.TowerCoordinates` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
