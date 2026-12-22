# Coordinate equivalences preserve the two literal Boolean complexity measures (Reindex.lean)

Declarations: OAI/Combinatorics/Sensitivity/Reindex.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let I and J be finite types. Let e be a bijection from elements of I to elements of J. Let f be a function from (I → Bool) to Bool.

## `flip_reindex`

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let x be a function from J to Bool. Let B be a finite set of elements of I.

Then (i ↦ *flip*(x, *image under embedding*(the *underlying embedding* of e, B), e(i))) = *flip*((i ↦ x(e(i))), B).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L17) · `OAI.Paper320.flip_reindex`

## `flip_reindex_singleton`

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let x be a function from J to Bool. Let i be an element of I.

Then (a ↦ *flip*(x, {e(i)}, e(a))) = *flip*((a ↦ x(e(a))), {i}).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L23) · `OAI.Paper320.flip_reindex_singleton`

## `reindex_symm`

Let I and J be types. Let e be a bijection from elements of I to elements of J. Let f be a function from (I → Bool) to Bool.

Then *coordinate renaming*(the *inverse* of e, *coordinate renaming*(e, f)) = f.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L27) · `OAI.Paper320.reindex_symm`

## `sensitivityAt_reindex`

*Setting A.* Let x be a function from J to Bool.

Then *local sensitivity*(*coordinate renaming*(e, f), x) = *local sensitivity*(f, (i ↦ x(e(i)))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L35) · `OAI.Paper320.sensitivityAt_reindex`

## `sensitivity_reindex`

*Setting A.*

Then *sensitivity*(*coordinate renaming*(e, f)) = *sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L48) · `OAI.Paper320.sensitivity_reindex`

## `blockSensitivityAt_le_reindex`

*Setting A.* Let x be a function from J to Bool.

Then *local block sensitivity*(f, (i ↦ x(e(i)))) ≤ *local block sensitivity*(*coordinate renaming*(e, f), x).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L61) · `OAI.Paper320.blockSensitivityAt_le_reindex`

## `blockSensitivityAt_reindex`

*Setting A.* Let x be a function from J to Bool.

Then *local block sensitivity*(*coordinate renaming*(e, f), x) = *local block sensitivity*(f, (i ↦ x(e(i)))).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L80) · `OAI.Paper320.blockSensitivityAt_reindex`

## `blockSensitivity_reindex`

*Setting A.*

Then *block sensitivity*(*coordinate renaming*(e, f)) = *block sensitivity*(f).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/Reindex.lean#L88) · `OAI.Paper320.blockSensitivity_reindex`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. Some functions read as a noun phrase: “the *inverse* of X” stands for *inverse*(X). A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *block sensitivity* | `OAI.Paper320.blockSensitivity` |
| *coordinate renaming* | `OAI.Paper320.reindex` |
| *flip* | `OAI.Paper320.flip` |
| *image under embedding* | `Finset.map` |
| *inverse* | `Equiv.symm` |
| *local block sensitivity* | `OAI.Paper320.blockSensitivityAt` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *sensitivity* | `OAI.Paper320.sensitivity` |
| *underlying embedding* | `Equiv.toEmbedding` |
