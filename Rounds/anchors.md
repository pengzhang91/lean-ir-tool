# Anchor items

Each was scored the same overall by four independent reviewers (rounds 0–3, text unchanged); the dimension scores
are the median of the reviews by dimension of rounds 4–6 where the text was the same. Score new items on the same
scale, for every dimension. No item has had overall score 1 ("cannot tell what it says").

## Overall 5 (dimensions: not reviewed with this text)

Let A and B be real numbers.

Suppose that 1 < A. Suppose that A ^ 2 < B.

Then 2 < *log*(B) / *log*(A).

## Overall 5 (leak 0, notation 0, structure 0, naming 0, first reading: yes)

All of the following hold:
- *move*(*left*, z) = z − 1 for every z ∈ ℤ.
- *move*(*stay*, z) = z for every z ∈ ℤ.
- *move*(*right*, z) = z + 1 for every z ∈ ℤ.

## Overall 4 (leak 0, notation 1, structure 0, naming 0, first reading: yes)

Let N ∈ ℕ. Let w ∈ ℝ.

Then *wire dimension*(N, w) = *ceil*((N : ℝ) ^ w).

## Overall 4 (leak 0, notation 1, structure 0, naming 0, first reading: yes)

Let q, w and h be natural numbers. Let nextState ∈ {0, …, q}. Let write be a function from {0, …, w − 1} to Bool. Let workMove be a function from {0, …, w − 1} to *direction*. Let inputMove be a function from {0, …, h − 1} to *direction*.

Together, these make an element of *action*(q, w, h).

## Overall 3 (leak 2, notation 1, structure 0, naming 1, first reading: no)

Let ω be a function from ℝ to ℝ.

Then *dual exponent*(ω) = *s sup*((the set of t ∈ *icc*(0, 1) such that ω(t) = 2)).

## Overall 3 (leak 1, notation 2, structure 1, naming 1, first reading: no)

Let q, w and h be natural numbers. Let M be an element of *machine*(q, w, h). Let x be a *word*. Let coins be a *coin tape*. Let t ∈ ℕ.

Then *space through*(M, x, coins, t) = (the sum of #*image*((s ↦ *work pos*(*run*(M, x, coins, s), k)), {0, 1, …, (t + 1) − 1}) over all k ∈ {0, …, w − 1}).

## Overall 2 (leak 2, notation 1, structure 0, naming 2, first reading: no)

Let k, q and g be natural numbers. Let M be an element of *machine*(k, q, g). Let input be a list of Booleans. Let t ∈ ℕ.

Then *run*(M, input, t) = *iterate*((c ↦ *get d*(*step*(M, c), c)), t, *initial*(M, input)).

## Overall 2 (dimensions: not reviewed with this text)

Let M, r and d be natural numbers. Let T be an element of *regular tournament*(M). Let A be an element of *good labeling*(*to tournament*(T), r).

Then *final witness*(d, T, A) = *reindex*(*equiv fin of card eq*(*final coordinates card*(d, M, r)), *final boolean*(d, T, A)).
