# Glossary check log

Written by `glossary.py` from the saved glossary pages; do not edit.

- Basic: 5/5 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- ScalarBounds: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- ComparisonSequences: 3/3 labels of openai/math have a checked definition; 0 without; 150/150 random trees recovered
- Composition: 5/5 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- CompositionFamilies: 3/3 labels of openai/math have a checked definition; 0 without; 150/150 random trees recovered
- HammingBase: 4/4 labels of openai/math have a checked definition; 0 without; 200/200 random trees recovered
- RecursiveProfiles: 6/6 labels of openai/math have a checked definition; 0 without; 300/300 random trees recovered
- InitialPredicates: 11/11 labels of openai/math have a checked definition; 0 without; 549/549 random trees recovered
- Tournament: 6/6 labels of openai/math have a checked definition; 0 without; 100/100 random trees recovered
- RecursiveDefinitions: 8/8 labels of openai/math have a checked definition; 0 without; 300/300 random trees recovered
- RecursiveBlocks: 9/9 labels of openai/math have a checked definition; 0 without; 350/350 random trees recovered
- RecursiveFlips: 7/7 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- RecursiveSets: 12/12 labels of openai/math have a checked definition; 0 without; 500/500 random trees recovered
- RecursiveOne: 13/13 labels of openai/math have a checked definition; 0 without; 550/550 random trees recovered
- TournamentCounts: 4/4 labels of openai/math have a checked definition; 0 without; 100/100 random trees recovered
- RecursiveFailures: 15/15 labels of openai/math have a checked definition; 0 without; 550/550 random trees recovered
- RecursiveRepair: 11/11 labels of openai/math have a checked definition; 0 without; 450/450 random trees recovered
- RecursiveCandidates: 12/12 labels of openai/math have a checked definition; 0 without; 500/500 random trees recovered
- RecursiveZero: 16/16 labels of openai/math have a checked definition; 0 without; 600/600 random trees recovered
- RecursiveJointZero: 16/16 labels of openai/math have a checked definition; 0 without; 600/600 random trees recovered
- Recursive: 19/19 labels of openai/math have a checked definition; 0 without; 650/650 random trees recovered
- Tower: 15/15 labels of openai/math have a checked definition; 0 without; 649/649 random trees recovered
- RecursiveChildren: 7/7 labels of openai/math have a checked definition; 0 without; 150/150 random trees recovered
- TowerProfiles: 23/23 labels of openai/math have a checked definition; 0 without; 850/850 random trees recovered
- ProfileArithmetic: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- QuantitativeProfiles: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- Or: 6/7 labels of openai/math have a checked definition; 1 without; 300/300 random trees recovered
- Reindex: 6/6 labels of openai/math have a checked definition; 0 without; 300/300 random trees recovered
- Construction: 38/39 labels of openai/math have a checked definition; 1 without; 1597/1597 random trees recovered
- LabelingConstraints: 4/4 labels of openai/math have a checked definition; 0 without; 100/100 random trees recovered
- FixedCoordinates: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- LabelingEvents: 6/6 labels of openai/math have a checked definition; 0 without; 200/200 random trees recovered
- LabelingBounds: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- LabelingEstimate: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- TournamentCyclic: 3/4 labels of openai/math have a checked definition; 1 without; 50/50 random trees recovered
- Labeling: 10/11 labels of openai/math have a checked definition; 1 without; 200/200 random trees recovered
- ParameterBounds: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- Iterates: 10/10 labels of openai/math have a checked definition; 0 without; 500/500 random trees recovered
- ConstructedSeed: 4/4 labels of openai/math have a checked definition; 0 without; 200/200 random trees recovered
- DividedProfiles: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- FiniteDepthError: 2/2 labels of openai/math have a checked definition; 0 without; 100/100 random trees recovered
- HammingSource: 2/2 labels of openai/math have a checked definition; 0 without; 100/100 random trees recovered
- UniformCoordinates: 0/0 labels of openai/math have a checked definition; 0 without; 0/0 random trees recovered
- LabelingProbability: 5/5 labels of openai/math have a checked definition; 0 without; 150/150 random trees recovered
- PowerAmplification: 11/11 labels of openai/math have a checked definition; 0 without; 550/550 random trees recovered
- SeparationArithmetic: 5/5 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- SeedAmplification: 5/5 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- Separation: 5/5 labels of openai/math have a checked definition; 0 without; 250/250 random trees recovered
- OrSource: 4/5 labels of openai/math have a checked definition; 1 without; 200/200 random trees recovered

## Basic

SHA-256 of the checked page: `d59b64dbb928a7287401dff7ac8f95751f8bad549d07733b7932983edacebddc`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

## ScalarBounds

SHA-256 of the checked page: `ee55b6fc67dd7cfb51c41be95a1002d362c079a905507a12bfc7b69ca9d8cad1`

## ComparisonSequences

SHA-256 of the checked page: `739d5df262755d1cdc52ff9aea21d5e6066e46eed3c3b673fb1cf6208744faf6`

### *first comparison sequence* · `OAI.Paper320.comparisonU`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonU ε L n ) = ( Prod.fst ( OAI.Paper320.comparisonPair ε L n ) ) )
```

### *second comparison sequence* · `OAI.Paper320.comparisonV`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonV ε L n ) = ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) )
```

