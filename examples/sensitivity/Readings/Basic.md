# Finite Boolean flips and the exact maximum/witness interfaces for sensitivity (Basic.lean)

Declarations: OAI/Combinatorics/Sensitivity/Basic.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

## `flip_empty`

Let I be a type. Let x be a function from I to Bool.

Then *flip*(x, *empty set*) = x.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L14) · `OAI.Paper320.flip_empty`

## `flip_singleton_self`

Let I be a type. Let x be a function from I to Bool. Let i be an element of I.

Then *flip*(x, {i}, i) = ¬x(i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L18) · `OAI.Paper320.flip_singleton_self`

## `flip_singleton_other`

Let I be a type. Let x be a function from I to Bool. Let i and j be elements of I.

Suppose that j ≠ i.

Then *flip*(x, {i}, j) = x(j).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L22) · `OAI.Paper320.flip_singleton_other`

## `flip_flip`

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I.

Then *flip*(*flip*(x, B), B) = x.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L26) · `OAI.Paper320.flip_flip`

## `flip_insert`

Let I be a type. Let x be a function from I to Bool. Let i be an element of I. Let B be a finite set of elements of I.

Suppose that i ∉ B.

Then *flip*(x, *insertion*(i, B)) = *flip*(*flip*(x, B), {i}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L30) · `OAI.Paper320.flip_insert`

## `flip_prod_same`

Let I and J be types. Let x be a function from J × I to Bool. Let j be an element of J. Let i be an element of I.

Then (a ↦ *flip*(x, {(j, i)}, (j, a))) = *flip*((a ↦ x((j, a))), {i}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L38) · `OAI.Paper320.flip_prod_same`

## `flip_prod_other`

Let I and J be types. Let x be a function from J × I to Bool. Let j and k be elements of J. Let i be an element of I.

Suppose that k ≠ j.

Then (a ↦ *flip*(x, {(j, i)}, (k, a))) = (a ↦ x((k, a))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L43) · `OAI.Paper320.flip_prod_other`

## `flip_false`

Let I be a type. Let B be a finite set of elements of I. Let i be an element of I.

Then *flip*((the constant function *false*), B, i) = *true* exactly when i ∈ B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L48) · `OAI.Paper320.flip_false`

## `flip_differences`

Let I be a finite type. Let x be a function from I to Bool. Let y be a function from I to Bool.

Then *flip*(x, {i ∈ *full set* : x(i) ≠ y(i)}) = y.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L56) · `OAI.Paper320.flip_differences`

## `sensitivityAt_le_card`

*Setting A.* Let x be a function from I to Bool.

Then *local sensitivity*(f, x) ≤ (the number of elements of I).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L61) · `OAI.Paper320.sensitivityAt_le_card`

## `sensitivityAt_le_sensitivity`

*Setting A.* Let x be a function from I to Bool.

Then *local sensitivity*(f, x) ≤ *sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L65) · `OAI.Paper320.sensitivityAt_le_sensitivity`

## `sensitivity_le`

*Setting A.* Let n ∈ ℕ.

Suppose that *local sensitivity*(f, x) ≤ n for every function x from I to Bool.

Then *sensitivity*(f) ≤ n.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L69) · `OAI.Paper320.sensitivity_le`

## `sensitivityAt_eq_zero_iff`

*Setting A.* Let x be a function from I to Bool.

The following are equivalent:
- *local sensitivity*(f, x) = 0.
- Let i be an element of I. Then f(*flip*(x, {i})) = f(x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L73) · `OAI.Paper320.sensitivityAt_eq_zero_iff`

## `sensitivityAt_pos`

*Setting A.* Let x be a function from I to Bool. Let i be an element of I.

Suppose that f(*flip*(x, {i})) ≠ f(x).

Then 0 < *local sensitivity*(f, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L77) · `OAI.Paper320.sensitivityAt_pos`

## `exists_sensitivityAt_eq`

*Setting A.*

Then there is a function x from I to Bool such that *local sensitivity*(f, x) = *sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L81) · `OAI.Paper320.exists_sensitivityAt_eq`

## `blockSensitivityAt_le_blockSensitivity`

*Setting A.* Let x be a function from I to Bool.

Then *local block sensitivity*(f, x) ≤ *block sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L87) · `OAI.Paper320.blockSensitivityAt_le_blockSensitivity`

## `blockSensitivity_le`

*Setting A.* Let n ∈ ℕ.

Suppose that *local block sensitivity*(f, x) ≤ n for every function x from I to Bool.

Then *block sensitivity*(f) ≤ n.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L91) · `OAI.Paper320.blockSensitivity_le`

## `le_blockSensitivityAt`

*Setting A.* Let x be a function from I to Bool. Let blocks be a finite set of finite sets of elements of I.

Suppose that for every A ∈ blocks, for every B ∈ blocks, if A ≠ B, then A is *disjoint* from B. Suppose that for every B ∈ blocks, B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

Then #blocks ≤ *local block sensitivity*(f, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L95) · `OAI.Paper320.le_blockSensitivityAt`

## `blockSensitivityAt_le`

*Setting A.* Let x be a function from I to Bool. Let n ∈ ℕ.

Suppose that for every finite set blocks of finite sets of elements of I, if (for every A ∈ blocks, for every B ∈ blocks, if A ≠ B, then A is *disjoint* from B), then if (for every B ∈ blocks, B is *nonempty* and f(*flip*(x, B)) ≠ f(x)), then #blocks ≤ n.

Then *local block sensitivity*(f, x) ≤ n.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L109) · `OAI.Paper320.blockSensitivityAt_le`

## `exists_blockSensitivityAt_family`

*Setting A.* Let x be a function from I to Bool.

There is a finite set blocks of finite sets of elements of I with the following properties:
- #blocks = *local block sensitivity*(f, x).
- Let A ∈ blocks. Let B ∈ blocks. Suppose that A ≠ B. Then A is *disjoint* from B.
- Let B ∈ blocks. Then B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L120) · `OAI.Paper320.exists_blockSensitivityAt_family`

## `le_blockSensitivityAt_of_family`

Let I and K be finite types. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool. Let blocks be a function from K to finite sets of elements of I.

Suppose that blocks(k) is *nonempty* for every element k of K. Suppose that (k ↦ the property l ↦ blocks(k) is *disjoint* from blocks(l)) *holds pairwise*. Suppose that f(*flip*(x, blocks(k))) ≠ f(x) for every element k of K.

Then (the number of elements of K) ≤ *local block sensitivity*(f, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L137) · `OAI.Paper320.le_blockSensitivityAt_of_family`

## `eq_of_singleton_invariant`

*Setting A.*

Suppose that for every function x from I to Bool, f(*flip*(x, {i})) = f(x) for every element i of I.

Let x be a function from I to Bool. Let y be a function from I to Bool.

Then f(x) = f(y).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L160) · `OAI.Paper320.eq_of_singleton_invariant`

## `sensitivity_pos_of_nonconstant`

*Setting A.*

Suppose that there are a function x from I to Bool and a function y from I to Bool such that f(x) ≠ f(y).

Then 0 < *sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Basic.lean#L168) · `OAI.Paper320.sensitivity_pos_of_nonconstant`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *disjoint* | `Disjoint` |
| *empty set* | `EmptyCollection.emptyCollection` |
| *false* | `Bool.false` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *holds pairwise* | `Pairwise` |
| *insertion* | `Insert.insert` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nonempty* | `Finset.Nonempty` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
