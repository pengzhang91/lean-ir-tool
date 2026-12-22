"""A round's plan for the person (ir.toml `[rounds] plan = "person"`, METHOD.md 2.4): a checklist of the proposed
changes, ticked when the audit approves them, which the person edits before the round is built.

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/plan.py make ROUND    # ROUND/plan.md (and plan.json) from ROUND/<table>-rows.tsv
    python3 path/to/ir-tool/Rounds/plan.py apply ROUND   # after the person's edits: drops the rows of unticked changes

A change is one constant's label words and frame (L…), one page's display names (N-page), or one page's decisions to
unfold or keep (U-page). The audit's latest verdict on each (ROUND/project-audit*.json, matched by the headings
"## C1: `constant`" and "## C2: display names on page P" of the ROUND/project-changes*.md it audited) is shown; only
an approved change starts ticked. `apply` keeps the proposed rows in ROUND/<table>-rows.planned.tsv, writes the rows
of the ticked changes to ROUND/<table>-rows.tsv, and copies what the person wrote under "Your changes and comments"
to ROUND/person.md: the next step turns it into rows, checks them (checkrows.py) and has them audited before the
round is built.
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from apply import HEADERS, TABLES, read  # noqa: E402

YOURS = "## Your changes and comments"


def verdicts(round_dir):
    """{constant or ("names", page): (verdict, reason)} from the round's audits, the latest audit of a change winning.
    The changes are those of changes.py, "## C1: `constant`" and "## C2: display names on page P" (page "" for
    "(every page)"); each file's ids hold for the audits of that file only, so the ids are read file by file."""
    out = {}
    # First audit first; the parts of an audit split by split.py are in its merged file.
    for f in sorted(round_dir.glob("project-changes*.md"), key=lambda f: (len(f.name), f.name)):
        if "-part-" in f.name:
            continue
        text = f.read_text()
        ids = {k: c for k, c in re.findall(r"^## (C\d+): `([^`]+)`", text, re.M)}
        ids |= {k: ("names", "" if p == "(every page)" else p)
                for k, p in re.findall(r"^## (C\d+): display names on page (.+)$", text, re.M)}
        audit = f.with_name(f.name.replace("project-changes", "project-audit").replace(".md", ".json"))
        if not audit.exists():
            continue
        for k, v in json.loads(audit.read_text()).items():
            k = k if k.startswith("C") else "C" + k
            if k in ids:
                out[ids[k]] = (v.get("verdict", ""), v.get("reasons", "") if v.get("verdict") == "reject" else v.get("note", ""))
    return out


def tick(verdict):
    """Ticked only when the audit approved the change: a rejected change, and one without a verdict, start unticked."""
    return "x" if verdict.startswith("approve") else " "


def rows(round_dir, stem):
    f = round_dir / f"{stem}-rows.tsv"
    return read(f, HEADERS[TABLES[stem][0]])[1] if f.exists() else []


def make(round_dir):
    seen = verdicts(round_dir)
    labels = {}
    for r in rows(round_dir, "labels"):   # a constant's words for every page, and for single pages
        labels.setdefault(r["constant"], []).append(r)
    frames = {r["constant"]: r for r in rows(round_dir, "frames")}
    changes, lines = {}, []
    lines += [f"# {round_dir.name}: the plan", "",
              "Tick what goes ahead, untick what should not. Write your own changes or comments at the end, in words: "
              "they are turned into rows, checked and audited before the round is built. Then say “go ahead”.", "",
              "## Label words and frames (every page)", ""]
    for i, c in enumerate(dict.fromkeys([*labels, *frames]), 1):
        cid = f"L{i}"
        changes[cid] = {"labels": [c], "frames": [c]}
        what = [f"words *{r['words']}*" + (f" on {r['page']}" if r.get("page") else "")
                + (f" (plural *{r['plural']}*)" if r.get("plural") else "") for r in labels.get(c, [])] + \
               ([f"frame “{frames[c]['frame']}”"] if c in frames else [])
        verdict, why = seen.get(c, ("not audited", ""))
        lines.append(f"- [{tick(verdict)}] {cid} `{c}`: {'; '.join(what)}. Audit: {verdict}"
                     + (f" ({why[:200]})" if why else "") + ".")
    for stem, prefix, title in (("renaming", "N", "Display names (one page each)"),
                                ("unfolding", "U", "Unfold or keep (one page each)")):
        by_page = {}
        for r in rows(round_dir, stem):
            by_page.setdefault(r["page"], []).append(r)
        if by_page:
            lines += ["", f"## {title}", ""]
        for page, rs in by_page.items():
            cid = f"{prefix}-{page or 'all'}"
            changes[cid] = {stem: [page]}
            if stem == "renaming":
                desc = "; ".join(f"{r['display name']} for {r['Lean name']}" for r in rs)
                verdict = seen.get(("names", page), ("not audited", ""))[0]
            else:
                unfold = [r["constant"].rsplit(".", 1)[-1] for r in rs if r["decision"] == "unfold"]
                desc = (f"unfold {', '.join(unfold)}; " if unfold else "") + f"keep {len(rs) - len(unfold)}"
                # A page's decisions go ahead together: approved only when the audit approved each of them.
                each = [seen.get(r["constant"], ("not audited", ""))[0] for r in rs]
                verdict = next((v for v in each if not v.startswith("approve")), each[0])
            lines.append(f"- [{tick(verdict)}] {cid} {page}: {desc}. Audit: {verdict}.")
    lines += ["", YOURS, "", ""]
    (round_dir / "plan.md").write_text("\n".join(lines))
    (round_dir / "plan.json").write_text(json.dumps(changes, indent=1))
    print(f"{round_dir / 'plan.md'}: {len(changes)} changes")


def apply(round_dir):
    changes = json.loads((round_dir / "plan.json").read_text())
    text = (round_dir / "plan.md").read_text()
    ticked = {m[2]: m[1].lower() == "x" for m in re.finditer(r"^- \[([ xX])\] (\S+)", text, re.M)}
    struck = [cid for cid in changes if not ticked.get(cid, False)]
    drop = {"labels": set(), "frames": set(), "renaming": set(), "unfolding": set()}
    for cid in struck:
        for stem, keys in changes[cid].items():
            drop[stem] |= set(keys)
    for stem, keyset in drop.items():
        f = round_dir / f"{stem}-rows.tsv"
        if not f.exists():
            continue
        planned = round_dir / f"{stem}-rows.planned.tsv"
        if not planned.exists():
            shutil.copyfile(f, planned)
        header = HEADERS[TABLES[stem][0]]
        rs = read(planned, header)[1]
        col = "constant" if stem in ("labels", "frames") else "page"
        kept = [r for r in rs if r[col] not in keyset]
        f.write_text("".join("\t".join(c) + "\n" for c in [header] + [[r.get(x, "") or "" for x in header] for r in kept]))
    yours = text.split(YOURS, 1)[1].strip() if YOURS in text else ""
    if yours:
        (round_dir / "person.md").write_text(f"# The person's changes and comments on {round_dir.name}'s plan\n\n{yours}\n")
    print(f"{len(changes) - len(struck)} changes go ahead, {len(struck)} struck ({', '.join(struck) or 'none'})"
          + ("; the person's own changes are in person.md" if yours else ""))


if __name__ == "__main__":
    {"make": make, "apply": apply}[sys.argv[1]](Path(sys.argv[2]))
