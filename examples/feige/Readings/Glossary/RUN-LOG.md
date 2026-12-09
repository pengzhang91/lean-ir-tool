# Glossary check log

Written by `glossary.py` from the saved glossary pages; do not edit.

- Feige: 2/2 labels of Feige have a checked definition; 0 without; 100/100 random trees recovered

## Feige

SHA-256 of the checked page: `32e11f9f1497e241c54f96b1a93cdbfaddb45b6f464d1fcd67caf3146d9832b2`

### *optimal unit-slack Feige lower bound* · `PalomarFeige.IsOptimalFixedDimensionalFeigeBound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( n : ℕ ) , ∀ ( c : ℝ ) , ( ( PalomarFeige.IsOptimalFixedDimensionalFeigeBound n c ) ) ↔ ( ( ( PalomarFeige.FixedDimensionalFeigeLowerBound n c ) ) ∧ ( ∀ ( d : ℝ ) , ∀ ( _ : ( PalomarFeige.FixedDimensionalFeigeLowerBound n d ) ) , ( d ≤ c ) ) )
```

### *unit-slack Feige lower bound* · `PalomarFeige.FixedDimensionalFeigeLowerBound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( n : ℕ ) , ∀ ( c : ℝ ) , ( ( PalomarFeige.FixedDimensionalFeigeLowerBound n c ) ) ↔ ( ∀ ( Ω : Type _ ) , ∀ ( m : ( MeasurableSpace Ω ) ) , ∀ ( «ℙ» : ( MeasureTheory.Measure Ω ) ) , ∀ ( _ : ( MeasureTheory.IsProbabilityMeasure «ℙ» ) ) , ∀ ( X : ( ( Fin n ) → Ω → ℝ ) ) , ∀ ( _ : ( ∀ i : ( Fin n ) , ( Measurable ( X i ) ) ) ) , ∀ ( _ : ( ∀ i : ( Fin n ) , ( MeasureTheory.Integrable ( X i ) «ℙ» ) ) ) , ∀ ( _ : ( ProbabilityTheory.iIndepFun X «ℙ» ) ) , ∀ ( _ : ( ∀ i : ( Fin n ) , ( ∀ ω : Ω , ( 0 ≤ ( X i ω ) ) ) ) ) , ∀ ( _ : ( ∀ i : ( Fin n ) , ( ( MeasureTheory.integral «ℙ» ( fun ω => ( X i ω ) ) ) ≤ 1 ) ) ) , ( c ≤ ( MeasureTheory.Measure.real «ℙ» { ω : Ω | ( ( ∑ ( i : ( Fin n ) ) , ( X i ω ) ) < ( ( MeasureTheory.integral «ℙ» ( fun ω' => ( ∑ ( i : ( Fin n ) ) , ( X i ω' ) ) ) ) + 1 ) ) } ) ) )
```
