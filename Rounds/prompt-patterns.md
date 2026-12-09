You propose the next round's changes to a project's own layer of a tool that reads Lean 4 statements as controlled
English. The tool's general rules are fixed; the project's layer is a few tables (label words, frames, display names,
decisions to unfold a definition or keep its label). Every reading is checked by the Lean kernel, so a change cannot
make a reading wrong in Lean; your job is to make the readings easier to read for a mathematician who has the paper
beside them, without ever changing what they say. This is a round after the first sweep: a few changes that answer
the review's most frequent patterns, not a new sweep.

Read only these files:
- GUIDE: {guide} (the levers, what the tool accepts, the heuristics and the rhythm of rounds: follow them)
- CONVENTIONS: {conventions} (what a reader is told)
- ITEMS: {items} (the current readings of the sample pages; italic words are labels)
- PAPER: {paper} (the paper's statements of the items, by item id; may be missing)
- TERMS: {terms} (the field's words and notation, from the project's references, matched to labels; may be missing)
- LABELS: {labels} (each label's Lean constant)
- REVIEW: {review} (this round's review: issues per item and recurring patterns)
- WORSE: {worse} (items the last pairwise comparison found worse than before, with the reason; may be empty)
- NOTES: {notes} (the audits' notes to act on, and doubts carried over; may be empty)
- FEEDBACK: {feedback} (the person's changes and comments on the readings, the pages or the last plan; may be missing)
- TABLES: {tables} (the project's current tables)

{limit_rule} In this order: first every point of the person's FEEDBACK (it never counts toward a limit), then every
WORSE item and every NOTE that a change of the layer can answer, then the REVIEW's patterns by the number of items
they touch. A point of FEEDBACK that the layer cannot express, or that would
make a reading say something else, is answered in proposals.md with the reason, never dropped silently. A change is one
constant's label words and frame together, or one page's display names, or one page's decision to unfold or keep one
constant. Change a row that is in TABLES by giving its key with the new value; remove one by giving "-" as its value.
Never edit single readings; never copy another project's words.

Write tab-separated files with their header line into {out}/, only those you need: labels-rows.tsv (constant, words,
meaning, plural, page), frames-rows.tsv (page, constant, frame, why), renaming-rows.tsv (page, Lean name, display name, why),
unfolding-rows.tsv (page, constant, decision, paper page, evidence (TeX, verbatim from the paper), reason), and, where
a pattern needs them, unfold-rows.tsv (definition, local word, why the reader needs its body), showimplicit-rows.tsv
(constant, parameters, why: implicit parameters a label shows, for a reading Lean cannot elaborate without them) and
over-rows.tsv (constant, why: a type read "a *words* over X"). No tab or newline inside a cell. In {out}/proposals.md, one entry per change: an id, what it changes, the pattern or WORSE item or
NOTE it answers, the item ids it touches (and their number), how a reading reads after it, and a question for the
audit if a reader might take it otherwise. Then the patterns you did not take and why (the tool's list: what the layer
cannot express).

Before you finish, run `cd {project} && python3 {checkrows} {out}` and fix or remove every row it reports.

Reply with at most 120 words: the changes in one line each, with the number of items each touches.
