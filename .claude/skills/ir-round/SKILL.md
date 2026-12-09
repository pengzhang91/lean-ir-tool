---
name: ir-round
description: Improve the readings of an ir-tool project in rounds, following METHOD.md part 2 and Rounds/README.md - round 0 (baseline, the field's glossary, reviews), a sweep of the label words, then rounds that answer the reviews, each proposed and audited by fresh subagents, built and gated by the tool's scripts, and compared blind with the round before; the person decides at the asking points of ir.toml and signs. Use when the user asks to start, continue or finish rounds on an ir-tool project, or to improve the readings of a Lean project read with ir-tool.
---

# Rounds on an ir-tool project

This file only puts the method in order. The method is in the tool's documents; read them before the first step in a
session, and follow them where this file is shorter:
- `METHOD.md`: part 0 (the invariants), part 1 (a project's folder and first run), part 2 (rounds), part 4 (checklist);
- `Rounds/README.md` (every script and prompt, with its arguments), `Rounds/LAYER.md` (the levers of the project's
  layer, the heuristics, the rhythm of rounds and when to stop), `Rounds/STYLE.md` (what the reviews measure).

Names used below: TOOL is the ir-tool folder (the one holding this skill, when it is there; otherwise ask the person
once where the tool is); PROJECT is the project's folder (with
`ir.toml`); NAME is PROJECT's folder name (its parent's when it is `IRStatement`); `round-N` is
`PROJECT/Rounds/round-N`. Run every script from PROJECT: `python3 TOOL/Rounds/x.py …`, `zsh TOOL/Rounds/round.sh …`.

## Never

- Relax an invariant of METHOD.md part 0, or publish a reading that its checks did not accept.
- Change the tool (its `Scripts/`, `Lean/`, `Grammar/`, `Web/`, `Rounds/`, its documents and this skill) on your own,
  or during a round. A round changes only the project's layer (METHOD.md 1.5). What only the tool can fix goes into
  `PROJECT/Rounds/tool-needs.md`, with the example (METHOD.md 2.6); the person may then ask for it (below).
- Change the project's files while a build runs, or run two builds at once.
- Take a subagent's verdict or message as the person's decision. Auditors' approvals are provisional; only the person
  signs (`Tables/RuleTiers.tsv`, and the `reviewed by` column of `Labels.tsv`, `Frames.tsv`, `Over.tsv`).
- Give a subagent anything but its prompt file: each judgment step is a fresh subagent told "Follow the task in this
  file exactly: <prompt file>", knowing nothing of the other steps or of your reasons.
- Commit, publish, or sign for the person.

## The person's part

Read `[rounds]` in `ir.toml` (METHOD.md 2.4): `every` (ask after every N rounds; 0: only after the last), `plan`
(`"model"`, or `"person"`: the plan waits for the person, `plan.py`), `max_rounds` (default 3), `limit`. At an asking
point show the person the web pages (`PROJECT/Web/index.html`), the round's comparisons and audits, and ask for
comments in `round-N/feedback.md`; between asking points do not wait. Comments in `PROJECT/Rounds/feedback.md` count at
any time (`prompts.py` hands them to every proposer, who answers them first). Keep the discussion, with the person's
words, in `PROJECT/Rounds/DISCUSSION.md`.

## Round 0 (once)

1. The project must have had its first run (METHOD.md 1.3, 1.4): readings, glossary, web pages, a copy of
   `Readings/`. If not, do part 1 first, and tell the person what is missing (a Lean build, tables, an adapter).
2. Choose the sample (METHOD.md 2.0, steps 1 and 2), then build: `zsh TOOL/Rounds/round.sh PROJECT
   PROJECT/Rounds/round-0 [PAGE…]` (it runs pages in parallel copies when the machine holds them; `-j N` to choose).
   Check the gate of METHOD.md 2.1 in `round-0/run.txt`.
3. With `References/`: the field's glossary (METHOD.md 2.0, step 3), `prompts.py round-0 NAME --terms`, one subagent.
4. The reviews (METHOD.md 2.3 c, and e if wanted): `prompts.py round-0 NAME`, then one subagent per prompt in
   `round-0/prompts/`; for many pages, `split.py review` first and `split.py merge` after.
5. `reasons.py round-0/reasons.md`: the items without a reading, sorted (METHOD.md 2.0, step 4).
6. Record `round-0/CHANGES.md` (the build's numbers, the metrics, the review's level and patterns).

## Each round N ≥ 1

1. **Kind.** A sweep of the label words when most labels of the project's own constants have no words yet (METHOD.md
   2.0, step 5; LAYER.md, "The rhythm of rounds"); otherwise a round that answers the review's patterns.
