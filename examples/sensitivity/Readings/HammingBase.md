# Hamming balls used by the initial nested predicates (HammingBase.lean)

Declarations: OAI/Combinatorics/Sensitivity/HammingBase.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## Throughout

Each setting below begins several readings on this page. A reading that begins with “*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the mark and checks the full reading.

### Setting A

Let I and C be finite types. Let centers be a function from C and I to Bool.

## `hammingDist_flip_self`

Let I be a finite type. Let x be a function from I to Bool. Let i be an element of I.

Then *Hamming distance*(x, *flip*(x, {i})) = 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L14) · `OAI.Paper320.hammingDist_flip_self`

## `hammingDist_le_flip_add_one`

Let I be a finite type. Let x be a function from I to Bool. Let z be a function from I to Bool. Let i be an element of I.

Then *Hamming distance*(x, z) ≤ *Hamming distance*(*flip*(x, {i}), z) + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L25) · `OAI.Paper320.hammingDist_le_flip_add_one`

## `hammingDist_flip_le_add_one`

Let I be a finite type. Let x be a function from I to Bool. Let z be a function from I to Bool. Let i be an element of I.

Then *Hamming distance*(*flip*(x, {i}), z) ≤ *Hamming distance*(x, z) + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L31) · `OAI.Paper320.hammingDist_flip_le_add_one`

## `hammingDist_flip_eq_add_one`

Let I be a finite type. Let x be a function from I to Bool. Let z be a function from I to Bool. Let i be an element of I.

Suppose that x(i) = z(i).

Then *Hamming distance*(*flip*(x, {i}), z) = *Hamming distance*(x, z) + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L37) · `OAI.Paper320.hammingDist_flip_eq_add_one`

## `ballPredicate_eq_true`

*Setting A.* Let R ∈ ℕ. Let x be a function from I to Bool.

The following are equivalent:
- *Hamming ball indicator*(centers, R, x) = *true*.
- There is an element c of C such that *Hamming distance*(x, centers(c)) ≤ R.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L55) · `OAI.Paper320.ballPredicate_eq_true`

## `ballPredicate_nested`

*Setting A.* Let R ∈ ℕ. Let S ≥ R. Let x be a function from I to Bool.

Suppose that *Hamming ball indicator*(centers, R, x) = *true*.

Then *Hamming ball indicator*(centers, S, x) = *true*.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L60) · `OAI.Paper320.ballPredicate_nested`

## `ballPredicate_zero_flip`

*Setting A.* Let R ∈ ℕ. Let x be a function from I to Bool. Let i be an element of I.

Suppose that *Hamming ball indicator*(centers, R, x) = *false*. Suppose that *Hamming ball indicator*(centers, R, *flip*(x, {i})) = *true*.

Then there is an element c of C such that *Hamming distance*(x, centers(c)) = R + 1 and x(i) ≠ centers(c, i).

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L66) · `OAI.Paper320.ballPredicate_zero_flip`

## `near_center_unique`

Let I and C be types. Assume that I is *finite*. Let centers be a function from C and I to Bool. Let R ∈ ℕ.

Suppose that for all elements a and b of C, if a ≠ b, then 2 · (R + 1) < *Hamming distance*(centers(a), centers(b)).

Let x be a function from I to Bool. Let a and b be elements of C.

Suppose that *Hamming distance*(x, centers(a)) ≤ R + 1. Suppose that *Hamming distance*(x, centers(b)) ≤ R + 1.

Then a = b.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L81) · `OAI.Paper320.near_center_unique`

## `ballPredicate_sensitivityAt_zero_le`

*Setting A.* Let R ∈ ℕ. Let B = *Hamming ball indicator*(centers, R).

Suppose that for all elements a and b of C, if a ≠ b, then 2 · (R + 1) < *Hamming distance*(centers(a), centers(b)).

Let x be a function from I to Bool.

Suppose that B(x) = *false*.

Then *local sensitivity*(B, x) ≤ R + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L91) · `OAI.Paper320.ballPredicate_sensitivityAt_zero_le`

## `ballPredicate_no_joint_zero`

*Setting A.* Let R and S be natural numbers.

Suppose that R < S.

Let x be a function from I to Bool. Let i be an element of I.

Suppose that *Hamming ball indicator*(centers, S, x) = *false*. Suppose that *Hamming ball indicator*(centers, R, *flip*(x, {i})) = *true*.

Then *a contradiction* holds.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L115) · `OAI.Paper320.ballPredicate_no_joint_zero`

## `ballPredicate_no_joint_one`

*Setting A.* Let R and S be natural numbers.

Suppose that R < S.

Let x be a function from I to Bool. Let i be an element of I.

Suppose that *Hamming ball indicator*(centers, R, x) = *true*. Suppose that *Hamming ball indicator*(centers, S, *flip*(x, {i})) = *false*.

Then *a contradiction* holds.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L124) · `OAI.Paper320.ballPredicate_no_joint_one`

## `ballPredicate_eq_nearestDistance`

Let I and C be finite types. Assume that C is *nonempty*. Let centers be a function from C and I to Bool. Let R ∈ ℕ. Let x be a function from I to Bool.

Then *Hamming ball indicator*(centers, R, x) = *true* exactly when *distance to nearest center*(centers, x) ≤ R.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L138) · `OAI.Paper320.ballPredicate_eq_nearestDistance`

## `nearestDistance_le_flip_add_one`

Let I and C be finite types. Assume that C is *nonempty*. Let centers be a function from C and I to Bool. Let x be a function from I to Bool. Let i be an element of I.

Then *distance to nearest center*(centers, x) ≤ *distance to nearest center*(centers, *flip*(x, {i})) + 1.

[Lean declaration](../../lean/OAI/Combinatorics/Sensitivity/HammingBase.lean#L143) · `OAI.Paper320.nearestDistance_le_flip_add_one`

## Labels

Each label in italics stands for one Lean constant. Its words are the project's (`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A property of one argument reads “X is *label*”; other labels, functions of one argument among them, read “*label*(X, Y, …)”, with the arguments in Lean's order. A proof argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: Lean supplies it. Any other proof argument is shown.

| Label | Lean constant |
|---|---|
| *Hamming ball indicator* | `OAI.Paper320.ballPredicate` |
| *Hamming distance* | `hammingDist` |
| *a contradiction* | `False` |
| *distance to nearest center* | `OAI.Paper320.nearestDistance` |
| *false* | `Bool.false` |
| *finite* | `Fintype` |
| *flip* | `OAI.Paper320.flip` |
| *local sensitivity* | `OAI.Paper320.sensitivityAt` |
| *nonempty* | `Nonempty` |
| *true* | `Bool.true` |
