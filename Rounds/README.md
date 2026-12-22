# Rounds: improving a project's readings

The method is in [../METHOD.md](../METHOD.md), section 2. A project's rounds change only its own layer (its tables, its
grammar extension, `ir.toml`, its conventions); the tool stays as released. Keep each round's files in the project's
folder, as `Rounds/round-N/`.

| File | Use |
|---|---|
| `round.sh [-j N] PROJECT ROUND [PAGE…]` | build and gate: write and check the readings and glossary of the sample pages, web pages, extract the English, metrics, and (with `PREV=…`) the pairs of changed items. Several pages at once, each in a copy of the project (`Scripts/parallel.sh`, `page-job.sh`, `merge.py`): as many as the machine holds (`Scripts/jobs.py`: about 6 GB of memory per job, and one at a time if the copies would not fit on the disk), or `-j N` (`-j 1`: one at a time). Needs zsh |
| `reasons.py OUT.md [PAGE…]` | after round 0, from the project's folder: the items without a reading, sorted into what the project's layer can fix, what is not read by design, and what only the tool can fix |
| `extract.py OUT PAGE…` | from the project's folder: `english.md` (English only, with item ids), `labels.md`, `key.json`, `conventions.txt` (the pages' summary of the conventions), `conventions-full.txt` (the whole conventions page, for back-translation), and `paper.md` (the paper's statements and definitions, when the project has `Papers/`) |
| `metrics.py ROUND/NAME…` | the countable style items of STYLE.md, and the longest items |
| `pairs.py make OLD NEW OUT [PROJECT]`, `pairs.py score OUT` | the changed items of two rounds side by side, in random order, and the old round's items that the new one lacks, each marked unfolded or not (`left.md`, the gate); the pairwise verdicts counted |
| `prompts.py ROUND NAME` | the reviewers' prompts, each for a fresh subagent: review by dimension (`prompt-reader2.md`), pairwise comparison (`prompt-pairwise.md`), audit of the project's changes (`prompt-audit-project.md`, from `ROUND/project-changes.md`), of new grammar rules (`prompt-audit.md`, from `rules.py`), back-translation (`prompt-back.md`) |
| `rules.py OUT.md RULE…` | the rule cards of the named rules (the project's extension), for the audit |
| `backcheck.py DIR` | the back-translations checked by the kernel: compared with the declarations, not judged as readings (a translation may write a - b on ℕ) |
| `drift.py OLD NEW` | the reviews by dimension of two rounds, corrected for the reviewers' drift |
| `LAYER.md` | how to choose the changes of the project's layer: the levers (its tables) and heuristics, for the proposers of `prompt-lexicon.md` and `prompt-patterns.md` |
| `prompt-lexicon.md` | a sweep of the label words for a batch of pages: every label of the project's constants without words gets the paper's or the field's words, frames for relations, a decision to unfold or keep for each of the project's definitions (short Lean-only ones unfolded), the paper's names for variables and named terms; structures that need rules are listed for the grammar extension (`prompts.py ROUND NAME --lexicon BATCH [REVIEW]`) |
| `prompt-terms.md` | the field's glossary (`References/terms.md`) from the project's natural-language references, matched to its labels (`prompts.py ROUND NAME --terms`) |
| `prompt-patterns.md` | after the sweep: the prompt of a subagent that proposes a round's changes (as many as it finds, unless `[rounds] limit` in `ir.toml` sets a cap) from the review's patterns, the items found worse and the audits' notes (`prompts.py ROUND NAME --patterns NEXT [NOTES]`) |
| `join.py ROUND BATCH…` | from the project's folder, after a sweep's batches: their rows joined into `ROUND/<table>-rows.tsv` (one header each), and their notes into `ROUND/proposals.md`; where two batches give one constant different words, the first is kept and the conflict listed there for a decision (exit status 1) |
| `checkrows.py DIR…` | from the project's folder: proposed rows checked against what the tool accepts (frames, label words, display names), a label and a frame of one constant together; warnings for frames that will not be used (a noun phrase: frames read only claims) |
| `probe.py [DIR…]` | from the project's folder: the proposed frames (DIR's rows, as if applied) and the project's, each linearized and parsed back, and random trees of the project's grammar: a frame or rule that another rule also writes is reported before the round's run (no Lean) |
| `changes.py ROUND PREV [--only FILE --out NAME]` | from the project's folder, before the audit: `ROUND/project-changes.md`, one section per change (a constant's rows together, or a page's display names): the words before and after, the frame or decision with its why, the Lean definition (the project's source, from the file of the page that shows it; a library constant's type and docstring, from one Lean run), the items it changes with the first one's reading, the proposer's notes; `--only` for the audit of revised changes |
| `split.py review ROUND NAME K`, `split.py merge ROUND NAME`; `split.py audit ROUND K [FILE]`, `split.py merge-audit ROUND [FILE]` | faster reviews and audits: the review by dimension in K parallel parts (whole pages each, the same anchors), then merged into `review2.json`; the audit of `project-changes.md` (or FILE) in K parts, then merged into `project-audit.json`; a round's time is mostly its LLM steps (review ~20 min, proposal ~15, audit ~10; Lean a few minutes on ten pages), so the review, the proposals of a sweep and a long audit run in parts |
| `plan.py make ROUND`, `plan.py apply ROUND` | with `plan = "person"`: the round's changes as a checklist for the person (`plan.md`), then only the ticked ones kept, and the person's own changes set aside (`person.md`) to be turned into rows |
| `apply.py ROUND` | from the project's folder: the proposed rows (`ROUND/<table>-rows.tsv`) into the project's tables; the old tables are kept in `ROUND/tables-before/` |
| `STYLE.md`, `anchors.md`, `calibration.md` | the style standard the reviews refer to; items with agreed scores the reviewers read (anchors); items with agreed scores they score blind, which measure each review's offset (`split.py`) |

Round 0, the baseline: build (`round.sh`), the field's glossary when the project has `References/` (`--terms`), the
reviews, and the items without a reading sorted by reason (`reasons.py`); when most labels of the project's own
constants have no words yet, round 1 is a sweep of the label words (`--lexicon`, LAYER.md). A round, in short: build
(`round.sh`), measure (metrics, reviews), decide by pattern which changes of the project's
layer answer the reviews (anything that needs the tool goes into the tool's list), write them into
`ROUND/project-changes.md` (`changes.py`), audit them, let the person decide and sign, build the next round and compare it pairwise.

With Claude Code, the skill `ir-round` (`.claude/skills/ir-round/` in the tool's folder) puts these steps in order:
start Claude Code in the tool's folder, or copy that skill folder into `~/.claude/skills/` and start it anywhere,
and ask for rounds on a project, naming its folder. The skill reads METHOD.md and this folder's documents; the
judgment steps run as fresh subagents, and you decide and sign.

How the person takes part is the project's choice, in its `ir.toml` (METHOD.md 2.4): `[rounds] every = N` (asked
after every N rounds; 0: only at the end), `plan = "model"` or `"person"` (each plan waits for the person, who ticks,
strikes and adds: `plan.py`), `max_rounds` (default 3). Comments go into `round-N/feedback.md` at an asking point, or into the
project's `Rounds/feedback.md` at any time; the next proposer answers them first. Rounds that run without asking keep
their changes only if they pass the gates; the person signs the rules in any case.
