# Four sensitivity recurrences for a regular tournament and a good labeling (Recursive.lean)

Declarations: OAI/Combinatorics/Sensitivity/Recursive.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `recursive_four_recurrences`

Let M, r and h be natural numbers. Let I be a finite type. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(the *underlying tournament* of T, r). Let F be a function from {0, …, h} and (I → Bool) to Bool. Let S = *one-sided sensitivity*(F, *false*). Let J = *one-sided joint sensitivity*(F, *true*). Let K = *one-sided sensitivity*(F, *true*).

Suppose that F is *nested*. Suppose that 0 < r.

Let P = *recursive family*(the *underlying tournament* of T, the *labeling map* of A, F).

Then *one-sided sensitivity*(P, *true*) ≤ M<sup>2</sup> · S + r · K, *one-sided joint sensitivity*(P, *true*) ≤ M<sup>2</sup> · *one-sided joint sensitivity*(F, *false*) + r · K, *one-sided sensitivity*(P, *false*) ≤ 16 · S + K + 3 · J and *one-sided joint sensitivity*(P, *false*) ≤ 16 · S + 3 · J.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Recursive.lean#L15) · `OAI.Paper320.recursive_four_recurrences`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *labeling map* of X” stands for *labeling map*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *false* | `Bool.false` |
| *good labeling* | `OAI.Paper320.GoodLabeling` |
| *labeling map* | `OAI.Paper320.GoodLabeling.label` |
| *nested* | `OAI.Paper320.NestedFamily` |
| *one-sided joint sensitivity* | `OAI.Paper320.jointSensitivity` |
| *one-sided sensitivity* | `OAI.Paper320.sideSensitivity` |
| *recursive family* | `OAI.Paper320.recursiveFamily` |
| *regular tournament* | `OAI.Paper320.RegularTournament` |
| *true* | `Bool.true` |
| *underlying tournament* | `OAI.Paper320.RegularTournament.toTournament` |
