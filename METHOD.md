# From a Lean formalization to IR statements: the general method

How to take a Lean formalization (a paper's results, a library, a benchmark) and produce IR statements with ir-tool:
controlled-English readings that are easy to read and that the Lean kernel checks, one by one. Part 1 brings a project
onto the tool; part 2 improves the readings in rounds, with LLM reviewers and auditors and a person who decides and
signs; part 6 says how to change the tool itself. It sums up what was learned bringing several Lean projects onto
the tool.

The round scripts and prompt templates named below (`round.sh`, `prompts.py`, `prompt-*.md`, `STYLE.md`, …) are in
`Rounds/` (see its README); a project keeps its rounds' files in its own folder, as `Rounds/round-N/`.

## 0. Goal and invariants

Goal: readings that are easy to read and that the Lean kernel checks, every one of them.

Four things no round and no project may relax:
1. Every published English text parses back to exactly one tree, whose Lean side the kernel compares with the original
   declaration (`#check_statement`).
2. Random trees: every tree the grammar can generate parses back from its English as the only parse (no ambiguity).
   This is tested on a sample, not proved: each page's check draws random trees of its readings' grammar (with a
   fixed seed), and a page is published only when every tree of its sample comes back as the only parse.
3. The reading conventions tell the truth: a reader who follows them understands what Lean means (a case the
   conventions do not cover does not occur in a reading).
4. LLM verdicts are advice and provisional approvals; a person signs the rules (last column of each project's
   `Tables/RuleTiers.tsv`: a name and the digest of the rule's card, which counts only while the card is unchanged),
   and the rows of the tables that say what words mean (`Labels.tsv`, `Frames.tsv`, `Over.tsv`: last column
   `reviewed by`, a name and the row's digest, which `RULE-CARDS.md` lists with the unsigned rows).

Roles: LLM subagents review and audit (a fresh one each time, knowing nothing of the others or of our reasons, reading
only the files given); whoever makes the changes fixes rules by pattern; a person decides the direction and signs rules.

## 1. From a formalization to first readings

### 1.1 The Lean project

Build it (`lake build`) at a fixed commit; the tool reads its compiled files and never changes it. Note Lean's version
(the tool's Lean files are compiled with the project's Lean into `local/ir-build/`). What the tool needs is in
README.md, "Install".

### 1.2 The project folder

One folder per project (it may live inside the Lean project or next to it); every command runs in it. It holds:

- `ir.toml`:
  - `[lean]`: `project` (the Lean project's path), `pin` (its URL and commit, for links), `own_modules` and
    `own_prefix` (what is the project's own, as opposed to Mathlib), `preamble` (`open …`, local instances,
    `set_option`s that every checked file starts with: copy what the project's files open, such as `open scoped
    Classical`), `extra` and `vocabulary` (Lean files of the project's own for phrases its grammar uses), `memory_mb`
    and `seconds` (a Lean run that uses more memory, default 4500 MB, or prints nothing for longer, default 600 s, is
    stopped, and the check it was on is marked stopped; the environment's IR_LEAN_MEMORY_MB and IR_LEAN_SECONDS
    override them);
  - `[grammar] extensions`: the project's grammar extensions (1.5);
  - `[pages]`, `[web]`: titles, the first page, links to the source, the project's conventions page, and whether the
    Lean statements, the paper's notes and the definitions are shown open (`expanded = true`) or folded, and the page
    of the main theorems, linked from the index (`main = "PAGE"`);
  - `[glossary] closure`: also define the labels used by definitions, wherever they come from;
  - `plugin`: a Python file with optional hooks (headings, descriptions of declarations, checks that stop a page, such
    as a check that the quotations of a paper match it).
- `Tables/` (tab-separated, one header line; only `Pages.tsv` and `Inventory.tsv` are required, a missing table is
  empty):
  - `Pages.tsv` (page, title, source) and `Inventory.tsv` (page, declaration, module): which declarations are read, on
    which page. Write them by hand for a few pages, or with an `adapter.py` that derives them from the project's layout
    (for example one page per file, in import order, or one declaration per step of a proof);
  - `Unfold.tsv` (definitions whose body a reading must show, such as a definition whose name is a main theorem's
    whole statement) and `Unfolding.tsv` (per page);
  - `Renaming.tsv` (display names of bound variables), `ShowImplicit.tsv` (implicit arguments a label must show);
  - `Labels.tsv` (the words of a label, its meaning and plural, for every page or one page), `Frames.tsv` (labels
    read as sentences, "{1} {label} {2}", or as nouns, "the {label} of {1}") and `Over.tsv` (types read as "a
    *label* over A"): their rows end with `reviewed by`, which the person signs;
  - `Controls.tsv` (negative controls: edits of a reading that the kernel must reject, such as "n + 1" replaced by
    "n" or "<" by "≤"; and variants, edits it must accept);
  - `Fallbacks.tsv`, `GlossaryFallbacks.tsv` (written by the tools; a definition no mode made Lean accept is marked
    with the tool's version, and a later version searches again), `RuleTiers.tsv` (the rules of the project's
    grammar extensions with their tier and what to check, and who signed which rule; the core's rules, tiers and
    texts are in the tool's `Grammar/RuleTiers.tsv`, and a core rule without a row here is unsigned).
- `Papers/` (optional, recommended when the declarations formalize papers): `<page>.json`, the paper's statement of
  each declaration it states (its number, such as "Theorem 2.1", and the quotation, as text or as LaTeX), with the
  terms it uses, and the paper's definition of each label's notion it defines (keyed by the definition's Lean name,
  such as "Definition 2.3"); the format is in `Scripts/papers.py`. The web pages show them beside the readings ("In
  the paper"; a definition's on every page that reads it) and the rounds' reviewers read them: the paper's names and
  notation are what a reader of the readings knows. Neither the
  tool nor Lean checks a quotation (a plugin may: `check`).
- `References/` (optional, recommended): natural-language sources from which the rounds learn the field's words and
  notation: the papers the project formalizes (their full text), related papers, lecture notes, books. Text files
  (Markdown, LaTeX, plain text; a PDF converted to text first), listed in `References/README.md` with what each
  covers and the pages it concerns. They are not shown on the pages. A subagent reads them once
  (`prompts.py round-0 NAME --terms`, `prompt-terms.md`) and writes `References/terms.md`: each notion of the
  sources that a label stands for, with its words, notation and a quotation, and whether it matches the Lean
  definition. Every proposer reads that glossary.
- `README.md`: what the project is; `web.py` turns it into the about page.
- `Readings/`, `Web/`, `RULE-CARDS.md`, `local/` (caches): written by the tools.

### 1.3 First run

    python3 path/to/ir-tool/Scripts/reader.py --write --pages PAGE…   # readings of the theorems
    python3 path/to/ir-tool/Scripts/reader.py --all                   # check everything, write the log and rule cards
    python3 path/to/ir-tool/Scripts/glossary.py --write               # the definitions of the labels
    python3 path/to/ir-tool/Scripts/web.py                            # the web pages (Lean and IR side by side)

The tool reads one project at a time: the current folder, or the folder in `IR_PROJECT`. It keeps Lean's and GF's
results in `local/ir-cache/` and reuses a result while everything it depends on is the same; `IR_FRESH=1` (or
`reader.py --fresh`) reuses nothing: use it for the run before you publish. `Rounds/round.sh` writes many pages at
once, each in its own copy of the project folder, with the same readings as one page at a time; `-j N` sets how many
(by default what the machine holds, `Scripts/jobs.py`).

A declaration without a reading is listed with its reason. Usual reasons and what to do:
- "no checked reading yet (Lean: …)": Lean could not elaborate the English. Run `fallbacks.py PAGE` (it tries the
  fallback modes: types written, conversions written, implicit arguments shown, …, and records the first that works).
- "no reading yet (…)": the selector has no construction for that Lean shape (a new grammar rule, 1.5) or refuses
  it on purpose (inexact arithmetic, a case analysis it cannot state): the reason says which.
- a definition with a match, an inductive type, a structure: the glossary reads them by their equations, their
  constructors, their fields.

### 1.4 The baseline

Before changing anything: the numbers of readings and definitions, the controls (all rejected or accepted as
expected), all random trees recovered. Keep a copy of `Readings/`. Every later change is checked against it
(regression).

### 1.5 The project's own layer

The tool's grammar has only general rules (logic, sets, functions, numbers). What is particular to the project goes
into its folder, not into the tool, and is reviewed and signed like the tool's rules:
- labels that read badly: a display name (`Renaming.tsv` for variables) or a label lexicon (words or a phrase for a
  constant), a frame (`Frames.tsv`) for a relation;
- notations of the field (its own objects, the vocabulary of its papers): a grammar extension `X.gf`,
  `XEng.gf`, `XLean.gf` and `X.py` (when the selector uses the rules), listed in `[grammar] extensions`; its rules'
  names must differ from the core's, and if a new release of the tool adds a rule with the same name, GF refuses and
  the tool says which name to change;
- the types whose arithmetic the project vouches for as exact (`ir.toml`), its own conventions (shown after the
  tool's on the conventions page), and the meanings of its label words (shown in each page's table of labels).
Moving to another project means redoing only this layer.

## 2. Improving the readings in rounds

A round changes only the project's own layer (1.5): the tool stays fixed while rounds run, so that they can be
compared. A problem that only the tool can fix goes into the tool's list (2.6), with the project's example; the reading
stays as it is, or has no reading, with the reason. The list is for the tool's next version, or for a change of the
person's own copy of the tool, which only the person decides (part 6, “Changing the tool”): between two rounds, with
that section's checks, and the round after it changes only the tool, so that its pairwise comparison measures the
tool's change alone.

### 2.0 Setting up the rounds

1. Choose the sample: all pages if there are few; otherwise 6–10 pages covering the main theorems, pages with many
   definitions, and the kinds of Lean the project uses (structures, inductive types, match, sums, coercions, …). Keep
   the sample fixed across rounds, so that rounds can be compared.
2. Only when the sample is a part of the project (a large project): set aside a few other pages as a check, run them
   every few rounds; their results do not guide the rules, and show whether the project's rules carry over to its
   pages outside the sample. When the rounds cover every page, there are no check pages: the project's rules only
   have to be right on its own pages, and they are measured there.
3. Round 0 is the baseline: `round.sh PROJECT round-0 [PAGE…]`; then, when the project has `References/` (1.2), the
   field's glossary: `prompts.py round-0 NAME --terms` fills `prompt-terms.md` for a fresh subagent, which writes
   `References/terms.md` from the references and round 0's readings (written once, and again when the references
   change; every proposal and sweep reads it); then the reviews of step 2.3 (no pairwise comparison).
4. Sort round 0's statements and definitions without a reading by their reasons (`reasons.py`): what the project's
   layer can fix (its own classes to vouch for, implicit arguments to show, its vocabulary, labels) is the first
   rounds' work; what is not read by design (the conventions refuse it) stays; what only the tool can fix goes into
   the tool's list.
5. When most labels of the project's own constants have no words yet (no row in `Tables/Labels.tsv`: the label is
   made from the Lean name), as after round 0 of a project read from scratch, round 1 is a sweep of the label words
   (`Rounds/LAYER.md`, “The rhythm of rounds”): from the project's folder, for each batch of pages, `extract.py
   round-1/BATCH PAGE…`, then `prompts.py round-1 NAME --lexicon round-1/BATCH round-0/NAME/review2.json` fills
   `prompt-lexicon.md` for a fresh subagent; the batches run in parallel. Then `join.py round-1 round-1/BATCH…` joins
   their rows into `round-1/<table>-rows.tsv` and their notes into `round-1/proposals.md`, where a constant that two
   batches give different words is listed for a decision.


### 2.1 Each round: build and gate (script)

    PREV=round-(N-1) ./round.sh PROJECT round-N [PAGE…]

In order: write the readings → pages that lost a reading get a fallback mode and are written again → check everything
→ glossary → web pages → English sample → metrics → pairs with the previous round. **One Lean process at a time in a
folder** (each opens about 10 000 files). `-j N` runs N pages at once, each in its own copy of the folder with its own
Lean process; where the memory or the system's limit of open files does not hold N of them (two at once have hit the
limit on a Mac), use a smaller N, down to `-j 1`. Do not change the project's files or
the tool while a round runs (a Python process loads them when it starts; a change mid-run makes one round use two
versions).

Gate (otherwise fix or roll back): no item loses its checked reading; all random trees are recovered; no "exit 1" in
`round-N/run.txt`. Items, not numbers: every statement and definition of the previous round is in this one, except a
definition that this round unfolds, whose body is then in the checked readings that use it (so the number of
definitions may drop). `round-N/NAME-pairs/left.md` lists the previous round's items that this round lacks, each
marked unfolded or not, and `run.txt` counts them ("… lacking: 4 unfolded, 0 not"); one not unfolded is a lost
reading, unless `CHANGES.md` shows why not. The negative controls (`Tables/Controls.tsv`) quote the English: when a
reading changes, update its controls.

### 2.2 English sample (script; `round.sh` does it)

`extract.py` writes `round-N/NAME/english.md` (English only, by page, every item with an id), `labels.md` (each label's
Lean constant, for back-translation only) and `key.json` (id → page, kind, constant, text); with `Papers/`, also
`paper.md`, the paper's statement of each item it states and its definition of each label it defines, which the review
and the pairwise comparison read beside the readings, as the web pages show them.

### 2.3 Measurements

    python3 prompts.py round-N NAME     # fills each reviewer's prompt into round-N/prompts/

Give each prompt to a **fresh subagent**: "Follow the task in this file exactly: round-N/prompts/….md". They can run
at the same time.

| Measurement | What it is for | Input | Output |
|---|---|---|---|
| a. Metrics, `metrics.py` (no LLM) | track the countable items of STYLE.md round by round: words, bracket depth, "such that", one-argument labels, non-English labels, Lean-only labels, …; and list the items over the thresholds (a sentence of more than 60 words or 350 characters, a label application of 40 characters or more written twice), worst first: the first candidates for step 2.4 | key.json | `NAME-metrics.md`, metrics.json, long.md |
| b. Pairwise comparison, `prompt-pairwise.md` | **measure this round's changes**: the old and new text of each changed item side by side, in random order: which is easier to read | `NAME-pairs/pairs.md` | pairwise.json; `pairs.py score round-N/NAME-pairs` counts new better / old better / same |
| c. Review by dimension, `prompt-reader2.md` | the overall level and **the next round's patterns**: leak, notation, structure, naming (0–2), understood at the first reading, overall 1–5; each issue tied to a STYLE rule, with a rewrite that says exactly the same; recurring patterns | english.md, STYLE.md, anchors.md | review2.json |
| d. Rule audit, `prompt-audit.md` | new or changed rules: adversarial search for English that means something else than its Lean side; approve / approve with note / reject | `round-N/rules.md` (from the project folder: `python3 path/to/Rounds/rules.py round-N/rules.md RULE…`: the cards of the extension's new or changed rules) | rule-audit.json |
| d′. Audit of the project's layer, `prompt-audit-project.md` | the round's changes of the project's tables and declarations (label words, frames, display names, implicit arguments shown, exact arithmetic of its own classes and types): does any make the English mean something else | `round-N/project-changes.md` (each change, its Lean constant or definition, examples; from the project folder: `python3 path/to/Rounds/changes.py round-N round-(N-1)/NAME`; a long one in parts: `split.py audit round-N K`, then `split.py merge-audit round-N`) | project-audit.json |
| e. Back-translation (optional), `prompt-back.md` + `backcheck.py` | can the Lean be written back from the English alone: checked by the kernel | english.md, labels.md | back.json; from the project folder: `python3 path/to/Rounds/backcheck.py round-N/NAME` |

Reading the results:
- Reviewers drift. Measure changes by the pairwise comparison; use absolute scores only for the level. Anchors
  (anchors.md) must carry every dimension's score, or the dimensions drift. To see the drift: the mean change, between
  two rounds, of the items whose text did not change.
- Tell an auditor's counterexample that occurs in the project from one that is only possible. A possible one goes into
  the conventions, or the reading is refused (no reading, with the reason), or it waits as future work; do not build
  large machinery for cases that do not occur.

### 2.4 Deciding what to change

- Change rules by **pattern**, never single texts. In order of priority: the audit's rejections → the audit's notes →
  items the pairwise comparison found worse → the review's patterns (the STYLE rules with most issues).
- How to choose the changes is in `Rounds/LAYER.md`: the levers (the project's tables), and heuristics from an earlier
  project tuned by hand (follow the paper; unfold what only Lean names when its body is short, keep the paper's terms;
  label words that never suggest a notion the constant is not; frames of role words; list the doubts). Fresh
  subagents propose them from the readings, the paper and the reviews: round 1's sweep (`prompt-lexicon.md`, one batch
  of pages each: label words, frames, the decisions to unfold or keep, the paper's names for variables), then each
  round's changes (`prompt-patterns.md`); `checkrows.py` checks the rows against what the tool accepts and `probe.py` tries the frames for ambiguity; `apply.py round-N` writes them
  (`round-N/<table>-rows.tsv`) into the tables, keeping the old ones in `round-N/tables-before/`. After a first sweep,
  rounds answer the review's patterns (no limit on the number of changes unless `[rounds] limit` sets one); a rejected
  change is revised and audited again; the rounds stop when one has no rejection and its first comparison (before
  any undo) finds no item worse (LAYER.md).
- Every change goes into **the project's folder**: how labels read (`Tables/Labels.tsv`, the label lexicon;
  `Tables/Renaming.tsv`, display names of bound variables), relations
  read as sentences (`Tables/Frames.tsv`), implicit arguments to show (`Tables/ShowImplicit.tsv`), the field's
  notations and the English of core rules it reads otherwise (the project's grammar extension, `[grammar]
  english_overrides`), its own classes and types whose arithmetic is exact (`ir.toml`), its conventions.
- What the project's layer cannot express, or a rule that would be right for any Lean, goes into the tool's list for
  its next version, not into the round. A pattern that several projects need (words for a Mathlib constant, say) is a
  candidate for the tool.
- **How the person takes part** is the project's choice, in its `ir.toml`:

      [rounds]
      every = 1          # the person is asked after every N rounds (0: only after the last)
      plan = "model"     # or "person": at each asking point, the next round's plan waits for the person
      max_rounds = 3     # at most this many rounds (the default: in the tests the third round no longer gained)
      limit = 0          # at most this many changes per round after the first sweep (0: no limit)

  For example: rounds that run by themselves (`every = 0`); the person's comments after every round, the model
  deciding the changes (`every = 1`, `plan = "model"`); the model proposing every round and the person approving,
  striking and adding (`every = 1`, `plan = "person"`); or a check every three rounds (`every = 3`).
  - At each asking point the person sees the pages and the comparisons, and may write comments in
    `round-N/feedback.md`. The next round's proposer answers every comment first, or says why the layer cannot.
  - With `plan = "person"`, `Rounds/plan.py make round-N` writes `round-N/plan.md`: one checkbox per change (one
    constant's label and frame, one page's display names, one page's unfold decisions), ticked when the audit approves
    it. The person unticks what should not go ahead and writes their own changes at the end, in words; `plan.py apply
    round-N` drops the struck rows, and the person's own changes are turned into rows, checked (`checkrows.py`) and
    audited before the round is built.
  - At any time, in any mode, the person may write in the project's `Rounds/feedback.md`: every round reads it.
  - Between asking points a round keeps its changes if it passes the gate of 2.1 and no change stays rejected (a
    rejected change is revised and audited again, or dropped). An item that the pairwise comparison finds worse is
    traced to its changes, and only they are undone: its id in `pairwise-scored.json` (verdict "old") is the previous
    round's id, which `project-changes.md` lists under "Items it changes" of every change that touches it. Put those
    changes' rows back as they are in `round-N/tables-before/` (a key that was not there loses its row), build again
    and compare again, until no item is worse; `CHANGES.md` says which changes were undone and for which items. A
    change of what a label means and nothing else (its `meaning`, which the readings do not show) is kept or dropped
    by the audit alone: the pairwise comparison cannot see it. When the gate fails, fix the change that broke it or
    undo the round (copy `tables-before/` back). Either way the person signs the rules; the auditors' approvals are
    provisional.

### 2.5 Implementing and checking

1. Change the project's files. Every new rule of its extension gets a row in its `RuleTiers.tsv`; a rule whose card
   changed (its English or Lean) loses its signature by itself, since a signature names the card's digest.
2. Offline checks (no Lean): the grammar (the core and the extension) compiles; random trees with a small lexicon (frames and new categories
   included) are all recovered.
3. Small Lean tests: the edge cases as a few `theorem … := rfl` and `#ir_export`; check what the export records and
   decides.
4. One page first, then the whole round again (2.1).

### 2.6 Records

- `round-N/CHANGES.md`: each change (where, which comment it answers, how it is checked, status), the build, the
  measurements;
- `round-N/AUDITS.md`: each audit's points and what was done with them (first verdict, change, second verdict);
- `../DISCUSSION.md`: the discussion with the person, questions, answers, decisions (in their words);
- `approvals.tsv`: the LLM's provisional approvals; the person signs `RuleTiers.tsv` in batches.
- `Rounds/tool-needs.md` (in the project's folder): the tool's list, what only the tool can fix (2.4), each with
  the project's example and the round that found it, for the tool's next version.

## 3. Lessons (traps met so far)

- **The kernel compares definitions, not equivalent propositions.** Before reading a Lean function in words or as a
  case analysis, check that it is defined in that form (`Option.bind` matches on both its arguments, so reading it as a
  case analysis of one is rejected; `Fintype.card {x // P}` and `Finset.card (filter P univ)` are the same number but
  not the same term). The one exception is type conversions: a proposition is also accepted when `push_cast` or
  `norm_cast`, which only move conversions, proves it equivalent, by a proof the kernel checks
  (`Lean/IRTool/Check.lean`); no other equivalence is accepted.
- **Correctness first.** Measure the cost in readability with the pairwise comparison and record it (naming universes:
  18 of 18 pairs preferred the shorter text, and the names stay).
- **The export's shapes can mislead.** Proof arguments become plain variables before a rule looks at them (the dite rule
  never fired because of it); `Finset.sum`'s first argument is the index's type; a polynomial's instance term contains
  the ℕ instances of its exponents. Confirm the shape a rule relies on with a small test.
- **Failed random trees** usually come from a grammar compiled half-edited, or from a new rule that says the same
  English as an old one ("(i + 1) mod n" and ℕ's mod).
- **Regressions**: after a change to the tool (a new version, made with the same steps on its own sample projects), run
  every project in full (readings, glossary, controls) and check that the numbers do not drop; a new core rule gets a
  row in `Grammar/RuleTiers.tsv`.

## 4. Checklist for a new project

1. Build the Lean project; make the project folder (1.2); first run (1.3); fallbacks; the baseline (1.4) with a few
   negative controls on the main theorems.
2. Choose the sample pages (and check pages, for a part of a large project); `round.sh PROJECT round-0`; do 2.3 a, c (and e); sort the reasons
   (2.0, `reasons.py`).
3. Look at the patterns: add the project's own (label words, frames, notations) in its folder; the general ones go
   into the tool's list (2.4).
4. Each round: `PREV=… round.sh`, 2.3 a–d, 2.4 decide, 2.5 implement, 2.6 record. Go on while the pairwise comparison
   clearly favours the new texts, no audit rejects, and readings and definitions do not drop; stop when one or two
   rounds change little.
5. Finish: run everything again; the person signs `RuleTiers.tsv`; tidy `DISCUSSION.md`.

## 5. Files

```text
lean-ir-tool/
├── README.md, METHOD.md     Start here; the method in full
├── figures/                 The two figures of README.md
├── Grammar/
│   ├── IR.gf                The grammar's rules (abstract syntax)
│   ├── IREng.gf, IRLean.gf  English and Lean for each rule
│   └── RuleTiers.tsv        Each core rule's tier and what to check
├── Lean/IRTool/
│   ├── Export.lean          #ir_export: a declaration's full type as JSON
│   ├── Check.lean           #check_statement: the kernel comparison
│   ├── Glossary.lean        A definition stated as a theorem, proved by Iff.rfl or rfl
│   └── Vocabulary.lean      Lean devices for English that has no library constant
├── Scripts/
│   ├── reader.py            Writes and checks the readings of the pages
│   ├── glossary.py          The same for the definitions of the labels
│   ├── web.py, papers.py    The web pages; the paper's statements beside the readings
│   ├── selector.py          Chooses one grammar tree per declaration
│   ├── runner.py            Reads ir.toml; runs Lake, Lean and GF
│   ├── cards.py             RULE-CARDS.md: one card per rule, with examples
│   ├── fallbacks.py, unfolding.py, throughout.py
│   │                        Fallback forms; definitions shown by body or label; settings shared by a page
│   └── parallel.sh, page-job.sh, merge.py, jobs.py
│                            Writing pages in parallel, each in its own copy of the project folder
├── Web/                     Page templates, the conventions page, style.css
├── Rounds/                  Improving a project's layer in rounds (see Rounds/README.md)
├── examples/
│   ├── first/               The first example: two theorems, run.sh
│   ├── sensitivity/         An openai/math result: 268 theorems, after six rounds
│   └── feige/               Feige's conjecture, with the paper's statement
└── .claude/                 The ir-round skill for Claude Code, and edit permissions
```

## 6. Changing the tool

A release is a version whose checks and rules were tested on every test project, and whose rules its author reviewed.
You may change your copy; the license allows it. Keep it in git. Then your changes are your own commits, a new release
merges with them, and you can send back what would help everyone (an issue or a pull request, with the example).

First try the project's layer. It is kept across new releases. Change the tool only for what the layer cannot do. The
risk depends on where the change is:

- **How a reading is chosen or laid out** (`Scripts/selector.py`, the layout in `Scripts/web.py`): only how well it
  reads. Steps 4–6 still check every reading.
- **The grammar's rules** (`Grammar/`): what the English means. A rule whose card changes loses its signature. It must
  be audited (2.3 d) and signed again.
- **The checks themselves**: steps 4–6 (`Lean/IRTool/Check.lean`, the parse in `Scripts/reader.py` and
  `Scripts/glossary.py`), the web pages' check of their layout (`Scripts/web.py`), and the rule cards and signatures
  (`Scripts/cards.py`). A reading's trust rests on them. Once you change them, it rests on you.

After a change, run every page again and check the gate of 2.1: no item loses its checked reading, and all
random trees are recovered. Audit and sign the rules that lost their signature. Commit the change, with what it does
and why. With rounds, change the tool between two rounds, never during one. The next round then changes only the tool,
so its comparison measures the tool's change alone.

Claude Code, run in this folder, asks before it edits the tool's files (`.claude/settings.json`). The skill `ir-round`
changes the tool only when you ask for that change.
