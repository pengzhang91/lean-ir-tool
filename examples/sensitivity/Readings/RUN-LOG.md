# Check log

Written by `reader.py` from the saved pages; do not edit.

- Basic: 23/23 readings checked; 24934/24934 random trees recovered
- ScalarBounds: 2/2 readings checked; 200/200 random trees recovered
- ComparisonSequences: 13/13 readings checked; 1294/1294 random trees recovered
- Composition: 6/6 readings checked; 598/598 random trees recovered
- CompositionFamilies: 2/2 readings checked; 199/199 random trees recovered
- HammingBase: 13/13 readings checked; 1295/1295 random trees recovered
- RecursiveProfiles: 8/8 readings checked; 796/796 random trees recovered
- InitialPredicates: 14/14 readings checked; 1397/1397 random trees recovered
- Tournament: 5/5 readings checked; 500/500 random trees recovered
- RecursiveDefinitions: 10/10 readings checked; 998/998 random trees recovered
- RecursiveBlocks: 9/9 readings checked; 900/900 random trees recovered
- RecursiveFlips: 5/5 readings checked; 499/499 random trees recovered
- RecursiveSets: 6/6 readings checked; 598/598 random trees recovered
- RecursiveOne: 4/4 readings checked; 400/400 random trees recovered
- TournamentCounts: 3/3 readings checked; 300/300 random trees recovered
- RecursiveFailures: 7/7 readings checked; 698/698 random trees recovered
- RecursiveRepair: 3/3 readings checked; 299/299 random trees recovered
- RecursiveCandidates: 6/6 readings checked; 600/600 random trees recovered
- RecursiveZero: 2/2 readings checked; 200/200 random trees recovered
- RecursiveJointZero: 2/2 readings checked; 200/200 random trees recovered
- Recursive: 1/1 readings checked; 100/100 random trees recovered
- Tower: 9/9 readings checked; 899/899 random trees recovered
- RecursiveChildren: 3/3 readings checked; 300/300 random trees recovered
- TowerProfiles: 4/4 readings checked; 400/400 random trees recovered
- ProfileArithmetic: 6/6 readings checked; 600/600 random trees recovered
- QuantitativeProfiles: 1/1 readings checked; 100/100 random trees recovered
- Or: 8/8 readings checked; 798/798 random trees recovered
- Reindex: 8/8 readings checked; 797/797 random trees recovered
- Construction: 16/16 readings checked; 1599/1599 random trees recovered
- LabelingConstraints: 2/2 readings checked; 199/199 random trees recovered
- FixedCoordinates: 1/1 readings checked; 100/100 random trees recovered
- LabelingEvents: 6/6 readings checked; 598/598 random trees recovered
- LabelingBounds: 2/2 readings checked; 199/199 random trees recovered
- LabelingEstimate: 6/6 readings checked; 599/599 random trees recovered
- TournamentCyclic: 1/1 readings checked; 100/100 random trees recovered
- Labeling: 4/4 readings checked; 400/400 random trees recovered
- ParameterBounds: 6/6 readings checked; 596/596 random trees recovered
- Iterates: 10/10 readings checked; 998/998 random trees recovered
- ConstructedSeed: 2/2 readings checked; 199/199 random trees recovered
- DividedProfiles: 1/1 readings checked; 100/100 random trees recovered
- FiniteDepthError: 3/3 readings checked; 299/299 random trees recovered
- HammingSource: 2/2 readings checked; 200/200 random trees recovered
- UniformCoordinates: 1/1 readings checked; 100/100 random trees recovered
- LabelingProbability: 4/4 readings checked; 399/399 random trees recovered
- PowerAmplification: 3/3 readings checked; 298/298 random trees recovered
- SeparationArithmetic: 9/9 readings checked; 900/900 random trees recovered
- SeedAmplification: 1/1 readings checked; 100/100 random trees recovered
- Separation: 3/3 readings checked; 4/4 negative controls rejected by the kernel; 300/300 random trees recovered
- OrSource: 2/2 readings checked; 199/199 random trees recovered

Lean environment (Lean's version, the packages and every compiled file): `483c75167f3786d8916071325b99317e6b3ebd7f339e5bd7e95819333878c48a`

## Basic

SHA-256 of the checked page: `fd61bd25b660c18a921bd60b52f3028cef45bce1656f6063c422cb78192e0690`
SHA-256 of the Lean files that declare its statements: `0727af6429d595fcdf5852e1c13897c299a2182c7c0d4102802ab8af3f24c6c1`

### `flip_empty` · `OAI.Paper320.flip_empty`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.flip x EmptyCollection.emptyCollection ) = x )
```

### `flip_singleton_self` · `OAI.Paper320.flip_singleton_self`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x ( { i } ) i ) = ( Bool.not ( x i ) ) )
```

### `flip_singleton_other` · `OAI.Paper320.flip_singleton_other`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i j : I ) , ∀ ( _ : ( j ≠ i ) ) , ( ( OAI.Paper320.flip x ( { i } ) j ) = ( x j ) )
```

### `flip_flip` · `OAI.Paper320.flip_flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ( ( OAI.Paper320.flip ( OAI.Paper320.flip x B ) B ) = x )
```

### `flip_insert` · `OAI.Paper320.flip_insert`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( B : ( Finset I ) ) , ∀ ( _ : ( i ∉ B ) ) , ( ( OAI.Paper320.flip x ( Insert.insert i B ) ) = ( OAI.Paper320.flip ( OAI.Paper320.flip x B ) ( { i } ) ) )
```

### `flip_prod_same` · `OAI.Paper320.flip_prod_same`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( x : ( ( J × I ) → Bool ) ) , ∀ ( j : J ) , ∀ ( i : I ) , ( ( fun a => ( OAI.Paper320.flip x ( { ( j , i ) } ) ( j , a ) ) ) = ( OAI.Paper320.flip ( fun a => ( x ( j , a ) ) ) ( { i } ) ) )
```

### `flip_prod_other` · `OAI.Paper320.flip_prod_other`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( x : ( ( J × I ) → Bool ) ) , ∀ ( j k : J ) , ∀ ( i : I ) , ∀ ( _ : ( k ≠ j ) ) , ( ( fun a => ( OAI.Paper320.flip x ( { ( j , i ) } ) ( k , a ) ) ) = ( fun a => ( x ( k , a ) ) ) )
```

### `flip_false` · `OAI.Paper320.flip_false`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip ( fun _ => Bool.false ) B i ) = ( if ir_h : ( i ∈ B ) then Bool.true else Bool.false ) )
```

### `flip_differences` · `OAI.Paper320.flip_differences`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( x : ( I → Bool ) ) , ∀ ( y : ( I → Bool ) ) , ( ( OAI.Paper320.flip x ( Finset.filter ( fun i => ( ( x i ) ≠ ( y i ) ) ) Finset.univ ) ) = y )
```

### `sensitivityAt_le_card` · `OAI.Paper320.sensitivityAt_le_card`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) ≤ ( Fintype.card I ) )
```

### `sensitivityAt_le_sensitivity` · `OAI.Paper320.sensitivityAt_le_sensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) ≤ ( OAI.Paper320.sensitivity f ) )
```

### `sensitivity_le` · `OAI.Paper320.sensitivity_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( ∀ x : ( I → Bool ) , ( ( OAI.Paper320.sensitivityAt f x ) ≤ n ) ) ) , ( ( OAI.Paper320.sensitivity f ) ≤ n )
```

### `sensitivityAt_eq_zero_iff` · `OAI.Paper320.sensitivityAt_eq_zero_iff`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( ( OAI.Paper320.sensitivityAt f x ) = 0 ) ) ↔ ( ∀ ( i : I ) , ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) = ( f x ) ) )
```

### `sensitivityAt_pos` · `OAI.Paper320.sensitivityAt_pos`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( _ : ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) , ( 0 < ( OAI.Paper320.sensitivityAt f x ) )
```

### `exists_sensitivityAt_eq` · `OAI.Paper320.exists_sensitivityAt_eq`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ∃ x : ( I → Bool ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( OAI.Paper320.sensitivity f ) ) )
```

### `blockSensitivityAt_le_blockSensitivity` · `OAI.Paper320.blockSensitivityAt_le_blockSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) ≤ ( OAI.Paper320.blockSensitivity f ) )
```

### `blockSensitivity_le` · `OAI.Paper320.blockSensitivity_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( ∀ x : ( I → Bool ) , ( ( OAI.Paper320.blockSensitivityAt f x ) ≤ n ) ) ) , ( ( OAI.Paper320.blockSensitivity f ) ≤ n )
```

### `le_blockSensitivityAt` · `OAI.Paper320.le_blockSensitivityAt`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( blocks : ( Finset ( Finset I ) ) ) , ∀ ( _ : ( ∀ A ∈ blocks , ( ∀ B ∈ blocks , ( ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ) ) ) , ∀ ( _ : ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) , ( ( Finset.card blocks ) ≤ ( OAI.Paper320.blockSensitivityAt f x ) )
```

### `blockSensitivityAt_le` · `OAI.Paper320.blockSensitivityAt_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( ∀ blocks : ( Finset ( Finset I ) ) , ( ∀ ( _ : ( ∀ A ∈ blocks , ( ∀ B ∈ blocks , ( ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ) ) ) , ( ∀ ( _ : ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) , ( ( Finset.card blocks ) ≤ n ) ) ) ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) ≤ n )
```

### `exists_blockSensitivityAt_family` · `OAI.Paper320.exists_blockSensitivityAt_family`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ∃ blocks : ( Finset ( Finset I ) ) , ( ( ( Finset.card blocks ) = ( OAI.Paper320.blockSensitivityAt f x ) ) ) ∧ ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) )
```

### `le_blockSensitivityAt_of_family` · `OAI.Paper320.le_blockSensitivityAt_of_family`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( K : Type _ ) [ Fintype I ] [ Fintype K ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( ∀ k : K , ( Finset.Nonempty ( blocks k ) ) ) ) , ∀ ( _ : ( Pairwise ( fun k => ( fun l => ( Disjoint ( blocks k ) ( blocks l ) ) ) ) ) ) , ∀ ( _ : ( ∀ k : K , ( ( f ( OAI.Paper320.flip x ( blocks k ) ) ) ≠ ( f x ) ) ) ) , ( ( Fintype.card K ) ≤ ( OAI.Paper320.blockSensitivityAt f x ) )
```

### `eq_of_singleton_invariant` · `OAI.Paper320.eq_of_singleton_invariant`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ∀ x : ( I → Bool ) , ( ∀ i : I , ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) = ( f x ) ) ) ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( y : ( I → Bool ) ) , ( ( f x ) = ( f y ) )
```

### `sensitivity_pos_of_nonconstant` · `OAI.Paper320.sensitivity_pos_of_nonconstant`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ∃ x : ( I → Bool ) , ∃ y : ( I → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) , ( 0 < ( OAI.Paper320.sensitivity f ) )
```

Grammar regression for Basic: 24934/24934 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## ScalarBounds

SHA-256 of the checked page: `0d83843926797824d83284e22f7eb28a8720f2e26e2dd447589199ab43defa48`
SHA-256 of the Lean files that declare its statements: `c039f429360894d5ed02b6ad7132f12009e75a36467426133ab566d800da783f`

### `geometric_error_le` · `OAI.Paper320.geometric_error_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( ( ( ( 3 / 2 ) * ε ) * L ) * ( ( 3 ^ n ) - 1 ) ) ≤ L )
```

### `coupled_profiles_bound` · `OAI.Paper320.coupled_profiles_bound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( u v : ( ℕ → ℝ ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ∀ ( _ : ( ( u 0 ) ≤ L ) ) , ∀ ( _ : ( ( v 0 ) ≤ 0 ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( u ( n + 1 ) ) ≤ ( ( ( 1 + ε ) * ( u n ) ) + ( 3 * ( v n ) ) ) ) ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( v ( n + 1 ) ) ≤ ( ( ε * ( u n ) ) + ( 3 * ( v n ) ) ) ) ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ( ( ( u n ) ≤ ( 2 * L ) ) ∧ ( ( v n ) ≤ ( ( ε * L ) * ( ( 3 ^ n ) - 1 ) ) ) )
```

Grammar regression for ScalarBounds: 200/200 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## ComparisonSequences

SHA-256 of the checked page: `2d8bf9131cd82d8328c549b793fb17bb361ef6efbd691ee6b43ad4e0ffbd48a8`
SHA-256 of the Lean files that declare its statements: `98e1eb97c4e922e744c0c5c22dbca6338dbb3a81603b6e6aa94a39cef543a328`

### `comparisonU_zero` · `OAI.Paper320.comparisonU_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ( ( OAI.Paper320.comparisonU ε L 0 ) = L )
```

### `comparisonV_zero` · `OAI.Paper320.comparisonV_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ( ( OAI.Paper320.comparisonV ε L 0 ) = 0 )
```

### `comparisonU_succ` · `OAI.Paper320.comparisonU_succ`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonU ε L ( n + 1 ) ) = ( ( ( 1 + ε ) * ( OAI.Paper320.comparisonU ε L n ) ) + ( 3 * ( OAI.Paper320.comparisonV ε L n ) ) ) )
```

### `comparisonV_succ` · `OAI.Paper320.comparisonV_succ`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonV ε L ( n + 1 ) ) = ( ( ε * ( OAI.Paper320.comparisonU ε L n ) ) + ( 3 * ( OAI.Paper320.comparisonV ε L n ) ) ) )
```

### `comparison_nonneg` · `OAI.Paper320.comparison_nonneg`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( n : ℕ ) , ( ( 0 ≤ ( OAI.Paper320.comparisonU ε L n ) ) ∧ ( 0 ≤ ( OAI.Paper320.comparisonV ε L n ) ) )
```

### `profiles_le_comparison` · `OAI.Paper320.profiles_le_comparison`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( u v : ( ℕ → ℝ ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( ( u 0 ) ≤ L ) ) , ∀ ( _ : ( ( v 0 ) ≤ 0 ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( u ( n + 1 ) ) ≤ ( ( ( 1 + ε ) * ( u n ) ) + ( 3 * ( v n ) ) ) ) ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( v ( n + 1 ) ) ≤ ( ( ε * ( u n ) ) + ( 3 * ( v n ) ) ) ) ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ( ( ( u n ) ≤ ( OAI.Paper320.comparisonU ε L n ) ) ∧ ( ( v n ) ≤ ( OAI.Paper320.comparisonV ε L n ) ) )
```

### `comparison_bounds` · `OAI.Paper320.comparison_bounds`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ( ( ( OAI.Paper320.comparisonU ε L n ) ≤ ( 2 * L ) ) ∧ ( ( OAI.Paper320.comparisonV ε L n ) ≤ ( ( ε * L ) * ( ( 3 ^ n ) - 1 ) ) ) )
```

### `comparisonU_sum` · `OAI.Paper320.comparisonU_sum`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonU ε L n ) = ( L + ( ∑ j ∈ ( Finset.range n ) , ( ( ε * ( OAI.Paper320.comparisonU ε L j ) ) + ( 3 * ( OAI.Paper320.comparisonV ε L j ) ) ) ) ) )
```

### `geometric_sum_sub_one` · `OAI.Paper320.geometric_sum_sub_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( n : ℕ ) , ( ( ( ∑ j ∈ ( Finset.range n ) , ( ( 3 ^ j ) - 1 ) ) : ℝ ) = ( ( ( ( ( 3 ^ n ) - 1 ) / 2 ) - n ) : ℝ ) )
```

### `comparisonU_sum_bound` · `OAI.Paper320.comparisonU_sum_bound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( OAI.Paper320.comparisonU ε L n ) ≤ ( ( L + ( ( ( 2 * ε ) * L ) * n ) ) + ( ( ( 3 * ε ) * L ) * ( ∑ j ∈ ( Finset.range n ) , ( ( 3 ^ j ) - 1 ) ) ) ) )
```

### `comparisonU_refined` · `OAI.Paper320.comparisonU_refined`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( OAI.Paper320.comparisonU ε L n ) ≤ ( L + ( ( ε * L ) * ( ( ( 3 / 2 ) * ( ( 3 ^ n ) - 1 ) ) - n ) ) ) )
```

### `refined_error_lt_one` · `OAI.Paper320.refined_error_lt_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( ε * ( ( ( 3 / 2 ) * ( ( 3 ^ n ) - 1 ) ) - n ) ) < 1 )
```

### `comparisonU_lt_two` · `OAI.Paper320.comparisonU_lt_two`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 < L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( OAI.Paper320.comparisonU ε L n ) < ( 2 * L ) )
```

Grammar regression for ComparisonSequences: 1294/1294 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Composition

SHA-256 of the checked page: `9a32e618e91c73558fa2cf088d709e3d2a04cbb5bd9591e3f61fd9315332416c`
SHA-256 of the Lean files that declare its statements: `02e9a5ce0f579732fe0fb772ab9e64bdcc926f855dd1ccd397f6fb2e3a019646`

### `compose_flip_sensitive_iff` · `OAI.Paper320.compose_flip_sensitive_iff`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ∀ ( i : I ) , ∀ ( j : J ) , ( ( ( OAI.Paper320.compose f g ( OAI.Paper320.flip x ( { ( i , j ) } ) ) ) ≠ ( OAI.Paper320.compose f g x ) ) ) ↔ ( ( ( ( g ( OAI.Paper320.flip ( fun a => ( x ( i , a ) ) ) ( { j } ) ) ) ≠ ( g ( fun a => ( x ( i , a ) ) ) ) ) ∧ ( ( f ( OAI.Paper320.flip ( fun k => ( g ( fun a => ( x ( k , a ) ) ) ) ) ( { i } ) ) ) ≠ ( f ( fun k => ( g ( fun a => ( x ( k , a ) ) ) ) ) ) ) ) )
```

### `compose_zero` · `OAI.Paper320.compose_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( _ : ( ( g ( fun _ => Bool.false ) ) = Bool.false ) ) , ( ( OAI.Paper320.compose f g ( fun _ => Bool.false ) ) = ( f ( fun _ => Bool.false ) ) )
```

### `compose_flip_product_zero` · `OAI.Paper320.compose_flip_product_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( C : ( Finset I ) ) , ∀ ( D : ( Finset J ) ) , ∀ ( _ : ( ( g ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( _ : ( ( g ( OAI.Paper320.flip ( fun _ => Bool.false ) D ) ) ≠ ( g ( fun _ => Bool.false ) ) ) ) , ( ( OAI.Paper320.compose f g ( OAI.Paper320.flip ( fun _ => Bool.false ) ( SProd.sprod C D ) ) ) = ( f ( OAI.Paper320.flip ( fun _ => Bool.false ) C ) ) )
```

### `sensitivityAt_compose` · `OAI.Paper320.sensitivityAt_compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.sensitivityAt ( OAI.Paper320.compose f g ) x ) = ( ∑ i ∈ ( Finset.filter ( fun i => ( ( f ( OAI.Paper320.flip ( fun k => ( g ( fun a => ( x ( k , a ) ) ) ) ) ( { i } ) ) ) ≠ ( f ( fun k => ( g ( fun a => ( x ( k , a ) ) ) ) ) ) ) ) Finset.univ ) , ( OAI.Paper320.sensitivityAt g ( fun a => ( x ( i , a ) ) ) ) ) )
```

### `sensitivity_compose_le` · `OAI.Paper320.sensitivity_compose_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.compose f g ) ) ≤ ( ( OAI.Paper320.sensitivity f ) * ( OAI.Paper320.sensitivity g ) ) )
```

### `blockSensitivityAt_compose_zero_le` · `OAI.Paper320.blockSensitivityAt_compose_zero_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( _ : ( ( g ( fun _ => Bool.false ) ) = Bool.false ) ) , ( ( ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) * ( OAI.Paper320.blockSensitivityAt g ( fun _ => Bool.false ) ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.compose f g ) ( fun _ => Bool.false ) ) )
```

Grammar regression for Composition: 598/598 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## CompositionFamilies

SHA-256 of the checked page: `b7aee56def2e1970fc12cde47c81e599e9a18a03eaeafae9433b9bf6f8418473`
SHA-256 of the Lean files that declare its statements: `7d94d2732848fd04ee4d25258e3bc9a049ebea8e22ed589b3a66222bbeb41ecd`

### `compose_block_family` · `OAI.Paper320.compose_block_family`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J K L : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( _ : ( ( g ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( C : ( K → ( Finset I ) ) ) , ∀ ( D : ( L → ( Finset J ) ) ) , ∀ ( _ : ( ∀ k : K , ( Finset.Nonempty ( C k ) ) ) ) , ∀ ( _ : ( ∀ l : L , ( Finset.Nonempty ( D l ) ) ) ) , ∀ ( _ : ( Pairwise ( fun k => ( fun k' => ( Disjoint ( C k ) ( C k' ) ) ) ) ) ) , ∀ ( _ : ( Pairwise ( fun l => ( fun l' => ( Disjoint ( D l ) ( D l' ) ) ) ) ) ) , ∀ ( _ : ( ∀ k : K , ( ( f ( OAI.Paper320.flip ( fun _ => Bool.false ) ( C k ) ) ) ≠ ( f ( fun _ => Bool.false ) ) ) ) ) , ∀ ( _ : ( ∀ l : L , ( ( g ( OAI.Paper320.flip ( fun _ => Bool.false ) ( D l ) ) ) ≠ ( g ( fun _ => Bool.false ) ) ) ) ) , ( ( ∀ p : ( K × L ) , ( Finset.Nonempty ( SProd.sprod ( C ( Prod.fst p ) ) ( D ( Prod.snd p ) ) ) ) ) ) ∧ ( ( ( Pairwise (Function.uncurry (fun p₁ => (fun p₂ => ( fun q => ( Disjoint ( SProd.sprod ( C p₁ ) ( D p₂ ) ) ( SProd.sprod ( C ( Prod.fst q ) ) ( D ( Prod.snd q ) ) ) ) ) ) ) ) ) ) ∧ ( ( ∀ p : ( K × L ) , ( ( OAI.Paper320.compose f g ( OAI.Paper320.flip ( fun _ => Bool.false ) ( SProd.sprod ( C ( Prod.fst p ) ) ( D ( Prod.snd p ) ) ) ) ) ≠ ( OAI.Paper320.compose f g ( fun _ => Bool.false ) ) ) ) ) )
```

