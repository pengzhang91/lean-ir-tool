# Style standard for IR readings

What a reading should look like, as rules that can be checked: by a script (metric) or by the reviewer
(checklist). Sources: the LLM rounds 0–3 (round-N/CHANGES.md) and Informath's generation passes and variant
penalties (Ranta, "Symbolic Informalization: Fluent, Productive, Multilingual", arXiv 2606.16893).

Rule 0 is not negotiable: every published reading parses back uniquely and the kernel checks it against the
declaration. A style rule is implemented as grammar rules plus selector choices, never by editing a single text. Where
several readings are possible, the best one by the metrics below may be chosen, but only among readings that pass rule 0.

| # | Rule | Example (bad → good) | Check | Status |
|---|---|---|---|---|
| S1 | One subject with several predicates is said once | M is *det* and M is *log space* → M is *det* and *log space* | metric: "X is … and X is" | done for labels and frames (Preds2–4) |
| S2 | One predicate of several subjects is said once | x is *prime* and y is *prime* → x and y are *prime* | metric: same predicate twice in a conjunction | not yet |
| S3 | Binders of one type are merged, one "such that" per block | there is q ∈ ℕ such that there is w ∈ ℕ such that → there are q, w ∈ ℕ such that | metric: "such that" per sentence | done (LetMany, ManyBind, ExistsMany) |
| S4 | A variable used once is quantified in place | for every *word* x, M *halts* on x → M *halts* on every *word* | checklist | not yet (Informath does it only when the variable occurs once) |
| S5 | A function of one argument reads as a noun | *length*(x) → the *length* of x | metric: label(X) with one argument | partly (OF_FRAME) |
| S6 | A relation reads as a sentence | *decides*(M, A) → M *decides* A | metric: label(X, Y) that is a Prop | partly (Frames.tsv, pilot only) |
| S7 | A negation sits in the predicate | it is false that n is *odd* → n is not *odd* | metric: "it is false that" | done (IsNotLbl, negated frames) |
| S8 | No sentence starts with a formula; two formulas are never side by side | Informath's "initial dollars" and "subsequent dollars" | metric | to measure |
| S9 | Brackets only where precedence needs them | ((2 · (M ^ 2)) + 1) → 2 · M ^ 2 + 1 | metric: deepest bracket nesting | done (round 2) |
| S10 | No Lean leakage | *dite*, *cases*, Option, ↑, universes when not needed, instance names | metric: list of Lean-only words | partly |
| S11 | Labels read as English | *get elem*, *ioo* → words a mathematician uses | metric: label words outside a word list | not yet (needs a lexicon, as Informath's symbol tables) |
| S12 | Three or more cases are a list | (a if P, and b if Q, and c otherwise) → By cases: … | checklist | not yet |
| S13 | Sentences stay short | hypotheses as separate "Suppose that" sentences | metric: words per sentence | partly (outline) |

## Metrics (script, no LLM; per item, then mean per page and project)

words; words per sentence; deepest bracket nesting; "such that" per sentence; repeated subject (S1); repeated predicate
(S2); one-argument label applications (S5); two-argument Prop labels (S6); "it is false that" (S7); sentences that start
with a formula, formulas side by side (S8); Lean-only words (S10); labels with words outside the word list (S11).

## Reviewer rubric (replaces the single score)

Per item, each with anchors: Lean leakage 0–2, notation load 0–2, structure 0–2, naming 0–2, understood at the first
reading (yes/no), and an overall score 1–5 as before. Every review gets the same anchor items (two or three per overall
score, scored once and kept), so reviewers are calibrated instead of corrected for drift afterwards. A change is
measured by blind pairwise comparison: the old and the new text of each changed item side by side, in random order,
"which is easier to read, or the same". Absolute scores track the overall level only. A user-scored set of about
20 items calibrates the LLM scores against a human reader.
