# The side and joint profiles count literal flips of the same raw input (RecursiveProfiles.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let h ∈ ℕ. Let I be a finite type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool. Let b be a Boolean.

## `rejects_of_le`

Let h ∈ ℕ. Let I be a type. Let F be a function from {0, …, h − 1} and (I → Bool) to Bool.

Suppose that F is *nested*.

Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q ≤ q'. Suppose that F(q, x) = *false*.

Then F(q', x) = *false*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L17) · `OAI.Paper320.NestedFamily.rejects_of_le`

## `sensitivityAt_le_sideSensitivity`

*Setting A.* Let q ∈ {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that F(q, x) = b.

Then *local sensitivity*(F(q), x) ≤ *one-sided sensitivity*(F, b).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L45) · `OAI.Paper320.sensitivityAt_le_sideSensitivity`

## `sideSensitivity_le`

*Setting A.* Let B ∈ ℕ.

Suppose that for every q ∈ {0, …, h − 1}, for every function x from I to Bool, if F(q, x) = b, then *local sensitivity*(F(q), x) ≤ B.

Then *one-sided sensitivity*(F, b) ≤ B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L52) · `OAI.Paper320.sideSensitivity_le`

## `jointSensitivityAt_le_jointSensitivity`

*Setting A.* Let q and q' be elements of {0, …, h − 1}. Let x be a function from I to Bool.

Suppose that q < q'. Suppose that F(q, x) = b. Suppose that F(q', x) = b.

Then *joint sensitivity at*(F(q), F(q'), x) ≤ *one-sided joint sensitivity*(F, b).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L64) · `OAI.Paper320.jointSensitivityAt_le_jointSensitivity`

## `jointSensitivity_le`

*Setting A.* Let B ∈ ℕ.

Suppose that for all elements of {0, …, h − 1} q and q', for every function x from I to Bool, if q < q', then if F(q, x) = b, then if F(q', x) = b, then *joint sensitivity at*(F(q), F(q'), x) ≤ B.

Then *one-sided joint sensitivity*(F, b) ≤ B.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L73) · `OAI.Paper320.jointSensitivity_le`

## `jointSensitivityAt_le_left`

Let I be a finite type. Let f and g be functions from (I → Bool) to Bool. Let x be a function from I to Bool.

Then *joint sensitivity at*(f, g, x) ≤ *local sensitivity*(f, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L87) · `OAI.Paper320.jointSensitivityAt_le_left`

## `jointSensitivityAt_comm`

Let I be a finite type. Let f and g be functions from (I → Bool) to Bool. Let x be a function from I to Bool.

Then *joint sensitivity at*(f, g, x) = *joint sensitivity at*(g, f, x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L94) · `OAI.Paper320.jointSensitivityAt_comm`

## `jointSensitivity_one`

Let I be a finite type. Let F be a function from {0, …, 0} and (I → Bool) to Bool. Let b be a Boolean.

Then *one-sided joint sensitivity*(F, b) = 0.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveProfiles.lean#L99) · `OAI.Paper320.jointSensitivity_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