### `compose_block_family_card` · `OAI.Paper320.compose_block_family_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J K L : Type _ ) , ∀ [ Fintype I ] , ∀ [ Fintype J ] , ∀ [ Fintype K ] , ∀ [ Fintype L ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( _ : ( ( g ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( C : ( K → ( Finset I ) ) ) , ∀ ( D : ( L → ( Finset J ) ) ) , ∀ ( _ : ( ∀ k : K , ( Finset.Nonempty ( C k ) ) ) ) , ∀ ( _ : ( ∀ l : L , ( Finset.Nonempty ( D l ) ) ) ) , ∀ ( _ : ( Pairwise ( fun k => ( fun k' => ( Disjoint ( C k ) ( C k' ) ) ) ) ) ) , ∀ ( _ : ( Pairwise ( fun l => ( fun l' => ( Disjoint ( D l ) ( D l' ) ) ) ) ) ) , ∀ ( _ : ( ∀ k : K , ( ( f ( OAI.Paper320.flip ( fun _ => Bool.false ) ( C k ) ) ) ≠ ( f ( fun _ => Bool.false ) ) ) ) ) , ∀ ( _ : ( ∀ l : L , ( ( g ( OAI.Paper320.flip ( fun _ => Bool.false ) ( D l ) ) ) ≠ ( g ( fun _ => Bool.false ) ) ) ) ) , ( ( ( Fintype.card K ) * ( Fintype.card L ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.compose f g ) ( fun _ => Bool.false ) ) )
```

Grammar regression for CompositionFamilies: 199/199 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## HammingBase

SHA-256 of the checked page: `bc3826b839189128216b0828e7048b26a4517bcde5d406f94d84412634efb9bb`
SHA-256 of the Lean files that declare its statements: `ddfb19ff37eab71f8a12a3b2cbfa2f50adcec40cfbee8caeb63822db056e8b31`

### `hammingDist_flip_self` · `OAI.Paper320.hammingDist_flip_self`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ( ( hammingDist x ( OAI.Paper320.flip x ( { i } ) ) ) = 1 )
```

### `hammingDist_le_flip_add_one` · `OAI.Paper320.hammingDist_le_flip_add_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( x : ( I → Bool ) ) , ∀ ( z : ( I → Bool ) ) , ∀ ( i : I ) , ( ( hammingDist x z ) ≤ ( ( hammingDist ( OAI.Paper320.flip x ( { i } ) ) z ) + 1 ) )
```

### `hammingDist_flip_le_add_one` · `OAI.Paper320.hammingDist_flip_le_add_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( x : ( I → Bool ) ) , ∀ ( z : ( I → Bool ) ) , ∀ ( i : I ) , ( ( hammingDist ( OAI.Paper320.flip x ( { i } ) ) z ) ≤ ( ( hammingDist x z ) + 1 ) )
```

### `hammingDist_flip_eq_add_one` · `OAI.Paper320.hammingDist_flip_eq_add_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( x : ( I → Bool ) ) , ∀ ( z : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( _ : ( ( x i ) = ( z i ) ) ) , ( ( hammingDist ( OAI.Paper320.flip x ( { i } ) ) z ) = ( ( hammingDist x z ) + 1 ) )
```

### `ballPredicate_eq_true` · `OAI.Paper320.ballPredicate_eq_true`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ( ( ( OAI.Paper320.ballPredicate centers R x ) = Bool.true ) ) ↔ ( ( ∃ c : C , ( ( hammingDist x ( centers c ) ) ≤ R ) ) )
```

### `ballPredicate_nested` · `OAI.Paper320.ballPredicate_nested`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( S : ℕ ) , ∀ ( _ : R ≤ S ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers R x ) = Bool.true ) ) , ( ( OAI.Paper320.ballPredicate centers S x ) = Bool.true )
```

### `ballPredicate_zero_flip` · `OAI.Paper320.ballPredicate_zero_flip`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers R x ) = Bool.false ) ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers R ( OAI.Paper320.flip x ( { i } ) ) ) = Bool.true ) ) , ( ∃ c : C , ( ( ( hammingDist x ( centers c ) ) = ( R + 1 ) ) ∧ ( ( x i ) ≠ ( centers c i ) ) ) )
```

### `near_center_unique` · `OAI.Paper320.near_center_unique`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I C : Type _ ) , ∀ [ Fintype I ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( _ : ( ∀ ( a b : C ) , ( ∀ ( _ : ( a ≠ b ) ) , ( ( 2 * ( R + 1 ) ) < ( hammingDist ( centers a ) ( centers b ) ) ) ) ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( a b : C ) , ∀ ( _ : ( ( hammingDist x ( centers a ) ) ≤ ( R + 1 ) ) ) , ∀ ( _ : ( ( hammingDist x ( centers b ) ) ≤ ( R + 1 ) ) ) , ( a = b )
```

### `ballPredicate_sensitivityAt_zero_le` · `OAI.Paper320.ballPredicate_sensitivityAt_zero_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , let B := ( OAI.Paper320.ballPredicate centers R ) ; ∀ ( _ : ( ∀ ( a b : C ) , ( ∀ ( _ : ( a ≠ b ) ) , ( ( 2 * ( R + 1 ) ) < ( hammingDist ( centers a ) ( centers b ) ) ) ) ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( ( B x ) = Bool.false ) ) , ( ( OAI.Paper320.sensitivityAt B x ) ≤ ( R + 1 ) )
```

### `ballPredicate_no_joint_zero` · `OAI.Paper320.ballPredicate_no_joint_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R S : ℕ ) , ∀ ( _ : ( R < S ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers S x ) = Bool.false ) ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers R ( OAI.Paper320.flip x ( { i } ) ) ) = Bool.true ) ) , False
```

### `ballPredicate_no_joint_one` · `OAI.Paper320.ballPredicate_no_joint_one`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R S : ℕ ) , ∀ ( _ : ( R < S ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers R x ) = Bool.true ) ) , ∀ ( _ : ( ( OAI.Paper320.ballPredicate centers S ( OAI.Paper320.flip x ( { i } ) ) ) = Bool.false ) ) , False
```