### *comparison pair* · `OAI.Paper320.comparisonPair`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ( ( ( OAI.Paper320.comparisonPair ε L 0 ) = ( L , 0 ) ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.comparisonPair ε L ( n + 1 ) ) = ( ( ( ( 1 + ε ) * ( Prod.fst ( OAI.Paper320.comparisonPair ε L n ) ) ) + ( 3 * ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) ) ) , ( ( ε * ( Prod.fst ( OAI.Paper320.comparisonPair ε L n ) ) ) + ( 3 * ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) ) ) ) ) ) )
```

## Composition

SHA-256 of the checked page: `b1b2a13cdb1ba7629380b697d98d36636ac2d9b0f72b37e61358006726d61df8`

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

## CompositionFamilies

SHA-256 of the checked page: `809094162873680c87947b15dab2716dc8ed7fe45ac06382e0234d975567bebd`

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

## HammingBase

SHA-256 of the checked page: `9b6eb2592af91bdc41d77bcb3d4f19e456c9db87d531e1636e4453f60a30b7a7`

### *distance to nearest center* · `OAI.Paper320.nearestDistance`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.nearestDistance centers x ) = ( Finset.inf' (H := by ((try simp only [IRStatement.natSub, IRStatement.natDiv] at *); first | assumption | linarith | positivity | simp_all +zetaDelta)) Finset.univ ( fun c => ( hammingDist x ( centers c ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *Hamming ball indicator* · `OAI.Paper320.ballPredicate`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.ballPredicate centers R x ) = ( if ir_h : ( ∃ c : C , ( ( hammingDist x ( centers c ) ) ≤ R ) ) then Bool.true else Bool.false ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## RecursiveProfiles

SHA-256 of the checked page: `f7ad7d9e304d6e21f1016fe11c21e7d875009e2b10d9849265429f98ae896754`

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

## InitialPredicates

SHA-256 of the checked page: `53f3d85b679c99ddc372ee1f8630c5d21be7f406fa5b925ec16f8e535b205c21`

### *distance to nearest center* · `OAI.Paper320.nearestDistance`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.nearestDistance centers x ) = ( Finset.inf' (H := by ((try simp only [IRStatement.natSub, IRStatement.natDiv] at *); first | assumption | linarith | positivity | simp_all +zetaDelta)) Finset.univ ( fun c => ( hammingDist x ( centers c ) ) ) ) )
```

### *first-coordinate slice* · `OAI.Paper320.baseBlock`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ( ( ir_named% OAI.Paper320.baseBlock [L] L j ) = ( Finset.filter ( fun p => ( ( Prod.fst p ) = j ) ) Finset.univ ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *initial family* · `OAI.Paper320.initialFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( q : ( Fin ( d + 1 ) ) ) , ( ( OAI.Paper320.initialFamily d M q ) = ( OAI.Paper320.ballPredicate OAI.Paper320.blockCenter ( IRStatement.natSub d q ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *slice indicator* · `OAI.Paper320.blockCenter`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ∀ ( p : ( ( Fin M ) × ( Fin L ) ) ) , ( ( OAI.Paper320.blockCenter j p ) = ( if ir_h : ( ( Prod.fst p ) = j ) then Bool.true else Bool.false ) )
```

### *Hamming ball indicator* · `OAI.Paper320.ballPredicate`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.ballPredicate centers R x ) = ( if ir_h : ( ∃ c : C , ( ( hammingDist x ( centers c ) ) ≤ R ) ) then Bool.true else Bool.false ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## Tournament

SHA-256 of the checked page: `ee8626ca597526c1fbe524e6caf498febe7b7ce5a766cc68dba6a9faa79a0719`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## RecursiveDefinitions

SHA-256 of the checked page: `6d4f6df07a3ea8c0c9144cbec4f0db21c83bdc1abd28ca375cafe6732ccdcf5b`

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## RecursiveBlocks

SHA-256 of the checked page: `ebeb530c9f0ef65fca83fe615e959342ed1eb6da16eb7cd421aafd59b39f4c3a`

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *lifted block* · `OAI.Paper320.rowLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ( ( ir_named% OAI.Paper320.rowLift [r] r i B ) = ( Finset.map ( Function.Embedding.mk (Function.uncurry (fun p₁ => (fun p₂ => ( ( i , p₁ ) , p₂ ) ) ) ) ( OAI.Paper320.rowLift._proof_1 i ) ) ( Finset.product Finset.univ B ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## RecursiveFlips

SHA-256 of the checked page: `4a61eafb32a02c692a095aa9e4cb0feba4fc2208137c04fa97442fec95a18319`

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## RecursiveSets

SHA-256 of the checked page: `caa9fd4897c846bf726d8034c91c473778db9e56ea83de1dca192ac198094ab0`

### *child copy* · `OAI.Paper320.childLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( J I : Type _ ) , ∀ ( j : J ) , ∀ ( A : ( Finset I ) ) , ( ( OAI.Paper320.childLift j A ) = ( Finset.map ( Function.Embedding.mk ( fun a => ( j , a ) ) ( OAI.Paper320.childLift._proof_1 j ) ) A ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

### *child jointly sensitive set* · `OAI.Paper320.childJointChanges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ( ( OAI.Paper320.childJointChanges F q q' x j c ) = ( OAI.Paper320.childLift ( j , c ) ( Finset.filter ( fun a => ( ( ( F q ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F q ( OAI.Paper320.recursiveChild x j c ) ) ) ∧ ( ( F q' ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F q' ( OAI.Paper320.recursiveChild x j c ) ) ) ) ) Finset.univ ) ) )
```

### *child sensitive set* · `OAI.Paper320.childChanges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ( ( OAI.Paper320.childChanges F q x j c ) = ( OAI.Paper320.childLift ( j , c ) ( Finset.filter ( fun a => ( ( F q ( OAI.Paper320.flip ( OAI.Paper320.recursiveChild x j c ) ( { a } ) ) ) ≠ ( F q ( OAI.Paper320.recursiveChild x j c ) ) ) ) Finset.univ ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## RecursiveOne

SHA-256 of the checked page: `6af4f51e4cf8cada43332ae9591bd485e03a794b039cbc8621e278d4149ee48c`

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## TournamentCounts

SHA-256 of the checked page: `13e2b416cf5b78ab0d29508d54cf78fcc6df3b261955152001d91683f0b54fa8`

### *internal edge set* · `OAI.Paper320.Tournament.internalEdges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ( ( OAI.Paper320.Tournament.internalEdges T I ) = ( Finset.filter ( fun p => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( Prod.fst p ) ( Prod.snd p ) ) ) ( SProd.sprod I I ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## RecursiveFailures

SHA-256 of the checked page: `e98614187d9ba63d9353239df9599130bacf3e6ce8bbb53595712ba09a709985`

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

### *chosen failed gate* · `OAI.Paper320.gateWitness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.gateWitness T label F q x i ) = ( if ir_h : ( Finset.Nonempty ( OAI.Paper320.gateFailures T label F q x i ) ) then Exists.choose (P := by assumption) else i ) )
```

### *chosen failed target* · `OAI.Paper320.targetWitness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( hr : ( 0 < r ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.targetWitness (hr := by assumption) F x i ) = ( if ir_h : ( Finset.Nonempty ( OAI.Paper320.targetFailures F x i ) ) then Exists.choose (P := by assumption) else ( ⟨ 0 , by ( try simp only [ IRStatement.natSub , IRStatement.natDiv ] at * ) ; first | assumption | exact ⟨ _ , rfl ⟩ | omega | simp ⟩ ) ) )
```

### *failed gate set* · `OAI.Paper320.gateFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.gateFailures T label F q x i ) = ( Finset.filter ( fun j => ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.true ) ) ) Finset.univ ) )
```

### *failed target set* · `OAI.Paper320.targetFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.targetFailures F x i ) = ( Finset.filter ( fun c => ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.false ) ) Finset.univ ) )
```

### *gate candidate set* · `OAI.Paper320.gateCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.gateCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( OAI.Paper320.targetFailures F x i ) = EmptyCollection.emptyCollection ) ∧ ( ( Finset.card ( OAI.Paper320.gateFailures T label F q x i ) ) = 1 ) ) ) Finset.univ ) )
```

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *target candidate set* · `OAI.Paper320.targetCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.targetCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( Finset.card ( OAI.Paper320.targetFailures F x i ) ) = 1 ) ∧ ( ( OAI.Paper320.gateFailures T label F q x i ) = EmptyCollection.emptyCollection ) ) ) Finset.univ ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## RecursiveRepair

