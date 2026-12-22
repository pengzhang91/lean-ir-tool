"""The review by dimension, or the audit of the project's changes, in parallel parts (faster: one subagent per part),
and the parts merged.

Run from the project's folder (the one with ir.toml), after prompts.py has written ROUND/prompts/reader2-NAME.md:
    python3 path/to/ir-tool/Rounds/split.py review ROUND NAME K   # K prompts, reader2-NAME-1.md … -K.md
    python3 path/to/ir-tool/Rounds/split.py merge ROUND NAME      # ROUND/NAME/review2.json from the parts
and, after prompts.py has written ROUND/prompts/audit-project.md (from ROUND/project-changes.md):
    python3 path/to/ir-tool/Rounds/split.py audit ROUND K [FILE]       # K prompts, audit-project[-SUFFIX]-1.md … -K.md
    python3 path/to/ir-tool/Rounds/split.py merge-audit ROUND [FILE]   # ROUND/project-audit[-SUFFIX].json from the parts

`review` splits ROUND/NAME/english.md (and paper.md) at their "# Page" headings into K groups of whole pages, about
equal in items, and writes each group's prompt from reader2-NAME.md with its own items, paper and output
(review2-part-k.json). Every part reads the same anchors, so the reviewers share one scale, and scores the same
calibration items blind (calibration.md, as the page "X"). `merge` joins the parts' items, and their patterns with the
part each comes from; it reports each part's calibration offset (its mean on the calibration items minus their agreed
mean), keeps it in review2.json ("calibration"), and leaves the calibration items out.

`audit` splits FILE (default ROUND/project-changes.md, as changes.py writes it; another changes.py --out file, such
as project-changes-r2.md for revised changes, gives SUFFIX "-r2") at its "## " changes into K parts of about equal
length, each with the file's opening lines, and writes each part's prompt from audit-project.md with its own changes
and output (project-audit[-SUFFIX]-part-k.json). K = 1 gives one prompt for FILE. `merge-audit` joins the parts'
verdicts into project-audit[-SUFFIX].json, counts them, and exits with status 1 if a change of FILE has no verdict
(give that part's prompt to a new subagent).
"""
import json
import re
import sys
from pathlib import Path

CALIBRATION = Path(__file__).resolve().parent / "calibration.md"


