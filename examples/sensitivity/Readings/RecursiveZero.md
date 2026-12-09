# The zero-side recurrence separates the unique possible gate-list sink (RecursiveZero.lean)

Declarations: OAI/Combinatorics/Sensitivity/RecursiveZero.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let k, r and h be natural numbers. Let I be a finite type. Let T be an element of *tournament*(k). Let A be an element of *good labeling*(T, r). Let F be a function from {0, …, h} and (I → Bool) to Bool.

Suppose that F is *nested*. Suppose that 0 < r.

## `recursive_sensitivity_zero_at`

*Setting A.*

Let q ∈ {0, …, h − 1}. Let R = *recursive family*(T, the *labeling map* of A, F, q). Let x be a function from ({0, …, k − 1} × {0, …, r − 1}) × I to Bool.

Suppose that R(x) = *false*.

Then *local sensitivity*(R, x) ≤ 16 · *one-sided sensitivity*(F, *false*) + *one-sided sensitivity*(F, *true*) + 3 · *one-sided joint sensitivity*(F, *true*).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveZero.lean#L12) · `OAI.Paper320.recursive_sensitivity_zero_at`

## `recursive_side_zero`

*Setting A.*

Then *one-sided sensitivity*(*recursive family*(T, the *labeling map* of A, F), *false*) ≤ 16 · *one-sided sensitivity*(F, *false*) + *one-sided sensitivity*(F, *true*) + 3 · *one-sided joint sensitivity*(F, *true*).

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/RecursiveZero.lean#L109) · `OAI.Paper320.recursive_side_zero`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *tournament* | `OAI.Paper320.Tournament` |
| *true* | `Bool.true` |