SHA-256 of the checked page: `5d45fd324ce7bd0bbc7bf8d956d688d9f1d4a42563328e5961b8ca21f7eee80b`

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *gate candidate set* · `OAI.Paper320.gateCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.gateCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( OAI.Paper320.targetFailures F x i ) = EmptyCollection.emptyCollection ) ∧ ( ( Finset.card ( OAI.Paper320.gateFailures T label F q x i ) ) = 1 ) ) ) Finset.univ ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *target candidate set* · `OAI.Paper320.targetCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.targetCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( Finset.card ( OAI.Paper320.targetFailures F x i ) ) = 1 ) ∧ ( ( OAI.Paper320.gateFailures T label F q x i ) = EmptyCollection.emptyCollection ) ) ) Finset.univ ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *failed gate set* · `OAI.Paper320.gateFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.gateFailures T label F q x i ) = ( Finset.filter ( fun j => ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.true ) ) ) Finset.univ ) )
```

### *failed target set* · `OAI.Paper320.targetFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.targetFailures F x i ) = ( Finset.filter ( fun c => ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.false ) ) Finset.univ ) )
```

## RecursiveCandidates

SHA-256 of the checked page: `c187da6b974bb8688f666b16531d0c806fa880843119d723c6bf73c79bb2400d`

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

### *chosen failed gate* · `OAI.Paper320.gateWitness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.gateWitness T label F q x i ) = ( if ir_h : ( Finset.Nonempty ( OAI.Paper320.gateFailures T label F q x i ) ) then Exists.choose (P := by assumption) else i ) )
```

### *chosen failed target* · `OAI.Paper320.targetWitness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( hr : ( 0 < r ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.targetWitness (hr := by assumption) F x i ) = ( if ir_h : ( Finset.Nonempty ( OAI.Paper320.targetFailures F x i ) ) then Exists.choose (P := by assumption) else ( ⟨ 0 , by ( try simp only [ IRStatement.natSub , IRStatement.natDiv ] at * ) ; first | assumption | exact ⟨ _ , rfl ⟩ | omega | simp ⟩ ) ) )
```

### *gate candidate set* · `OAI.Paper320.gateCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.gateCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( OAI.Paper320.targetFailures F x i ) = EmptyCollection.emptyCollection ) ∧ ( ( Finset.card ( OAI.Paper320.gateFailures T label F q x i ) ) = 1 ) ) ) Finset.univ ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *target candidate set* · `OAI.Paper320.targetCandidates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.targetCandidates T label F q x ) = ( Finset.filter ( fun i => ( ( ( Finset.card ( OAI.Paper320.targetFailures F x i ) ) = 1 ) ∧ ( ( OAI.Paper320.gateFailures T label F q x i ) = EmptyCollection.emptyCollection ) ) ) Finset.univ ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *failed gate set* · `OAI.Paper320.gateFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.gateFailures T label F q x i ) = ( Finset.filter ( fun j => ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.true ) ) ) Finset.univ ) )
```

### *failed target set* · `OAI.Paper320.targetFailures`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.targetFailures F x i ) = ( Finset.filter ( fun c => ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.false ) ) Finset.univ ) )
```

## RecursiveZero

SHA-256 of the checked page: `4b70009e6d17893944b4643294a9c01ef64f826e05eb5a81c7ecf35c38daff1a`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## RecursiveJointZero

SHA-256 of the checked page: `261a53723b079f7b95bd5d1a7b44dd0d88e00090426b8095a471c2ca084492c6`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## Recursive

SHA-256 of the checked page: `1478e793a6b283365253e4d5df2dc3860de2c721296310049f9780e5331d28e0`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *regular tournament* · `OAI.Paper320.RegularTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ∀ ( _ : ( ∀ i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = ( M ^ 2 ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.RegularTournament M ) ( OAI.Paper320.RegularTournament.mk (outdegree := by assumption) ( toTournament := T ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## Tower

SHA-256 of the checked page: `5cb4b5f4ebbcb80c34b936411acd9cbf557b9807d4f88370b51ce1111755a13b`

### *family placed at one height* · `OAI.Paper320.baseExtension`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( D : ℕ ) , ∀ ( F : ( ( Fin D ) → ( I → Bool ) → Bool ) ) , ∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.baseExtension D F h q x ) = ( if ir_h : ( h = D ) then ( F ( Fin.cast (eq := by assumption) q ) x ) else Bool.false ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *tower block* · `OAI.Paper320.towerBlocks`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ( ( ∀ b : ( OAI.Paper320.TowerBlockIndex k K 0 ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks 0 b ) = ( blocks b ) ) ) ) ∧ ( ∀ ( n : ℕ ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks ( n + 1 ) b ) = ( ir_named% OAI.Paper320.rowLift [r] r ( Prod.fst b ) ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n ( Prod.snd b ) ) ) ) )
```

