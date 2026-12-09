# Glossary · The sharp unit-slack Feige inequality

Definitions of the labels in [the Feige readings](../Feige.md), read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by `Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its constructor and data fields point to; for another structure without data fields or another inductive type with one constructor, the type of its constructor (what makes an element); for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, its constructors' statements (that they are the only ways to make an element is what an inductive type is, as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. [Glossary log](RUN-LOG.md)

## *optimal unit-slack Feige lower bound*

Let n ∈ ℕ. Let c ∈ ℝ.

By definition, c is the *optimal unit-slack Feige lower bound* for n variables if and only if the following holds.

All of the following hold:
- c is a *unit-slack Feige lower bound* for n variables.
- Let d ∈ ℝ. Suppose that d is a *unit-slack Feige lower bound* for n variables. Then d ≤ c.

[Lean definition](../../local/Feige/Challenge.lean#L51) · `PalomarFeige.IsOptimalFixedDimensionalFeigeBound`

## *unit-slack Feige lower bound*

Let n ∈ ℕ. Let c ∈ ℝ.

By definition, c is a *unit-slack Feige lower bound* for n variables if and only if the following holds.

Let Ω be a type. Let m be a *σ-algebra* over Ω. Let ℙ be a *measure* over Ω.

Suppose that ℙ *is a probability measure*.

Let X be a function from {0, …, n − 1} and Ω to ℝ.

Suppose that X(i) is *measurable* for every i ∈ {0, …, n − 1}. Suppose that X(i) is *integrable* with respect to ℙ for every i ∈ {0, …, n − 1}. Suppose that the family X is *independent* under ℙ. Suppose that for every i ∈ {0, …, n − 1}, 0 ≤ X(i, ω) for every element ω of Ω. Suppose that *expectation*(ℙ, (ω ↦ X(i, ω))) ≤ 1 for every i ∈ {0, …, n − 1}.

Then c ≤ *probability*(ℙ, (the set of elements ω of Ω such that (the sum of X(i, ω) over all i ∈ {0, …, n − 1}) < *expectation*(ℙ, (ω' ↦ the sum of X(i, ω') over all i ∈ {0, …, n − 1})) + 1)).

[Lean definition](../../local/Feige/Challenge.lean#L34) · `PalomarFeige.FixedDimensionalFeigeLowerBound`

## Labels

| Label | Lean constant |
|---|---|
| *expectation* | `MeasureTheory.integral` |
| *independent* | `ProbabilityTheory.iIndepFun` |
| *integrable* | `MeasureTheory.Integrable` |
| *is a probability measure* | `MeasureTheory.IsProbabilityMeasure` |
| *measurable* | `Measurable` |
| *measure* | `MeasureTheory.Measure` |
| *optimal unit-slack Feige lower bound* | `PalomarFeige.IsOptimalFixedDimensionalFeigeBound` |
| *probability* | `MeasureTheory.Measure.real` |
| *unit-slack Feige lower bound* | `PalomarFeige.FixedDimensionalFeigeLowerBound` |
| *σ-algebra* | `MeasurableSpace` |
