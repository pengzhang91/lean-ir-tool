# Glossary · The separated Hamming-ball predicates and their explicit sensitive blocks (InitialPredicates.lean)

Definitions of the labels in [the InitialPredicates readings](../InitialPredicates.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## Throughout

Each setting below begins several definitions on this page. A definition that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full definition.

### Setting A

Let h ∈ ℕ. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let b be a Boolean.

## *distance to nearest center*

Let I and C be finite types. Assume that C is *Nonempty*. Let centers be a function from C and I to Bool. Let x be a function from I to Bool.

By definition, *distance to nearest center*(centers, x) = *minimum over*(*full set*, (c ↦ *Hamming distance*(x, centers(c)))).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L133) · `OAI.Paper320.nearestDistance`

## *first-coordinate slice*

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}.

By definition, *first-coordinate slice*(L, j) = {p ∈ *full set* : (the first component of p) = j}.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L17) · `OAI.Paper320.baseBlock`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *initial family*

Let d and M be natural numbers. Let q ∈ {0, …, d}.

By definition, *initial family*(d, M, q) = *Hamming ball indicator*(*slice indicator*, (d − q)₊).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L72) · `OAI.Paper320.initialFamily`

## *nested*

Let h ∈ ℕ. Let I be a type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool.

By definition, F is *nested* if and only if the following holds.

Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q ≤ q'. Suppose that F(q', x) = *true*.

Then F(q, x) = *true*.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L12) · `OAI.Paper320.NestedFamily`

## *one-sided joint sensitivity*

*Setting A.*

By definition, *one-sided joint sensitivity*(F, b) is the maximum of *joint sensitivity at*(F(q), F(q'), x) over all q, q' and x with the following properties, or 0 if they hold for no triple (q, q', x):
- q < q'.
- F(q, x) = b.
- F(q', x) = b.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L38) · `OAI.Paper320.jointSensitivity`

## *one-sided sensitivity*

*Setting A.*

By definition, *one-sided sensitivity*(F, b) = (the maximum of *local sensitivity*(F(q), x) over all q and x such that F(q, x) = b, or 0 if there are none).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L32) · `OAI.Paper320.sideSensitivity`

## *slice indicator*

Let M and L be natural numbers. Let j ∈ {0, …, M − 1}. Let p be a pair in {0, …, M − 1} × {0, …, L − 1}.

By definition, *slice indicator*(j, p) = *true* exactly when (the first component of p) = j.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/InitialPredicates.lean#L14) · `OAI.Paper320.blockCenter`

## *Hamming ball indicator*

Let I and C be finite types. Let centers be a function from C and I to Bool. Let R ∈ ℕ. Let x be a function from I to Bool.

By definition, *Hamming ball indicator*(centers, R, x) = *true* exactly when (there is an element c of C such that *Hamming distance*(x, centers(c)) ≤ R).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L50) · `OAI.Paper320.ballPredicate`

## *joint sensitivity at*

Let I be a finite type. Let f and g be functions from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *joint sensitivity at*(f, g, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x) and g(*flip*(x, {i})) ≠ g(x)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L26) · `OAI.Paper320.jointSensitivityAt`

## *local sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## Labels

| Label | Lean constant |
|---|---|
| *Hamming ball indicator* | `OAI.Paper320.ballPredicate` |
| *Hamming distance* | `hammingDist` |
| *Nonempty* | `Nonempty` |
| *distance to nearest center* | `OAI.Paper320.nearestDistance` |
| *first-coordinate slice* | `OAI.Paper320.baseBlock` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *initial family* | `OAI.Paper320.initialFamily` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *minimum over* | `Finset.inf'` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *slice indicator* | `OAI.Paper320.blockCenter` |
| *true* | `Bool.true` |
