# The proof of a superquadratic separation of sensitivity and block sensitivity

Controlled-English readings of the theorems and lemmas of the Lean proof, one page per file of the proof, each file after the files it uses (Tables/Pages.tsv, Tables/Inventory.tsv). Every reading listed here was parsed back from the saved page and accepted by the Lean kernel as definitionally equal to its declaration's entire type, or equivalent to it by a kernel-checked `push_cast` or `norm_cast` proof that only moves type conversions. [How it is checked](../README.md) · [Rule cards](../RULE-CARDS.md) · [Check log](RUN-LOG.md)

| Page | Title | Checked readings |
|---|---|---:|
| [Basic](Basic.md) | Finite Boolean flips and the exact maximum/witness interfaces for sensitivity (Basic.lean) | 23 / 23 |
| [ScalarBounds](ScalarBounds.md) | Scalar bounds for the two coupled sensitivity profiles (ScalarBounds.lean) | 2 / 2 |
| [ComparisonSequences](ComparisonSequences.md) | Comparison sequences, a telescoping sum, and geometric estimates (ComparisonSequences.lean) | 13 / 13 |
| [Composition](Composition.md) | Disjoint Boolean composition, with each child retaining its own raw coordinates (Composition.lean) | 6 / 6 |
| [CompositionFamilies](CompositionFamilies.md) | The Cartesian block construction works for arbitrary sensitive families (CompositionFamilies.lean) | 2 / 2 |
| [HammingBase](HammingBase.md) | Hamming balls used by the initial nested predicates (HammingBase.lean) | 13 / 13 |
| [RecursiveProfiles](RecursiveProfiles.md) | The side and joint profiles count literal flips of the same raw input (RecursiveProfiles.lean) | 8 / 8 |
| [InitialPredicates](InitialPredicates.md) | The separated Hamming-ball predicates and their explicit sensitive blocks (InitialPredicates.lean) | 14 / 14 |
| [Tournament](Tournament.md) | Finite tournaments and the target-constant labeling condition (Tournament.lean) | 5 / 5 |
| [RecursiveDefinitions](RecursiveDefinitions.md) | The literal target-row and labeled-gate construction (RecursiveDefinitions.lean) | 10 / 10 |
| [RecursiveBlocks](RecursiveBlocks.md) | Disjoint zero-input blocks lift to every column of a chosen row (RecursiveBlocks.lean) | 9 / 9 |
| [RecursiveFlips](RecursiveFlips.md) | A raw bit belongs to one child and changes at most one condition of a clause (RecursiveFlips.lean) | 5 / 5 |
| [RecursiveSets](RecursiveSets.md) | Finite sets of changing raw coordinates inside an individual child (RecursiveSets.lean) | 6 / 6 |
| [RecursiveOne](RecursiveOne.md) | The two recurrences for inputs at which the parent predicates accept (RecursiveOne.lean) | 4 / 4 |
| [TournamentCounts](TournamentCounts.md) | The exact internal edge count and the small gate-candidate bound (TournamentCounts.lean) | 3 / 3 |
| [RecursiveFailures](RecursiveFailures.md) | Fixed initial-input lists of clauses with exactly one failed condition (RecursiveFailures.lean) | 7 / 7 |
| [RecursiveRepair](RecursiveRepair.md) | A successful raw-bit flip repairs the unique initial failed condition (RecursiveRepair.lean) | 3 / 3 |
| [RecursiveCandidates](RecursiveCandidates.md) | Unique failed children and the unique possible sink of the gate-clause list (RecursiveCandidates.lean) | 6 / 6 |
| [RecursiveZero](RecursiveZero.md) | The zero-side recurrence separates the unique possible gate-list sink (RecursiveZero.lean) | 2 / 2 |
| [RecursiveJointZero](RecursiveJointZero.md) | The joint zero recurrence uses the fixed weaker-threshold failure lists (RecursiveJointZero.lean) | 2 / 2 |
| [Recursive](Recursive.md) | Four sensitivity recurrences for a regular tournament and a good labeling (Recursive.lean) | 1 / 1 |
| [Tower](Tower.md) | An indexed tower of the literal recursive construction and its common blocks (Tower.lean) | 9 / 9 |
| [RecursiveChildren](RecursiveChildren.md) | Each row clause uses exactly the stated number of distinct child blocks (RecursiveChildren.lean) | 3 / 3 |
| [TowerProfiles](TowerProfiles.md) | The fixed-initial-height profiles and their exact four recurrences (TowerProfiles.lean) | 4 / 4 |
| [ProfileArithmetic](ProfileArithmetic.md) | The four raw recurrences imply the two normalized scalar recurrences (ProfileArithmetic.lean) | 6 / 6 |
| [QuantitativeProfiles](QuantitativeProfiles.md) | Quantitative bounds for any literal profiles satisfying the four recurrences (QuantitativeProfiles.lean) | 1 / 1 |
| [Or](Or.md) | Balancing the zero and one sensitivities by an OR of disjoint copies (Or.lean) | 8 / 8 |
| [Reindex](Reindex.md) | Coordinate equivalences preserve the two literal Boolean complexity measures (Reindex.lean) | 8 / 8 |
| [Construction](Construction.md) | The initial family, recursively constructed predicates, and final OR (Construction.lean) | 16 / 16 |
| [LabelingConstraints](LabelingConstraints.md) | The labeling constraints are exactly fixed values on the internal edges (LabelingConstraints.lean) | 2 / 2 |
| [FixedCoordinates](FixedCoordinates.md) | Exact finite counting when a specified set of coordinates is fixed (FixedCoordinates.lean) | 1 / 1 |
| [LabelingEvents](LabelingEvents.md) | Exact counts of target-constant label constraints on sixteen vertices (LabelingEvents.lean) | 6 / 6 |
| [LabelingBounds](LabelingBounds.md) | Symbolic estimates for the sixteen-vertex labeling union bound (LabelingBounds.lean) | 2 / 2 |
| [LabelingEstimate](LabelingEstimate.md) | An explicit numerical union-bound estimate (LabelingEstimate.lean) | 6 / 6 |
| [TournamentCyclic](TournamentCyclic.md) | The literal regular tournament on an odd cyclic set (TournamentCyclic.lean) | 1 / 1 |
| [Labeling](Labeling.md) | A finite union bound supplies a good edge labeling (Labeling.lean) | 4 / 4 |
| [ParameterBounds](ParameterBounds.md) | Uniform numerical estimates for the size parameter (ParameterBounds.lean) | 6 / 6 |
| [Iterates](Iterates.md) | Repeated disjoint composition with explicit finite raw-coordinate types (Iterates.lean) | 10 / 10 |
| [ConstructedSeed](ConstructedSeed.md) | All construction parameters and labels are supplied unconditionally (ConstructedSeed.lean) | 2 / 2 |
| [DividedProfiles](DividedProfiles.md) | The four individual inequalities before taking the normalized maxima (DividedProfiles.lean) | 1 / 1 |
| [FiniteDepthError](FiniteDepthError.md) | The explicit finite-depth error fraction (FiniteDepthError.lean) | 3 / 3 |
| [HammingSource](HammingSource.md) | The two-sided distance change under one raw-bit flip (HammingSource.lean) | 2 / 2 |
| [UniformCoordinates](UniformCoordinates.md) | The exact probability of prescribed values under uniform independent labels (UniformCoordinates.lean) | 1 / 1 |
| [LabelingProbability](LabelingProbability.md) | The uniform-label probability calculation and the numerical union bound (LabelingProbability.lean) | 4 / 4 |
| [PowerAmplification](PowerAmplification.md) | A fixed seed with a strict quadratic gap gives a fixed power separation (PowerAmplification.lean) | 3 / 3 |
| [SeparationArithmetic](SeparationArithmetic.md) | The exact final ratio, the depth-nine seed gap, and exponential divergence (SeparationArithmetic.lean) | 9 / 9 |
| [SeedAmplification](SeedAmplification.md) | The depth-nine seed gives a fixed exponent and explicit ratios (SeedAmplification.lean) | 1 / 1 |
| [Separation](Separation.md) | Quantitative, unbounded quadratic, and fixed-power separations of sensitivity (Separation.lean) | 3 / 3 |
| [OrSource](OrSource.md) | The two explicit accepting-input cases for an OR of disjoint copies (OrSource.lean) | 2 / 2 |
| **Total** | | **268 / 268** |
