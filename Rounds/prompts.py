"""Fill the reviewers' prompts of a round (METHOD.md, step 2.3): one file per reviewer in ROUND/prompts/, each to be
given to a fresh subagent ("Follow the task in this file exactly: …").

    python3 prompts.py ROUND NAME [CONVENTIONS_HTML]

NAME is the project's folder name under ROUND (as round.sh writes it). The conventions are those of the project's web
pages (ROUND/NAME/conventions.txt, written by extract.py); without that file, ROUND/conventions.txt is made from the
tool's Web/conventions.html (or the given page). Writes, when their inputs exist: reader2-NAME.md (review by
dimension), pairwise-NAME.md (ROUND/NAME-pairs/pairs.md), audit.md (ROUND/rules.md, made by rules.py),
audit-project.md (ROUND/project-changes.md: the round's changes of the project's layer), back-NAME.md (back-translation).
The review and the pairwise comparison also read ROUND/NAME/paper.md, the paper's statements, when extract.py wrote it
(the project has Papers/).

    python3 prompts.py ROUND NAME --lexicon BATCH [REVIEW]
    python3 prompts.py ROUND NAME --patterns NEXT [NOTES]
    python3 prompts.py ROUND NAME --terms [PART FILE...]

fills prompt-lexicon.md for one batch of pages instead (the sweep of round 1: label words, frames, the decisions to
unfold, the paper's names for variables): BATCH is a folder that extract.py wrote for those pages; the
proposer reads it, the review (REVIEW, by default ROUND/NAME/review2.json, usually the previous round's), the
project's Tables/ and Rounds/LAYER.md, and writes its rows and
proposals.md into BATCH. Run it from the project's folder. With --patterns, after the sweep: prompt-patterns.md for the
next round's folder NEXT, from ROUND/NAME's readings and review2.json, the items ROUND's pairwise comparisons found
worse (NEXT/worse.md) and the audits' notes (NOTES): every change the layer can make, or at most `[rounds] limit`
of them, most items first.
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
round_dir, name = Path(sys.argv[1]).resolve(), sys.argv[2]


def person_feedback(round_dir, out):
    """The person's comments for a proposer, gathered into OUT/feedback-input.md: Rounds/feedback.md (the project's, which
    the person may write at any time), ROUND/feedback.md (on the round's pages) and ROUND/person.md (on the round's
    plan, from plan.py apply). Returns its path, or "(none)"."""
    parts = [(f, f.read_text().strip()) for f in (Path("Rounds/feedback.md").resolve(), round_dir / "feedback.md",
                                                  round_dir / "person.md") if f.exists() and f.read_text().strip()]
    if not parts:
        return "(none)"
    out.mkdir(parents=True, exist_ok=True)
    target = out / "feedback-input.md"
    target.write_text("\n\n".join(f"<!-- from {f} -->\n{text}" for f, text in parts) + "\n")
    return target
if len(sys.argv) > 3 and sys.argv[3] == "--terms":
    # The field's glossary from the project's references (References/README.md lists them): prompt-terms.md, which
    # writes References/terms.md, read by every proposer. Once at the start, and again when the references change.
    refs = Path("References/README.md").resolve()
    if not refs.exists():
        raise SystemExit("No References/README.md: list the project's natural-language sources there (METHOD.md 1.2)")
    # A large set of sources is read in parts: --terms PART FILE… writes References/terms-PART.md from those files
    # (with ROUND/NAME extracted for the pages they concern); terms.md is then the parts one after the other.
    part, files = (sys.argv[4], sys.argv[5:]) if len(sys.argv) > 4 else ("", [])
    sources = ", ".join(str(refs.parent / f) for f in files) or "every file REFERENCES lists"
    values = dict(references=refs, sources=sources, labels=round_dir / name / "labels.md",
                  items=round_dir / name / "english.md", out=refs.parent / (f"terms-{part}.md" if part else "terms.md"))
    (round_dir / "prompts").mkdir(exist_ok=True)
    target = round_dir / "prompts" / (f"terms-{part}.md" if part else "terms.md")
    target.write_text((HERE / "prompt-terms.md").read_text().format(**{k: str(v) for k, v in values.items()}))
    print(target)
    sys.exit()
if len(sys.argv) > 4 and sys.argv[3] == "--patterns":
    # A round after the sweep: prompt-patterns.md, from this round's review, the items the pairwise comparison found
    # worse, and the audits' notes. OUT is the next round's folder; NOTES a file of notes (optional); the number of
    # changes is capped by `[rounds] limit` in ir.toml (0, the default: no cap).
    import json
    nxt = Path(sys.argv[4]).resolve()
    import tomllib
    LIMIT = tomllib.loads(Path("ir.toml").read_text()).get("rounds", {}).get("limit", 0)   # 0: no limit
    notes = Path(sys.argv[5]).resolve() if len(sys.argv) > 5 else None
    nxt.mkdir(parents=True, exist_ok=True)
    worse = []
    for pairs in sorted(round_dir.glob(f"{name}*-pairs")):
        key, verdicts = pairs / "pairs-key.json", pairs / "pairwise.json"
        if key.exists() and verdicts.exists():
            k, v = json.loads(key.read_text()), json.loads(verdicts.read_text())
            for pid, e in k.items():
                b = v.get(pid, {}).get("better")
                if b in ("A", "B") and (b == "A") == (e["A"] == "old"):
                    worse.append(f"- {e.get('new_item', e['item'])} ({e['page']}, {e['kind']}, `{e['const']}`): {v[pid].get('why', '')}")
    (nxt / "worse.md").write_text("# Items found worse than in the round before\n\n" + ("\n".join(worse) or "None.") + "\n")
    feedback = person_feedback(round_dir, nxt)
    terms = Path("References/terms.md").resolve()
    values = dict(guide=HERE / "LAYER.md", conventions=round_dir / name / "conventions.txt",
                  items=round_dir / name / "english.md", feedback=feedback,
                  terms=terms if terms.exists() else "(none)",
                  paper=round_dir / name / "paper.md" if (round_dir / name / "paper.md").exists() else "(none)",
                  labels=round_dir / name / "labels.md", review=round_dir / name / "review2.json",
                  worse=nxt / "worse.md", notes=notes or "(none)", tables=Path("Tables").resolve(),
                  limit_rule=(f"Choose at most {LIMIT} changes, those that answer the most items." if LIMIT else
                              "Answer every pattern, item and note that a change of the layer can answer; there is no "
                              "limit on the number of changes."),
                  out=nxt, checkrows=HERE / "checkrows.py", project=Path.cwd())
    (nxt / "prompts").mkdir(exist_ok=True)
    target = nxt / "prompts" / "propose-patterns.md"
    target.write_text((HERE / "prompt-patterns.md").read_text().format(**{k: str(v) for k, v in values.items()}))
    print(target, f"({len(worse)} items worse)")
    sys.exit()
if len(sys.argv) > 4 and sys.argv[3] == "--lexicon":
    # A sweep of the label words, with the paper's names for variables (prompt-lexicon.md), for one batch of pages.
    import json
    batch = Path(sys.argv[4]).resolve()
    pages = sorted({v["page"] for v in json.loads((batch / "key.json").read_text()).values()})
    review = Path(sys.argv[5]).resolve() if len(sys.argv) > 5 else round_dir / name / "review2.json"
    values = dict(guide=HERE / "LAYER.md", conventions=batch / "conventions.txt", items=batch / "english.md",
                  paper=batch / "paper.md" if (batch / "paper.md").exists() else "(none: the project has no paper)",
                  labels=batch / "labels.md", review=review if review.exists() else "(none)",
                  tables=Path("Tables").resolve(), pages=", ".join(pages), out=batch, checkrows=HERE / "checkrows.py",
                  feedback=person_feedback(round_dir, batch),
                  terms=Path("References/terms.md").resolve() if Path("References/terms.md").exists() else "(none)",
                  project=Path.cwd())
    (round_dir / "prompts").mkdir(exist_ok=True)
    target = round_dir / "prompts" / f"lexicon-{batch.name}.md"
    template = (HERE / "prompt-lexicon.md").read_text()
    fields = set(re.findall(r"(?<!\{)\{(\w+)\}(?!\})", template))
    target.write_text(template.format(**{k: str(v) for k, v in values.items() if k in fields}))
    print(target)
    sys.exit()
if len(sys.argv) > 3 and sys.argv[3].startswith("-"):
    raise SystemExit(f"Unknown option {sys.argv[3]}, or one without its argument.\n\n{__doc__}")
source = Path(sys.argv[3]) if len(sys.argv) > 3 else HERE.parent / "Web" / "conventions.html"
items = re.findall(r"<li>(.*?)</li>", source.read_text(), re.S)
conventions = round_dir / name / "conventions.txt"
if not conventions.exists():
    conventions = round_dir / "conventions.txt"
    conventions.write_text("\n\n".join(
        "- " + html.unescape(re.sub(r"<[^>]+>", lambda m: "*" if m.group(0) in ("<em>", "</em>") else "", i)).strip()
        for i in items) + "\n")
paper = round_dir / name / "paper.md"
paper_line = (f"- PAPER: {paper} (the paper's own statements of the items it states, under the same ids, with the terms "
              "it defines and its setting, by item id; not a standard of correctness: Lean is)") if paper.exists() else ""
out = round_dir / "prompts"
out.mkdir(exist_ok=True)
jobs = [("reader2-" + name, "prompt-reader2.md", round_dir / name / "english.md",
         dict(style=HERE / "STYLE.md", anchors=HERE / "anchors.md", items=round_dir / name / "english.md",
              out=round_dir / name / "review2.json")),
        ("pairwise-" + name, "prompt-pairwise.md", round_dir / f"{name}-pairs" / "pairs.md",
         dict(pairs=round_dir / f"{name}-pairs" / "pairs.md", out=round_dir / f"{name}-pairs" / "pairwise.json")),
        ("audit", "prompt-audit.md", round_dir / "rules.md",
         dict(rules=round_dir / "rules.md", out=round_dir / "rule-audit.json")),
        ("audit-project", "prompt-audit-project.md", round_dir / "project-changes.md",
         dict(changes=round_dir / "project-changes.md", out=round_dir / "project-audit.json")),
        ("back-" + name, "prompt-back.md", round_dir / name / "english.md",
         dict(items=round_dir / name / "english.md", labels=round_dir / name / "labels.md",
              out=round_dir / name / "back.json", notes=round_dir / name / "back-notes.md"))]
# A back-translation must write each form as the readings mean it, so it gets the whole conventions page (v0.2).
full = round_dir / name / "conventions-full.txt"
for job, template, needed, args in jobs:
    if not needed.exists():
        continue
    text = (HERE / template).read_text()
    fields = set(re.findall(r"(?<!\{)\{(\w+)\}(?!\})", text))
    known = full if job.startswith("back-") and full.exists() else conventions
    values = {k: str(v) for k, v in {**args, "conventions": known, "paper": paper_line}.items() if k in fields}
    (out / f"{job}.md").write_text(re.sub(r"\n{3,}", "\n\n", text.format(**values)))
    print(out / f"{job}.md")
