# Choosing a project's layer changes

How a round turns the reviews (and the paper, when the project has `Papers/`) into changes of the project's tables
(METHOD.md, step 2.4). The proposer is the person, or a fresh subagent given `prompt-lexicon.md` (the sweep of round 1, a batch of pages
each) or `prompt-patterns.md` (a round after it). Every change is a row
of a table; the kernel still checks every reading, so a change can make a reading harder to read, never wrong in
Lean. What the kernel cannot check is listed for the audit (`prompt-audit-project.md`) and for the person.

These heuristics come from an earlier reader of one project, tuned by hand over many rounds with a person reviewing
(35 papers; 175 frames, 181 display names, 604 decisions to unfold or keep). They say how to decide, not what: the
words and decisions of one project are never copied into another.

## The levers

| Table | Row | Applies | Checked by the kernel |
|---|---|---|---|
| `Labels.tsv` | constant, words, meaning, plural, page | every page (empty page) or that page, before the row without a page | no: the words are a name; the audit reads them against the definition |
| `Frames.tsv` | page, constant, frame, why | every page | the arguments and their order; the frame's words are read by the audit |
| `Renaming.tsv` | page, Lean name, display name, why | every page (empty page) or that page | yes: renaming is α-equivalence |
| `Unfolding.tsv` | page, constant, decision, paper page, evidence, reason | that page | yes: the unfolded reading is checked |
| `Unfold.tsv` | definition, local word, why | every page | yes |
| `ShowImplicit.tsv` | constant, parameters, why | every page | yes |
| `Over.tsv` | constant, why | every page | the type, yes; that the label names what an element is (*language family*, not *ring of integers*) is read by the audit |
| a grammar extension (`X.gf`, `XEng.gf`, `XLean.gf`, `X.py`; METHOD.md 1.5) | rules with an English and a Lean side, for the field's own constructions | every page that uses them | yes, and random trees for ambiguity; each rule is audited and signed |

## What the tool accepts

`checkrows.py DIR` checks proposed rows against these before they go into the tables (a refused row is lost work, and
in one project a quarter of the proposed frames were refused):
- A frame has `{label}` once and `{1}`, `{2}`, … each once, **at least two**; its other tokens are lower-case words
  that are not the grammar's logic words (or, not, every, some, no, if, then, …; "and" and "the" are allowed) and
  ( ) , - written with or without spaces: "{1} and {2} are {label}", "{2} is the {label} of {1}",
  "{4} is {label} ({2}, {3}) with respect to {1}", "{3} is ({1}, {2})-{label}". A one-argument function may read "the
  {label} of {1}"; a one-argument predicate has no frame: it reads "X is *words*", or "X *words*" when its label words
  begin with one of the tool's verbs (satisfies, has, contains, presents, …), so "X satisfies *Condition 1*" is the
  label words "satisfies Condition 1" (its negation reads "X does not *satisfy Condition 1*").
- A frame of two or more slots reads only a **claim**, with all its slots: a constant whose value is a proposition (a
  relation). A function of two or more arguments keeps *words*(x, y) whatever its frame ("the {label} {2} of {1}" is
  never used); a frame of a type former is not used either. `checkrows.py` warns about a frame that reads as a noun
  phrase, or whose constant the last build read as a value; after the build, `RULE-CARDS.md` lists the frames that no
  checked text uses, with the reason (a value, or the number of arguments).