### *tower block index* · `OAI.Paper320.TowerBlockIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( K : Type _ ) , ( ( ( OAI.Paper320.TowerBlockIndex k K 0 ) = K ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) = ( ( Fin k ) × ( OAI.Paper320.TowerBlockIndex k K n ) ) ) ) )
```

### *tower coordinates* · `OAI.Paper320.TowerCoordinates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ( ( ( OAI.Paper320.TowerCoordinates k r I 0 ) = I ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.TowerCoordinates k r I ( n + 1 ) ) = ( ( ( Fin k ) × ( Fin r ) ) × ( OAI.Paper320.TowerCoordinates k r I n ) ) ) ) )
```

### *tower family* · `OAI.Paper320.towerFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( x : ℕ ) , ( ( ( OAI.Paper320.towerFamily T label base 0 x ) = ( base x ) ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.towerFamily T label base ( n + 1 ) x ) = ( OAI.Paper320.recursiveFamily T label ( OAI.Paper320.towerFamily T label base n ( x + 1 ) ) ) ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *lifted block* · `OAI.Paper320.rowLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ( ( ir_named% OAI.Paper320.rowLift [r] r i B ) = ( Finset.map ( Function.Embedding.mk (Function.uncurry (fun p₁ => (fun p₂ => ( ( i , p₁ ) , p₂ ) ) ) ) ( OAI.Paper320.rowLift._proof_1 i ) ) ( Finset.product Finset.univ B ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## RecursiveChildren

SHA-256 of the checked page: `bbfdc2a4e18a6eddfb3c52c75d44f265eb3e9b38e830a593781caf18d2bba74d`

### *child block set* · `OAI.Paper320.rowChildren`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowChildren T label i ) = ( ( Finset.image ( fun c => ( i , c ) ) Finset.univ ) ∪ ( Finset.image ( fun j => ( j , ( label i j ) ) ) ( Finset.filter ( fun x => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) ) )
```

### *regular tournament* · `OAI.Paper320.RegularTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ∀ ( _ : ( ∀ i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = ( M ^ 2 ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.RegularTournament M ) ( OAI.Paper320.RegularTournament.mk (outdegree := by assumption) ( toTournament := T ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## TowerProfiles

SHA-256 of the checked page: `a4657672bc40bc59bd747066de3bf664107887353a3bc057559425834058175b`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided joint sensitivity* · `OAI.Paper320.jointSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.jointSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun q' => Finset.sup Finset.univ ( fun x => if ir_h : ( ( ( q < q' ) ) ∧ ( ( ( ( F q x ) = b ) ) ∧ ( ( ( F q' x ) = b ) ) ) ) then ( OAI.Paper320.jointSensitivityAt ( F q ) ( F q' ) x ) else ( 0 : Nat ) ) ) ) ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *regular tournament* · `OAI.Paper320.RegularTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ∀ ( _ : ( ∀ i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = ( M ^ 2 ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.RegularTournament M ) ( OAI.Paper320.RegularTournament.mk (outdegree := by assumption) ( toTournament := T ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *tower block* · `OAI.Paper320.towerBlocks`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ( ( ∀ b : ( OAI.Paper320.TowerBlockIndex k K 0 ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks 0 b ) = ( blocks b ) ) ) ) ∧ ( ∀ ( n : ℕ ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks ( n + 1 ) b ) = ( ir_named% OAI.Paper320.rowLift [r] r ( Prod.fst b ) ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n ( Prod.snd b ) ) ) ) )
```

### *tower block index* · `OAI.Paper320.TowerBlockIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( K : Type _ ) , ( ( ( OAI.Paper320.TowerBlockIndex k K 0 ) = K ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) = ( ( Fin k ) × ( OAI.Paper320.TowerBlockIndex k K n ) ) ) ) )
```

### *tower family* · `OAI.Paper320.towerFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( x : ℕ ) , ( ( ( OAI.Paper320.towerFamily T label base 0 x ) = ( base x ) ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.towerFamily T label base ( n + 1 ) x ) = ( OAI.Paper320.recursiveFamily T label ( OAI.Paper320.towerFamily T label base n ( x + 1 ) ) ) ) ) )
```

### *joint sensitivity at* · `OAI.Paper320.jointSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f g : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.jointSensitivityAt f g x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ∧ ( ( g ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( g x ) ) ) ) Finset.univ ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *lifted block* · `OAI.Paper320.rowLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ( ( ir_named% OAI.Paper320.rowLift [r] r i B ) = ( Finset.map ( Function.Embedding.mk (Function.uncurry (fun p₁ => (fun p₂ => ( ( i , p₁ ) , p₂ ) ) ) ) ( OAI.Paper320.rowLift._proof_1 i ) ) ( Finset.product Finset.univ B ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## ProfileArithmetic

SHA-256 of the checked page: `bd7d8cff2b7a96570ad2de6586375729bd4558d189f740e3ba24399c19ef12e6`

## QuantitativeProfiles

SHA-256 of the checked page: `34d9af06a601341e6d9c9d19a955bca86990bd86f5a771b8efaee1a31d1ed89d`

## Or

SHA-256 of the checked page: `604ae8556adffc53ee0cc41cc351c2bbb2aa6bf202aaa15a19d49fcc3bbd0b65`

### *disjunction* · `OAI.Paper320.orBits`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ( ( OAI.Paper320.orBits x ) = ( if ir_h : ( ∃ k : K , ( ( x k ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

## Reindex

SHA-256 of the checked page: `cdc2dc4ab4297e48719ecb227f9b2b914ec934fd0f588c9faa3b14292e2050e3`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *coordinate renaming* · `OAI.Paper320.reindex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.reindex e f x ) = ( f ( fun i => ( x ( e i ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

## Construction

SHA-256 of the checked page: `764b1515d21aac2e4d7fad02f98cf6e8d27ab5b2436b78b6396ae1bff30ef9ef`

### *base family* · `OAI.Paper320.constructionBase`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ( ( OAI.Paper320.constructionBase d M ) = ( OAI.Paper320.baseExtension ( d + 1 ) ( OAI.Paper320.initialFamily d M ) ) )
```

### *construction coordinates* · `OAI.Paper320.ConstructionCoordinates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M r n : ℕ ) , ( ( OAI.Paper320.ConstructionCoordinates d M r n ) = ( OAI.Paper320.TowerCoordinates ( ( 2 * ( M ^ 2 ) ) + 1 ) r ( ( Fin M ) × ( Fin ( ( d + 1 ) + 1 ) ) ) n ) )
```

### *final function* · `OAI.Paper320.finalBoolean`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ( ( OAI.Paper320.finalBoolean d T A ) = ( OAI.Paper320.orCopies ( OAI.Paper320.terminalPredicate d T A ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *nested* · `OAI.Paper320.NestedFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.NestedFamily F ) ) ↔ ( ∀ ( q q' : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ∀ ( _ : ( q ≤ q' ) ) , ∀ ( _ : ( ( F q' x ) = Bool.true ) ) , ( ( F q x ) = Bool.true ) )
```

### *one-sided sensitivity* · `OAI.Paper320.sideSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( I : Type _ ) [ Fintype I ] , ∀ ( F : ( ( Fin h ) → ( I → Bool ) → Bool ) ) , ∀ ( b : Bool ) , ( ( OAI.Paper320.sideSensitivity F b ) = ( Finset.sup Finset.univ ( fun q => Finset.sup Finset.univ ( fun x => if ir_h : ( ( F q x ) = b ) then ( OAI.Paper320.sensitivityAt ( F q ) x ) else ( 0 : Nat ) ) ) ) )
```

### *regular tournament* · `OAI.Paper320.RegularTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ∀ ( _ : ( ∀ i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = ( M ^ 2 ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.RegularTournament M ) ( OAI.Paper320.RegularTournament.mk (outdegree := by assumption) ( toTournament := T ) ) )
```

### *renumbered final function* · `OAI.Paper320.finalWitness`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ( ( OAI.Paper320.finalWitness d T A ) = ( OAI.Paper320.reindex ( Fintype.equivFinOfCardEq ( OAI.Paper320.final_coordinates_card d M r ) ) ( OAI.Paper320.finalBoolean d T A ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *terminal predicate* · `OAI.Paper320.terminalPredicate`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M r d : ℕ ) , ∀ ( T : ( OAI.Paper320.RegularTournament M ) ) , ∀ ( A : ( OAI.Paper320.GoodLabeling ( OAI.Paper320.RegularTournament.toTournament T ) r ) ) , ( ( OAI.Paper320.terminalPredicate d T A ) = ( OAI.Paper320.towerFamily ( OAI.Paper320.RegularTournament.toTournament T ) ( OAI.Paper320.GoodLabeling.label A ) ( OAI.Paper320.constructionBase d M ) d 1 0 ) )
```

### *tower block* · `OAI.Paper320.towerBlocks`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I K : Type _ ) , ∀ ( blocks : ( K → ( Finset I ) ) ) , ( ( ∀ b : ( OAI.Paper320.TowerBlockIndex k K 0 ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks 0 b ) = ( blocks b ) ) ) ) ∧ ( ∀ ( n : ℕ ) , ∀ ( b : ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) ) , ( ( ir_named% OAI.Paper320.towerBlocks [r] r blocks ( n + 1 ) b ) = ( ir_named% OAI.Paper320.rowLift [r] r ( Prod.fst b ) ( ir_named% OAI.Paper320.towerBlocks [r] r blocks n ( Prod.snd b ) ) ) ) )
```

### *tower block index* · `OAI.Paper320.TowerBlockIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( K : Type _ ) , ( ( ( OAI.Paper320.TowerBlockIndex k K 0 ) = K ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.TowerBlockIndex k K ( n + 1 ) ) = ( ( Fin k ) × ( OAI.Paper320.TowerBlockIndex k K n ) ) ) ) )
```

### *tower family* · `OAI.Paper320.towerFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( base : ( ( h : ℕ ) → ( ( Fin h ) → ( I → Bool ) → Bool ) ) ) , ∀ ( x : ℕ ) , ( ( ( OAI.Paper320.towerFamily T label base 0 x ) = ( base x ) ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.towerFamily T label base ( n + 1 ) x ) = ( OAI.Paper320.recursiveFamily T label ( OAI.Paper320.towerFamily T label base n ( x + 1 ) ) ) ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *tower coordinates* · `OAI.Paper320.TowerCoordinates`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ( ( ( OAI.Paper320.TowerCoordinates k r I 0 ) = I ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.TowerCoordinates k r I ( n + 1 ) ) = ( ( ( Fin k ) × ( Fin r ) ) × ( OAI.Paper320.TowerCoordinates k r I n ) ) ) ) )
```

### *family placed at one height* · `OAI.Paper320.baseExtension`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( D : ℕ ) , ∀ ( F : ( ( Fin D ) → ( I → Bool ) → Bool ) ) , ∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.baseExtension D F h q x ) = ( if ir_h : ( h = D ) then ( F ( Fin.cast (eq := by assumption) q ) x ) else Bool.false ) )
```

### *count formula for final coordinates* · `OAI.Paper320.final_coordinates_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M r : ℕ ) , ( ( Fintype.card ( ( Fin M ) × ( OAI.Paper320.ConstructionCoordinates d M r d ) ) ) = ( OAI.Paper320.constructionDimension d M r ) )
```

### *initial family* · `OAI.Paper320.initialFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M : ℕ ) , ∀ ( q : ( Fin ( d + 1 ) ) ) , ( ( OAI.Paper320.initialFamily d M q ) = ( OAI.Paper320.ballPredicate OAI.Paper320.blockCenter ( IRStatement.natSub d q ) ) )
```

### *recursive family* · `OAI.Paper320.recursiveFamily`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ( ( OAI.Paper320.recursiveFamily T label F q x ) = ( if ir_h : ( ∃ i : ( Fin k ) , ( ( OAI.Paper320.rowClause T label F q x i ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *coordinate renaming* · `OAI.Paper320.reindex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.reindex e f x ) = ( f ( fun i => ( x ( e i ) ) ) ) )
```

### *lifted block* · `OAI.Paper320.rowLift`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( i : ( Fin k ) ) , ∀ ( B : ( Finset I ) ) , ( ( ir_named% OAI.Paper320.rowLift [r] r i B ) = ( Finset.map ( Function.Embedding.mk (Function.uncurry (fun p₁ => (fun p₂ => ( ( i , p₁ ) , p₂ ) ) ) ) ( OAI.Paper320.rowLift._proof_1 i ) ) ( Finset.product Finset.univ B ) ) )
```

