# Glossary · A fixed seed with a strict quadratic gap gives a fixed power separation (PowerAmplification.lean)

Definitions of the labels in [the PowerAmplification readings](../PowerAmplification.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## Throughout

Each setting below begins several definitions on this page. A definition that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full definition.

### Setting A

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

## *block sensitivity*

*Setting A.*

By definition, *block sensitivity*(f) = (the maximum of *local block sensitivity*(f, x) over all x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L35) · `OAI.Paper320.blockSensitivity`

## *local block sensitivity*

*Setting A.* Let x be a function from I to Bool.

By definition, *local block sensitivity*(f, x) is the maximum of #blocks over all blocks with the following properties, or 0 if they hold for no blocks:
- Let A ∈ blocks. Let B ∈ blocks. Suppose that A ≠ B. Then A is *disjoint* from B.
- Let B ∈ blocks. Then B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L26) · `OAI.Paper320.blockSensitivityAt`

## *renumbered iterated composition*

*Setting A.* Let m ∈ ℕ.

By definition, *renumbered iterated composition*(f, m) = *coordinate renaming*(*chosen numbering*(*count of iterated coordinates*(I, m)), *iterated composition*(f, m)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L91) · `OAI.Paper320.iterateFin`

## *sensitivity*

*Setting A.*

By definition, *sensitivity*(f) = (the maximum of *local sensitivity*(f, x) over all x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L22) · `OAI.Paper320.sensitivity`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *iterated composition*

Let I be a type. Let f be a function from (I → Bool) to Bool.

All of the following hold:
- *iterated composition*(f, 0) = (x ↦ x(())).
- *iterated composition*(f, m + 1) = *block composition*(f, *iterated composition*(f, m)) for every m ∈ ℕ.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L24) · `OAI.Paper320.iterateCompose`

## *count of iterated coordinates*

Let I be a finite type. Let m ∈ ℕ.

Then (the number of elements of *iterated coordinate type*(I, m)) = (the number of elements of I)<sup>m</sup>.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L42) · `OAI.Paper320.iterateCoord_card`

## *coordinate renaming*

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let f be a function from (I → Bool) to Bool. Let x be a function from J to Bool.

By definition, *coordinate renaming*(e, f, x) = f((i ↦ x(e(i)))).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L14) · `OAI.Paper320.reindex`

## *local sensitivity*

*Setting A.* Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## *iterated coordinate type*

Let I be a type.

All of the following hold:
- *iterated coordinate type*(I, 0) = *one-point type*.
- *iterated coordinate type*(I, m + 1) = (the type (I × *iterated coordinate type*(I, m))) for every m ∈ ℕ.

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Iterates.lean#L13) · `OAI.Paper320.IterateCoord`

## *block composition*

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let x be a function from I × J to Bool.

By definition, *block composition*(f, g, x) = f((i ↦ g((j ↦ x((i, j)))))).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L14) · `OAI.Paper320.compose`

## Labels

| Label | Lean constant |
|---|---|
| *block composition* | `OAI.Paper320.compose` |
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *chosen numbering* | `Fintype.equivFinOfCardEq` |
| *coordinate renaming* | `OAI.Paper320.reindex` |
| *count of iterated coordinates* | `OAI.Paper320.iterateCoord_card` |
| *disjoint* | `Disjoint` |
| *flip* | `OAI.Paper320.flip` |
| *iterated composition* | `OAI.Paper320.iterateCompose` |
| *iterated coordinate type* | `OAI.Paper320.IterateCoord` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nonempty* | `Finset.Nonempty` |
| *one-point type* | `Unit` |
| *renumbered iterated composition* | `OAI.Paper320.iterateFin` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
