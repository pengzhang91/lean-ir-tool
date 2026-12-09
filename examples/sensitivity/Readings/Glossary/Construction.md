# Glossary · The initial family, recursively constructed predicates, and final OR (Construction.lean)

Definitions of the labels in [the Construction readings](../Construction.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *base family*

Let d and M be natural numbers.

By definition, *base family*(d, M) = *family placed at one height*(d + 1, *initial family*(d, M)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L16) · `OAI.Paper320.constructionBase`

## *construction coordinates*

Let d, M, r and n be natural numbers.

By definition, elements of *construction coordinates*(d, M, r, n) are elements of *tower coordinates*(2 · M<sup>2</sup> + 1, r, the type ({0, …, M − 1} × {0, …, (d + 1)}), n).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L18) · `OAI.Paper320.ConstructionCoordinates`

## *final function*

Let M, r and d be natural numbers. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r).

By definition, *final function*(d, T, A) = *disjunction of disjoint copies*(*terminal predicate*(d, T, A)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L103) · `OAI.Paper320.finalBoolean`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *good labeling*

Let k ∈ ℕ. Let T be an element of *tournament*(k). Let r ∈ ℕ. Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}.

Suppose that for every finite set I of elements of {0, …, k − 1}, if #I = 16, then for every function m from {0, …, k − 1} to {0, …, r − 1}, there is i ∈ I such that there is j ∈ I such that the *underlying digraph* of T has an *edge* from i to j and label(i, j) ≠ m(j).

Together, these make the element of *good labeling*(T, r) whose *labeling map* is label.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L23) · `OAI.Paper320.GoodLabeling`

## *labeling map*

*labeling map* is a field of *good labeling*: the entry of *good labeling* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L24) · `OAI.Paper320.GoodLabeling.label` · field of `OAI.Paper320.GoodLabeling`

## *local block sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *local block sensitivity*(f, x) is the maximum of #blocks over all blocks with the following properties, or 0 if there are none:
- Let A ∈ blocks. Let B ∈ blocks. Suppose that A ≠ B. Then A is *disjoint* from B.
- Let B ∈ blocks. Then B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L26) · `OAI.Paper320.blockSensitivityAt`

## *local sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## *nested*

Let h ∈ ℕ. Let I be a type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool.

By definition, F is *nested* if and only if the following holds.

Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q ≤ q'. Suppose that F(q', x) = *true*.

Then F(q, x) = *true*.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L12) · `OAI.Paper320.NestedFamily`

## *one-sided sensitivity*

Let h ∈ ℕ. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let b be a Boolean.

By definition, *one-sided sensitivity*(F, b) = (the maximum of *local sensitivity*(F(q), x) over all q and x such that F(q, x) = b, or 0 if there are none).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L32) · `OAI.Paper320.sideSensitivity`

## *regular tournament*

Let M ∈ ℕ. Let T be an element of *tournament*(2 · M<sup>2</sup> + 1).

Suppose that (the number of x ∈ {0, …, (2 · M<sup>2</sup>)} such that the *underlying digraph* of T has an *edge* from i to x) = M<sup>2</sup> for every i ∈ {0, …, (2 · M<sup>2</sup>)}.

Together, these make the element of *regular tournament*(M) whose *underlying tournament* is T.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L20) · `OAI.Paper320.RegularTournament`

## *renumbered final function*

Let M, r and d be natural numbers. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r).

By definition, *renumbered final function*(d, T, A) = *coordinate renaming*(*chosen numbering*(*count formula for final coordinates*(d, M, r)), *final function*(d, T, A)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L142) · `OAI.Paper320.finalWitness`

## *sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

By definition, *sensitivity*(f) = (the maximum of *local sensitivity*(f, x) over all x).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L22) · `OAI.Paper320.sensitivity`

## *terminal predicate*

Let M, r and d be natural numbers. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r).