def calibration():
    """({item id: agreed overall score}, the items as a page "X" of english.md)."""
    text = CALIBRATION.read_text()
    items = re.findall(r"^## (X\.S\d+) overall (\d)[^\n]*\n\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    page = "# Page X: other items\n\n## Statements\n\n" + "".join(f"**{i}**\n\n{body.strip()}\n\n" for i, _, body in items)
    return {i: int(score) for i, score, _ in items}, page


def pages(path):
    """[(page, text)] of a file made of "# Page P…" sections."""
    if not path.exists():
        return []
    parts = re.split(r"^(?=# Page )", path.read_text(), flags=re.M)
    return [(re.match(r"# Page (\S+?):?\s", p)[1], p) for p in parts if p.startswith("# Page ")]


def review(round_dir, name, k):
    folder = round_dir / name
    english = pages(folder / "english.md")
    paper = dict(pages(folder / "paper.md"))
    groups, sizes = [[] for _ in range(k)], [0] * k
    for page, text in sorted(english, key=lambda p: -p[1].count("\n**")):
        i = sizes.index(min(sizes))
        groups[i].append((page, text))
        sizes[i] += text.count("\n**")
    template = (round_dir / "prompts" / f"reader2-{name}.md").read_text()
    for i, group in enumerate(groups, 1):
        if not group:
            continue
        items = folder / f"english-part-{i}.md"
        items.write_text("".join(t for _, t in group) + calibration()[1])
        text = template.replace(str(folder / "english.md"), str(items))
        text = text.replace(str(folder / "review2.json"), str(folder / f"review2-part-{i}.json"))
        if paper:
            part = folder / f"paper-part-{i}.md"
            part.write_text("".join(paper.get(p, "") for p, _ in group))
            text = text.replace(str(folder / "paper.md"), str(part))
        target = round_dir / "prompts" / f"reader2-{name}-{i}.md"
        target.write_text(text)
        print(target, "pages", " ".join(p for p, _ in group), f"({sizes[i - 1]} items)")


def merge(round_dir, name):
    folder = round_dir / name
    out = {"items": {}, "patterns": [], "summary": []}
    for f in sorted(folder.glob("review2-part-*.json")):
        part = json.loads(f.read_text())
        out["items"].update(part.get("items", {}))
        out["patterns"] += [{**p, "part": f.stem} for p in part.get("patterns", [])]
        out["summary"].append(f"{f.stem}: {part.get('summary', '')}")
    out["summary"] = "\n".join(out["summary"])
    # The calibration items, scored in every part: each part's offset from their agreed scores; then left out.
    agreed, _ = calibration()
    out["calibration"] = {}
    for f in sorted(folder.glob("review2-part-*.json")):
        got = json.loads(f.read_text()).get("items", {})
        diffs = [got[i]["overall"] - a for i, a in agreed.items()
                 if isinstance(got.get(i, {}).get("overall"), (int, float))]
        if diffs:
            out["calibration"][f.stem] = {"items": len(diffs), "offset": round(sum(diffs) / len(diffs), 2)}
    for i in agreed:
        out["items"].pop(i, None)
    (folder / "review2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    scores = [v["overall"] for v in out["items"].values() if isinstance(v.get("overall"), (int, float))]
    offsets = [c["offset"] for c in out["calibration"].values()]
    print(f"{len(out['items'])} items, mean overall {sum(scores) / max(len(scores), 1):.2f}, {len(out['patterns'])} patterns"
          + (f"; calibration offset {', '.join('part %s %+.2f' % (k.rsplit('-', 1)[-1], c['offset']) for k, c in out['calibration'].items())}"
             f" (mean {sum(offsets) / len(offsets):+.2f}: the reviewers scored the calibration items that much "
             f"{'above' if sum(offsets) >= 0 else 'below'} their agreed scores)" if offsets else ""))


def audit_names(round_dir, changes):
    """(changes file, suffix): FILE, by default ROUND/project-changes.md, and what follows "project-changes" in its
    name ("" or "-r2")."""
    path = Path(changes).resolve() if changes else round_dir / "project-changes.md"
    return path, path.stem[len("project-changes"):] if path.stem.startswith("project-changes") else "-" + path.stem


def audit(round_dir, k, changes=None):
    path, suffix = audit_names(round_dir, changes)
    head, *parts = re.split(r"^(?=## )", path.read_text(), flags=re.M)
    groups, sizes = [[] for _ in range(k)], [0] * k
    for part in parts:   # in order, each part to the next group until it holds its share
        i = min(len(groups) - 1, int(sum(sizes) * k / max(sum(len(p.split()) for p in parts), 1)))
        groups[i].append(part)
        sizes[i] += len(part.split())
    template = (round_dir / "prompts" / "audit-project.md").read_text()
    default = round_dir / "project-changes.md"
    for i, group in enumerate(groups, 1):
        if not group:
            continue
        own = path if k == 1 else path.with_name(f"{path.stem}-part-{i}.md")
        if k > 1:
            own.write_text(head + "".join(group))
        out = round_dir / (f"project-audit{suffix}.json" if k == 1 else f"project-audit{suffix}-part-{i}.json")
        text = template.replace(str(default), str(own)).replace(str(round_dir / "project-audit.json"), str(out))
        target = round_dir / "prompts" / (f"audit-project{suffix}.md" if k == 1 else f"audit-project{suffix}-{i}.md")
        target.write_text(text)
        ids = [re.match(r"## (\S+?):", g)[1] for g in group if re.match(r"## (\S+?):", g)]
        print(target, f"changes {ids[0]}…{ids[-1]}" if ids else "", f"({sizes[i - 1]} words)")


def merge_audit(round_dir, changes=None):
    path, suffix = audit_names(round_dir, changes)
    ids = re.findall(r"^## (\S+?):", path.read_text(), re.M)
    verdicts = {}
    parts = sorted(round_dir.glob(f"project-audit{suffix}-part-*.json"))
    target = round_dir / f"project-audit{suffix}.json"
    for f in parts:
        verdicts.update(json.loads(f.read_text()))
    if parts:
        target.write_text(json.dumps(verdicts, indent=1, ensure_ascii=False))
    elif target.exists():   # an audit in one part: only counted
        verdicts = json.loads(target.read_text())
    counts = {}
    for v in verdicts.values():
        counts[v.get("verdict", "?")] = counts.get(v.get("verdict", "?"), 0) + 1
    missing = [i for i in ids if i not in verdicts]
    print(f"{target}: {len(verdicts)} verdicts ({', '.join(f'{n} {v}' for v, n in sorted(counts.items()))})"
          + (f"; no verdict for {', '.join(missing)}" if missing else ""))
    if missing:
        sys.exit(1)


if __name__ == "__main__":
    cmd, round_dir = sys.argv[1], Path(sys.argv[2]).resolve()
    if cmd == "review":
        review(round_dir, sys.argv[3], int(sys.argv[4]))
    elif cmd == "merge":
        merge(round_dir, sys.argv[3])
    elif cmd == "audit":
        audit(round_dir, int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)
    elif cmd == "merge-audit":
        merge_audit(round_dir, sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        raise SystemExit(__doc__)