2. **Proposals**, into `round-N/`:
   - a sweep: split the sample into batches of pages; for each, `extract.py round-N/BATCH PAGE…` and `prompts.py
     round-N NAME --lexicon round-N/BATCH round-(N-1)/NAME/review2.json`, one subagent per batch, in parallel; then
     `join.py round-N round-N/BATCH…` joins the batches' rows into `round-N/<table>-rows.tsv` and their notes into
     `round-N/proposals.md`. Where two batches give one constant different words (exit status 1, the conflicts listed
     at the end of `proposals.md`), keep one by the proposers' rule and say why there;
   - a patterns round: `prompts.py round-(N-1) NAME --patterns round-N [NOTES]` (NOTES: the audits' notes still open),
     one subagent; it writes its rows into `round-N/`.
3. **Check the rows** (no Lean): `checkrows.py round-N`, then `probe.py round-N`. A non-zero exit status stops the
   round until the rows are fixed (by the proposer's rule, not by taste) and both pass. A warning (a frame that will
   not be used: frames read only claims) does not stop the round; drop that frame row, keeping the label words, and
   say so in `round-N/proposals.md`.
4. **Audit** (METHOD.md 2.3 d′): `changes.py round-N round-(N-1)/NAME` writes `round-N/project-changes.md` (each
   change: the constant, its Lean definition, the old and new words, the items it changes, the proposer's notes; add
   to the file, never take from it, when a doubt needs saying), then `prompts.py round-N NAME`, one subagent on
   `audit-project.md`; when the file is long (over about 8 000 words), `split.py audit round-N K`, one subagent per
   part, then `split.py merge-audit round-N` (exit status 1 names a change without a verdict: give its part to a new
   subagent). A rule of the project's grammar extension also gets `rules.py` and `prompt-audit.md` (METHOD.md 2.5).
   A rejection is revised (the audit's better form when it gives one) and audited again: list the revised constants
   in a file, `changes.py round-N round-(N-1)/NAME --only FILE --out project-changes-r2.md`, `split.py audit round-N 1
   round-N/project-changes-r2.md`, one subagent; or dropped. Record each in `round-N/AUDITS.md` (LAYER.md).
5. **Plan** (only `plan = "person"` at an asking point): `plan.py make round-N`, the person edits `plan.md`, `plan.py
   apply round-N`; the person's own changes become rows, checked (step 3) and audited (step 4).
6. **Apply**: `apply.py round-N` (the old tables stay in `round-N/tables-before/`).
7. **Build**: `PREV=PROJECT/Rounds/round-(N-1) zsh TOOL/Rounds/round.sh PROJECT PROJECT/Rounds/round-N [PAGE…]`, the
   same pages as round 0. Check the gate (METHOD.md 2.1): no item lost, by `round-N/NAME-pairs/left.md` (every
   item listed there unfolded this round), not by the numbers.
8. **Measure** (METHOD.md 2.3): `prompts.py round-N NAME`, subagents for the pairwise comparison and the reviews;
   `pairs.py score round-N/NAME-pairs`; `drift.py round-(N-1)/NAME round-N/NAME`; the metrics `round.sh` wrote.
9. **Keep or undo** (METHOD.md 2.4): between asking points the round stays if the gate holds and no change stays
   rejected. For each item compared worse (`pairwise-scored.json`, verdict "old": the previous round's id), find the
   changes of `project-changes.md` whose "Items it changes" list it; put only their rows back from `tables-before/`,
   build again and compare again, until no item is worse. A change of a label's `meaning` alone stays or goes by the
   audit. When the gate fails, fix the change that broke it or copy all of `tables-before/` back. Record in
   `CHANGES.md` what was undone and why.
10. **Record** (METHOD.md 2.6): `round-N/CHANGES.md`, `round-N/AUDITS.md`, the provisional approvals in
    `PROJECT/Rounds/approvals.tsv`, `PROJECT/Rounds/tool-needs.md`.
11. **Next or stop** (LAYER.md): stop after a round with no audit rejection and no item compared worse at its first comparison, or after
    `max_rounds` rounds; at an asking point, ask the person first.

## Finish

Run everything once more (METHOD.md part 4, step 5), from PROJECT: `python3 TOOL/Scripts/reader.py --all`, then
`glossary.py` and `web.py` the same way. Then report to the
person: per round, the gate's numbers, the pairwise counts, the review's level with its drift, the changes kept and
undone; what waits for their signature (rules, label words, frames); the tool's list; the open doubts. The person signs;
you do not.

## When something goes wrong

- A build job fails: `round.sh` stops before merging and keeps the copies. Read `round-N/logs/` and the job's log. A
  row that causes it is revised or dropped; an error of the tool goes into the tool's list, and the round goes on
  without what needs it.
- A reading or definition is lost (the gate): `round-N/NAME-pairs/left.md` lists it; find why in `Readings/RUN-LOG.md`
  or `Readings/Glossary/RUN-LOG.md`; never accept a loss to keep a change.
- A subagent's output is missing or malformed: give the same prompt to a new subagent; never edit its verdicts.
- A step these documents do not cover: do what their intent says, record what you did and why in
  `PROJECT/Rounds/DISCUSSION.md`, and tell the person.

## When the person asks to change the tool

The person may change their own copy of the tool (METHOD.md part 6, “Changing the tool”); you change it only when they ask
for that change, between two rounds.
1. Say first whether the project's layer can do it (METHOD.md 1.5), and if not, what the tool's change would be and of
   which kind: how a reading is chosen or laid out; a rule of the grammar (it loses its signature); or the checks
   themselves (steps 4–6, the web pages' check, the rule cards and signatures). Do not change the checks unless the
   person insists after you have told them that the trust in a reading then rests on them.
2. Change the files with the Edit tool, never with shell commands: the folder's permission rules
   (`.claude/settings.json`) ask the person before each edit of the tool, and shell commands pass them by.
3. Run every page again and check the gate (METHOD.md 2.1); list the rules that lost their signature, for the audit
   and the person's signature; when the person says so, commit it in the tool's git, with what it does and why.
4. The next round changes only the tool (no rows of the project's layer), so that its pairwise comparison measures
   the tool's change alone; record it in `PROJECT/Rounds/DISCUSSION.md` and `round-N/CHANGES.md`.
5. A change that would help every project: offer to write it up for the tool's authors (an issue or a pull request,
   with the project's example).