### `ballPredicate_eq_nearestDistance` · `OAI.Paper320.ballPredicate_eq_nearestDistance`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.ballPredicate centers R x ) = ( if ir_h : ( ( OAI.Paper320.nearestDistance centers x ) ≤ R ) then Bool.true else Bool.false ) )
```

### `nearestDistance_le_flip_add_one` · `OAI.Paper320.nearestDistance_le_flip_add_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.nearestDistance centers x ) ≤ ( ( OAI.Paper320.nearestDistance centers ( OAI.Paper320.flip x ( { i } ) ) ) + 1 ) )
```

Grammar regression for HammingBase: 1295/1295 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveProfiles

SHA-256 of the checked page: `f481e129ba62e88cf2a808ca6ac6da6685fafed3ffd0e0e52faa722d2943da2b`
SHA-256 of the Lean files that declare its statements: `aedf73fb09793061215847117e02e7269805af14602dd59708bef6b310ef7af6`

### `rejects_of_le` · `OAI.Paper320.NestedFamily.rejects_of_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q x ) = Bool.false ) ) , ( ( F q' x ) = Bool.false )
```

### `sensitivityAt_le_sideSensitivity` · `OAI.Paper320.sensitivityAt_le_sideSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( ( F q x ) = b ) ) , ( ( OAI.Paper320.sensitivityAt ( F q ) x ) ≤ ( OAI.Paper320.sideSensitivity F b ) )
```

### `sideSensitivity_le` · `OAI.Paper320.sideSensitivity_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ∀ ( B : ℕ ) , ∀ ( _ : ( ∀ q : ( Fin h ) , ( ∀ x : ( I → Bool ) , ( ∀ ( _ : ( ( F q x ) = b ) ) , ( ( OAI.Paper320.sensitivityAt ( F q ) x ) ≤ B ) ) ) ) ) , ( ( OAI.Paper320.sideSensitivity F b ) ≤ B )
```

### `jointSensitivityAt_le_jointSensitivity` · `OAI.Paper320.jointSensitivityAt_le_jointSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q < q' ) ) , ∀ ( _ : ( ( F q x ) = b ) ) , ∀ ( _ : ( ( F q' x ) = b ) ) , ( ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) ≤ ( OAI.Paper320.jointSensitivity F b ) )
```

### `jointSensitivity_le` · `OAI.Paper320.jointSensitivity_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ∀ ( B : ℕ ) , ∀ ( _ : ( ∀ ( q q' : ( Fin h ) ) , ( ∀ x : ( I → Bool ) , ( ∀ ( _ : ( q < q' ) ) , ( ∀ ( _ : ( ( F q x ) = b ) ) , ( ∀ ( _ : ( ( F q' x ) = b ) ) , ( ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) ≤ B ) ) ) ) ) ) ) , ( ( OAI.Paper320.jointSensitivity F b ) ≤ B )
```

### `jointSensitivityAt_le_left` · `OAI.Paper320.jointSensitivityAt_le_left`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) ≤ ( OAI.Paper320.sensitivityAt f x ) )
```

### `jointSensitivityAt_comm` · `OAI.Paper320.jointSensitivityAt_comm`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( OAI.Paper320.jointSensitivityAt g f x ) )
```

### `jointSensitivity_one` · `OAI.Paper320.jointSensitivity_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin ( 0 + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = 0 )
```

Grammar regression for RecursiveProfiles: 796/796 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## InitialPredicates

SHA-256 of the checked page: `ce9528040fdc7d63f69a25e0e9802b4b138ac62e9ba21be3be0ebaca2433918b`
SHA-256 of the Lean files that declare its statements: `165aed5dcb488d16a63aa3d74363ace844016ee10d5bfc367eec1776d5c217d8`

### `mem_baseBlock` · `OAI.Paper320.mem_baseBlock`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ∀ ( p : ( ( Fin M ) × ( Fin L ) ) ) , ( ( p ∈ ( ir_named% OAI.Paper320.baseBlock [L] L j ) ) ↔ ( ( Prod.fst p ) = j ) )
```

### `baseBlock_card` · `OAI.Paper320.baseBlock_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ( ( Finset.card ( ir_named% OAI.Paper320.baseBlock [L] L j ) ) = L )
```

### `baseBlock_nonempty` · `OAI.Paper320.baseBlock_nonempty`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( _ : ( 0 < L ) ) , ∀ ( j : ( Fin M ) ) , ( Finset.Nonempty ( ir_named% OAI.Paper320.baseBlock [L] L j ) )
```

### `baseBlock_disjoint` · `OAI.Paper320.baseBlock_disjoint`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ( Pairwise ( fun ( i : ( Fin M ) ) => ( fun ( j : ( Fin M ) ) => ( Disjoint ( ir_named% OAI.Paper320.baseBlock [L] L i ) ( ir_named% OAI.Paper320.baseBlock [L] L j ) ) ) ) )
```

### `flip_zero_baseBlock` · `OAI.Paper320.flip_zero_baseBlock`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ( ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.baseBlock [L] L j ) ) = ( OAI.Paper320.blockCenter j ) )
```

### `hammingDist_zero_blockCenter` · `OAI.Paper320.hammingDist_zero_blockCenter`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ( ( hammingDist ( fun _ => Bool.false ) ( fun ( p : ( ( Fin M ) × ( Fin L ) ) ) => ( OAI.Paper320.blockCenter j p ) ) ) = L )
```

### `hammingDist_blockCenter` · `OAI.Paper320.hammingDist_blockCenter`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( i j : ( Fin M ) ) , ∀ ( _ : ( i ≠ j ) ) , ( ( hammingDist ( fun ( p : ( ( Fin M ) × ( Fin L ) ) ) => ( OAI.Paper320.blockCenter i p ) ) ( fun ( p : ( ( Fin M ) × ( Fin L ) ) ) => ( OAI.Paper320.blockCenter j p ) ) ) = ( 2 * L ) )
```

### `initialFamily_nested` · `OAI.Paper320.initialFamily_nested`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ( OAI.Paper320.NestedFamily ( OAI.Paper320.initialFamily d M ) )
```

### `initialFamily_zero` · `OAI.Paper320.initialFamily_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( q : ( Fin ( d + 1 ) ) ) , ( ( OAI.Paper320.initialFamily d M q ( fun _ => Bool.false ) ) = Bool.false )
```

### `initialFamily_baseBlock` · `OAI.Paper320.initialFamily_baseBlock`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( q : ( Fin ( d + 1 ) ) ) , ∀ ( j : ( Fin M ) ) , ( ( OAI.Paper320.initialFamily d M q ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.baseBlock [L] ( d + 2 ) j ) ) ) = Bool.true )
```

### `initialFamily_side_zero` · `OAI.Paper320.initialFamily_side_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ( ( OAI.Paper320.sideSensitivity ( OAI.Paper320.initialFamily d M ) Bool.false ) ≤ ( d + 2 ) )
```

### `initialFamily_side_one` · `OAI.Paper320.initialFamily_side_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ( ( OAI.Paper320.sideSensitivity ( OAI.Paper320.initialFamily d M ) Bool.true ) ≤ ( ( d + 2 ) * M ) )
```

### `initialFamily_joint` · `OAI.Paper320.initialFamily_joint`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity ( OAI.Paper320.initialFamily d M ) b ) = 0 )
```

### `nearestDistance_blockCenter_zero` · `OAI.Paper320.nearestDistance_blockCenter_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ [ NeZero M ] , ( ( OAI.Paper320.nearestDistance ( fun ( j : ( Fin M ) ) => ( fun ( p : ( ( Fin M ) × ( Fin L ) ) ) => ( OAI.Paper320.blockCenter j p ) ) ) ( fun _ => Bool.false ) ) = L )
```

Grammar regression for InitialPredicates: 1397/1397 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Tournament

SHA-256 of the checked page: `3f37df4dae70a62e423ac4a9c0ca5cd5fd7c1b28f30eda47ad3f685d12646fcd`
SHA-256 of the Lean files that declare its statements: `72b199b39f6d13541eb1280037d2754bf511614a92b6a3f2fdde922d924be46b`

### `ne_of_adj` · `OAI.Paper320.Tournament.ne_of_adj`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( i ≠ j )
```

### `not_adj_reverse` · `OAI.Paper320.Tournament.not_adj_reverse`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ¬ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) j i ) )
```

### `adj_or_reverse` · `OAI.Paper320.Tournament.adj_or_reverse`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∨ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) j i ) )
```

### `internal_sink_unique` · `OAI.Paper320.Tournament.internal_sink_unique`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( _ : ( i ∈ I ) ) , ∀ ( _ : ( j ∈ I ) ) , ∀ ( _ : ( ∀ v ∈ I , ( ¬ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i v ) ) ) ) , ∀ ( _ : ( ∀ v ∈ I , ( ¬ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) j v ) ) ) ) , ( i = j )
```

### `good_implies_card_lt_sixteen` · `OAI.Paper320.GoodLabeling.good_implies_card_lt_sixteen`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ∀ ( m : ( ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ i ∈ I , ( ∀ j ∈ I , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( OAI.Paper320.GoodLabeling.label A i j ) = ( m j ) ) ) ) ) ) , ( ( Finset.card I ) < 16 )
```

Grammar regression for Tournament: 500/500 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveDefinitions

SHA-256 of the checked page: `dd4f21888ac9c2c3ccbe88fa92a813ef98d54c026d35a098f678b26449ac066c`
SHA-256 of the Lean files that declare its statements: `9b35fcabbff3ef9e964ca12927f6d6d7f565b83ec9308079d680202b9674d0a0`

### `gateIndex_lt_last` · `OAI.Paper320.gateIndex_lt_last`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) < ( Fin.last h ) )
```

### `gateIndex_antitone` · `OAI.Paper320.gateIndex_antitone`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ∀ ( q' : ( Fin h ) ) , ∀ ( _ : ( q ≤ q' ) ) , ( ( OAI.Paper320.gateIndex q' ) ≤ ( OAI.Paper320.gateIndex q ) )
```

### `gateIndex_strictAnti` · `OAI.Paper320.gateIndex_strictAnti`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( _ : ( q < q' ) ) , ( ( OAI.Paper320.gateIndex q' ) < ( OAI.Paper320.gateIndex q ) )
```

### `rowClause_eq_true_iff` · `OAI.Paper320.rowClause_eq_true_iff`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) ↔ ( ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( fun a => ( x ( ( i , c ) , a ) ) ) ) = Bool.true ) ) ) ∧ ( ∀ ( j : ( Fin k ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( fun a => ( x ( ( j , ( label i j ) ) , a ) ) ) ) = Bool.false ) ) )
```

### `recursiveFamily_eq_true_iff` · `OAI.Paper320.recursiveFamily_eq_true_iff`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( ( OAI.Paper320.recursiveFamily T label F q x ) = Bool.true ) ) ↔ ( ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) )
```

### `recursiveFamily_eq_false_iff` · `OAI.Paper320.recursiveFamily_eq_false_iff`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( ( OAI.Paper320.recursiveFamily T label F q x ) = Bool.false ) ) ↔ ( ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.false ) )
```

### `rowClause_nested` · `OAI.Paper320.rowClause_nested`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( q' : ( Fin h ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q' x i ) = Bool.true ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true )
```

### `recursiveFamily_nested` · `OAI.Paper320.recursiveFamily_nested`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ( OAI.Paper320.NestedFamily ( OAI.Paper320.recursiveFamily T label F ) )
```

### `recursiveFamily_zero` · `OAI.Paper320.recursiveFamily_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ∀ q : ( Fin ( h + 1 ) ) , ( ( F q ( fun _ => Bool.false ) ) = Bool.false ) ) ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.recursiveFamily T label F q ( fun _ => Bool.false ) ) = Bool.false )
```

### `recursive_coordinates_card` · `OAI.Paper320.recursive_coordinates_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ( ( Fintype.card ( ( ( Fin k ) × ( Fin r ) ) × I ) ) = ( ( k * r ) * ( Fintype.card I ) ) )
```

Grammar regression for RecursiveDefinitions: 998/998 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveBlocks

SHA-256 of the checked page: `77f455f9786e05b0961aa53d02f71aa6dfa1b9fa1a4a73e18dc19f15fe05e462`
SHA-256 of the Lean files that declare its statements: `29776867ac178d7b0f134a9d834a08490024a3a987016e5a6ed22ade6f0d0232`

### `mem_rowLift` · `OAI.Paper320.mem_rowLift`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( p : ( ( ( Fin k ) × ( Fin r ) ) × I ) ) , ( ( p ∈ ( ir_named% OAI.Paper320.rowLift [r] r i B ) ) ) ↔ ( ( ( ( Prod.fst ( Prod.fst p ) ) = i ) ∧ ( ( Prod.snd p ) ∈ B ) ) )
```

### `rowLift_card` · `OAI.Paper320.rowLift_card`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ( ( Finset.card ( ir_named% OAI.Paper320.rowLift [r] r i B ) ) = ( r * ( Finset.card B ) ) )
```

### `rowLift_nonempty` · `OAI.Paper320.rowLift_nonempty`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( Finset.Nonempty B ) ) , ( Finset.Nonempty ( ir_named% OAI.Paper320.rowLift [r] r i B ) )
```

### `rowLift_disjoint_of_ne` · `OAI.Paper320.rowLift_disjoint_of_ne`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i j : ( Fin k ) ) , ∀ ( B C : ( Finset I ) ) , ∀ ( _ : ( i ≠ j ) ) , ( Disjoint ( ir_named% OAI.Paper320.rowLift [r] r i B ) ( ir_named% OAI.Paper320.rowLift [r] r j C ) )
```

### `rowLift_disjoint` · `OAI.Paper320.rowLift_disjoint`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i j : ( Fin k ) ) , ∀ ( B C : ( Finset I ) ) , ∀ ( _ : ( Disjoint B C ) ) , ( Disjoint ( ir_named% OAI.Paper320.rowLift [r] r i B ) ( ir_named% OAI.Paper320.rowLift [r] r j C ) )
```

### `rowLift_family_disjoint` · `OAI.Paper320.rowLift_family_disjoint`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( Pairwise ( fun ( a : K ) => ( fun ( b : K ) => ( Disjoint ( blocks a ) ( blocks b ) ) ) ) ) ) , ( Pairwise ( fun ( a : ( ( Fin k ) × K ) ) => ( fun ( b : ( ( Fin k ) × K ) ) => ( Disjoint ( ir_named% OAI.Paper320.rowLift [r] r ( Prod.fst a ) ( blocks ( Prod.snd a ) ) ) ( ir_named% OAI.Paper320.rowLift [r] r ( Prod.fst b ) ( blocks ( Prod.snd b ) ) ) ) ) ) )
```

### `recursiveChild_rowLift_same` · `OAI.Paper320.recursiveChild_rowLift_same`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( c : ( Fin r ) ) , ( ( fun a => ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.rowLift [r] r i B ) ( ( i , c ) , a ) ) ) = ( OAI.Paper320.flip ( fun _ => Bool.false ) B ) )
```

### `recursiveChild_rowLift_other` · `OAI.Paper320.recursiveChild_rowLift_other`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i j : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( _ : ( j ≠ i ) ) , ( ( fun a => ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.rowLift [r] r i B ) ( ( j , c ) , a ) ) ) = ( fun _ => Bool.false ) )
```

### `recursiveFamily_rowLift` · `OAI.Paper320.recursiveFamily_rowLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ∀ q : ( Fin ( h + 1 ) ) , ( ( F q ( fun _ => Bool.false ) ) = Bool.false ) ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( _ : ( ∀ q : ( Fin ( h + 1 ) ) , ( ( F q ( OAI.Paper320.flip ( fun _ => Bool.false ) B ) ) = Bool.true ) ) ) , ∀ ( i : ( Fin k ) ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.recursiveFamily T label F q ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.rowLift [r] r i B ) ) ) = Bool.true )
```

Grammar regression for RecursiveBlocks: 900/900 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveFlips

SHA-256 of the checked page: `65e48fd744659a35ad1ec6ac840e1638aa48f2310a649d4c58ecf724ac22ada2`
SHA-256 of the Lean files that declare its statements: `fb96981b5ee93cc3b6f23e60e57fa1f75f6f8ed63f2dd76dd3748ba60d279811`

### `recursiveChild_flip_same` · `OAI.Paper320.recursiveChild_flip_same`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) j c ) = ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) )
```

### `recursiveChild_flip_other` · `OAI.Paper320.recursiveChild_flip_other`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j j' : ( Fin k ) ) , ∀ ( c c' : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( j' , c' ) ≠ ( j , c ) ) ) , ( ( OAI.Paper320.recursiveChild ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) j' c' ) = ( OAI.Paper320.recursiveChild x j' c' ) )
```

### `rowClause_eq_of_conditions` · `OAI.Paper320.rowClause_eq_of_conditions`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x y : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ∀ ( _ : ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild y i c ) ) ) ) ) , ∀ ( _ : ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild y j ( label i j ) ) ) ) ) ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( OAI.Paper320.rowClause T label F q y i ) )
```

### `rowClause_flip_eq` · `OAI.Paper320.rowClause_flip_eq`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ∀ ( _ : ( j = i ) ) , ( ( F ( Fin.last h ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) = ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) , ∀ ( _ : ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ∀ ( _ : ( c = ( label i j ) ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) = ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) ) , ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) = ( OAI.Paper320.rowClause T label F q x i ) )
```

### `rowClause_flip_change` · `OAI.Paper320.rowClause_flip_change`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) ≠ ( OAI.Paper320.rowClause T label F q x i ) ) ) , ( ( ( j = i ) ∧ ( ( F ( Fin.last h ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) ∨ ( ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( c = ( label i j ) ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) )
```

Grammar regression for RecursiveFlips: 499/499 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveSets

SHA-256 of the checked page: `05cff779dd95578013db4d13242c974c160c6e46868b3af14e6df4566183820f`
SHA-256 of the Lean files that declare its statements: `e5acaf63043f3dc291d27bcd8c3066fd9458fa9d9f2488893cbad732286e70b1`

### `mem_childLift` · `OAI.Paper320.mem_childLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( J I : Type _ ) , ∀ ( j : J ) , ∀ ( A : ( Finset I ) ) , ∀ ( p : ( J × I ) ) , ( ( p ∈ ( OAI.Paper320.childLift j A ) ) ) ↔ ( ( ( ( Prod.fst p ) = j ) ∧ ( ( Prod.snd p ) ∈ A ) ) )
```

### `childLift_card` · `OAI.Paper320.childLift_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( J I : Type _ ) , ∀ ( j : J ) , ∀ ( A : ( Finset I ) ) , ( ( Finset.card ( OAI.Paper320.childLift j A ) ) = ( Finset.card A ) )
```

### `childChanges_card` · `OAI.Paper320.childChanges_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ( ( Finset.card ( OAI.Paper320.childChanges F q x j c ) ) = ( OAI.Paper320.sensitivityAt ( F q ) ( OAI.Paper320.recursiveChild x j c ) ) )
```

### `childJointChanges_card` · `OAI.Paper320.childJointChanges_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ( ( Finset.card ( OAI.Paper320.childJointChanges F q q' x j c ) ) = ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) ( OAI.Paper320.recursiveChild x j c ) ) )
```

### `card_biUnion_le_mul` · `OAI.Paper320.card_biUnion_le_mul`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( J I : Type _ ) , ∀ [ DecidableEq I ] , ∀ ( A : ( Finset J ) ) , ∀ ( B : ( J → ( Finset I ) ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( ∀ j ∈ A , ( ( Finset.card ( B j ) ) ≤ n ) ) ) , ( ( Finset.card ( Finset.biUnion A B ) ) ≤ ( ( Finset.card A ) * n ) )
```

### `rowClause_joint_flip_change` · `OAI.Paper320.rowClause_joint_flip_change`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) ≠ ( OAI.Paper320.rowClause T label F q x i ) ) ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q' ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) ≠ ( OAI.Paper320.rowClause T label F q' x i ) ) ) , ( ( ( j = i ) ∧ ( ( F ( Fin.last h ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) ∨ ( ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( c = ( label i j ) ) ∧ ( ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j c ) ) ) ∧ ( ( F ( OAI.Paper320.gateIndex q' ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F ( OAI.Paper320.gateIndex q' ) ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) ) )
```

Grammar regression for RecursiveSets: 598/598 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveOne

SHA-256 of the checked page: `002a740a45ab68a6fc948111d18c3b9a53e92121533ed659726dd18c4ce97989`
SHA-256 of the Lean files that declare its statements: `4732c255d5da8fb67c515c3e33dbe9243b03f7a03ff2abe4efcfbd3550471afd`

### `recursive_sensitivity_one_at` · `OAI.Paper320.recursive_sensitivity_one_at`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( o : ℕ ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin k ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = o ) ) ) , ∀ ( q : ( Fin h ) ) , let R := ( OAI.Paper320.recursiveFamily T label F q ) ; ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( ( R x ) = Bool.true ) ) , ( ( OAI.Paper320.sensitivityAt R x ) ≤ ( ( o * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( r * ( OAI.Paper320.sideSensitivity F Bool.true ) ) ) )
```

### `recursive_side_one` · `OAI.Paper320.recursive_side_one`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( o : ℕ ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin k ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = o ) ) ) , ( ( OAI.Paper320.sideSensitivity ( OAI.Paper320.recursiveFamily T label F ) Bool.true ) ≤ ( ( o * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( r * ( OAI.Paper320.sideSensitivity F Bool.true ) ) ) )
```

### `recursive_joint_one_at` · `OAI.Paper320.recursive_joint_one_at`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( o : ℕ ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin k ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = o ) ) ) , ∀ ( q q' : ( Fin h ) ) , let R := ( OAI.Paper320.recursiveFamily T label F q' ) ; let K := ( OAI.Paper320.recursiveFamily T label F q ) ; ∀ ( _ : ( q < q' ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( ( K x ) = Bool.true ) ) , ∀ ( _ : ( ( R x ) = Bool.true ) ) , ( ( OAI.Paper320.jointSensitivityAt K R x ) ≤ ( ( o * ( OAI.Paper320.jointSensitivity F Bool.false ) ) + ( r * ( OAI.Paper320.sideSensitivity F Bool.true ) ) ) )
```

### `recursive_joint_one` · `OAI.Paper320.recursive_joint_one`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( o : ℕ ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin k ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = o ) ) ) , ( ( OAI.Paper320.jointSensitivity ( OAI.Paper320.recursiveFamily T label F ) Bool.true ) ≤ ( ( o * ( OAI.Paper320.jointSensitivity F Bool.false ) ) + ( r * ( OAI.Paper320.sideSensitivity F Bool.true ) ) ) )
```

Grammar regression for RecursiveOne: 400/400 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## TournamentCounts

SHA-256 of the checked page: `1bd43ccd9070b204c696778e4fdc55810f5dea05ec901a6e36c6ab25a59a3539`
SHA-256 of the Lean files that declare its statements: `b6bec8e8bcdd7b64f0c4585025b617a068ca3df5440ada5794463889d81871eb`

### `card_internalEdges` · `OAI.Paper320.Tournament.card_internalEdges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ( ( Finset.card ( OAI.Paper320.Tournament.internalEdges T I ) ) = ( Nat.choose ( Finset.card I ) 2 ) )
```

### `sum_outdegree_eq` · `OAI.Paper320.Tournament.sum_outdegree_eq`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ( ( ∑ i ∈ I , ( Finset.card ( Finset.filter ( fun x => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) I ) ) ) = ( Finset.card ( OAI.Paper320.Tournament.internalEdges T I ) ) )
```

### `card_le_three_of_outdegree_le_one` · `OAI.Paper320.Tournament.card_le_three_of_outdegree_le_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ∀ ( _ : ( ∀ i ∈ I , ( ( Finset.card ( Finset.filter ( fun x => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) I ) ) ≤ 1 ) ) ) , ( ( Finset.card I ) ≤ 3 )
```

Grammar regression for TournamentCounts: 300/300 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveFailures

SHA-256 of the checked page: `861f189a8deacf51f3fa2524170a32bb4421fffda821793fd6c90cc15b47af63`
SHA-256 of the Lean files that declare its statements: `4e1ad1a6b1321ff264dc467774e4ecd4421ace6c588bd154aabe1dea3dcfd1bf`

### `targetFailures_empty_iff` · `OAI.Paper320.targetFailures_empty_iff`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( ( OAI.Paper320.targetFailures F x i ) = EmptyCollection.emptyCollection ) ) ↔ ( ∀ ( c : ( Fin r ) ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) )
```

### `gateFailures_empty_iff` · `OAI.Paper320.gateFailures_empty_iff`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( ( OAI.Paper320.gateFailures T label F q x i ) = EmptyCollection.emptyCollection ) ) ↔ ( ∀ ( j : ( Fin k ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) )
```

### `targetFailures_singleton` · `OAI.Paper320.targetFailures_singleton`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ i ∈ ( OAI.Paper320.targetCandidates T label F q x ) , ( ( OAI.Paper320.targetFailures F x i ) = ( { ( OAI.Paper320.targetWitness (hr := by assumption) F x i ) } ) )
```

### `gateFailures_singleton` · `OAI.Paper320.gateFailures_singleton`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ i ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ( ( OAI.Paper320.gateFailures T label F q x i ) = ( { ( OAI.Paper320.gateWitness T label F q x i ) } ) )
```

### `targetCandidates_card` · `OAI.Paper320.targetCandidates_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( Finset.card ( OAI.Paper320.targetCandidates T ( OAI.Paper320.GoodLabeling.label A ) F q x ) ) < 16 )
```

### `gateCandidates_neighbor` · `OAI.Paper320.gateCandidates_neighbor`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( _ : ( i ∈ ( OAI.Paper320.gateCandidates T label F q x ) ) ) , ∀ ( _ : ( j ∈ ( OAI.Paper320.gateCandidates T label F q x ) ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( j = ( OAI.Paper320.gateWitness T label F q x i ) )
```

### `gateCandidates_card` · `OAI.Paper320.gateCandidates_card`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( Finset.card ( OAI.Paper320.gateCandidates T label F q x ) ) ≤ 3 )
```

Grammar regression for RecursiveFailures: 698/698 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveRepair

SHA-256 of the checked page: `08b918ad75acd68624e7dede45da854c9f8ae164f02de118b65f86cb60c10877`
SHA-256 of the Lean files that declare its statements: `5ee92e4f450f93ed71fdacb336d04735d1c7bec468bb4903cd69d9f015cd805b`

### `repaired_target_location` · `OAI.Paper320.repaired_target_location`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( c c' : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) = Bool.true ) ) , ∀ ( _ : ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c' ) ) = Bool.false ) ) , ( ( i , c' ) = ( j , c ) )
```

### `repaired_gate_location` · `OAI.Paper320.repaired_gate_location`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j j' : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) = Bool.true ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j' ) ) , ∀ ( _ : ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j' ( label i j' ) ) ) = Bool.true ) ) , ( ( j' , ( label i j' ) ) = ( j , c ) )
```

### `rowClause_repair_cases` · `OAI.Paper320.rowClause_repair_cases`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.false ) ) , ∀ ( _ : ( ( OAI.Paper320.rowClause T label F q ( OAI.Paper320.flip x ( { ( ( j , c ) , a ) } ) ) i ) = Bool.true ) ) , ( ( ( i ∈ ( OAI.Paper320.targetCandidates T label F q x ) ) ∧ ( ( j = i ) ∧ ( ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x j c ) ) = Bool.false ) ∧ ( ( F ( Fin.last h ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) = Bool.true ) ) ) ) ) ∨ ( ( ( i ∈ ( OAI.Paper320.gateCandidates T label F q x ) ) ∧ ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( c = ( label i j ) ) ∧ ( ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j c ) ) = Bool.true ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) = Bool.false ) ) ) ) ) )
```

Grammar regression for RecursiveRepair: 299/299 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveCandidates

SHA-256 of the checked page: `bf97496648dc1bb8f493509eb43b900ecdb6e90d6acf0f75bbb6f8701abaa809`
SHA-256 of the Lean files that declare its statements: `ebe0c0ea79b8f67dd9f90ccc01fcd84c3bc6e08afa12c66af5f7e317168d83f5`

### `targetWitness_false` · `OAI.Paper320.targetWitness_false`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ i ∈ ( OAI.Paper320.targetCandidates T label F q x ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i ( OAI.Paper320.targetWitness (hr := by assumption) F x i ) ) ) = Bool.false )
```

### `targetWitness_unique` · `OAI.Paper320.targetWitness_unique`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ i ∈ ( OAI.Paper320.targetCandidates T label F q x ) , ∀ ( c : ( Fin r ) ) , ∀ ( _ : ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.false ) ) , ( c = ( OAI.Paper320.targetWitness (hr := by assumption) F x i ) )
```

### `gateWitness_spec` · `OAI.Paper320.gateWitness_spec`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ i ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i ( OAI.Paper320.gateWitness T label F q x i ) ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x ( OAI.Paper320.gateWitness T label F q x i ) ( label i ( OAI.Paper320.gateWitness T label F q x i ) ) ) ) = Bool.true ) )
```

### `gateWitness_unique` · `OAI.Paper320.gateWitness_unique`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ i ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ∀ ( j : ( Fin k ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ∀ ( _ : ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.true ) ) , ( j = ( OAI.Paper320.gateWitness T label F q x i ) )
```

### `gateSinks_card` · `OAI.Paper320.gateSinks_card`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , let J := ( Finset.filter ( fun i => ( ∀ j ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ( ¬ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) ) ) ( OAI.Paper320.gateCandidates T label F q x ) ) ; ( ( Finset.card J ) ≤ 1 )
```

### `nonsink_gateWitness_mem` · `OAI.Paper320.nonsink_gateWitness_mem`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , let J := ( Finset.filter ( fun i => ( ∀ j ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ( ¬ ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) ) ) ( OAI.Paper320.gateCandidates T label F q x ) ) ; ∀ i ∈ ( OAI.Paper320.gateCandidates T label F q x ) , ∀ ( _ : ( i ∉ J ) ) , ( ( OAI.Paper320.gateWitness T label F q x i ) ∈ ( OAI.Paper320.gateCandidates T label F q x ) )
```

Grammar regression for RecursiveCandidates: 600/600 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveZero

SHA-256 of the checked page: `e03ab25ff60f2420de5d1c67304987a1f100a6d06e2b584dfc856f4b6b5a8691`
SHA-256 of the Lean files that declare its statements: `65d7a4a95fc7c1a3119157912c8b0e8283836f9f49e3a4e09de966cb123fde9f`

### `recursive_sensitivity_zero_at` · `OAI.Paper320.recursive_sensitivity_zero_at`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( q : ( Fin h ) ) , let R := ( OAI.Paper320.recursiveFamily T ( OAI.Paper320.GoodLabeling.label A ) F q ) ; ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( ( R x ) = Bool.false ) ) , ( ( OAI.Paper320.sensitivityAt R x ) ≤ ( ( ( 16 * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( OAI.Paper320.sideSensitivity F Bool.true ) ) + ( 3 * ( OAI.Paper320.jointSensitivity F Bool.true ) ) ) )
```

### `recursive_side_zero` · `OAI.Paper320.recursive_side_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( OAI.Paper320.sideSensitivity ( OAI.Paper320.recursiveFamily T ( OAI.Paper320.GoodLabeling.label A ) F ) Bool.false ) ≤ ( ( ( 16 * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( OAI.Paper320.sideSensitivity F Bool.true ) ) + ( 3 * ( OAI.Paper320.jointSensitivity F Bool.true ) ) ) )
```

Grammar regression for RecursiveZero: 200/200 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveJointZero

SHA-256 of the checked page: `4a8beae6c7e33d2c92e64cfade182bfdf74707c56e030984367ca52b8cbe7b67`
SHA-256 of the Lean files that declare its statements: `40b602c72e2b4f064abf253a04611ef7dab6e0f7ed049bfcf869025813e0393b`

### `recursive_joint_zero_at` · `OAI.Paper320.recursive_joint_zero_at`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( q q' : ( Fin h ) ) , let R := ( OAI.Paper320.recursiveFamily T ( OAI.Paper320.GoodLabeling.label A ) F q' ) ; let K := ( OAI.Paper320.recursiveFamily T ( OAI.Paper320.GoodLabeling.label A ) F q ) ; ∀ ( _ : ( q < q' ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( _ : ( ( K x ) = Bool.false ) ) , ∀ ( _ : ( ( R x ) = Bool.false ) ) , ( ( OAI.Paper320.jointSensitivityAt K R x ) ≤ ( ( 16 * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( 3 * ( OAI.Paper320.jointSensitivity F Bool.true ) ) ) )
```

### `recursive_joint_zero` · `OAI.Paper320.recursive_joint_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( OAI.Paper320.jointSensitivity ( OAI.Paper320.recursiveFamily T ( OAI.Paper320.GoodLabeling.label A ) F ) Bool.false ) ≤ ( ( 16 * ( OAI.Paper320.sideSensitivity F Bool.false ) ) + ( 3 * ( OAI.Paper320.jointSensitivity F Bool.true ) ) ) )
```

Grammar regression for RecursiveJointZero: 200/200 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Recursive

SHA-256 of the checked page: `084601072de030452c7452b3992e980adc516be60f99356cba2c15948c04b6b2`
SHA-256 of the Lean files that declare its statements: `49c09b82cc43b1cd3234fdf71d9540823d9a4db3b3a8e87e9d20097f793ede4a`

### `recursive_four_recurrences` · `OAI.Paper320.recursive_four_recurrences`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , let S := ( OAI.Paper320.sideSensitivity F Bool.false ) ; let J := ( OAI.Paper320.jointSensitivity F Bool.true ) ; let K := ( OAI.Paper320.sideSensitivity F Bool.true ) ; ∀ ( _ : ( OAI.Paper320.NestedFamily F ) ) , ∀ ( _ : ( 0 < r ) ) , let P := ( OAI.Paper320.recursiveFamily ( OAI.Paper320.RegularTournament.toTournament T ) ( OAI.Paper320.GoodLabeling.label A ) F ) ; ( ( ( ( OAI.Paper320.sideSensitivity P Bool.true ) ≤ ( ( ( M ^ 2 ) * S ) + ( r * K ) ) ) ) ∧ ( ( ( OAI.Paper320.jointSensitivity P Bool.true ) ≤ ( ( ( M ^ 2 ) * ( OAI.Paper320.jointSensitivity F Bool.false ) ) + ( r * K ) ) ) ) ∧ ( ( ( OAI.Paper320.sideSensitivity P Bool.false ) ≤ ( ( ( 16 * S ) + K ) + ( 3 * J ) ) ) ) ∧ ( ( ( OAI.Paper320.jointSensitivity P Bool.false ) ≤ ( ( 16 * S ) + ( 3 * J ) ) ) ) )
```

Grammar regression for Recursive: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Tower

SHA-256 of the checked page: `26700a7c62f5376e02d5c2a2c7e0a6ed8d20929d92722253418449275412baa0`
SHA-256 of the Lean files that declare its statements: `ea41e4d37c15e7d200c130a1a6ea2b094f8bdc8d36542ba0e578fa48407b263d`

### `baseExtension_same` · `OAI.Paper320.baseExtension_same`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( D : ℕ ) , ∀ ( F : ( ( Fin D ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.baseExtension D F D ) = F )
```

### `tower_coordinates_card` · `OAI.Paper320.tower_coordinates_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( n : ℕ ) , ( ( Fintype.card ( OAI.Paper320.TowerCoordinates k r I n ) ) = ( ( ( k * r ) ^ n ) * ( Fintype.card I ) ) )
```

### `tower_block_index_card` · `OAI.Paper320.tower_block_index_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( K : Type _ ) [ Fintype K ] , ∀ ( n : ℕ ) , ( ( Fintype.card ( OAI.Paper320.TowerBlockIndex k K n ) ) = ( ( k ^ n ) * ( Fintype.card K ) ) )
```

### `towerBlocks_card` · `OAI.Paper320.towerBlocks_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( L : ℕ ) , ∀ ( _ : ( ∀ b : K , ( ( Finset.card ( blocks b ) ) = L ) ) ) , ∀ ( n : ℕ ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K n ) ) , ( ( Finset.card ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n b ) ) = ( ( r ^ n ) * L ) )
```

### `towerBlocks_nonempty` · `OAI.Paper320.towerBlocks_nonempty`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ∀ b : K , ( Finset.Nonempty ( blocks b ) ) ) ) , ∀ ( n : ℕ ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K n ) ) , ( Finset.Nonempty ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n b ) )
```

### `towerBlocks_pairwise` · `OAI.Paper320.towerBlocks_pairwise`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( Pairwise ( fun ( a : K ) => ( fun ( b : K ) => ( Disjoint ( blocks a ) ( blocks b ) ) ) ) ) ) , ∀ ( n : ℕ ) , ( Pairwise ( fun ( a : ( OAI.Paper320.TowerBlockIndex k K n ) ) => ( fun ( b : ( OAI.Paper320.TowerBlockIndex k K n ) ) => ( Disjoint ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n a ) ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n b ) ) ) ) )
```

### `towerFamily_nested` · `OAI.Paper320.towerFamily_nested`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( n h : ℕ ) , ∀ ( _ : ( OAI.Paper320.NestedFamily ( base ( h + n ) ) ) ) , ( OAI.Paper320.NestedFamily ( OAI.Paper320.towerFamily T label base n h ) )
```

### `towerFamily_zero` · `OAI.Paper320.towerFamily_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( n h : ℕ ) , ∀ ( _ : ( ∀ q : ( Fin ( h + n ) ) , ( ( base ( h + n ) q ( fun _ => Bool.false ) ) = Bool.false ) ) ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.towerFamily T label base n h q ( fun _ => Bool.false ) ) = Bool.false )
```

### `towerFamily_blocks` · `OAI.Paper320.towerFamily_blocks`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( n h : ℕ ) , ∀ ( _ : ( ∀ q : ( Fin ( h + n ) ) , ( ( base ( h + n ) q ( fun _ => Bool.false ) ) = Bool.false ) ) ) , ∀ ( _ : ( ∀ b : K , ( ∀ q : ( Fin ( h + n ) ) , ( ( base ( h + n ) q ( OAI.Paper320.flip ( fun _ => Bool.false ) ( blocks b ) ) ) = Bool.true ) ) ) ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K n ) ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.towerFamily T label base n h q ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n b ) ) ) = Bool.true )
```

Grammar regression for Tower: 899/899 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## RecursiveChildren

SHA-256 of the checked page: `4ee119929c51169f3f228218d94b90da5a9aeb3fa9bb3e76aed4a016a49dc538`
SHA-256 of the Lean files that declare its statements: `e06051b654a46403bf0b6c2fecbbb78a3fd935c043bbe2e9f5a4f59382bf687d`

### `rowChildren_disjoint` · `OAI.Paper320.rowChildren_disjoint`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( i : ( Fin k ) ) , ( Disjoint ( Finset.image ( fun c => ( i , c ) ) Finset.univ ) ( Finset.image ( fun j => ( j , ( label i j ) ) ) ( Finset.filter ( fun x => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) )
```

### `rowChildren_card` · `OAI.Paper320.rowChildren_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( i : ( Fin k ) ) , ( ( Finset.card ( OAI.Paper320.rowChildren T label i ) ) = ( r + ( Finset.card ( Finset.filter ( fun ( x : ( Fin k ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) ) )
```

### `regular_rowChildren_card` · `OAI.Paper320.regular_rowChildren_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( label : ( ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) → ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) → ( Fin r ) ) ) , ∀ ( i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ( ( Finset.card ( OAI.Paper320.rowChildren ( OAI.Paper320.RegularTournament.toTournament T ) label i ) ) = ( r + ( M ^ 2 ) ) )
```

Grammar regression for RecursiveChildren: 300/300 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## TowerProfiles

SHA-256 of the checked page: `10b79650b91c88409fd8bdc0bc221f50db825ad29a924db39ac9f19416db60b1`
SHA-256 of the Lean files that declare its statements: `eb5d51d87e2c40344526f4f3cab7b40ffb7208f260a521e3658ffce3448a68cb`

### `towerSide_zero` · `OAI.Paper320.towerSide_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( D : ℕ ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity ( OAI.Paper320.towerFamily T label base 0 ( IRStatement.natSub D 0 ) ) b ) = ( OAI.Paper320.sideSensitivity ( base D ) b ) )
```

### `towerJoint_zero` · `OAI.Paper320.towerJoint_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( D : ℕ ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity ( OAI.Paper320.towerFamily T label base 0 ( IRStatement.natSub D 0 ) ) b ) = ( OAI.Paper320.jointSensitivity ( base D ) b ) )
```

### `tower_four_recurrences` · `OAI.Paper320.tower_four_recurrences`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( D n : ℕ ) , let N := ( OAI.Paper320.towerFamily ( OAI.Paper320.RegularTournament.toTournament T ) ( OAI.Paper320.GoodLabeling.label A ) base ( n + 1 ) ( IRStatement.natSub D ( n + 1 ) ) ) ; let Q := ( OAI.Paper320.towerFamily ( OAI.Paper320.RegularTournament.toTournament T ) ( OAI.Paper320.GoodLabeling.label A ) base n ( IRStatement.natSub D n ) ) ; let R := ( OAI.Paper320.sideSensitivity Q Bool.false ) ; let U := ( OAI.Paper320.jointSensitivity Q Bool.true ) ; let V := ( OAI.Paper320.sideSensitivity Q Bool.true ) ; ∀ ( _ : ( n < D ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( OAI.Paper320.NestedFamily ( base D ) ) ) , ( ( ( ( OAI.Paper320.sideSensitivity N Bool.true ) ≤ ( ( ( M ^ 2 ) * R ) + ( r * V ) ) ) ) ∧ ( ( ( OAI.Paper320.jointSensitivity N Bool.true ) ≤ ( ( ( M ^ 2 ) * ( OAI.Paper320.jointSensitivity Q Bool.false ) ) + ( r * V ) ) ) ) ∧ ( ( ( OAI.Paper320.sideSensitivity N Bool.false ) ≤ ( ( ( 16 * R ) + V ) + ( 3 * U ) ) ) ) ∧ ( ( ( OAI.Paper320.jointSensitivity N Bool.false ) ≤ ( ( 16 * R ) + ( 3 * U ) ) ) ) )
```

### `towerBlocks_family_card` · `OAI.Paper320.towerBlocks_family_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ [ Fintype K ] , ∀ ( blocks : ( K → ( Finset I ) ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ∀ b : K , ( Finset.Nonempty ( blocks b ) ) ) ) , ∀ ( _ : ( Pairwise ( fun a => ( fun b => ( Disjoint ( blocks a ) ( blocks b ) ) ) ) ) ) , ∀ ( n : ℕ ) , ( ( Finset.card ( Finset.image ( fun ( t : ( OAI.Paper320.TowerBlockIndex k K n ) ) => ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n t ) ) ( ir_named% Finset.univ [α] ( OAI.Paper320.TowerBlockIndex k K n ) ) ) ) = ( ( k ^ n ) * ( Fintype.card K ) ) )
```

Grammar regression for TowerProfiles: 400/400 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## ProfileArithmetic

SHA-256 of the checked page: `ef396212c44be4079eb14cfe23f657e5fc5028c7f780eb315b6be3e7e8dce2e2`
SHA-256 of the Lean files that declare its statements: `de8e61973e73840f274827f564846ff7908b48805f5d521f9cdcb18c048c1229`

### `normalizedMax_nonneg` · `OAI.Paper320.normalizedMax_nonneg`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M s₀ s₁ : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 ≤ s₀ ) ) , ( 0 ≤ ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) )
```

### `le_normalizedMax_zero` · `OAI.Paper320.le_normalizedMax_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M s₀ s₁ : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ( s₀ ≤ ( ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) * ( M ^ n ) ) )
```

### `le_normalizedMax_one` · `OAI.Paper320.le_normalizedMax_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M s₀ s₁ : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ( s₁ ≤ ( ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) * ( M ^ ( n + 1 ) ) ) )
```

### `normalizedMax_le` · `OAI.Paper320.normalizedMax_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M s₀ s₁ u : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( s₀ ≤ ( u * ( M ^ n ) ) ) ) , ∀ ( _ : ( s₁ ≤ ( u * ( M ^ ( n + 1 ) ) ) ) ) , ( ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) ≤ u )
```

### `raw_profiles_step` · `OAI.Paper320.raw_profiles_step`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r ε u v p : ℝ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 ≤ p ) ) , ∀ ( _ : ( 0 ≤ u ) ) , ∀ ( _ : ( 0 ≤ v ) ) , ∀ ( _ : ( 0 ≤ r ) ) , ∀ ( _ : ( r ≤ ( ε * M ) ) ) , ∀ ( _ : ( 16 ≤ ( ε * M ) ) ) , ∀ ( s₀ s₁ j₀ j₁ s₀' s₁' j₀' j₁' : ℝ ) , ∀ ( _ : ( s₀ ≤ ( u * p ) ) ) , ∀ ( _ : ( s₁ ≤ ( u * ( p * M ) ) ) ) , ∀ ( _ : ( j₀ ≤ ( v * p ) ) ) , ∀ ( _ : ( j₁ ≤ ( v * ( p * M ) ) ) ) , ∀ ( _ : ( s₀' ≤ ( ( ( 16 * s₀ ) + s₁ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( s₁' ≤ ( ( ( M ^ 2 ) * s₀ ) + ( r * s₁ ) ) ) ) , ∀ ( _ : ( j₀' ≤ ( ( 16 * s₀ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( j₁' ≤ ( ( ( M ^ 2 ) * j₀ ) + ( r * s₁ ) ) ) ) , ( ( ( s₀' ≤ ( ( ( ( 1 + ε ) * u ) + ( 3 * v ) ) * ( p * M ) ) ) ) ∧ ( ( s₁' ≤ ( ( ( ( 1 + ε ) * u ) + ( 3 * v ) ) * ( ( p * M ) * M ) ) ) ) ∧ ( ( j₀' ≤ ( ( ( ε * u ) + ( 3 * v ) ) * ( p * M ) ) ) ) ∧ ( ( j₁' ≤ ( ( ( ε * u ) + ( 3 * v ) ) * ( ( p * M ) * M ) ) ) ) )
```

### `normalized_profiles_step` · `OAI.Paper320.normalized_profiles_step`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r ε : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 ≤ r ) ) , ∀ ( _ : ( ( r / M ) ≤ ε ) ) , ∀ ( _ : ( ( 16 / M ) ≤ ε ) ) , ∀ ( s₀ s₁ j₀ j₁ s₀' s₁' j₀' j₁' : ℝ ) , let N := ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) ; let K := ( Max.max ( j₀ / ( M ^ n ) ) ( j₁ / ( M ^ ( n + 1 ) ) ) ) ; ∀ ( _ : ( 0 ≤ s₀ ) ) , ∀ ( _ : ( 0 ≤ j₀ ) ) , ∀ ( _ : ( s₀' ≤ ( ( ( 16 * s₀ ) + s₁ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( s₁' ≤ ( ( ( M ^ 2 ) * s₀ ) + ( r * s₁ ) ) ) ) , ∀ ( _ : ( j₀' ≤ ( ( 16 * s₀ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( j₁' ≤ ( ( ( M ^ 2 ) * j₀ ) + ( r * s₁ ) ) ) ) , ( ( ( Max.max ( s₀' / ( M ^ ( n + 1 ) ) ) ( s₁' / ( M ^ ( ( n + 1 ) + 1 ) ) ) ) ≤ ( ( ( 1 + ε ) * N ) + ( 3 * K ) ) ) ∧ ( ( Max.max ( j₀' / ( M ^ ( n + 1 ) ) ) ( j₁' / ( M ^ ( ( n + 1 ) + 1 ) ) ) ) ≤ ( ( ε * N ) + ( 3 * K ) ) ) )
```

Grammar regression for ProfileArithmetic: 600/600 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## QuantitativeProfiles

SHA-256 of the checked page: `54c733455a5f924b6c62f60f2484330406673709fe6b69287d73ea8db80af5c4`
SHA-256 of the Lean files that declare its statements: `73c7a9c3e5b39491ce965e4e10bdcaa477e24111b6eed43fa25c5467fe0b2c36`

### `quantitative_profile_bounds` · `OAI.Paper320.quantitative_profile_bounds`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d L M r : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( ( ( ( ( Max.max r 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) ) ) , ∀ ( S J : ( ℕ → ( Bool → ℕ ) ) ) , ∀ ( _ : ( ( S 0 Bool.false ) ≤ L ) ) , ∀ ( _ : ( ( S 0 Bool.true ) ≤ ( L * M ) ) ) , ∀ ( _ : ( ( J 0 Bool.false ) = 0 ) ) , ∀ ( _ : ( ( J 0 Bool.true ) = 0 ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( S ( n + 1 ) Bool.false ) ≤ ( ( ( 16 * ( S n Bool.false ) ) + ( S n Bool.true ) ) + ( 3 * ( J n Bool.true ) ) ) ) ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( S ( n + 1 ) Bool.true ) ≤ ( ( ( M ^ 2 ) * ( S n Bool.false ) ) + ( r * ( S n Bool.true ) ) ) ) ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( J ( n + 1 ) Bool.false ) ≤ ( ( 16 * ( S n Bool.false ) ) + ( 3 * ( J n Bool.true ) ) ) ) ) ) , ∀ ( _ : ( ∀ ( n : ℕ ) , n < d → ( ( J ( n + 1 ) Bool.true ) ≤ ( ( ( M ^ 2 ) * ( J n Bool.false ) ) + ( r * ( S n Bool.true ) ) ) ) ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ( ( ( S n Bool.false ) ≤ ( ( 2 * L ) * ( M ^ n ) ) ) ∧ ( ( S n Bool.true ) ≤ ( ( 2 * L ) * ( M ^ ( n + 1 ) ) ) ) )
```

Grammar regression for QuantitativeProfiles: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Or

SHA-256 of the checked page: `51b2caef9f13ab356d7592412a5574d4c42e746927627ace05919b691358607d`
SHA-256 of the Lean files that declare its statements: `5d8f0f19d98877edc9fbdc50a0588d9eff0a09845c84cd56ff945cc70cdb5205`

### `orBits_eq_true` · `OAI.Paper320.orBits_eq_true`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ( ( ( OAI.Paper320.orBits x ) = Bool.true ) ) ↔ ( ( ∃ k : K , ( ( x k ) = Bool.true ) ) )
```

### `orBits_eq_false` · `OAI.Paper320.orBits_eq_false`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ( ( ( OAI.Paper320.orBits x ) = Bool.false ) ) ↔ ( ∀ ( k : K ) , ( ( x k ) = Bool.false ) )
```

### `orBits_zero` · `OAI.Paper320.orBits_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ( ( OAI.Paper320.orBits ( fun ( k : K ) => Bool.false ) ) = Bool.false )
```

### `orBits_flip_of_witness` · `OAI.Paper320.orBits_flip_of_witness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ∀ ( i j : K ) , ∀ ( _ : ( j ≠ i ) ) , ∀ ( _ : ( ( x j ) = Bool.true ) ) , ( ( OAI.Paper320.orBits ( OAI.Paper320.flip x ( { i } ) ) ) = ( OAI.Paper320.orBits x ) )
```

### `orCopies_zero` · `OAI.Paper320.orCopies_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I K : Type _ ) , ∀ [ Fintype K ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun ( x : I ) => Bool.false ) ) = Bool.false ) ) , ( ( OAI.Paper320.orCopies f ( fun ( p : ( K × I ) ) => Bool.false ) ) = Bool.false )
```

### `sensitivity_orCopies_le` · `OAI.Paper320.sensitivity_orCopies_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I K : Type _ ) , ∀ [ Fintype K ] , ∀ [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( S₀ S₁ : ℕ ) , ∀ ( _ : ( ∀ x : ( I → Bool ) , ( ∀ ( _ : ( ( f x ) = Bool.false ) ) , ( ( OAI.Paper320.sensitivityAt f x ) ≤ S₀ ) ) ) ) , ∀ ( _ : ( ∀ x : ( I → Bool ) , ( ∀ ( _ : ( ( f x ) = Bool.true ) ) , ( ( OAI.Paper320.sensitivityAt f x ) ≤ S₁ ) ) ) ) , ( ( OAI.Paper320.sensitivity ( fun ( x : ( ( K × I ) → Bool ) ) => ( OAI.Paper320.orCopies f x ) ) ) ≤ ( Max.max ( ( Fintype.card K ) * S₀ ) S₁ ) )
```

### `card_le_blockSensitivityAt_orBits_zero` · `OAI.Paper320.card_le_blockSensitivityAt_orBits_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ( ( Fintype.card K ) ≤ ( OAI.Paper320.blockSensitivityAt ( fun ( x : ( K → Bool ) ) => ( OAI.Paper320.orBits x ) ) ( fun _ => Bool.false ) ) )
```

### `blockSensitivityAt_orCopies_zero` · `OAI.Paper320.blockSensitivityAt_orCopies_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I K : Type _ ) , ∀ [ Fintype K ] , ∀ [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ( ( ( Fintype.card K ) * ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( fun ( x : ( ( K × I ) → Bool ) ) => ( OAI.Paper320.orCopies f x ) ) ( fun _ => Bool.false ) ) )
```

Grammar regression for Or: 798/798 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Reindex

SHA-256 of the checked page: `ef21acc6eabb15c0b33b8ae6ade5fa65d6d86a4e7795adb9dc9db50d8b5a65ce`
SHA-256 of the Lean files that declare its statements: `0d6c7df6fc03ebcfde050977f1f02fa88e8c34de4fd9ab05cdd13c069e4244a1`

### `flip_reindex` · `OAI.Paper320.flip_reindex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( x : ( J → Bool ) ) , ∀ ( B : ( Finset I ) ) , ( ( fun i => ( OAI.Paper320.flip x ( Finset.map ( Equiv.toEmbedding e ) B ) ( e i ) ) ) = ( OAI.Paper320.flip ( fun i => ( x ( e i ) ) ) B ) )
```

### `flip_reindex_singleton` · `OAI.Paper320.flip_reindex_singleton`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( x : ( J → Bool ) ) , ∀ ( i : I ) , ( ( fun a => ( OAI.Paper320.flip x ( { ( e i ) } ) ( e a ) ) ) = ( OAI.Paper320.flip ( fun a => ( x ( e a ) ) ) ( { i } ) ) )
```

### `reindex_symm` · `OAI.Paper320.reindex_symm`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.reindex ( Equiv.symm e ) ( OAI.Paper320.reindex e f ) ) = f )
```

### `sensitivityAt_reindex` · `OAI.Paper320.sensitivityAt_reindex`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.sensitivityAt ( OAI.Paper320.reindex e f ) x ) = ( OAI.Paper320.sensitivityAt f ( fun i => ( x ( e i ) ) ) ) )
```

### `sensitivity_reindex` · `OAI.Paper320.sensitivity_reindex`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.reindex e f ) ) = ( OAI.Paper320.sensitivity f ) )
```

### `blockSensitivityAt_le_reindex` · `OAI.Paper320.blockSensitivityAt_le_reindex`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f ( fun i => ( x ( e i ) ) ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.reindex e f ) x ) )
```

### `blockSensitivityAt_reindex` · `OAI.Paper320.blockSensitivityAt_reindex`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.reindex e f ) x ) = ( OAI.Paper320.blockSensitivityAt f ( fun i => ( x ( e i ) ) ) ) )
```

### `blockSensitivity_reindex` · `OAI.Paper320.blockSensitivity_reindex`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( J : Type _ ) [ Fintype I ] [ Fintype J ] , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity ( OAI.Paper320.reindex e f ) ) = ( OAI.Paper320.blockSensitivity f ) )
```

Grammar regression for Reindex: 797/797 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Construction

SHA-256 of the checked page: `7347b5363cf0d86c9a1625918239948ba39e1e3c3c5f9f5c982b95848e912009`
SHA-256 of the Lean files that declare its statements: `a52ee88e665301a0fd9d84953f75dc95422feb506f19046ff0f42703cb2b06a9`

### `construction_base_nested` · `OAI.Paper320.construction_base_nested`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ( OAI.Paper320.NestedFamily ( OAI.Paper320.constructionBase d M ( d + 1 ) ) )
```

### `construction_base_zero` · `OAI.Paper320.construction_base_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( q : ( Fin ( 1 + d ) ) ) , ( ( OAI.Paper320.constructionBase d M ( 1 + d ) q ( fun _ => Bool.false ) ) = Bool.false )
```

### `construction_base_blocks` · `OAI.Paper320.construction_base_blocks`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( b : ( Fin M ) ) , let I := ( Finset.filter ( fun p => ( ( Prod.fst p ) = b ) ) Finset.univ ) ; ∀ ( q : ( Fin ( 1 + d ) ) ) , ( ( OAI.Paper320.constructionBase d M ( 1 + d ) q ( OAI.Paper320.flip ( fun _ => Bool.false ) I ) ) = Bool.true )
```

### `terminalPredicate_zero` · `OAI.Paper320.terminalPredicate_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( OAI.Paper320.terminalPredicate d T A ( fun _ => Bool.false ) ) = Bool.false )
```

### `terminalPredicate_blocks` · `OAI.Paper320.terminalPredicate_blocks`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex ( ( 2 * ( M ^ 2 ) ) + 1 ) ( Fin M ) d ) ) , ( ( OAI.Paper320.terminalPredicate d T A ( OAI.Paper320.flip ( fun _ => Bool.false ) ( ir_named% OAI.Paper320.towerBlocks [r] r ( fun j => ( Finset.filter ( fun p => ( ( Prod.fst p ) = j ) ) Finset.univ ) ) d b ) ) ) = Bool.true )
```

### `terminalPredicate_blockSensitivity` · `OAI.Paper320.terminalPredicate_blockSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( M * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.terminalPredicate d T A ) ( fun _ => Bool.false ) ) )
```

### `construction_profiles` · `OAI.Paper320.construction_profiles`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ( ( ( ( Max.max r 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) ) ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , let K := ( OAI.Paper320.towerFamily ( OAI.Paper320.RegularTournament.toTournament T ) ( OAI.Paper320.GoodLabeling.label A ) ( OAI.Paper320.constructionBase d M ) n ( IRStatement.natSub ( d + 1 ) n ) ) ; ( ( ( OAI.Paper320.sideSensitivity K Bool.false ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ n ) ) ) ∧ ( ( OAI.Paper320.sideSensitivity K Bool.true ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( n + 1 ) ) ) ) )
```

### `terminalPredicate_sensitivityAt` · `OAI.Paper320.terminalPredicate_sensitivityAt`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , let K := ( OAI.Paper320.terminalPredicate d T A ) ; ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ( ( ( ( Max.max r 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) ) ) , ( ∀ ( x : ( ( OAI.Paper320.ConstructionCoordinates d M r d ) → Bool ) ) , ∀ ( _ : ( ( K x ) = Bool.false ) ) , ( ( OAI.Paper320.sensitivityAt K x ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ d ) ) ) ) ∧ ( ∀ ( x : ( ( OAI.Paper320.ConstructionCoordinates d M r d ) → Bool ) ) , ∀ ( _ : ( ( K x ) = Bool.true ) ) , ( ( OAI.Paper320.sensitivityAt K x ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) ) )
```

### `finalBoolean_zero` · `OAI.Paper320.finalBoolean_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( OAI.Paper320.finalBoolean d T A ( fun _ => Bool.false ) ) = Bool.false )
```

### `finalBoolean_sensitivity` · `OAI.Paper320.finalBoolean_sensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ( ( ( ( Max.max r 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) ) ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.finalBoolean d T A ) ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) )
```

### `finalBoolean_blockSensitivity` · `OAI.Paper320.finalBoolean_blockSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.finalBoolean d T A ) ( fun _ => Bool.false ) ) )
```

### `final_coordinates_card` · `OAI.Paper320.final_coordinates_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M r : ℕ ) , ( ( Fintype.card ( ( Fin M ) × ( OAI.Paper320.ConstructionCoordinates d M r d ) ) ) = ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * r ) ^ d ) ) )
```

### `finalWitness_zero` · `OAI.Paper320.finalWitness_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( OAI.Paper320.finalWitness d T A ( fun _ => Bool.false ) ) = Bool.false )
```

### `finalWitness_sensitivity` · `OAI.Paper320.finalWitness_sensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( ( ( ( ( Max.max r 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) ) ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.finalWitness d T A ) ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) )
```

### `finalWitness_blockSensitivity` · `OAI.Paper320.finalWitness_blockSensitivity`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ∀ ( _ : ( 0 < r ) ) , ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.finalWitness d T A ) ( fun _ => Bool.false ) ) )
```

