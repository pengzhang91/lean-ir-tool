# The fixed-initial-height profiles and their exact four recurrences (TowerProfiles.lean)

Declarations: OAI/Combinatorics/Sensitivity/TowerProfiles.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k and r be natural numbers. Let I be a finite type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool. Let D ∈ ℕ. Let b be a Boolean.

## `towerSide_zero`

*Setting A.*

Then *one-sided sensitivity*(*tower family*(T, label, base, 0, (D − 0)₊), b) = *one-sided sensitivity*(base(D), b).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TowerProfiles.lean#L23) · `OAI.Paper320.towerSide_zero`

## `towerJoint_zero`

*Setting A.*

Then *one-sided joint sensitivity*(*tower family*(T, label, base, 0, (D − 0)₊), b) = *one-sided joint sensitivity*(base(D), b).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TowerProfiles.lean#L28) · `OAI.Paper320.towerJoint_zero`

## `tower_four_recurrences`

Let M and r be natural numbers. Let I be a finite type. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r). Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool. Let D and n be natural numbers. Let N = *tower family*(the *underlying tournament* of T, the *labeling map* of A, base, n + 1, (D − (n + 1))₊). Let Q = *tower family*(the *underlying tournament* of T, the *labeling map* of A, base, n, (D − n)₊). Let R = *one-sided sensitivity*(Q, *false*). Let U = *one-sided joint sensitivity*(Q, *true*). Let V = *one-sided sensitivity*(Q, *true*).

Suppose that n < D. Suppose that 0 < r. Suppose that base(D) is *nested*.

Then *one-sided sensitivity*(N, *true*) ≤ M<sup>2</sup> · R + r · V, *one-sided joint sensitivity*(N, *true*) ≤ M<sup>2</sup> · *one-sided joint sensitivity*(Q, *false*) + r · V, *one-sided sensitivity*(N, *false*) ≤ 16 · R + V + 3 · U and *one-sided joint sensitivity*(N, *false*) ≤ 16 · R + 3 · U.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TowerProfiles.lean#L33) · `OAI.Paper320.tower_four_recurrences`

## `towerBlocks_family_card`

Let k and r be natural numbers. Let I and K be types. Assume that K is *finite*. Let blocks be a function from K to finite sets of elements of I.

Suppose that 0 < r. Suppose that blocks(b) is *nonempty* for every element b of K. Suppose that (a ↦ the property b ↦ blocks(a) is *disjoint* from blocks(b)) *holds pairwise*.

Let n ∈ ℕ.

Then #*image*((t ∈ *tower block index*(k, K, n) ↦ *tower block*(r, blocks, n, t)), *full set*(*tower block index*(k, K, n))) = k<sup>n</sup> · (the number of elements of K).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/TowerProfiles.lean#L65) · `OAI.Paper320.towerBlocks_family_card`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *disjoint* | `Disjoint` |
| *false* | `Bool.false` |
| *finite* | `Fintype` |
| *full set* | `Finset.univ` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *holds pairwise* | `Pairwise` |
| *image* | `Finset.image` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *nonempty* | `Finset.Nonempty` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
