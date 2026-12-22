# The Cartesian block construction works for arbitrary sensitive families (CompositionFamilies.lean)

Declarations: OAI/Combinatorics/Sensitivity/CompositionFamilies.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `compose_block_family`

Let I, J, K and L be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool.

Suppose that g((the constant function *false*)) = *false*.

Let C be a function from K to finite sets of elements of I. Let D be a function from L to finite sets of elements of J.

Suppose that C(k) is *nonempty* for every element k of K. Suppose that D(l) is *nonempty* for every element l of L. Suppose that (k ↦ the property k' ↦ C(k) is *disjoint* from C(k')) *holds pairwise*. Suppose that (l ↦ the property l' ↦ D(l) is *disjoint* from D(l')) *holds pairwise*. Suppose that f(*flip*((the constant function *false*), C(k))) ≠ f((the constant function *false*)) for every element k of K. Suppose that g(*flip*((the constant function *false*), D(l))) ≠ g((the constant function *false*)) for every element l of L.

All of the following hold:
- *Cartesian product*(C((the first component of p)), D((the second component of p))) is *nonempty* for every pair p in K × L.
- ((p₁, p₂) ↦ the property q ↦ *Cartesian product*(C(p₁), D(p₂)) is *disjoint* from *Cartesian product*(C((the first component of q)), D((the second component of q)))) *holds pairwise*.
- *block composition*(f, g, *flip*((the constant function *false*), *Cartesian product*(C((the first component of p)), D((the second component of p))))) ≠ *block composition*(f, g, (the constant function *false*)) for every pair p in K × L.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/CompositionFamilies.lean#L14) · `OAI.Paper320.compose_block_family`

## `compose_block_family_card`

Let I, J, K and L be types. Assume that I, J and K are *finite*. Assume that L is *finite*. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool.

Suppose that g((the constant function *false*)) = *false*.

Let C be a function from K to finite sets of elements of I. Let D be a function from L to finite sets of elements of J.

Suppose that C(k) is *nonempty* for every element k of K. Suppose that D(l) is *nonempty* for every element l of L. Suppose that (k ↦ the property k' ↦ C(k) is *disjoint* from C(k')) *holds pairwise*. Suppose that (l ↦ the property l' ↦ D(l) is *disjoint* from D(l')) *holds pairwise*. Suppose that f(*flip*((the constant function *false*), C(k))) ≠ f((the constant function *false*)) for every element k of K. Suppose that g(*flip*((the constant function *false*), D(l))) ≠ g((the constant function *false*)) for every element l of L.

Then (the number of elements of K) · (the number of elements of L) ≤ *local block sensitivity*(*block composition*(f, g), (the constant function *false*)).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/CompositionFamilies.lean#L40) · `OAI.Paper320.compose_block_family_card`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some labels read as a short sentence instead: “X is *disjoint* from Y” stands for *disjoint*(X, Y). Frames.tsv lists these sentences, and the glossary states each definition in the same form. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *Cartesian product* | `SProd.sprod` |
| *block composition* | `OAI.Paper320.compose` |
| *disjoint* | `Disjoint` |
| *false* | `Bool.false` |
| *finite* | `Fintype` |
| *flip* | `OAI.Paper320.flip` |
| *holds pairwise* | `Pairwise` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *nonempty* | `Finset.Nonempty` |