### *Hamming ball indicator* · `OAI.Paper320.ballPredicate`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( R : ℕ ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.ballPredicate centers R x ) = ( if ir_h : ( ∃ c : C , ( ( hammingDist x ( centers c ) ) ≤ R ) ) then Bool.true else Bool.false ) )
```

### *slice indicator* · `OAI.Paper320.blockCenter`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M L : ℕ ) , ∀ ( j : ( Fin M ) ) , ∀ ( p : ( ( Fin M ) × ( Fin L ) ) ) , ( ( OAI.Paper320.blockCenter j p ) = ( if ir_h : ( ( Prod.fst p ) = j ) then Bool.true else Bool.false ) )
```

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

### *construction dimension* · `OAI.Paper320.constructionDimension`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( d M r : ℕ ) , ( ( OAI.Paper320.constructionDimension d M r ) = ( ( ( d + 2 ) * ( M ^ 2 ) ) * ( ( ( ( 2 * ( M ^ 2 ) ) + 1 ) * r ) ^ d ) ) )
```

### *disjunction* · `OAI.Paper320.orBits`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ( ( OAI.Paper320.orBits x ) = ( if ir_h : ( ∃ k : K , ( ( x k ) = Bool.true ) ) then Bool.true else Bool.false ) )
```

### *row condition* · `OAI.Paper320.rowClause`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r h : ℕ ) , ∀ ( I : Type _ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( F : ( ( Fin ( h + 1 ) ) → ( I → Bool ) → Bool ) ) , ∀ ( q : ( Fin h ) ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( i : ( Fin k ) ) , ( ( OAI.Paper320.rowClause T label F q x i ) = ( if ir_h : ( ( ∀ c : ( Fin r ) , ( ( F ( Fin.last h ) ( OAI.Paper320.recursiveChild x i c ) ) = Bool.true ) ) ∧ ( ∀ j : ( Fin k ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ) , ( ( F ( OAI.Paper320.gateIndex q ) ( OAI.Paper320.recursiveChild x j ( label i j ) ) ) = Bool.false ) ) ) ) then Bool.true else Bool.false ) )
```

### *reversed index* · `OAI.Paper320.gateIndex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( h : ℕ ) , ∀ ( q : ( Fin h ) ) , ( ( OAI.Paper320.gateIndex q ) = ( Fin.castSucc ( Fin.rev q ) ) )
```

### *child input* · `OAI.Paper320.recursiveChild`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r : ℕ ) , ∀ ( I : Type _ ) , ∀ ( x : ( ( ( ( Fin k ) × ( Fin r ) ) × I ) → Bool ) ) , ∀ ( j : ( Fin k ) ) , ∀ ( c : ( Fin r ) ) , ∀ ( a : I ) , ( ( OAI.Paper320.recursiveChild x j c a ) = ( x ( ( j , c ) , a ) ) )
```

