# Glossary · The fixed-initial-height profiles and their exact four recurrences (TowerProfiles.lean)

Definitions of the labels in [the TowerProfiles readings](../TowerProfiles.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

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

## *one-sided joint sensitivity*

Let h ∈ ℕ. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let b be a Boolean.

By definition, *one-sided joint sensitivity*(F, b) is the maximum of *joint sensitivity at*(F(q), F(q'), x) over all q, q' and x with the following properties, or 0 if there are none:
- q < q'.
- F(q, x) = b.
- F(q', x) = b.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L38) · `OAI.Paper320.jointSensitivity`

## *one-sided sensitivity*

Let h ∈ ℕ. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let b be a Boolean.

By definition, *one-sided sensitivity*(F, b) = (the maximum of *local sensitivity*(F(q), x) over all q and x such that F(q, x) = b, or 0 if there are none).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L32) · `OAI.Paper320.sideSensitivity`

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

## *tower family*

Let k and r be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let base be a function assigning to each h ∈ ℕ a function from {0, …, h − 1} and (I → Bool) to Bool. Let x ∈ ℕ.

All of the following hold:
- *tower family*(T, label, base, 0, x) = base(x).
- *tower family*(T, label, base, n + 1, x) = *recursive family*(T, label, *tower family*(T, label, base, n, x + 1)) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L34) · `OAI.Paper320.towerFamily`

## *underlying tournament*

*underlying tournament* is a field of *regular tournament*: the entry of *regular tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament.toTournament` · field of `OAI.Paper320.RegularTournament`

## *good labeling mk*

*good labeling mk* is the constructor of *good labeling*: the entry of *good labeling* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L23) · `OAI.Paper320.GoodLabeling.mk` · constructor of `OAI.Paper320.GoodLabeling`

## *regular tournament of*

*regular tournament of* is the constructor of *regular tournament*: the entry of *regular tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament.mk` · constructor of `OAI.Paper320.RegularTournament`

## *tournament mk*

*tournament mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *joint sensitivity at*

Let I be a finite type. Let f and g be functions from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *joint sensitivity at*(f, g, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x) and g(*flip*(x, {i})) ≠ g(x)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L26) · `OAI.Paper320.jointSensitivityAt`

## *recursive family*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

By definition, *recursive family*(T, label, F, q, x) = *true* exactly when (there is i ∈ {0, …, k − 1} such that *row condition*(T, label, F, q, x, i) = *true*).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L37) · `OAI.Paper320.recursiveFamily`

## *lifted block*

Let k and r be natural numbers. Let I be a type. Let i ∈ {0, …, k − 1}. Let B be a finite set of elements of I.

By definition, *lifted block*(r, i, B) = *image under embedding*(*embedding*(((p₁, p₂) ↦ ((i, p₁), p₂)), *row injectivity proof*(i)), *product set*(*full set*, B)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L12) · `OAI.Paper320.rowLift`

## *local sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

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
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *good labeling mk* | `OAI.Paper320.GoodLabeling.mk` |
| *image under embedding* | `Finset.map` |
| *inclusion* | `Fin.castSucc` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *lifted block* | `OAI.Paper320.rowLift` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *product set* | `Finset.product` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *regular tournament of* | `OAI.Paper320.RegularTournament.mk` |
| *reversal* | `Fin.rev` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *row injectivity proof* | `OAI.Paper320.rowLift._proof_1` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tournament mk* | `OAI.Paper320.Tournament.mk` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
