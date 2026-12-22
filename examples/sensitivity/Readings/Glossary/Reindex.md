# Glossary · Coordinate equivalences preserve the two literal Boolean complexity measures (Reindex.lean)

Definitions of the labels in [the Reindex readings](../Reindex.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## Throughout

Each setting below begins several definitions on this page. A definition that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full definition.

### Setting B

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

## *block sensitivity*

*Setting B.*

By definition, *block sensitivity*(f) = (the maximum of *local block sensitivity*(f, x) over all x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L35) · `OAI.Paper320.blockSensitivity`

## *coordinate renaming*

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let f be a function from (I → Bool) to Bool. Let x be a function from J to Bool.

By definition, *coordinate renaming*(e, f, x) = f((i ↦ x(e(i)))).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L14) · `OAI.Paper320.reindex`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *local block sensitivity*

*Setting B.* Let x be a function from I to Bool.

By definition, *local block sensitivity*(f, x) is the maximum of #blocks over all blocks with the following properties, or 0 if they hold for no blocks:
- Let A ∈ blocks. Let B ∈ blocks. Suppose that A ≠ B. Then A is *disjoint* from B.
- Let B ∈ blocks. Then B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L26) · `OAI.Paper320.blockSensitivityAt`

## *local sensitivity*

*Setting B.* Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## *sensitivity*

*Setting B.*

By definition, *sensitivity*(f) = (the maximum of *local sensitivity*(f, x) over all x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L22) · `OAI.Paper320.sensitivity`

## Labels

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *coordinate renaming* | `OAI.Paper320.reindex` |
| *disjoint* | `Disjoint` |
| *flip* | `OAI.Paper320.flip` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nonempty* | `Finset.Nonempty` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
