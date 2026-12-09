# Glossary · Exact counts of target-constant label constraints on sixteen vertices (LabelingEvents.lean)

Definitions of the labels in [the LabelingEvents readings](../LabelingEvents.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *internal edge set*

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let I be a finite set of elements of {0, …, k − 1}.

By definition, *internal edge set*(T, I) = {p ∈ *Cartesian product*(I, I) : the *underlying digraph* of T has an *edge* from (the first component of p) to (the second component of p)}.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/TournamentCounts.lean#L16) · `OAI.Paper320.Tournament.internalEdges`

## *labeling event*

Let k, r and n be natural numbers. Let T be an element of *tournament*(k). Let v be a function from {0, …, n − 1} to {0, …, k − 1}. Let m be a function from {0, …, n − 1} to {0, …, r − 1}.

By definition, *labeling event*(T, v, m) = ({A ∈ *full set* : for all elements of {0, …, n − 1} i and j, if the *underlying digraph* of T has an *edge* from v(i) to v(j), then A((v(i), v(j))) = m(j)} if v is injective, and *empty set* otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L15) · `OAI.Paper320.Tournament.labelingEvent`

## *tournament*

Let k ∈ ℕ. Let G be an element of *digraph*({0, …, k − 1}).

Suppose that for every i ∈ {0, …, k − 1}, G does not have an *edge* from i to i. Suppose that for all elements of {0, …, k − 1} i and j, if i ≠ j, then G has an *edge* from i to j if and only if (G does not have an *edge* from j to i).

Together, these make the element of *tournament*(k) whose *underlying digraph* is G.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *union of labeling events*

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let n and r be natural numbers.

By definition, *union of labeling events*(T, n, r) = *indexed union*(*full set*(the type ({0, …, n − 1} → {0, …, k − 1})), (v ↦ *indexed union*(*full set*(the type ({0, …, n − 1} → {0, …, r − 1})), (m ↦ *labeling event*(T, v, m))))).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/LabelingEvents.lean#L55) · `OAI.Paper320.Tournament.badLabelings`

## *mk*

*mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## Labels

| Label | Lean constant |
|---|---|
| *Cartesian product* | `SProd.sprod` |
| *digraph* | `Digraph` |
| *edge* | `Digraph.Adj` |
| *empty set* | `EmptyCollection.emptyCollection` |
| *full set* | `Finset.univ` |
| *indexed union* | `Finset.biUnion` |
| *internal edge set* | `OAI.Paper320.Tournament.internalEdges` |
| *labeling event* | `OAI.Paper320.Tournament.labelingEvent` |
| *mk* | `OAI.Paper320.Tournament.mk` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *union of labeling events* | `OAI.Paper320.Tournament.badLabelings` |