### `constructionDimension_pos` · `OAI.Paper320.constructionDimension_pos`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M r : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 < r ) ) , ( 0 < ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * r ) ^ d ) ) )
```

Grammar regression for Construction: 1599/1599 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## LabelingConstraints

SHA-256 of the checked page: `c709f5811a7f697e47863cdffd8132873938573ecb07da735fc7f3c397c02c58`
SHA-256 of the Lean files that declare its statements: `c77d67a0e6eff405f6590f881b8139aa019bbdc78d7a0d819062eff230ef4fdd`

### `mem_internalEdges` · `OAI.Paper320.Tournament.mem_internalEdges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ∀ ( p : ( ( Fin k ) × ( Fin k ) ) ) , ( ( p ∈ ( OAI.Paper320.Tournament.internalEdges T I ) ) ) ↔ ( ( ( ( ( Prod.fst p ) ∈ I ) ∧ ( ( Prod.snd p ) ∈ I ) ) ) ∧ ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( Prod.fst p ) ( Prod.snd p ) ) ) )
```

### `labelingConstraint_iff` · `OAI.Paper320.Tournament.labelingConstraint_iff`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( α β : Type _ ) , ∀ [ Nonempty α ] , ∀ ( s : ( Finset α ) ) , ∀ ( v : ( α → ( Fin k ) ) ) , ∀ ( m : ( α → β ) ) , ∀ ( _ : ( Function.Injective v ) ) , ∀ ( A : ( ( ( Fin k ) × ( Fin k ) ) → β ) ) , ( ∀ i ∈ s , ∀ j ∈ s , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( v i ) ( v j ) ) ) , ( ( A ( ( v i ) , ( v j ) ) ) = ( m j ) ) ) ↔ ( ∀ p ∈ ( OAI.Paper320.Tournament.internalEdges T ( Finset.image v s ) ) , ( ( A p ) = ( m ( Function.invFun v ( Prod.snd p ) ) ) ) )
```