## LabelingConstraints

SHA-256 of the checked page: `cb3e40c1a0461fe348377eba3edfe37916cca5123bcd80f9742c02ed3ef5a46b`

### *internal edge set* · `OAI.Paper320.Tournament.internalEdges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ( ( OAI.Paper320.Tournament.internalEdges T I ) = ( Finset.filter ( fun p => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( Prod.fst p ) ( Prod.snd p ) ) ) ( SProd.sprod I I ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## FixedCoordinates

SHA-256 of the checked page: `2bb547319cb074a643a682307af4b2574b41c1c2a3e69f12b13901a1c3177dc5`

## LabelingEvents

SHA-256 of the checked page: `ebab6db6372a3f728ee45dcede4da25590f789f608e4db342cbd747de729239f`

### *internal edge set* · `OAI.Paper320.Tournament.internalEdges`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( I : ( Finset ( Fin k ) ) ) , ( ( OAI.Paper320.Tournament.internalEdges T I ) = ( Finset.filter ( fun p => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( Prod.fst p ) ( Prod.snd p ) ) ) ( SProd.sprod I I ) ) )
```

### *labeling event* · `OAI.Paper320.Tournament.labelingEvent`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ( ( OAI.Paper320.Tournament.labelingEvent T v m ) = ( if ir_h : ( Function.Injective v ) then ( Finset.filter ( fun A => ( ∀ ( i j : ( Fin n ) ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( v i ) ( v j ) ) ) , ( ( A ( ( v i ) , ( v j ) ) ) = ( m j ) ) ) ) ) Finset.univ ) else EmptyCollection.emptyCollection ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *union of labeling events* · `OAI.Paper320.Tournament.badLabelings`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( n r : ℕ ) , ( ( OAI.Paper320.Tournament.badLabelings T n r ) = ( Finset.biUnion ( ir_named% Finset.univ [α] ( ( Fin n ) → ( Fin k ) ) ) ( fun v => ( Finset.biUnion ( ir_named% Finset.univ [α] ( ( Fin n ) → ( Fin r ) ) ) ( fun m => ( OAI.Paper320.Tournament.labelingEvent T v m ) ) ) ) ) )
```

## LabelingBounds

SHA-256 of the checked page: `8ecf3f6da8fcbd8adb5afc1d9f7284e3e90e78610397c511a65375afbb039734`

## LabelingEstimate

SHA-256 of the checked page: `96becf98cbd1b54b749fe7e1f607dc1ce718b00cd2ee24459145379941ece65f`

## TournamentCyclic

SHA-256 of the checked page: `e3bfb9603ac9407645fb19f58a153cd4186c82d002ce796a41801686585cb991`

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

## Labeling

SHA-256 of the checked page: `ec35107f21dabb6ba1bbc02d9b3213395b3c8d9e293dce0a7536ab062e2eb3f0`

