# Glossary · Comparison sequences, a telescoping sum, and geometric estimates (ComparisonSequences.lean)

Definitions of the labels in [the ComparisonSequences readings](../ComparisonSequences.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *first comparison sequence*

Let ε and L be real numbers. Let n ∈ ℕ.

By definition, *first comparison sequence*(ε, L, n) = (the first component of *comparison pair*(ε, L, n)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L18) · `OAI.Paper320.comparisonU`

## *second comparison sequence*

Let ε and L be real numbers. Let n ∈ ℕ.

By definition, *second comparison sequence*(ε, L, n) = (the second component of *comparison pair*(ε, L, n)).

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L19) · `OAI.Paper320.comparisonV`

## *comparison pair*

Let ε and L be real numbers.

All of the following hold:
- *comparison pair*(ε, L, 0) = (L, 0).
- *comparison pair*(ε, L, n + 1) = ((1 + ε) · (the first component of *comparison pair*(ε, L, n)) + 3 · (the second component of *comparison pair*(ε, L, n)), ε · (the first component of *comparison pair*(ε, L, n)) + 3 · (the second component of *comparison pair*(ε, L, n))) for every n ∈ ℕ.

[Lean definition](../../../tcs/lean/OAI/Combinatorics/Sensitivity/ComparisonSequences.lean#L12) · `OAI.Paper320.comparisonPair`

## Labels

| Label | Lean constant |
|---|---|
| *comparison pair* | `OAI.Paper320.comparisonPair` |
| *first comparison sequence* | `OAI.Paper320.comparisonU` |
| *second comparison sequence* | `OAI.Paper320.comparisonV` |
