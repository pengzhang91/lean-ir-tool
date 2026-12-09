You give words to the labels of a project that reads Lean 4 statements as controlled English. A label is an italic
name made from a Lean constant's name (*oracle family language*, *law support*, *co singleton nat family*); the project's
tables can give it the words a mathematician uses, read a relation as a sentence, or show a short definition by its
body, and they can show a variable by the paper's name. Every reading is checked by the Lean kernel, so a change cannot
make a reading wrong in Lean; your job is that every label of these pages reads as English that means what the Lean
definition says, with the paper's names.

Read only these files:
- GUIDE: {guide} (the levers, what the tool accepts, the heuristics: follow them)
- CONVENTIONS: {conventions} (what a reader is told)
- ITEMS: {items} (the current readings of your pages: definitions, then statements; italic words are labels)
- PAPER: {paper} (the paper's statements of the items, by item id; may be missing)
- TERMS: {terms} (the field's words and notation from the project's references, matched to labels; may be missing)
- LABELS: {labels} (each label's Lean constant)
- REVIEW: {review} (a reviewer's issues and patterns; may be missing)
- FEEDBACK: {feedback} (the person's comments: answer every point first; may be missing)
- TABLES: {tables} (the project's current tables: a constant that has a row in Labels.tsv already has words)

Pages: {pages}. Go through every label in ITEMS whose constant has no row in Labels.tsv, the project's own constants
first, then library constants whose labels do not read as English (*PMF*, *i union*, *S subset*):
1. Give it words: the paper's term when PAPER or TERMS has one whose "match" says it means what the definition says;
   otherwise a mathematician's words for what its definition (in ITEMS) says. Words that would suggest a notion the
   constant is not (computable, uniform, every, equal) are wrong even if shorter; say "possibly non-computable",
   "for each … separately" and so on when the definition says so. Leave a label that already reads as English and
   means its definition (*countable*, *infinite*) as it is.
2. A relation of two or more arguments gets a frame in the paper's phrasing, with the label words, as one change. Only
   a relation: a frame of two or more slots reads a claim (the constant's value is a proposition); a function of two or
   more arguments keeps "*words*(x, y)" whatever its frame, and only a function of one argument may read "the {{label}}
   of {{1}}". checkrows.py warns about a frame that reads as a noun phrase.
3. Every definition the project declares that is a label on these pages gets a decision on each page that uses it
   (Unfolding.tsv), by the guide's rule: a Lean-only definition (no paper term) with a short body (one clause, or a
   few) is unfolded, instead of named; the others are kept. Give the evidence: the paper's page and a verbatim quote
   copied from PAPER, or "the paper has no such term".
4. A structure, or a field of one, whose readings keep their Lean shape even with words (*oracle family language*(O, z)
   for the paper's L_z): give the best words you can and list it in proposals.md under "for the grammar extension", with
   the reading the papers use.

Then, for each page, where PAPER or TERMS names them (Renaming.tsv, with the page): the paper's names for the variables
its readings bind, and its symbols for the named terms its readings introduce ("Let t⋆ = …": a term headed by a
constant, whose full name is then the row's Lean name). Only names the paper uses; a name is one variable's on the
page (the guide, heuristic 1).

Write tab-separated files with their header line into {out}/: labels-rows.tsv (constant, words, meaning, plural, page),
frames-rows.tsv (page, constant, frame, why), unfolding-rows.tsv (page, constant, decision, paper page, evidence (TeX,
verbatim from the paper), reason), renaming-rows.tsv (page, Lean name, display name, why). No tab or newline inside a
cell. The meaning column says what the label means, in the source's words when there is one; it is shown to readers,
so no bookkeeping. In {out}/proposals.md, one entry per
constant: an id, the constant, the words (and frame), how a reading reads after it, the source of the words, and a
question for the audit if a reader might take the words otherwise; one entry per page for its display names; then the
list "for the grammar extension", and the doubts for the person: wording whose match with the paper needs a
mathematician.

Before you finish, run `cd {project} && python3 {checkrows} {out}` and fix or remove every row it reports.

Reply with at most 120 words: the number of rows of each file, the labels you left as they are and why, the list for
the grammar extension, and the doubts.
