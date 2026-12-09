# Glossary · Fixed initial-input lists of clauses with exactly one failed condition (RecursiveFailures.lean)

Definitions of the labels in [the RecursiveFailures readings](../RecursiveFailures.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *child input*

Let k and r be natural numbers. Let I be a type. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j ∈ {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

By definition, *child input*(x, j, c, a) = x(((j, c), a)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L13) · `OAI.Paper320.recursiveChild`

## *chosen failed gate*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

By definition, *chosen failed gate*(T, label, F, q, x, i) = (*choose* if *failed gate set*(T, label, F, q, x, i) is *nonempty*, and i otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L39) · `OAI.Paper320.gateWitness`

## *chosen failed target*

Let k, r and h be natural numbers. Let I be a type. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that 0 < r, and call this assumption hr.

Let i ∈ {0, …, k − 1}.

By definition, *chosen failed target*(F, x, i) = (*choose* if *failed target set*(F, x, i) is *nonempty*, and ⟨0⟩ otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L34) · `OAI.Paper320.targetWitness`

## *failed gate set*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

By definition, *failed gate set*(T, label, F, q, x, i) = {j ∈ *full set* : the *underlying digraph* of T has an *edge* from i to j and F(*reversed index*(q), *child input*(x, j, label(i, j))) = *true*}.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L18) · `OAI.Paper320.gateFailures`

## *failed target set*

Let k, r and h be natural numbers. Let I be a type. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

By definition, *failed target set*(F, x, i) = {c ∈ *full set* : F(*top element*(h), *child input*(x, i, c)) = *false*}.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L13) · `OAI.Paper320.targetFailures`

## *gate candidate set*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

By definition, *gate candidate set*(T, label, F, q, x) = {i ∈ *full set* : *failed target set*(F, x, i) = *empty set* and #*failed gate set*(T, label, F, q, x, i) = 1}.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L29) · `OAI.Paper320.gateCandidates`

## *good labeling*

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let r ∈ ℕ. Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}.

Suppose that for every finite set I of elements of {0, …, k − 1}, if #I = 16, then for every function m from {0, …, k − 1} to {0, …, r − 1}, there is i ∈ I such that there is j ∈ I such that the *underlying digraph* of T has an *edge* from i to j and label(i, j) ≠ m(j).

Together, these make the element of *good labeling*(T, r) whose *labeling map* is label.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L23) · `OAI.Paper320.GoodLabeling`

## *labeling map*

*labeling map* is a field of *good labeling*: the entry of *good labeling* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L24) · `OAI.Paper320.GoodLabeling.label` · field of `OAI.Paper320.GoodLabeling`

## *nested*

Let h ∈ ℕ. Let I be a type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool.

By definition, F is *nested* if and only if the following holds.

Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q ≤ q'. Suppose that F(q', x) = *true*.

Then F(q, x) = *true*.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L12) · `OAI.Paper320.NestedFamily`

## *reversed index*

Let h ∈ ℕ. Let q ∈ {0, …, h − 1}.

By definition, *reversed index*(q) = the *inclusion* of (the *reversal* of q).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L17) · `OAI.Paper320.gateIndex`

## *target candidate set*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

By definition, *target candidate set*(T, label, F, q, x) = {i ∈ *full set* : #*failed target set*(F, x, i) = 1 and *failed gate set*(T, label, F, q, x, i) = *empty set*}.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveFailures.lean#L24) · `OAI.Paper320.targetCandidates`

## *tournament*

Let k ∈ ℕ. Let G be an element of *digraph*({0, …, k − 1}).

Suppose that for every i ∈ {0, …, k − 1}, G does not have an *edge* from i to i. Suppose that for all elements of {0, …, k − 1} i and j, if i ≠ j, then G has an *edge* from i to j if and only if (G does not have an *edge* from j to i).

Together, these make the element of *tournament*(k) whose *underlying digraph* is G.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *good labeling mk*

*good labeling mk* is the constructor of *good labeling*: the entry of *good labeling* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L23) · `OAI.Paper320.GoodLabeling.mk` · constructor of `OAI.Paper320.GoodLabeling`

## *tournament mk*

*tournament mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## Labels

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *choose* | `Exists.choose` |
| *chosen failed gate* | `OAI.Paper320.gateWitness` |
| *chosen failed target* | `OAI.Paper320.targetWitness` |
| *digraph* | `Digraph` |
| *edge* | `Digraph.Adj` |
| *empty set* | `EmptyCollection.emptyCollection` |
| *failed gate set* | `OAI.Paper320.gateFailures` |
| *failed target set* | `OAI.Paper320.targetFailures` |
| *false* | `Bool.false` |
| *full set* | `Finset.univ` |
| *gate candidate set* | `OAI.Paper320.gateCandidates` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *good labeling mk* | `OAI.Paper320.GoodLabeling.mk` |
| *inclusion* | `Fin.castSucc` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *nonempty* | `Finset.Nonempty` |
| *reversal* | `Fin.rev` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *target candidate set* | `OAI.Paper320.targetCandidates` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tournament mk* | `OAI.Paper320.Tournament.mk` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
