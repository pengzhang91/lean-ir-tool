# Calibration items

Items that every review scores blind, among its own (split.py puts them into each part as the page "X"; the reviewers
are not told their scores). Each kept the same text and got the same overall score in every review of the TCS pilot
rounds (2026-11/12; the number of reviews in brackets). `split.py merge` compares each part's scores of them with these,
reports the part's offset (its mean minus the agreed mean), and leaves them out of the round's items: a round whose
reviewers score lower or higher than earlier ones shows it, instead of reading as a change in the readings.
They are not the anchors (`anchors.md`), which the reviewers read with their scores.

## X.S1 overall 5 (9 reviews)

Let c, k and n be natural numbers.

Then *polynomial clock*(c, k, n) = c · (n + 2) ^ k.

## X.S2 overall 5 (11 reviews)

*stay* is a *head move*.

## X.S3 overall 4 (10 reviews)

There is a function f from *instance* to *word* with the following properties:
- f *has polynomial implementation*.
- Let S be an *instance*. Then f(S) *is common superstring* of S and *length*(f(S)) ≤ 2 · *opt*(S).

## X.S4 overall 4 (11 reviews)

Let V be a type. Let C be an element of *circuit 3*(V). Let j ∈ {0, …, *middle count*(C) − 1}. Let x be an element of *cube*(V).

Then *middle eval*(C, j, x) = (*true* if *raw clause eval*(*bottom*(C, i), x) = *true* for every i ∈ *middle*(C, j), and *false* otherwise).

## X.S5 overall 3 (10 reviews)

Let M be a *finite multi tape machine*. Let input be a list of Booleans. Let output be a Boolean. Let time ∈ ℕ.

M *multi tape halts in* at most time steps on input with output output if and only if the following holds.

There is k ∈ ℕ with the following properties:
- k ≤ time.
- There is an element c of *cfg*(M) such that *run steps*(*step*(M), k, *some*(*init*(M, input))) = *some*(c) and *step*(M, c) = *none* and *accept*(M, *q*(c)) = output.

## X.S6 overall 3 (8 reviews)

Let F be a type. Assume that F is *field*.

Then *formal alpha*(F) = *dual exponent*(*formal omega*(F, 1, 1)).

## X.S7 overall 2 (11 reviews)

Let f be a function from *instance* to *word*.

f *has polynomial implementation* if and only if the following holds.

There is an element M of *TM 2 computable in poly time*(*encode instance*, *encode word*, f), depending only on f, with the following property.

Let k be an element of *K*(*tm*(*to TM 2 computable aux*(M))).

Then *Γ*(*tm*(*to TM 2 computable aux*(M)), k) is *finite*.

## X.S8 overall 2 (4 reviews)

Let S be a type. Let step be a function from S to optional elements of S. Let n ∈ ℕ. Let c be an optional element of S.

Then *run steps*(step, n, c) = *iterate*((oc ↦ *bind*(oc, step)), n, c).