- `probe.py DIR` then tries the proposed frames, with the project's, for ambiguity and for sentences that do not parse back
  (no Lean): a frame whose sentence another rule also writes would make every reading that uses it fail its check.
  Run `checkrows.py` and `probe.py` again after every revision (an audit's better form is a new frame too).
- Label words are words the tokenizer reads (letters, digits, a hyphen inside a word, a final '), unique among the
  project's labels on every page; no apostrophe-s, dash, prime or symbol. A row with a page gives the words on that
  page only (a paper that names the notion otherwise: "Condition 2" in Angluin's paper, "Angluin's condition" in
  later ones), before the row without a page. The plural is made from the head word, the word before the first
  preposition (*methods of presentation*, *multiclass hypotheses*); the `plural` column gives it where that is wrong.
- A display name is one word: letters and digits, Unicode subscripts (₁, ₘ, ₐ; there is no subscript for most
  letters, such as g or C), a final '; not ⋆, ^, _, not a reserved name (a, i, n, c, it, …), and not a Greek letter
  that an opened namespace of Mathlib makes notation (π, φ, θ, ψ, μ, σ, ζ, ω, Ω, Λ: Lean reads π back as Real.pi
  under `open Real`; `checkrows.py` refuses them).
- A label row and a frame row of one constant are **one change**: propose, check, audit and drop them together.
- Rows of `Labels.tsv`, `Frames.tsv` and `Over.tsv` end with `reviewed by`, which only the person fills in (a name and
  the row's digest, from `RULE-CARDS.md`); a proposal leaves it empty, and a changed row is unsigned again.
- The `meaning` column of `Labels.tsv` and the `why` of a frame are shown to readers (the conventions, the label table):
  they say what the label means, with the source's words. The round's bookkeeping (audit ids, the reason for a
  revision, the items it answers) goes into `proposals.md` and `AUDITS.md`, never into a table.

## Heuristics

1. **Follow the paper, then the field.** With paper statements, the paper decides names and notation; where it says
   nothing, the field's words from the project's references (`References/terms.md`), when they mean what the Lean
   definition says (its "match" column). A variable gets the paper's
   name for it on that page (`Renaming.tsv` with the page); a named term headed by a constant gets the paper's symbol
   on that page (the constant as Lean name). A display name that is taken in a statement is skipped there, so no
   letter means two things.
2. **Unfold or keep, per page, by one rule.** Keep the paper's own terms: a label whose notion the paper names. Unfold
   what only Lean names (a helper, a wrapper, a predicate a structure bundles) when its body is short: one clause, or
   a few. Keep a long body even without a paper name; its definition is on the page. Each decision gives its evidence:
   the paper's page and a verbatim quote that names or states the notion, or "the paper has no such term".
3. **Label words.** The paper's term when there is one; otherwise a mathematician's words for what the definition
   says. Never a familiar notion that the constant is not (a count that may be ∞ is not a "cardinality"; a filter is
   not "infinity"). An abbreviation stays only if the paper uses it; a plural or a verb in a label reads badly.
4. **Frames for relations, mostly role words.** A relation of two or three arguments reads as a sentence in the paper's
   phrasing ("x presents L", "M is no slower than G on S"). Add role words (is, of, on, at, for, from, with, in, to, by,
   than, using, given); a word that names an argument's role (threshold, rate, prompt) only when the definition gives
   it that role. The order must be the one a reader takes without thinking.
5. **Display names read as mathematics.** One letter for a sequence or a function (x(n), p(t)); a variable whose name
   repeats its type's word gets a letter; subscripts as the paper writes them (t_C).
6. **List the doubts, do not decide them.** A change whose words a reader might take otherwise goes into the round's
   `project-changes.md` with the question for the audit. Wording whose match with the paper needs a mathematician
   (indexing from 0 or from 1, "at step t", a condition the paper leaves implicit) is listed for the person.
7. **Patterns, not items.** A row applies wherever its constant or name occurs: a change made for one item must be
   right on every page where its row applies. Per-page rows (`Renaming.tsv`, `Unfolding.tsv` with a page) are the
   place for what holds on one page only.
8. **Batches may be large.** A round may change tens of labels and frames and a few hundred per-page decisions: the
   gates and the pairwise comparison measure the whole batch, and the audit reads every row with new words. If the
   project has check pages (METHOD.md 2.0: only when the rounds cover a part of it), leave them out: they measure
   whether the changes carry over.
9. **Structures need the grammar extension, not words.** A label can only rename a constant: a structure and its
   fields still read as *oracle family language*(O, z). When the readings of the field's main objects keep their
   Lean shape after their labels have words (a structure's projections, an algorithm's output at a step, a family
   indexed by ℕ), write rules of the project's grammar extension that read them as the papers do (“an indexed
   family of languages L_0, L_1, …”, “L_z”, “the output of G on x at step t”). Rules are heavier than rows: each has a
   rule card, an audit (`prompt-audit.md`) and a signature, so write few, for the constructions that occur most.
10. **What the layer cannot express** (a word defined once from a body and then used, a layout, a symbol name such as
   t⋆, label words per page) goes into the tool's list with its example, not into the round.

## The rhythm of rounds

From the rounds that went smoothly (a pilot of six pages, eleven rounds):
- When most labels of the project's own constants have no words yet (no row in `Tables/Labels.tsv`: the label is made
  from the Lean name), the next round is a **sweep of the label words** (every label of the project's constants in the
  statements, in parallel batches of pages: `prompts.py ROUND NAME --lexicon BATCH`), before more focused rounds:
  round 1 of a project read from scratch, or a later round when new pages bring many labels without words.
- After a first sweep (heuristics 1–5 over all pages), a round answers **the review's patterns**, each change with
  the number of items it touches, most items first. There is no limit on the number of changes unless the project
  sets one (`[rounds] limit` in `ir.toml`): the kernel checks every reading, the audit runs in parallel parts, and the
  pairwise comparison still tells which change made an item worse. (The pilot made ten to fifteen per round because
  its changes were to the tool itself.)
- A rejected change is **revised and audited again**, with the audit's better form when it gives one, not just
  dropped; `AUDITS.md` in the round's folder records the first verdict, the revision and the second verdict.
- **Stop** when a round has no audit rejection and its first pairwise comparison (before any undo, METHOD.md 2.4)
  finds no item worse; otherwise run another round, up to `max_rounds` (default 3).