Grammar regression for LabelingConstraints: 199/199 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## FixedCoordinates

SHA-256 of the checked page: `af84a662fa0a75f9b8a875166f2880e229b7b88bfb19c3ffe9e39c446e88f1d2`
SHA-256 of the Lean files that declare its statements: `eb0690f554fc8bc788372e663ee87e1206488c9e70ad0e01dc2296d420835416`

### `card_fixedCoordinates` · `OAI.Paper320.card_fixedCoordinates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( α : Type _ ) ( β : Type _ ) [ Fintype α ] [ Fintype β ] , ∀ [ DecidableEq α ] , ∀ ( s : ( Finset α ) ) , ∀ ( v : ( α → β ) ) , ∀ [ DecidablePred ( fun ( f : ( α → β ) ) => ( ∀ i ∈ s , ( ( f i ) = ( v i ) ) ) ) ] , ( ( Finset.card ( Finset.filter ( fun ( f : ( α → β ) ) => ( ∀ i ∈ s , ( ( f i ) = ( v i ) ) ) ) Finset.univ ) ) = ( ( Fintype.card β ) ^ ( IRStatement.natSub ( Fintype.card α ) ( Finset.card s ) ) ) )
```

Grammar regression for FixedCoordinates: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## LabelingEvents

SHA-256 of the checked page: `d6d3790707e9e1ff13592d083d0d28da84dcf03823d4c3a1f50aa234afbd6604`
SHA-256 of the Lean files that declare its statements: `e6074b0cfbcd671e0eda22f1a20db8cda564a06c7e9d94ca31717373ad6eeaa4`

### `mem_labelingEvent_iff` · `OAI.Paper320.Tournament.mem_labelingEvent_iff`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ∀ ( A : ( ( ( Fin k ) × ( Fin k ) ) → ( Fin r ) ) ) , ∀ ( _ : ( Function.Injective v ) ) , ( ( A ∈ ( OAI.Paper320.Tournament.labelingEvent T v m ) ) ) ↔ ( ∀ ( i j : ( Fin n ) ) , ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( v i ) ( v j ) ) ) , ( ( A ( ( v i ) , ( v j ) ) ) = ( m j ) ) )
```

