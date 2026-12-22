# The joint zero recurrence uses the fixed weaker-threshold failure lists (RecursiveJointZero.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveJointZero.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a finite type. Let T be an element of *tournament*(k). Let A be an element of *good labeling*(T, r). Let F be a function from {0, …, h} and (I → Bool) to Bool.

Suppose that F is *nested*. Suppose that 0 < r.

## `recursive_joint_zero_at`

*Setting A.*

Let q and q' be elements of {0, …, h − 1}. Let R = *recursive family*(T, the *labeling map* of A, F, q'). Let K = *recursive family*(T, the *labeling map* of A, F, q).

Suppose that q < q'.

Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that K(x) = *false*. Suppose that R(x) = *false*.

Then *joint sensitivity at*(K, R, x) ≤ 16 · *one-sided sensitivity*(F, *false*) + 3 · *one-sided joint sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveJointZero.lean#L12) · `OAI.Paper320.recursive_joint_zero_at`

## `recursive_joint_zero`

*Setting A.*

Then *one-sided joint sensitivity*(*recursive family*(T, the *labeling map* of A, F), *false*) ≤ 16 · *one-sided sensitivity*(F, *false*) + 3 · *one-sided joint sensitivity*(F, *true*).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/RecursiveJointZero.lean#L85) · `OAI.Paper320.recursive_joint_zero`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *joint sensitivity at* | `OAI.Paper320.jointSensitivityAt` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
