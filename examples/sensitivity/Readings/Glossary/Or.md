# Glossary · Balancing the zero and one sensitivities by an OR of disjoint copies (Or.lean)

Definitions of the labels in [the Or readings](../Or.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## Throughout

Each setting below begins several definitions on this page. A definition that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full definition.

### Setting A

Let I be a finite type. Let f be a function from (I → Bool) to Bool.

## *disjunction*

Let K be a finite type. Let x be a function from K to Bool.

By definition, *disjunction*(x) = *true* exactly when (there is an element k of K such that x(k) = *true*).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Or.lean#L14) · `OAI.Paper320.orBits`

## *flip*

Let I be a type. Let x be a function from I to Bool. Let B be a finite set of elements of I. Let i be an element of I.

By definition, *flip*(x, B, i) = (¬x(i) if i ∈ B, and x(i) otherwise).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L13) · `OAI.Paper320.flip`

## *local block sensitivity*

*Setting A.* Let x be a function from I to Bool.

By definition, *local block sensitivity*(f, x) is the maximum of #blocks over all blocks with the following properties, or 0 if they hold for no blocks:
- Let A ∈ blocks. Let B ∈ blocks. Suppose that A ≠ B. Then A is *disjoint* from B.
- Let B ∈ blocks. Then B is *nonempty* and f(*flip*(x, B)) ≠ f(x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L26) · `OAI.Paper320.blockSensitivityAt`

## *local sensitivity*

*Setting A.* Let x be a function from I to Bool.

By definition, *local sensitivity*(f, x) = (the number of elements i of I such that f(*flip*(x, {i})) ≠ f(x)).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L17) · `OAI.Paper320.sensitivityAt`

## *sensitivity*

*Setting A.*

By definition, *sensitivity*(f) = (the maximum of *local sensitivity*(f, x) over all x).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Model.lean#L22) · `OAI.Paper320.sensitivity`

## *block composition*

Let I and J be types. Let f be a function from (I → Bool) to Bool. Let g be a function from (J → Bool) to Bool. Let x be a function from I × J to Bool.

By definition, *block composition*(f, g, x) = f((i ↦ g((j ↦ x((i, j)))))).

[Lean definition](../../../lean/OAI/Combinatorics/Sensitivity/Composition.lean#L14) · `OAI.Paper320.compose`

## Labels without a checked definition

- *disjunction of disjoint copies* `OAI.Paper320.orCopies`: no checked reading yet (Lean: elaboration error: typeclass instance problem is stuck)

## Labels

| Label | Lean constant |
|---|---|
| *block composition* | `OAI.Paper320.compose` |
| *disjoint* | `Disjoint` |
| *disjunction* | `OAI.Paper320.orBits` |
| *flip* | `OAI.Paper320.flip` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nonempty* | `Finset.Nonempty` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
| *true* | `Bool.true` |