By definition, *terminal predicate*(d, T, A) = *tower family*(the *underlying tournament* of T, the *labeling map* of A, *base family*(d, M), d, 1, 0).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L21) · `OAI.Paper320.terminalPredicate`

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

## *tournament*

Let k ∈ ℕ. Let G be an element of *digraph*({0, …, k − 1}).

Suppose that for every i ∈ {0, …, k − 1}, G does not have an *edge* from i to i. Suppose that for all elements of {0, …, k − 1} i and j, if i ≠ j, then G has an *edge* from i to j if and only if (G does not have an *edge* from j to i).

Together, these make the element of *tournament*(k) whose *underlying digraph* is G.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament`

## *underlying digraph*

*underlying digraph* is a field of *tournament*: the entry of *tournament* states its value on each element.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.toDigraph` · field of `OAI.Paper320.Tournament`

## *tower coordinates*

Let k and r be natural numbers. Let I be a type.

All of the following hold:
- *tower coordinates*(k, r, I, 0) = I.
- *tower coordinates*(k, r, I, n + 1) = (the type (({0, …, k − 1} × {0, …, r − 1}) × *tower coordinates*(k, r, I, n))) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L12) · `OAI.Paper320.TowerCoordinates`

## *family placed at one height*

Let I be a type. Let D ∈ ℕ. Let F be a function from {0, …, D − 1} and (I → Bool) to Bool. Let h ∈ ℕ. Let q ∈ {0, …, h − 1}. Let x be a function from I to Bool.

By definition, *family placed at one height*(D, F, h, q, x) = (F(*same index*(q), x) if h = D, and *false* otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tower.lean#L45) · `OAI.Paper320.baseExtension`

## *count formula for final coordinates*

Let d, M and r be natural numbers.

Then (the number of elements of ({0, …, M − 1} × *construction coordinates*(d, M, r, d))) = *construction dimension*(d, M, r).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L136) · `OAI.Paper320.final_coordinates_card`

## *initial family*

Let d and M be natural numbers. Let q ∈ {0, …, d}.

By definition, *initial family*(d, M, q) = *Hamming ball indicator*(*slice indicator*, (d − q)₊).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L72) · `OAI.Paper320.initialFamily`

## *recursive family*

Let k, r and h be natural numbers. Let I be a type. Let T be an element of *tournament*(k). Let label be a function from {0, …, k − 1} and {0, …, k − 1} to {0, …, r − 1}. Let F be a function from {0, …, h} and (I → Bool) to Bool. Let q ∈ {0, …, h − 1}. Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

By definition, *recursive family*(T, label, F, q, x) = *true* exactly when (there is i ∈ {0, …, k − 1} such that *row condition*(T, label, F, q, x, i) = *true*).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveDefinitions.lean#L37) · `OAI.Paper320.recursiveFamily`

## *coordinate renaming*

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let f be a function from (I → Bool) to Bool. Let x be a function from J to Bool.

By definition, *coordinate renaming*(e, f, x) = f((i ↦ x(e(i)))).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L14) · `OAI.Paper320.reindex`

## *lifted block*

Let k and r be natural numbers. Let I be a type. Let i ∈ {0, …, k − 1}. Let B be a finite set of elements of I.

By definition, *lifted block*(r, i, B) = *image under embedding*(*embedding*(((p₁, p₂) ↦ ((i, p₁), p₂)), *row injectivity proof*(i)), *product set*(*full set*, B)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveBlocks.lean#L12) · `OAI.Paper320.rowLift`

## *tournament mk*

*tournament mk* is the constructor of *tournament*: the entry of *tournament* states what it takes and what it makes.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Tournament.lean#L16) · `OAI.Paper320.Tournament.mk` · constructor of `OAI.Paper320.Tournament`

## *Hamming ball indicator*

Let I and C be finite types. Let centers be a function from C and I to Bool. Let R ∈ ℕ. Let x be a function from I to Bool.

By definition, *Hamming ball indicator*(centers, R, x) = *true* exactly when (there is an element c of C such that *Hamming distance*(x, centers(c)) ≤ R).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L50) · `OAI.Paper320.ballPredicate`