### `labelingEvent_eq` · `OAI.Paper320.Tournament.labelingEvent_eq`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ [ NeZero n ] , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ∀ ( _ : ( Function.Injective v ) ) , ( ( OAI.Paper320.Tournament.labelingEvent T v m ) = ( Finset.filter ( fun A => ( ∀ p ∈ ( OAI.Paper320.Tournament.internalEdges T ( Finset.image v Finset.univ ) ) , ( ( A p ) = ( m ( Function.invFun v ( Prod.snd p ) ) ) ) ) ) Finset.univ ) )
```

### `card_labelingEvent` · `OAI.Paper320.Tournament.card_labelingEvent`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ [ NeZero n ] , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ∀ ( _ : ( Function.Injective v ) ) , ( ( Finset.card ( OAI.Paper320.Tournament.labelingEvent T v m ) ) = ( r ^ ( IRStatement.natSub ( k * k ) ( Nat.choose n 2 ) ) ) )
```

### `card_labelingEvent_le` · `OAI.Paper320.Tournament.card_labelingEvent_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ [ NeZero n ] , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ( ( Finset.card ( OAI.Paper320.Tournament.labelingEvent T v m ) ) ≤ ( r ^ ( IRStatement.natSub ( k * k ) ( Nat.choose n 2 ) ) ) )
```

### `labelingEvent_subset_bad` · `OAI.Paper320.Tournament.labelingEvent_subset_bad`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ( ( OAI.Paper320.Tournament.labelingEvent T v m ) ≤ ( OAI.Paper320.Tournament.badLabelings T n r ) )
```

### `card_badLabelings_le` · `OAI.Paper320.Tournament.card_badLabelings_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ [ NeZero n ] , ( ( Finset.card ( OAI.Paper320.Tournament.badLabelings T n r ) ) ≤ ( ( ( k ^ n ) * ( r ^ n ) ) * ( r ^ ( IRStatement.natSub ( k * k ) ( Nat.choose n 2 ) ) ) ) )
```

Grammar regression for LabelingEvents: 598/598 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## LabelingBounds

SHA-256 of the checked page: `0a8515e29ada98d9435def1238b27f835eb92d556c1b7951e5133a08ff7c895b`
SHA-256 of the Lean files that declare its statements: `5bc7f0b0fdc411291c0c74723246bb665ab77a82617c80c4ca6963907efa7eb9`

### `le_ceil_sqrt_sq` · `OAI.Paper320.le_ceil_sqrt_sq`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ( M ≤ ( ( Nat.ceil ( Real.sqrt M ) ) ^ 2 ) )
```

### `labeling_space_large` · `OAI.Paper320.labeling_space_large`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∀ ( M : ℕ ) , 3 ≤ M → ( 120 ≤ ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) )
```

Grammar regression for LabelingBounds: 199/199 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## LabelingEstimate

SHA-256 of the checked page: `cdb00c18c94825f84caf952bc70198338b0b50fb5717ef28b4b4351b3513ac5a`
SHA-256 of the Lean files that declare its statements: `179cf497c4b21e0912be725f12d4d34e6b5a7dd56b138f10c52efd9610fc6d4f`

### `labeling_union_bound_numerator` · `OAI.Paper320.labeling_union_bound_numerator`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( _ : ( 3 ≤ M ) ) , ∀ ( _ : ( M ≤ ( r ^ 2 ) ) ) , ( ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 16 ) * ( M ^ 20 ) ) ≤ ( ( 3 ^ 16 ) * ( r ^ 104 ) ) )
```

### `labeling_union_bound_constant` · `OAI.Paper320.labeling_union_bound_constant`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∀ ( M : ℕ ) , 3 ≤ M → ( ( 3 ^ 16 ) < ( M ^ 20 ) ) )
```

### `labeling_power_bound` · `OAI.Paper320.labeling_power_bound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( _ : ( 3 ≤ M ) ) , ∀ ( _ : ( M ≤ ( r ^ 2 ) ) ) , ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 16 ) < ( r ^ 104 ) )
```

### `labeling_union_bound_real` · `OAI.Paper320.labeling_union_bound_real`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( _ : ( 3 ≤ M ) ) , ∀ ( _ : ( M ≤ ( r ^ 2 ) ) ) , ( ( ( ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 16 ) / ( r ^ 104 ) ) : ℝ ) ≤ ( ( ( 3 ^ 16 ) / ( M ^ 20 ) ) : ℝ ) ) ∧ ( ( ( ( 3 ^ 16 ) / ( M ^ 20 ) ) : ℝ ) < ( 1 : ℝ ) ) )
```

### `labeling_sqrt_expression` · `OAI.Paper320.labeling_sqrt_expression`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ( ( ( ( 3 * ( M ^ 2 ) ) ^ 16 ) / ( ( Real.sqrt M ) ^ 104 ) ) = ( ( 3 ^ 16 ) / ( M ^ 20 ) ) )
```

### `labeling_source_estimate` · `OAI.Paper320.labeling_source_estimate`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∀ ( M : ℕ ) , 3 ≤ M → ( ( ( ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 16 ) / ( ( Nat.ceil ( Real.sqrt M ) ) ^ 104 ) ) : ℝ ) ≤ ( ( ( ( 3 * ( M ^ 2 ) ) ^ 16 ) / ( ( Real.sqrt M ) ^ 104 ) ) : ℝ ) ) ∧ ( ( ( ( ( ( 3 * ( M ^ 2 ) ) ^ 16 ) / ( ( Real.sqrt M ) ^ 104 ) ) : ℝ ) = ( ( ( 3 ^ 16 ) / ( M ^ 20 ) ) : ℝ ) ) ∧ ( ( ( ( 3 ^ 16 ) / ( M ^ 20 ) ) : ℝ ) < ( 1 : ℝ ) ) ) ) )
```

Grammar regression for LabelingEstimate: 599/599 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## TournamentCyclic

SHA-256 of the checked page: `4ef55463c0ea388ee6021938685b36f4baf6c79d6495681ae5dadbdd84e875da`
SHA-256 of the Lean files that declare its statements: `1863e3ac8ecb9919b8cc4c1b2109dda13913bbf9d8c023ed46a403d681e01b05`

### `cyclicTournament_outdegree` · `OAI.Paper320.cyclicTournament_outdegree`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( a : ℕ ) , ∀ ( i : ( Fin ( ( 2 * a ) + 1 ) ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * a ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph ( OAI.Paper320.cyclicTournament a ) ) i x ) ) Finset.univ ) ) = a )
```

Grammar regression for TournamentCyclic: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Labeling

SHA-256 of the checked page: `4d267ba62fdec2c576717df01ff71bc9e2aa6c51233018947bae4ea36ef27b27`
SHA-256 of the Lean files that declare its statements: `e67f0a604abc105860449b6a65022ed2bcc95e63508bce54ee2ea9a8ffc13492`

### `goodLabeling_exists_of_power_bound` · `OAI.Paper320.Tournament.goodLabeling_exists_of_power_bound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( _ : ( 0 < r ) ) , ∀ ( _ : ( 120 ≤ ( k * k ) ) ) , ∀ ( _ : ( ( k ^ 16 ) < ( r ^ 104 ) ) ) , ( Nonempty ( OAI.Paper320.GoodLabeling T r ) )
```

### `goodLabeling_exists` · `OAI.Paper320.goodLabeling_exists`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℕ ) , ∀ ( _ : ( 3 ≤ M ) ) , ∀ ( _ : ( M ≤ ( r ^ 2 ) ) ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ( Nonempty ( OAI.Paper320.GoodLabeling T r ) )
```

### `regular_goodLabeling_exists` · `OAI.Paper320.regular_goodLabeling_exists`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∀ ( M : ℕ ) , 3 ≤ M → ( Nonempty ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament ( OAI.Paper320.regularCyclicTournament M ) ) ( Nat.ceil ( Real.sqrt M ) ) ) ) )
```

### `good_on_subset` · `OAI.Paper320.GoodLabeling.good_on_subset`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling T r ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ∀ ( m : ( I → ( Fin r ) ) ) , ( ∃ i : ( Fin k ) , ( ( i ∈ I ) ) ∧ ( ( ∃ j : ( Fin k ) , ( ∃ ( hj : ( j ∈ I ) ) , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( OAI.Paper320.GoodLabeling.label A i j ) ≠ ( m ( ⟨ j , by ( try simp only [ IRStatement.natSub , IRStatement.natDiv ] at * ) ; first | assumption | exact ⟨ _ , rfl ⟩ | omega | simp ⟩ ) ) ) ) ) ) ) )
```

Grammar regression for Labeling: 400/400 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## ParameterBounds

SHA-256 of the checked page: `a5e7c2e7b3cff12752af5563c4ef504ec5b4c13a8cb7d7027bfcdd24c9b556ee`
SHA-256 of the Lean files that declare its statements: `897def18cb656dfae5c6cb02c2df0a1f6264bc98f27a239404fa740d0854dd0c`