### *good labeling* · `OAI.Paper320.GoodLabeling`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( r : ℕ ) , ∀ ( label : ( ( Fin k ) → ( Fin k ) → ( Fin r ) ) ) , ∀ ( _ : ( ∀ I : ( Finset ( Fin k ) ) , ( ∀ ( _ : ( ( Finset.card I ) = 16 ) ) , ( ∀ m : ( ( Fin k ) → ( Fin r ) ) , ( ∃ i ∈ I , ( ∃ j ∈ I , ( ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i j ) ∧ ( ( label i j ) ≠ ( m j ) ) ) ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.GoodLabeling T r ) ( OAI.Paper320.GoodLabeling.mk (good := by assumption) ( label := label ) ) )
```

### *regular cyclic tournament* · `OAI.Paper320.regularCyclicTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , let x := ( OAI.Paper320.cyclicTournament ( M ^ 2 ) ) ; ( ( OAI.Paper320.regularCyclicTournament M ) = ( OAI.Paper320.RegularTournament.mk x ( OAI.Paper320.regularCyclicTournament._proof_1 M ) ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *regular tournament* · `OAI.Paper320.RegularTournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( M : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) , ∀ ( _ : ( ∀ i : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) , ( ( Finset.card ( Finset.filter ( fun ( x : ( Fin ( ( 2 * ( M ^ 2 ) ) + 1 ) ) ) => ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) i x ) ) Finset.univ ) ) = ( M ^ 2 ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.RegularTournament M ) ( OAI.Paper320.RegularTournament.mk (outdegree := by assumption) ( toTournament := T ) ) )
```

## ParameterBounds

SHA-256 of the checked page: `6a2808aec4b27182d0e1658994dd3057008a98bec6c5bd39d9997b617220ddf6`

## Iterates

SHA-256 of the checked page: `dee42db36839e09b479c6177a94dfe4be6148fd2505fa51581738d075410ae39`

### *iterated composition* · `OAI.Paper320.iterateCompose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( ( OAI.Paper320.iterateCompose f 0 ) = ( fun x => ( x () ) ) ) ) ∧ ( ( ∀ m : ℕ , ( ( OAI.Paper320.iterateCompose f ( m + 1 ) ) = ( OAI.Paper320.compose f ( OAI.Paper320.iterateCompose f m ) ) ) ) )
```

### *iterated coordinate type* · `OAI.Paper320.IterateCoord`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ( ( ( OAI.Paper320.IterateCoord I 0 ) = Unit ) ) ∧ ( ( ∀ m : ℕ , ( ( OAI.Paper320.IterateCoord I ( m + 1 ) ) = ( I × ( OAI.Paper320.IterateCoord I m ) ) ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *renumbered iterated composition* · `OAI.Paper320.iterateFin`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.iterateFin f m ) = ( OAI.Paper320.reindex ( Fintype.equivFinOfCardEq ( ir_named% OAI.Paper320.iterateCoord_card [I] I m ) ) ( OAI.Paper320.iterateCompose f m ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *count of iterated coordinates* · `OAI.Paper320.iterateCoord_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( m : ℕ ) , ( ( Fintype.card ( OAI.Paper320.IterateCoord I m ) ) = ( ( Fintype.card I ) ^ m ) )
```

### *coordinate renaming* · `OAI.Paper320.reindex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.reindex e f x ) = ( f ( fun i => ( x ( e i ) ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## ConstructedSeed

SHA-256 of the checked page: `a7899f76f4e56119e24422f29f128ec64b02e689751b711b3437bf6a81aa220f`

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## DividedProfiles

SHA-256 of the checked page: `455bd3399956ca536e6dacf453cc79db88efae6ab697822499bad53231228654`

## FiniteDepthError

SHA-256 of the checked page: `a84fc91430e84e326b9eeb4352b22eb75ba37bacf1c23ac6e60bcc8171709adf`

### *second comparison sequence* · `OAI.Paper320.comparisonV`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ∀ ( n : ℕ ) , ( ( OAI.Paper320.comparisonV ε L n ) = ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) )
```

### *comparison pair* · `OAI.Paper320.comparisonPair`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( ε L : ℝ ) , ( ( ( OAI.Paper320.comparisonPair ε L 0 ) = ( L , 0 ) ) ) ∧ ( ( ∀ n : ℕ , ( ( OAI.Paper320.comparisonPair ε L ( n + 1 ) ) = ( ( ( ( 1 + ε ) * ( Prod.fst ( OAI.Paper320.comparisonPair ε L n ) ) ) + ( 3 * ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) ) ) , ( ( ε * ( Prod.fst ( OAI.Paper320.comparisonPair ε L n ) ) ) + ( 3 * ( Prod.snd ( OAI.Paper320.comparisonPair ε L n ) ) ) ) ) ) ) )
```

## HammingSource

SHA-256 of the checked page: `069039f6242f345977da9d0e52ebd01187a4bb3a2ff113ea5eb67297bb5d988f`

### *distance to nearest center* · `OAI.Paper320.nearestDistance`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) ( C : Type _ ) [ Fintype I ] [ Fintype C ] , ∀ [ Nonempty C ] , ∀ ( centers : ( C → I → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.nearestDistance centers x ) = ( Finset.inf' (H := by ((try simp only [IRStatement.natSub, IRStatement.natDiv] at *); first | assumption | linarith | positivity | simp_all +zetaDelta)) Finset.univ ( fun c => ( hammingDist x ( centers c ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

## UniformCoordinates

SHA-256 of the checked page: `1b2d8ed560aade93890a2ba96424658945b16103f37f15245cd34f8ae1ac0e22`

## LabelingProbability

SHA-256 of the checked page: `0c863ea16c7bc6d7b016c9c52fedb080427849dbed2bfab414f30cbdfd66d64e`

### *labeling event* · `OAI.Paper320.Tournament.labelingEvent`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k r n : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( v : ( ( Fin n ) → ( Fin k ) ) ) , ∀ ( m : ( ( Fin n ) → ( Fin r ) ) ) , ( ( OAI.Paper320.Tournament.labelingEvent T v m ) = ( if ir_h : ( Function.Injective v ) then ( Finset.filter ( fun A => ( ∀ ( i j : ( Fin n ) ) , ( ∀ ( _ : ( Digraph.Adj ( OAI.Paper320.Tournament.toDigraph T ) ( v i ) ( v j ) ) ) , ( ( A ( ( v i ) , ( v j ) ) ) = ( m j ) ) ) ) ) Finset.univ ) else EmptyCollection.emptyCollection ) )
```

### *tournament* · `OAI.Paper320.Tournament`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( G : ( Digraph ( Fin k ) ) ) , ∀ ( _ : ( ∀ i : ( Fin k ) , ( ¬ ( Digraph.Adj G i i ) ) ) ) , ∀ ( _ : ( ∀ ( i j : ( Fin k ) ) , ( ∀ ( _ : ( i ≠ j ) ) , ( ( Digraph.Adj G i j ) ↔ ( ¬ ( Digraph.Adj G j i ) ) ) ) ) ) , ( IRStatement.Glossary.IsElement ( OAI.Paper320.Tournament k ) ( OAI.Paper320.Tournament.mk (loopless := by assumption) (edge_compl := by assumption) ( toDigraph := G ) ) )
```

### *union of labeling events* · `OAI.Paper320.Tournament.badLabelings`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( k : ℕ ) , ∀ ( T : ( OAI.Paper320.Tournament k ) ) , ∀ ( n r : ℕ ) , ( ( OAI.Paper320.Tournament.badLabelings T n r ) = ( Finset.biUnion ( ir_named% Finset.univ [α] ( ( Fin n ) → ( Fin k ) ) ) ( fun v => ( Finset.biUnion ( ir_named% Finset.univ [α] ( ( Fin n ) → ( Fin r ) ) ) ( fun m => ( OAI.Paper320.Tournament.labelingEvent T v m ) ) ) ) ) )
```

## PowerAmplification

SHA-256 of the checked page: `9774c8a8e73df9f9f008d4e37c8214580fe4b5f749e8f66363068344fc167123`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *renumbered iterated composition* · `OAI.Paper320.iterateFin`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( m : ℕ ) , ( ( OAI.Paper320.iterateFin f m ) = ( OAI.Paper320.reindex ( Fintype.equivFinOfCardEq ( ir_named% OAI.Paper320.iterateCoord_card [I] I m ) ) ( OAI.Paper320.iterateCompose f m ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *iterated composition* · `OAI.Paper320.iterateCompose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( ( OAI.Paper320.iterateCompose f 0 ) = ( fun x => ( x () ) ) ) ) ∧ ( ( ∀ m : ℕ , ( ( OAI.Paper320.iterateCompose f ( m + 1 ) ) = ( OAI.Paper320.compose f ( OAI.Paper320.iterateCompose f m ) ) ) ) )
```

### *count of iterated coordinates* · `OAI.Paper320.iterateCoord_card`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( m : ℕ ) , ( ( Fintype.card ( OAI.Paper320.IterateCoord I m ) ) = ( ( Fintype.card I ) ^ m ) )
```

### *coordinate renaming* · `OAI.Paper320.reindex`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( e : ( I ≃ J ) ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( J → Bool ) ) , ( ( OAI.Paper320.reindex e f x ) = ( f ( fun i => ( x ( e i ) ) ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *iterated coordinate type* · `OAI.Paper320.IterateCoord`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ( ( ( OAI.Paper320.IterateCoord I 0 ) = Unit ) ) ∧ ( ( ∀ m : ℕ , ( ( OAI.Paper320.IterateCoord I ( m + 1 ) ) = ( I × ( OAI.Paper320.IterateCoord I m ) ) ) ) )
```

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

## SeparationArithmetic

SHA-256 of the checked page: `91570e5ce9b872c94264d46b9dc3843201f7172d399caae4765621af55069076`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## SeedAmplification

SHA-256 of the checked page: `84c130d1e86742361479cdff73fa7254d1a62b512362e819fb2a76971aaa71ad`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## Separation

SHA-256 of the checked page: `34ba1a6295c1c351ef15ea83c54e322d2ceec758e52ef19112aece000716bcf7`

### *block sensitivity* · `OAI.Paper320.blockSensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.blockSensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.blockSensitivityAt f x ) ) ) )
```

### *local block sensitivity* · `OAI.Paper320.blockSensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.blockSensitivityAt f x ) = ( Finset.sup Finset.univ ( fun blocks => if ir_h : ( ( ∀ A ∈ blocks , ∀ B ∈ blocks , ∀ ( _ : ( A ≠ B ) ) , ( Disjoint A B ) ) ∧ ( ∀ B ∈ blocks , ( ( Finset.Nonempty B ) ∧ ( ( f ( OAI.Paper320.flip x B ) ) ≠ ( f x ) ) ) ) ) then ( Finset.card blocks ) else ( 0 : Nat ) ) ) )
```

### *sensitivity* · `OAI.Paper320.sensitivity`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ( ( OAI.Paper320.sensitivity f ) = ( Finset.sup Finset.univ ( fun x => ( OAI.Paper320.sensitivityAt f x ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

## OrSource

SHA-256 of the checked page: `3f117c7b60937e1719d180492e7b7777406cff64e96e2a0670fc68855c6cc06f`

### *local sensitivity* · `OAI.Paper320.sensitivityAt`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) [ Fintype I ] , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( x : ( I → Bool ) ) , ( ( OAI.Paper320.sensitivityAt f x ) = ( Finset.card ( Finset.filter ( fun ( i : I ) => ( ( f ( OAI.Paper320.flip x ( { i } ) ) ) ≠ ( f x ) ) ) Finset.univ ) ) )
```

### *block composition* · `OAI.Paper320.compose`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I J : Type _ ) , ∀ ( f : ( ( I → Bool ) → Bool ) ) , ∀ ( g : ( ( J → Bool ) → Bool ) ) , ∀ ( x : ( ( I × J ) → Bool ) ) , ( ( OAI.Paper320.compose f g x ) = ( f ( fun i => ( g ( fun j => ( x ( i , j ) ) ) ) ) ) )
```

### *flip* · `OAI.Paper320.flip`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( I : Type _ ) , ∀ ( x : ( I → Bool ) ) , ∀ ( B : ( Finset I ) ) , ∀ ( i : I ) , ( ( OAI.Paper320.flip x B i ) = ( if ir_h : ( i ∈ B ) then ( Bool.not ( x i ) ) else ( x i ) ) )
```

### *disjunction* · `OAI.Paper320.orBits`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the definition statement: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( K : Type _ ) [ Fintype K ] , ∀ ( x : ( K → Bool ) ) , ( ( OAI.Paper320.orBits x ) = ( if ir_h : ( ∃ k : K , ( ( x k ) = Bool.true ) ) then Bool.true else Bool.false ) )
```
