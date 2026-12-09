# Glossary · An indexed tower of the literal recursive construction and its common blocks (Tower.lean)

Definitions of the labels in [the Tower readings](../Tower.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *family placed at one height*

Let I be a type. Let D ∈ ℕ. Let F be a function from {0, …, D − 1} and (I → Bool) to Bool. Let h ∈ ℕ. Let q ∈ {0, …, h − 1}. Let x be a function from I to Bool.

By definition, *family placed at one height*(D, F, h, q, x) = (F(*same index*(q), x) if h = D, and *false* otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L45) · `OAI.Paper320.baseExtension`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *nested*

Let h ∈ ℕ. Let I be a type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool.

By definition, F is *nested* if and only if the following holds.

Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q ≤ q'. Suppose that F(q', x) = *true*.

Then F(q, x) = *true*.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L12) · `OAI.Paper320.NestedFamily`

## *tournament*

Let k ∈ ℕ. Let G be an element of *digraph*({0, …, k − 1}).

Suppose that for every i ∈ {0, …, k − 1}, G does not have an *edge* from i to i. Suppose that for all elements of {0, …, k − 1} i and j, if i ≠ j, then G has an *edge* from i to j if and only if (G does not have an *edge* from j to i).

Together, these make the element of *tournament*(k) whose *underlying digraph* is G.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament`

## *tower block*

Let k and r be natural numbers. Let I and K be types. Let blocks be a function from K to finite sets of elements of I.

All of the following hold:
- *tower block*(r, blocks, 0, b) = blocks(b) for every element b of *tower block index*(k, K, 0).
- Let n ∈ ℕ. Let b be an element of *tower block index*(k, K, n + 1). Then *tower block*(r, blocks, n + 1, b) = *lifted block*(r, (the first component of b), *tower block*(r, blocks, n, (the second component of b))).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L40) · `OAI.Paper320.towerBlocks`

## *tower block index*

Let k ∈ ℕ. Let K be a type.

All of the following hold:
- *tower block index*(k, K, 0) = K.
- *tower block index*(k, K, n + 1) = (the type ({0, …, k − 1} × *tower block index*(k, K, n))) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L23) · `OAI.Paper320.TowerBlockIndex`

## *tower coordinates*

Let k and r be natural numbers. Let I be a type.

All of the following hold:
- *tower coordinates*(k, r, I, 0) = I.
- *tower coordinates*(k, r, I, n + 1) = (the type (({0, …, k − 1} × {0, …, r − 1}) × *tower coordinates*(k, r, I, n))) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L12) · `OAI.Paper320.TowerCoordinates`

## *tower family*

Let k and r be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool. Let x ∈ ℕ.

All of the following hold:
- *tower family*(T, label, base, 0, x) = base(x).
- *tower family*(T, label, base, n + 1, x) = *recursive family*(T, label, *tower family*(T, label, base, n, x + 1)) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L34) · `OAI.Paper320.towerFamily`

## *mk*

*mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *recursive family*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

By definition, *recursive family*(T, label, F, q, x) = *true* exactly when (there is i ∈ {0, …, k − 1} such that *row condition*(T, label, F, q, x, i) = *true*).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L37) · `OAI.Paper320.recursiveFamily`

## *lifted block*

Let k and r be natural numbers. Let I be a type. Let i ∈ {0, …, k − 1}. Let B be a finite set of elements of I.

By definition, *lifted block*(r, i, B) = *image under embedding*(*embedding*(((p₁, p₂) ↦ ((i, p₁), p₂)), *row injectivity proof*(i)), *product set*(*full set*, B)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L12) · `OAI.Paper320.rowLift`

## *row condition*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let i ∈ {0, …, k − 1}.

By definition, *row condition*(T, label, F, q, x, i) = *true* exactly when ((F(*top element*(h), *child input*(x, i, c)) = *true* for every c ∈ {0, …, r − 1}) and for every j ∈ {0, …, k − 1}, if the *underlying digraph* of T has an *edge* from i to j, then F(*reversed index*(q), *child input*(x, j, label(i, j))) = *false*).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L30) · `OAI.Paper320.rowClause`

## *reversed index*

Let h ∈ ℕ. Let q ∈ {0, …, h − 1}.

By definition, *reversed index*(q) = the *inclusion* of (the *reversal* of q).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L17) · `OAI.Paper320.gateIndex`

## *child input*

Let k and r be natural numbers. Let I be a type. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool. Let j ∈ {0, …, k − 1}. Let c ∈ {0, …, r − 1}. Let a be an element of I.

By definition, *child input*(x, j, c, a) = x(((j, c), a)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L13) · `OAI.Paper320.recursiveChild`

## Labels

| Label | Lean constant |
|---|---|
| *child input* | `OAI.Paper320.recursiveChild` |
| *digraph* | `Digraph` |
| *edge* | `Digraph.Adj` |
| *embedding* | `Function.Embedding.mk` |
| *false* | `Bool.false` |
| *family placed at one height* | `OAI.Paper320.baseExtension` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *image under embedding* | `Finset.map` |
| *inclusion* | `Fin.castSucc` |
| *lifted block* | `OAI.Paper320.rowLift` |
| *mk* | `OAI.Paper320.Tournament.mk` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *product set* | `Finset.product` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *reversal* | `Fin.rev` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *row injectivity proof* | `OAI.Paper320.rowLift._proof_1` |
| *same index* | `Fin.cast` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower coordinates* | `OAI.Paper320.TowerCoordinates` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