### `parameter_ge_eighty_one` · `OAI.Paper320.parameter_ge_eighty_one`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( _ : ( 1 ≤ d ) ) , ∀ ( _ : ( ( 9 ^ ( d + 1 ) ) ≤ M ) ) , ( 81 ≤ M )
```

### `ceil_sqrt_max_le_two_sqrt` · `OAI.Paper320.ceil_sqrt_max_le_two_sqrt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∀ ( M : ℕ ) , 81 ≤ M → ( ( Max.max ( Nat.ceil ( Real.sqrt M ) ) 16 ) ≤ ( 2 * ( Real.sqrt M ) ) ) )
```

### `parameter_sqrt_lower` · `OAI.Paper320.parameter_sqrt_lower`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ( ∀ ( M : ℕ ) , ( 9 ^ ( d + 1 ) ) ≤ M → ( ( 3 ^ ( d + 1 ) ) ≤ ( Real.sqrt M ) ) )
```

### `parameter_epsilon_budget` · `OAI.Paper320.parameter_epsilon_budget`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( _ : ( 1 ≤ d ) ) , ∀ ( _ : ( ( 9 ^ ( d + 1 ) ) ≤ M ) ) , ( ( ( ( ( Max.max ( Nat.ceil ( Real.sqrt M ) ) 16 ) / M ) * ( 3 ^ ( d + 1 ) ) ) : ℝ ) ≤ ( 2 : ℝ ) )
```

### `parameter_epsilon_le` · `OAI.Paper320.parameter_epsilon_le`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( _ : ( 1 ≤ d ) ) , ∀ ( _ : ( ( 9 ^ ( d + 1 ) ) ≤ M ) ) , ( ( ( ( Max.max ( Nat.ceil ( Real.sqrt M ) ) 16 ) / M ) : ℝ ) ≤ ( ( 2 / ( 3 ^ ( d + 1 ) ) ) : ℝ ) )
```

### `parameter_epsilon_sqrt` · `OAI.Paper320.parameter_epsilon_sqrt`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( _ : ( 1 ≤ d ) ) , ∀ ( _ : ( ( 9 ^ ( d + 1 ) ) ≤ M ) ) , ( ( ( ( Max.max ( Nat.ceil ( Real.sqrt M ) ) 16 ) / M ) ≤ ( 2 / ( Real.sqrt M ) ) ) ∧ ( ( 2 / ( Real.sqrt M ) ) ≤ ( 2 / ( 3 ^ ( d + 1 ) ) ) ) )
```

Grammar regression for ParameterBounds: 596/596 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Iterates

SHA-256 of the checked page: `f9c01e954ce5a76f560c64f8a40d9a77211521919ab4efa6d0b698b65ddafc20`
SHA-256 of the Lean files that declare its statements: `b1b8f06ce5793e2de719c3d68bb33691f1152e32c9498ca7e0121dd38294b894`

### `iterateCompose_one` · `OAI.Paper320.iterateCompose_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( OAI.Paper320.IterateCoord I 1 ) → Bool ) ) , ( ( OAI.Paper320.iterateCompose f 1 x ) = ( f ( fun i => ( x ( i , () ) ) ) ) )
```

### `iterateCompose_zero` · `OAI.Paper320.iterateCompose_zero`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.iterateCompose f m ( fun _ => Bool.false ) ) = Bool.false )
```

### `iterateCoord_card` · `OAI.Paper320.iterateCoord_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( m : ℕ ) , ( ( Fintype.card ( OAI.Paper320.IterateCoord I m ) ) = ( ( Fintype.card I ) ^ m ) )
```

### `sensitivity_iterateCompose_le` · `OAI.Paper320.sensitivity_iterateCompose_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.iterateCompose f m ) ) ≤ ( ( OAI.Paper320.sensitivity f ) ^ m ) )
```

### `blockSensitivityAt_iterateCompose_zero` · `OAI.Paper320.blockSensitivityAt_iterateCompose_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( m : ℕ ) , ( ( ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ^ m ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.iterateCompose f m ) ( fun _ => Bool.false ) ) )
```

### `iterateFin_zero` · `OAI.Paper320.iterateFin_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.iterateFin f m ( fun _ => Bool.false ) ) = Bool.false )
```

### `sensitivity_iterateFin_le` · `OAI.Paper320.sensitivity_iterateFin_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.sensitivity ( OAI.Paper320.iterateFin f m ) ) ≤ ( ( OAI.Paper320.sensitivity f ) ^ m ) )
```

### `blockSensitivityAt_iterateFin_zero` · `OAI.Paper320.blockSensitivityAt_iterateFin_zero`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( m : ℕ ) , ( ( ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ^ m ) ≤ ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.iterateFin f m ) ( fun _ => Bool.false ) ) )
```

### `nonconstant_of_blockSensitivityAt_pos` · `OAI.Paper320.nonconstant_of_blockSensitivityAt_pos`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( 0 < ( OAI.Paper320.blockSensitivityAt f x ) ) ) , ( ∃ y z : ( I → Bool ) , ( ( f y ) ≠ ( f z ) ) )
```

### `iterateFin_nonconstant` · `OAI.Paper320.iterateFin_nonconstant`

- The body begins with Setting A; the check reads the setting's text in place of the mark
- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( _ : ( 0 < ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ) , ∀ ( m : ℕ ) , ( ∃ x y : ( ( Fin ( ( Fintype.card I ) ^ m ) ) → Bool ) , ( ( OAI.Paper320.iterateFin f m x ) ≠ ( OAI.Paper320.iterateFin f m y ) ) )
```

Grammar regression for Iterates: 998/998 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## ConstructedSeed

SHA-256 of the checked page: `e61568df023253c2a12bafd741a7661e88dbb5ce4fa2ab950a19644caccc9186`
SHA-256 of the Lean files that declare its statements: `51681e33d24c9d1ec3e0a0cbd5db9beaad1b92f793cc9ad7f0d7d0a74f7723a4`

### `construction_label_count_pos` · `OAI.Paper320.construction_label_count_pos`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ( 0 < ( Nat.ceil ( Real.sqrt M ) ) )
```

### `exists_constructed_seed` · `OAI.Paper320.exists_constructed_seed`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( _ : ( 1 ≤ d ) ) , ∀ ( _ : ( ( 9 ^ ( d + 1 ) ) ≤ M ) ) , ( ∃ f : ( ( ( Fin ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * ( Nat.ceil ( Real.sqrt M ) ) ) ^ d ) ) ) → Bool ) → Bool ) , ( ( 0 < ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * ( Nat.ceil ( Real.sqrt M ) ) ) ^ d ) ) ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * ( Nat.ceil ( Real.sqrt M ) ) ) ^ d ) ) ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( ( OAI.Paper320.sensitivity f ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) ) ) ∧ ( ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) ≤ ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ) ) ) ) )
```

Grammar regression for ConstructedSeed: 199/199 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## DividedProfiles

SHA-256 of the checked page: `b0a9e372f01e6e777b29045ec112d9c0fb163da7057fe3c3be14b96f53554c17`
SHA-256 of the Lean files that declare its statements: `4861be6bcdf33d9ed7c6cd99268fee9d6653a0e4bd939fd0b9cd5189d35b7f14`

### `divided_profiles_step` · `OAI.Paper320.divided_profiles_step`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r : ℝ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( 0 ≤ r ) ) , ∀ ( s₀ s₁ j₀ j₁ s₀' s₁' j₀' j₁' : ℝ ) , let N := ( Max.max ( s₀ / ( M ^ n ) ) ( s₁ / ( M ^ ( n + 1 ) ) ) ) ; let K := ( Max.max ( j₀ / ( M ^ n ) ) ( j₁ / ( M ^ ( n + 1 ) ) ) ) ; ∀ ( _ : ( s₀' ≤ ( ( ( 16 * s₀ ) + s₁ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( s₁' ≤ ( ( ( M ^ 2 ) * s₀ ) + ( r * s₁ ) ) ) ) , ∀ ( _ : ( j₀' ≤ ( ( 16 * s₀ ) + ( 3 * j₁ ) ) ) ) , ∀ ( _ : ( j₁' ≤ ( ( ( M ^ 2 ) * j₀ ) + ( r * s₁ ) ) ) ) , ( ( ( ( s₁' / ( M ^ ( n + 2 ) ) ) ≤ ( ( 1 + ( r / M ) ) * N ) ) ) ∧ ( ( ( s₀' / ( M ^ ( n + 1 ) ) ) ≤ ( ( ( 1 + ( 16 / M ) ) * N ) + ( 3 * K ) ) ) ) ∧ ( ( ( j₁' / ( M ^ ( n + 2 ) ) ) ≤ ( ( ( r / M ) * N ) + K ) ) ) ∧ ( ( ( j₀' / ( M ^ ( n + 1 ) ) ) ≤ ( ( ( 16 / M ) * N ) + ( 3 * K ) ) ) ) )
```

Grammar regression for DividedProfiles: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## FiniteDepthError

SHA-256 of the checked page: `dcdc40ea005019708da2f226589fb9d34b013e6a9771685e0cd33d1f6abf24f4`
SHA-256 of the Lean files that declare its statements: `2473f9b6256eab04c43601777dc2a0c835f22ac3fa6541c5585f75805041e15d`

### `three_pow_linear_lower` · `OAI.Paper320.three_pow_linear_lower`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( n : ℕ ) , ( ( ( 2 * n ) + 1 ) ≤ ( 3 ^ n ) )
```

### `finite_depth_error_fraction` · `OAI.Paper320.finite_depth_error_fraction`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε : ℝ ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( ( ( ε * ( ( ( 3 / 2 ) * ( ( 3 ^ n ) - 1 ) ) - n ) ) : ℝ ) ≤ ( ( ( ( ( 3 ^ ( n + 1 ) ) - 3 ) - ( 2 * n ) ) / ( 3 ^ ( d + 1 ) ) ) : ℝ ) ) ∧ ( ( ( ( ( ( 3 ^ ( n + 1 ) ) - 3 ) - ( 2 * n ) ) / ( 3 ^ ( d + 1 ) ) ) : ℝ ) < ( 1 : ℝ ) ) )
```

### `comparisonV_step_bound` · `OAI.Paper320.comparisonV_step_bound`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( n : ℕ ) , ∀ ( _ : ( n ≤ d ) ) , ∀ ( ε L : ℝ ) , ∀ ( _ : ( 0 ≤ ε ) ) , ∀ ( _ : ( 0 ≤ L ) ) , ∀ ( _ : ( ( ε * ( 3 ^ ( d + 1 ) ) ) ≤ 2 ) ) , ( ( ( OAI.Paper320.comparisonV ε L ( n + 1 ) ) ≤ ( ( ( 2 * ε ) * L ) + ( ( ( 3 * ε ) * L ) * ( ( 3 ^ n ) - 1 ) ) ) ) ∧ ( ( ( ( 2 * ε ) * L ) + ( ( ( 3 * ε ) * L ) * ( ( 3 ^ n ) - 1 ) ) ) = ( ( ε * L ) * ( ( 3 ^ ( n + 1 ) ) - 1 ) ) ) )
```

Grammar regression for FiniteDepthError: 299/299 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## HammingSource

SHA-256 of the checked page: `acb6454ff622508e33cb517f4554fd3b6a27b3e63a3f2c17975e727e05674534`
SHA-256 of the Lean files that declare its statements: `a521136d05a1a5587745e3e2af9b04c37b8d90d396fec5578f086528fc6c9671`

### `nearestDistance_flip_le_add_one` · `OAI.Paper320.nearestDistance_flip_le_add_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.nearestDistance centers ( OAI.Paper320.flip x ( { i } ) ) ) ≤ ( ( OAI.Paper320.nearestDistance centers x ) + 1 ) )
```

### `nearestDistance_flip_abs_le_one` · `OAI.Paper320.nearestDistance_flip_abs_le_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( i : I ) , ( ( abs ( ( ( OAI.Paper320.nearestDistance centers x ) : ℤ ) - ( ( OAI.Paper320.nearestDistance centers ( OAI.Paper320.flip x ( { i } ) ) ) : ℤ ) ) ) ≤ 1 )
```

Grammar regression for HammingSource: 200/200 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## UniformCoordinates

SHA-256 of the checked page: `2ca4ff79ce75460386587b8399ec02d9548a2b908533186a304970be95ebb29f`
SHA-256 of the Lean files that declare its statements: `3ae43fcffd45a0216540d4fc8e21e58e08adf401e60299b3c2a0f4af641d76ce`

### `uniform_fixedCoordinates_probability` · `OAI.Paper320.uniform_fixedCoordinates_probability`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( α : Type _ ) ( β : Type _ ) [ Fintype α ] [ Fintype β ] , ∀ [ DecidableEq α ] , ∀ [ Nonempty β ] , ∀ ( s : ( Finset α ) ) , ∀ ( v : ( α → β ) ) , ( ( ENNReal.toReal ( ( PMF.toOuterMeasure ( PMF.uniformOfFintype ( α → β ) ) ) { f : ( α → β ) | ( ∀ i ∈ s , ( ( f i ) = ( v i ) ) ) } ) ) = ( 1 / ( ( Fintype.card β ) ^ ( Finset.card s ) ) ) )
```

Grammar regression for UniformCoordinates: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## LabelingProbability

SHA-256 of the checked page: `b58ed129d4099a98925b4c776248f6e658e642f54730924ed01c9e225fd9aac5`
SHA-256 of the Lean files that declare its statements: `9acefc1083d73e4f5903f09e8b4f5d9b6c1b132edf631b1039b41b3417dd01a3`