## *slice indicator*

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}. Let p be a pair in {0, …, M − 1} × {0, …, L − 1}.

By definition, *slice indicator*(j, p) = *true* exactly when (the first component of p) = j.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L14) · `OAI.Paper320.blockCenter`

## *block composition*

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let x be a function from I × J to Bool.

By definition, *block composition*(f, g, x) = f((i ↦ g((j ↦ x((i, j)))))).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Composition.lean#L14) · `OAI.Paper320.compose`

## *construction dimension*

Let d, M and r be natural numbers.

By definition, *construction dimension*(d, M, r) = (d + 2) · M<sup>2</sup> · ((2 · M<sup>2</sup> + 1) · r)<sup>d</sup>.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Construction.lean#L133) · `OAI.Paper320.constructionDimension`

## *disjunction*

Let K be a finite type. Let x be a function from K to Bool.

By definition, *disjunction*(x) = *true* exactly when (there is an element k of K such that x(k) = *true*).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Or.lean#L14) · `OAI.Paper320.orBits`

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

## Labels without a checked definition

- *disjunction of disjoint copies* `OAI.Paper320.orCopies`: no checked reading yet (Lean: elaboration error: typeclass instance problem is stuck)

## Labels

| Label | Lean constant |
|---|---|
| *Hamming ball indicator* | `OAI.Paper320.ballPredicate` |
| *Hamming distance* | `hammingDist` |
| *base family* | `OAI.Paper320.constructionBase` |
| *block composition* | `OAI.Paper320.compose` |
| *child input* | `OAI.Paper320.recursiveChild` |
| *chosen numbering* | `Fintype.equivFinOfCardEq` |
| *construction coordinates* | `OAI.Paper320.ConstructionCoordinates` |
| *construction dimension* | `OAI.Paper320.constructionDimension` |
| *coordinate renaming* | `OAI.Paper320.reindex` |
| *count formula for final coordinates* | `OAI.Paper320.final_coordinates_card` |
| *digraph* | `Digraph` |
| *disjoint* | `Disjoint` |
| *disjunction* | `OAI.Paper320.orBits` |
| *disjunction of disjoint copies* | `OAI.Paper320.orCopies` |
| *edge* | `Digraph.Adj` |
| *embedding* | `Function.Embedding.mk` |
| *false* | `Bool.false` |
| *family placed at one height* | `OAI.Paper320.baseExtension` |
| *final function* | `OAI.Paper320.finalBoolean` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *good labeling mk* | `OAI.Paper320.GoodLabeling.mk` |
| *image under embedding* | `Finset.map` |
| *inclusion* | `Fin.castSucc` |
| *initial family* | `OAI.Paper320.initialFamily` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *lifted block* | `OAI.Paper320.rowLift` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *nonempty* | `Finset.Nonempty` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *product set* | `Finset.product` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *regular tournament of* | `OAI.Paper320.RegularTournament.mk` |
| *renumbered final function* | `OAI.Paper320.finalWitness` |
| *reversal* | `Fin.rev` |
| *reversed index* | `OAI.Paper320.gateIndex` |
| *row condition* | `OAI.Paper320.rowClause` |
| *row injectivity proof* | `OAI.Paper320.rowLift._proof_1` |
| *same index* | `Fin.cast` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
| *slice indicator* | `OAI.Paper320.blockCenter` |
| *terminal predicate* | `OAI.Paper320.terminalPredicate` |
| *top element* | `Fin.last` |
| *tournament* | `OAI.Paper320.Tournament` |
| *tournament mk* | `OAI.Paper320.Tournament.mk` |
| *tower block* | `OAI.Paper320.towerBlocks` |
| *tower block index* | `OAI.Paper320.TowerBlockIndex` |
| *tower coordinates* | `OAI.Paper320.TowerCoordinates` |
| *tower family* | `OAI.Paper320.towerFamily` |
| *true* | `Bool.true` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
