# Glossary · Hamming balls used by the initial nested predicates (HammingBase.lean)

Definitions of the labels in [the HammingBase readings](../HammingBase.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *distance to nearest center*

Let I and C be finite types. Assume that C is *nonempty*. Let centers be a function from C and I to Bool. Let x be a function from I to Bool.

By definition, *distance to nearest center*(centers, x) = *minimum over*(*full set*, (c ↦ *Hamming distance*(x, centers(c)))).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L133) · `OAI.Paper320.nearestDistance`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *Hamming ball indicator*

Let I and C be finite types. Let centers be a function from C and I to Bool. Let R ∈ ℕ. Let x be a function from I to Bool.

By definition, *Hamming ball indicator*(centers, R, x) = *true* exactly when (there is an element c of C such that *Hamming distance*(x, centers(c)) ≤ R).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L50) · `OAI.Paper320.ballPredicate`

## *local sensitivity*

Let I be a finite type. Let f be a function from (I → Bool) to Bool. Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## Labels

| Label | Lean constant |
|---|---|
| *Hamming ball indicator* | `OAI.Paper320.ballPredicate` |
| *Hamming distance* | `hammingDist` |
| *distance to nearest center* | `OAI.Paper320.nearestDistance` |
| *flip* | `OAI.Paper320.flip` |
| *full set* | `Finset.univ` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *minimum over* | `Finset.inf'` |
| *nonempty* | `Nonempty` |
| *true* | `Bool.true` |