### `labelingEvent_probability` · `OAI.Paper320.Tournament.labelingEvent_probability`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ [ NeZero r ] , ∀ [ NeZero n ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ∀ ( _ : ( Function.Injective v ) ) , ( ( ENNReal.toReal ( ( PMF.toOuterMeasure ( PMF.uniformOfFintype ( ( ( Fin k ) × ( Fin k ) ) → ( Fin r ) ) ) ) ( SetLike.coe ( OAI.Paper320.Tournament.labelingEvent T v m ) ) ) ) = ( 1 / ( r ^ ( Nat.choose n 2 ) ) ) )
```

### `badLabelings_probability_le` · `OAI.Paper320.Tournament.badLabelings_probability_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ [ NeZero r ] , ∀ [ NeZero n ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( _ : ( ( Nat.choose n 2 ) ≤ ( k * k ) ) ) , ( ( ENNReal.toReal ( ( PMF.toOuterMeasure ( PMF.uniformOfFintype ( ( ( Fin k ) × ( Fin k ) ) → ( Fin r ) ) ) ) ( SetLike.coe ( OAI.Paper320.Tournament.badLabelings T n r ) ) ) ) ≤ ( ( ( k ^ n ) * ( r ^ n ) ) / ( r ^ ( Nat.choose n 2 ) ) ) )
```

### `bad_sixteen_probability_le` · `OAI.Paper320.Tournament.bad_sixteen_probability_le`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ [ NeZero r ] , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( _ : ( 120 ≤ ( k * k ) ) ) , ( ( ENNReal.toReal ( ( PMF.toOuterMeasure ( PMF.uniformOfFintype ( ( ( Fin k ) × ( Fin k ) ) → ( Fin r ) ) ) ) ( SetLike.coe ( OAI.Paper320.Tournament.badLabelings T 16 r ) ) ) ) ≤ ( ( k ^ 16 ) / ( r ^ 104 ) ) )
```

### `bad_source_probability_lt_one` · `OAI.Paper320.Tournament.bad_source_probability_lt_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( r : ℕ ) , ∀ [ NeZero r ] , ∀ ( M : ℕ ) , ∀ ( _ : 3 ≤ M ) , ∀ ( _ : ( M ≤ ( r ^ 2 ) ) ) , ∀ ( S : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ( ( ENNReal.toReal ( ( PMF.toOuterMeasure ( PMF.uniformOfFintype ( ( ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) × ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) → ( Fin r ) ) ) ) ( SetLike.coe ( OAI.Paper320.Tournament.badLabelings S 16 r ) ) ) ) < 1 )
```

Grammar regression for LabelingProbability: 399/399 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## PowerAmplification

SHA-256 of the checked page: `8165572f6251ede4c1e0f3134c837a322d7f3f3039c31a2f542724494d7745ad`
SHA-256 of the Lean files that declare its statements: `e498fe6c4e556a9a33f064999f71594f370484b585c47da190b831d9d74390df`

### `log_exponent_gt_two` · `OAI.Paper320.log_exponent_gt_two`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( A B : ℝ ) , ∀ ( _ : ( 1 < A ) ) , ∀ ( _ : ( ( A ^ 2 ) < B ) ) , ( 2 < ( ( Real.log B ) / ( Real.log A ) ) )
```

### `rpow_log_exponent` · `OAI.Paper320.rpow_log_exponent`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( A B : ℝ ) , ∀ ( _ : ( 1 < A ) ) , ∀ ( _ : ( 0 < B ) ) , ( ( A ^ ( ( Real.log B ) / ( Real.log A ) ) ) = B )
```

### `power_amplification` · `OAI.Paper320.power_amplification`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( _ : ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) , ∀ ( A B : ℕ ) , ∀ ( _ : ( ( OAI.Paper320.sensitivity f ) ≤ A ) ) , ∀ ( _ : ( B ≤ ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ) , ∀ ( _ : ( 1 < A ) ) , ∀ ( _ : ( ( A ^ 2 ) < B ) ) , let α := ( ( Real.log ( B : ℝ ) ) / ( Real.log ( A : ℝ ) ) ) ; ( ( 2 < α ) ) ∧ ( ( ∀ ( m : ℕ ) , ( ( 0 < ( ( Fintype.card I ) ^ m ) ) ) ∧ ( ( ( ( OAI.Paper320.iterateFin f m ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin ( ( Fintype.card I ) ^ m ) ) → Bool ) , ( ( OAI.Paper320.iterateFin f m x ) ≠ ( OAI.Paper320.iterateFin f m y ) ) ) ) ∧ ( ( ( ( ( ( OAI.Paper320.sensitivity ( OAI.Paper320.iterateFin f m ) ) ^ α ) : ℝ ) ≤ ( ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.iterateFin f m ) ( fun _ => Bool.false ) ) : ℝ ) ) ) ∧ ( ( ( ( ( B / ( A ^ 2 ) ) ^ m ) : ℝ ) ≤ ( ( ( OAI.Paper320.blockSensitivity ( OAI.Paper320.iterateFin f m ) ) / ( ( OAI.Paper320.sensitivity ( OAI.Paper320.iterateFin f m ) ) ^ 2 ) ) : ℝ ) ) ) ) ) ) ) ∧ ( ( Filter.Tendsto ( fun ( m : ℕ ) => ( ( OAI.Paper320.blockSensitivityAt ( OAI.Paper320.iterateFin f m ) ( fun _ => Bool.false ) ) : ℝ ) ) Filter.atTop Filter.atTop ) ) )
```

Grammar regression for PowerAmplification: 298/298 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## SeparationArithmetic

SHA-256 of the checked page: `f5b7df0dbaf60c7770890d5726c47232e8044242f697c21a1cfacc28007ea28e`
SHA-256 of the Lean files that declare its statements: `1c1c30e55d3614702d299e2b9d8e1f257f4547d3972dc5eb94105975b41e4c75`

### `seed_ratio_identity` · `OAI.Paper320.seed_ratio_identity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( L M k : ℝ ) , ∀ ( _ : ( L ≠ 0 ) ) , ∀ ( _ : ( M ≠ 0 ) ) , ( ( ( ( M ^ 2 ) * ( k ^ d ) ) / ( ( ( 2 * L ) * ( M ^ ( d + 1 ) ) ) ^ 2 ) ) = ( ( ( k / ( M ^ 2 ) ) ^ d ) / ( 4 * ( L ^ 2 ) ) ) )
```

### `seed_ratio_lower` · `OAI.Paper320.seed_ratio_lower`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( M : ℝ ) , ∀ ( _ : ( 0 < M ) ) , ( ( ( 2 ^ d ) / ( 4 * ( ( d + 2 ) ^ 2 ) ) ) ≤ ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) / ( ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) ^ 2 ) ) )
```

### `ratio_of_bounds` · `OAI.Paper320.ratio_of_bounds`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , let S := ( OAI.Paper320.sensitivity f ) ; ∀ ( s b : ℝ ) , ∀ ( _ : ( 0 < S ) ) , ∀ ( _ : ( S ≤ s ) ) , ∀ ( _ : ( b ≤ ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ) , ∀ ( _ : ( 0 ≤ b ) ) , ( ( b / ( s ^ 2 ) ) ≤ ( ( OAI.Paper320.blockSensitivity f ) / ( S ^ 2 ) ) )
```

### `quantitative_ratio_of_bounds` · `OAI.Paper320.quantitative_ratio_of_bounds`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( d M : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ∀ ( _ : ( ∃ x : ( I → Bool ) , ∃ y : ( I → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) , ∀ ( _ : ( ( OAI.Paper320.sensitivity f ) ≤ ( ( 2 * ( d + 2 ) ) * ( M ^ ( d + 1 ) ) ) ) ) , ∀ ( _ : ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ d ) ) ≤ ( OAI.Paper320.blockSensitivityAt f ( fun _ => Bool.false ) ) ) ) , ( ( ( ( 2 ^ d ) / ( 4 * ( ( d + 2 ) ^ 2 ) ) ) : ℝ ) ≤ ( ( ( OAI.Paper320.blockSensitivity f ) / ( ( OAI.Paper320.sensitivity f ) ^ 2 ) ) : ℝ ) )
```

### `depth_nine_ratio` · `OAI.Paper320.depth_nine_ratio`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ( ( ( 2 ^ 9 ) / ( 4 * ( ( 9 + 2 ) ^ 2 ) ) ) : ℝ ) = ( ( 128 / 121 ) : ℝ ) )
```

### `depth_nine_ratio_gt_one` · `OAI.Paper320.depth_nine_ratio_gt_one`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ( 1 : ℝ ) < ( ( 128 / 121 ) : ℝ ) )
```

### `depth_nine_seed_ratio` · `OAI.Paper320.depth_nine_seed_ratio`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℝ ) , ∀ ( _ : ( 0 < M ) ) , ( ( 128 / 121 ) ≤ ( ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 9 ) ) / ( ( 22 * ( M ^ 10 ) ) ^ 2 ) ) )
```

### `depth_nine_seed_gap` · `OAI.Paper320.depth_nine_seed_gap`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( _ : ( 0 < M ) ) , ( ( 1 < ( 22 * ( M ^ 10 ) ) ) ∧ ( ( ( 22 * ( M ^ 10 ) ) ^ 2 ) < ( ( M ^ 2 ) * ( ( ( 2 * ( M ^ 2 ) ) + 1 ) ^ 9 ) ) ) )
```

### `quantitative_ratio_tendsto` · `OAI.Paper320.quantitative_ratio_tendsto`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( Filter.Tendsto ( fun ( d : ℕ ) => ( ( ( 2 ^ d ) / ( 4 * ( ( d + 2 ) ^ 2 ) ) ) : ℝ ) ) Filter.atTop Filter.atTop )
```

Grammar regression for SeparationArithmetic: 900/900 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## SeedAmplification

SHA-256 of the checked page: `014ec6dfcad722b615c99d985285e634648f38c6cfdd53135e3e2f61c93f25b3`
SHA-256 of the Lean files that declare its statements: `203fe247d84778b5a49d07fa4c5f0c5d9b5e027eaf644670f6953f201891f363`

### `constructed_power_family` · `OAI.Paper320.constructed_power_family`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∃ α : ℝ , ( ( 2 < α ) ) ∧ ( ( ∃ n : ( ℕ → ℕ ) , ∃ F : ( ( m : ℕ ) → ( ( ( Fin ( n m ) ) → Bool ) → Bool ) ) , ( ∀ ( m : ℕ ) , ( ( 0 < ( n m ) ) ) ∧ ( ( ( ( F m ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin ( n m ) ) → Bool ) , ( ( F m x ) ≠ ( F m y ) ) ) ) ∧ ( ( ( ( ( ( OAI.Paper320.sensitivity ( F m ) ) ^ α ) : ℝ ) ≤ ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) ) ∧ ( ( ( ( ( 128 / 121 ) ^ m ) : ℝ ) ≤ ( ( ( OAI.Paper320.blockSensitivity ( F m ) ) / ( ( OAI.Paper320.sensitivity ( F m ) ) ^ 2 ) ) : ℝ ) ) ) ) ) ) ) ∧ ( ( Filter.Tendsto ( fun ( m : ℕ ) => ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) Filter.atTop Filter.atTop ) ) ) ) )
```

Grammar regression for SeedAmplification: 100/100 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## Separation

SHA-256 of the checked page: `9a2b71f2fada9a997c65a7a58c1837a982dccf732b9d52df68983e7bd50682aa`
SHA-256 of the Lean files that declare its statements: `7d16bb9961bb2b1e11b966d6aab023426ead8845392660fe38fd917847b19d30`

### `quantitative_separation` · `OAI.Paper320.quantitative_separation`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( _ : 1 ≤ d ) , ( ∃ n : ℕ , ∃ f : ( ( ( Fin n ) → Bool ) → Bool ) , ( ( 0 < n ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin n ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( ( ( 2 ^ d ) / ( 4 * ( ( d + 2 ) ^ 2 ) ) ) : ℝ ) ≤ ( ( ( OAI.Paper320.blockSensitivity f ) / ( ( OAI.Paper320.sensitivity f ) ^ 2 ) ) : ℝ ) ) ) ) ) )
```

### `unbounded_quadratic_separation` · `OAI.Paper320.unbounded_quadratic_separation`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( C : ℝ ) , ∀ ( _ : ( 0 < C ) ) , ( ∃ n : ℕ , ∃ f : ( ( ( Fin n ) → Bool ) → Bool ) , ( ( 0 < n ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin n ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( C * ( ( OAI.Paper320.sensitivity f ) ^ 2 ) ) < ( OAI.Paper320.blockSensitivity f ) ) ) ) ) )
```

### `fixed_power_separation` · `OAI.Paper320.fixed_power_separation`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
( ∃ α : ℝ , ( ( 2 < α ) ) ∧ ( ( ∃ n : ( ℕ → ℕ ) , ∃ F : ( ( m : ℕ ) → ( ( ( Fin ( n m ) ) → Bool ) → Bool ) ) , ( ∀ ( m : ℕ ) , ∀ ( _ : 1 ≤ m ) , ( ( 0 < ( n m ) ) ) ∧ ( ( ( ( F m ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin ( n m ) ) → Bool ) , ( ( F m x ) ≠ ( F m y ) ) ) ) ∧ ( ( ( ( ( OAI.Paper320.sensitivity ( F m ) ) ^ α ) : ℝ ) ≤ ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) ) ) ) ) ∧ ( ( Filter.Tendsto ( fun ( m : ℕ ) => ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) Filter.atTop Filter.atTop ) ) ) ) )
```

## Negative controls · `OAI.Paper320.unbounded_quadratic_separation` with its meaning changed

### strict to non-strict

Edited English (temporary copy):

```text
Let C ∈ ℝ.

Suppose that 0 < C.

Then there are n ∈ ℕ and a function f from ({0, …, n − 1} → Bool) to Bool with the following properties:
- 0 < n.
- f((the constant function *false*)) = *false*.
- There are functions x and y from {0, …, n − 1} to Bool with the following property. f(x) ≠ f(y).
- C · *sensitivity*(f)<sup>2</sup> ≤ *block sensitivity*(f).
```

- GF parses: 1 complete
- Outcome: kernel: statement mismatch

Recovered proposition P′:

```lean
∀ ( C : ℝ ) , ∀ ( _ : ( 0 < C ) ) , ( ∃ n : ℕ , ∃ f : ( ( ( Fin n ) → Bool ) → Bool ) , ( ( 0 < n ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin n ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( C * ( ( OAI.Paper320.sensitivity f ) ^ 2 ) ) ≤ ( OAI.Paper320.blockSensitivity f ) ) ) ) ) )
```

### positive C dropped

Edited English (temporary copy):

```text
Let C ∈ ℝ.

Suppose that 0 ≤ C.

Then there are n ∈ ℕ and a function f from ({0, …, n − 1} → Bool) to Bool with the following properties:
- 0 < n.
- f((the constant function *false*)) = *false*.
- There are functions x and y from {0, …, n − 1} to Bool with the following property. f(x) ≠ f(y).
- C · *sensitivity*(f)<sup>2</sup> < *block sensitivity*(f).
```

- GF parses: 1 complete
- Outcome: kernel: statement mismatch

Recovered proposition P′:

```lean
∀ ( C : ℝ ) , ∀ ( _ : ( 0 ≤ C ) ) , ( ∃ n : ℕ , ∃ f : ( ( ( Fin n ) → Bool ) → Bool ) , ( ( 0 < n ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin n ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( C * ( ( OAI.Paper320.sensitivity f ) ^ 2 ) ) < ( OAI.Paper320.blockSensitivity f ) ) ) ) ) )
```

## Negative controls · `OAI.Paper320.quantitative_separation` with its meaning changed

### swapped measures

Edited English (temporary copy):

```text
Let d ≥ 1.

There are n ∈ ℕ and a function f from ({0, …, n − 1} → Bool) to Bool with the following properties:
- 0 < n.
- f((the constant function *false*)) = *false*.
- There are functions x and y from {0, …, n − 1} to Bool with the following property. f(x) ≠ f(y).
- In ℝ, 2<sup>d</sup> / (4 · (d + 2)<sup>2</sup>) ≤ *sensitivity*(f) / *block sensitivity*(f)<sup>2</sup>.
```

- GF parses: 1 complete
- Outcome: kernel: statement mismatch

Recovered proposition P′:

```lean
∀ ( d : ℕ ) , ∀ ( _ : 1 ≤ d ) , ( ∃ n : ℕ , ∃ f : ( ( ( Fin n ) → Bool ) → Bool ) , ( ( 0 < n ) ) ∧ ( ( ( ( f ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin n ) → Bool ) , ( ( f x ) ≠ ( f y ) ) ) ) ∧ ( ( ( ( ( 2 ^ d ) / ( 4 * ( ( d + 2 ) ^ 2 ) ) ) : ℝ ) ≤ ( ( ( OAI.Paper320.sensitivity f ) / ( ( OAI.Paper320.blockSensitivity f ) ^ 2 ) ) : ℝ ) ) ) ) ) )
```

## Negative controls · `OAI.Paper320.fixed_power_separation` with its meaning changed

### exponent bound

Edited English (temporary copy):

```text
There is α ∈ ℝ with the following properties:
- 1 < α.
- There are a sequence n of natural numbers and a function F assigning to each m ∈ ℕ a function from ({0, …, n(m) − 1} → Bool) to Bool with the following properties:
  - Let m ≥ 1. All of the following hold:
    - 0 < n(m).
    - F(m, (the constant function *false*)) = *false*.
    - There are functions x and y from {0, …, n(m) − 1} to Bool with the following property. F(m, x) ≠ F(m, y).
    - In ℝ, *sensitivity*(F(m))<sup>α</sup> ≤ *local block sensitivity*(F(m), (the constant function *false*)).
  - In ℝ, *local block sensitivity*(F(m), (the constant function *false*)) → ∞ as m → ∞ in ℕ.
```

- GF parses: 1 complete
- Outcome: kernel: statement mismatch

Recovered proposition P′:

```lean
( ∃ α : ℝ , ( ( 1 < α ) ) ∧ ( ( ∃ n : ( ℕ → ℕ ) , ∃ F : ( ( m : ℕ ) → ( ( ( Fin ( n m ) ) → Bool ) → Bool ) ) , ( ∀ ( m : ℕ ) , ∀ ( _ : 1 ≤ m ) , ( ( 0 < ( n m ) ) ) ∧ ( ( ( ( F m ( fun _ => Bool.false ) ) = Bool.false ) ) ∧ ( ( ( ∃ x y : ( ( Fin ( n m ) ) → Bool ) , ( ( F m x ) ≠ ( F m y ) ) ) ) ∧ ( ( ( ( ( OAI.Paper320.sensitivity ( F m ) ) ^ α ) : ℝ ) ≤ ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) ) ) ) ) ∧ ( ( Filter.Tendsto ( fun ( m : ℕ ) => ( ( OAI.Paper320.blockSensitivityAt ( F m ) ( fun _ => Bool.false ) ) : ℝ ) ) Filter.atTop Filter.atTop ) ) ) ) )
```

Grammar regression for Separation: 300/300 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.

## OrSource

SHA-256 of the checked page: `39355a7b145462ad7aca2bc2ef70be614c77e49a2ca8afb207b8741e2c72ba4b`
SHA-256 of the Lean files that declare its statements: `380af0b729212b60b857ba48ce62cc64db21de6190fc2766db133a40db12f506`

### `sensitivityAt_orCopies_eq_zero_of_two` · `OAI.Paper320.sensitivityAt_orCopies_eq_zero_of_two`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( K : Type _ ) [ Fintype I ] [ Fintype K ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( K × I ) → Bool ) ) , ∀ ( i j : K ) , ∀ ( _ : ( i ≠ j ) ) , ∀ ( _ : ( ( f ( fun a => ( x ( i , a ) ) ) ) = Bool.true ) ) , ∀ ( _ : ( ( f ( fun a => ( x ( j , a ) ) ) ) = Bool.true ) ) , ( ( OAI.Paper320.sensitivityAt ( OAI.Paper320.orCopies f ) x ) = 0 )
```

### `sensitivityAt_orCopies_eq_of_unique` · `OAI.Paper320.sensitivityAt_orCopies_eq_of_unique`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( K : Type _ ) [ Fintype I ] [ Fintype K ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( K × I ) → Bool ) ) , ∀ ( i : K ) , ∀ ( _ : ( ( f ( fun a => ( x ( i , a ) ) ) ) = Bool.true ) ) , ∀ ( _ : ( ∀ j : K , ( ∀ ( _ : ( j ≠ i ) ) , ( ( f ( fun a => ( x ( j , a ) ) ) ) = Bool.false ) ) ) ) , ( ( OAI.Paper320.sensitivityAt ( OAI.Paper320.orCopies f ) x ) = ( OAI.Paper320.sensitivityAt f ( fun a => ( x ( i , a ) ) ) ) )
```

Grammar regression for OrSource: 199/199 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.
