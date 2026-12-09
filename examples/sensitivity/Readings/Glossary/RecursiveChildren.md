# Glossary · Each row clause uses exactly the stated number of distinct child blocks (RecursiveChildren.lean)

Definitions of the labels in [the RecursiveChildren readings](../RecursiveChildren.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *child block set*

Let k and r be natural numbers. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let i ∈ {0, …, k − 1}.

By definition, *child block set*(T, label, i) = *image*((c ↦ (i, c)), *full set*) ∪ *image*((j ↦ (j, label(i, j))), {x ∈ *full set* : the *underlying digraph* of T has an *edge* from i to x}).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveChildren.lean#L12) · `OAI.Paper320.rowChildren`

## *regular tournament*

Let M ∈ ℕ. Let T be an element of *tournament*(2 · M<sup>2</sup> + 1).

Suppose that (the number of x ∈ {0, …, (2 · M<sup>2</sup>)} such that the *underlying digraph* of T has an *edge* from i to x) = M<sup>2</sup> for every i ∈ {0, …, (2 · M<sup>2</sup>)}.

Together, these make the element of *regular tournament*(M) whose *underlying tournament* is T.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament`

## *tournament*

Let k ∈ ℕ. Let G be an element of *digraph*({0, …, k − 1}).

Suppose that for every i ∈ {0, …, k − 1}, G does not have an *edge* from i to i. Suppose that for all elements of {0, …, k − 1} i and j, if i ≠ j, then G has an *edge* from i to j if and only if (G does not have an *edge* from j to i).

Together, these make the element of *tournament*(k) whose *underlying digraph* is G.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *underlying tournament*

*underlying tournament* is a field of *regular tournament*: the entry of *regular tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament.toTournament` · field of `OAI.Paper320.RegularTournament`

## *regular tournament of*

*regular tournament of* is the constructor of *regular tournament*: the entry of *regular tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament.mk` · constructor of `OAI.Paper320.RegularTournament`

## *mk*

*mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## Labels

| Label | Lean constant |
|---|---|
| *child block set* | `OAI.Paper320.rowChildren` |
| *digraph* | `Digraph` |
| *edge* | `Digraph.Adj` |
| *full set* | `Finset.univ` |
| *image* | `Finset.image` |
| *mk* | `OAI.Paper320.Tournament.mk` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *regular tournament of* | `OAI.Paper320.RegularTournament.mk` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
