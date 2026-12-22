# The initial family, recursively constructed predicates, and final OR (Construction.lean)

Declarations: OAI/Combinatorics/Sensitivity/Construction.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let M, r and d be natural numbers. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r).

## `construction_base_nested`

Let d and M be natural numbers.

Then *base family*(d, M, d + 1) is *nested*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L25) · `OAI.Paper320.construction_base_nested`

## `construction_base_zero`

Let d and M be natural numbers. Let q ∈ {0, …, (1 + d) − 1}.

Then *base family*(d, M, 1 + d, q, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L29) · `OAI.Paper320.construction_base_zero`

## `construction_base_blocks`

Let d and M be natural numbers. Let b ∈ {0, …, M − 1}. Let I = {p ∈ *full set* : (the first component of p) = b}. Let q ∈ {0, …, (1 + d) − 1}.

Then *base family*(d, M, 1 + d, q, *flip*((the constant function *false*), I)) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L34) · `OAI.Paper320.construction_base_blocks`

## `terminalPredicate_zero`

*Setting A.*

Suppose that 0 < r.

Then *terminal predicate*(d, T, A, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L41) · `OAI.Paper320.terminalPredicate_zero`

## `terminalPredicate_blocks`

*Setting A.*

Suppose that 0 < r.

Let b be an element of *tower block index*(2 · M<sup>2</sup> + 1, {0, …, M − 1}, d).

Then *terminal predicate*(d, T, A, *flip*((the constant function *false*), *tower block*(r, (j ↦ {p ∈ *full set* : (the first component of p) = j}), d, b))) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L47) · `OAI.Paper320.terminalPredicate_blocks`

## `terminalPredicate_blockSensitivity`

*Setting A.*

Suppose that 0 < r.

Then M · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(*terminal predicate*(d, T, A), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L56) · `OAI.Paper320.terminalPredicate_blockSensitivity`

## `construction_profiles`

*Setting A.*

Suppose that 0 < M. Suppose that 0 < r. Suppose that in ℝ, (max(r, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

Let n ∈ ℕ with n ≤ d. Let K = *tower family*(the *underlying tournament* of T, the *labeling map* of A, *base family*(d, M), n, (d + 1 − n)₊).

Then *one-sided sensitivity*(K, *false*) ≤ 2 · (d + 2) · M<sup>n</sup> and *one-sided sensitivity*(K, *true*) ≤ 2 · (d + 2) · M<sup>n + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L67) · `OAI.Paper320.construction_profiles`

## `terminalPredicate_sensitivityAt`

*Setting A.* Let K = *terminal predicate*(d, T, A).

Suppose that 0 < M. Suppose that 0 < r. Suppose that in ℝ, (max(r, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

All of the following hold:
- Let x be a function from *construction coordinates*(d, M, r, d) to Bool. Suppose that K(x) = *false*. Then *local sensitivity*(K, x) ≤ 2 · (d + 2) · M<sup>d</sup>.
- Let x be a function from *construction coordinates*(d, M, r, d) to Bool. Suppose that K(x) = *true*. Then *local sensitivity*(K, x) ≤ 2 · (d + 2) · M<sup>d + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L89) · `OAI.Paper320.terminalPredicate_sensitivityAt`

## `finalBoolean_zero`

*Setting A.*

Suppose that 0 < r.

Then *final function*(d, T, A, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L107) · `OAI.Paper320.finalBoolean_zero`

## `finalBoolean_sensitivity`

*Setting A.*

Suppose that 0 < M. Suppose that 0 < r. Suppose that in ℝ, (max(r, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

Then *sensitivity*(*final function*(d, T, A)) ≤ 2 · (d + 2) · M<sup>d + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L112) · `OAI.Paper320.finalBoolean_sensitivity`

## `finalBoolean_blockSensitivity`

*Setting A.*

Suppose that 0 < r.

Then M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(*final function*(d, T, A), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L121) · `OAI.Paper320.finalBoolean_blockSensitivity`

## `final_coordinates_card`

Let d, M and r be natural numbers.

Then (the number of elements of ({0, …, M − 1} × *construction coordinates*(d, M, r, d))) = (d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · r)<sup>d</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L136) · `OAI.Paper320.final_coordinates_card`

## `finalWitness_zero`

*Setting A.*

Suppose that 0 < r.

Then *renumbered final function*(d, T, A, (the constant function *false*)) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L146) · `OAI.Paper320.finalWitness_zero`

## `finalWitness_sensitivity`

*Setting A.*

Suppose that 0 < M. Suppose that 0 < r. Suppose that in ℝ, (max(r, 16) / M) · 3<sup>d + 1</sup> ≤ 2.

Then *sensitivity*(*renumbered final function*(d, T, A)) ≤ 2 · (d + 2) · M<sup>d + 1</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L150) · `OAI.Paper320.finalWitness_sensitivity`

## `finalWitness_blockSensitivity`

*Setting A.*

Suppose that 0 < r.

Then M<sup>2</sup> · (2 · M<sup>2</sup> + 1)<sup>d</sup> ≤ *local block sensitivity*(*renumbered final function*(d, T, A), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L157) · `OAI.Paper320.finalWitness_blockSensitivity`

## `constructionDimension_pos`

Let d, M and r be natural numbers.

Suppose that 0 < M. Suppose that 0 < r.

Then 0 < (d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · r)<sup>d</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Construction.lean#L163) · `OAI.Paper320.constructionDimension_pos`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *base family* | `OAI.Paper320.constructionBase` |
| *construction coordinates* | `OAI.Paper320.ConstructionCoordinates` |
| *false* | `Bool.false` |
| *final function* | `OAI.Paper320.finalBoolean` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *renumbered final function* | `OAI.Paper320.finalWitness` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
| *terminal predicate* | `OAI.Paper320.terminalPredicate` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
