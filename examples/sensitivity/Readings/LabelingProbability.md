# The uniform-label probability calculation and the numerical union bound (LabelingProbability.lean)

Declarations: OAI/Combinatorics/Sensitivity/LabelingProbability.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `labelingEvent_probability`

Let k, r and n be natural numbers. Assume that r and n are both *nonzero numbers*. Let T be an element of *tournament*(k). Let v be a function from {0, …, n − 1} to {0, …, k − 1}. Let m be a function from {0, …, n − 1} to {0, …, r − 1}.

Suppose that v is injective.

Then the *real value* of *outer measure*(*uniform distribution*(the type (({0, …, k − 1} × {0, …, k − 1}) → {0, …, r − 1})))(the *underlying set* of *labeling event*(T, v, m)) = 1 / r<sup>(n choose 2)</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingProbability.lean#L15) · `OAI.Paper320.Tournament.labelingEvent_probability`

## `badLabelings_probability_le`

Let k, r and n be natural numbers. Assume that r and n are both *nonzero numbers*. Let T be an element of *tournament*(k).

Suppose that (n choose 2) ≤ k · k.

Then the *real value* of *outer measure*(*uniform distribution*(the type (({0, …, k − 1} × {0, …, k − 1}) → {0, …, r − 1})))(the *underlying set* of *union of labeling events*(T, n, r)) ≤ k<sup>n</sup> · r<sup>n</sup> / r<sup>(n choose 2)</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingProbability.lean#L31) · `OAI.Paper320.Tournament.badLabelings_probability_le`

## `bad_sixteen_probability_le`

Let k and r be natural numbers. Assume that r is a *nonzero number*. Let T be an element of *tournament*(k).

Suppose that 120 ≤ k · k.

Then the *real value* of *outer measure*(*uniform distribution*(the type (({0, …, k − 1} × {0, …, k − 1}) → {0, …, r − 1})))(the *underlying set* of *union of labeling events*(T, 16, r)) ≤ k<sup>16</sup> / r<sup>104</sup>.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingProbability.lean#L52) · `OAI.Paper320.Tournament.bad_sixteen_probability_le`

## `bad_source_probability_lt_one`

Let r ∈ ℕ. Assume that r is a *nonzero number*. Let M ≥ 3 with M ≤ r<sup>2</sup>. Let S be an element of *tournament*(2 · M<sup>2</sup> + 1).

Then the *real value* of *outer measure*(*uniform distribution*(the type (({0, …, (2 · M<sup>2</sup>)} × {0, …, (2 · M<sup>2</sup>)}) → {0, …, r − 1})))(the *underlying set* of *union of labeling events*(S, 16, r)) < 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/LabelingProbability.lean#L61) · `OAI.Paper320.Tournament.bad_source_probability_lt_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *real value* of X” stands for *real value*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *labeling event* | `OAI.Paper320.Tournament.labelingEvent` |
| *nonzero number* | `NeZero` |
| *outer measure* | `PMF.toOuterMeasure` |
| *real value* | `ENNReal.toReal` |
| *tournament* | `OAI.Paper320.Tournament` |
| *underlying set* | `SetLike.coe` |
| *uniform distribution* | `PMF.uniformOfFintype` |
| *union of labeling events* | `OAI.Paper320.Tournament.badLabelings` |
