"""Merge the results of parallel.sh jobs (job copies under WORK) into the project folder they were copied from.

    python3 merge.py WORK PROJECT

PROJECT is the folder with ir.toml. Each job's name is PREFIX-PAGE (readings and glossary of PAGE), PREFIX-PAGE-r
(readings only) or PREFIX-PAGE-gI (shard I of PAGE's glossary, glossary.py --shard). From each job, by its kind:
- Readings/PAGE.md, and the rows of PAGE in Tables/Fallbacks.tsv (readings);
- Readings/Glossary/PAGE.md, and the rows of PAGE in Tables/GlossaryFallbacks.tsv (a whole glossary);
- the rows of its shard file Tables/GlossaryFallbacks.shard-I-of-N.tsv, each replacing that constant's row ("plain":
  no row);
- every job's cache (local/ir-cache under the project's root), merged entry by entry, so that a last run in PROJECT
  (reader.py --all; glossary.py --write for the sharded pages; glossary.py; web.py) finds the jobs' results.
Prints what it merged. A folder of WORK whose name is none of these is not merged: merge.py names it and stops with
exit status 1 after merging the others, so that a caller does not take the jobs as merged. Nothing is deleted from WORK. A page's relative links (to the Lean files, to other pages) were
written from the copy's folder: they are written again from the project's, and a link into the copy itself points to
the same file in the project.
"""
import json
import os
import re
import sys
import tomllib
from pathlib import Path

work, project = Path(sys.argv[1]), Path(sys.argv[2]).resolve()
config = tomllib.loads((project / "ir.toml").read_text())
root = (project / config.get("root", ".")).resolve()
rel = project.relative_to(root)


def rows(path):
    if not path.exists():
        return None, []
    lines = path.read_text().splitlines()
    return lines[0], [line for line in lines[1:] if line]


GLOSSARY_HEAD = "page\tconstant\tmode\ttool"   # glossary.py's header (the tool column marks a "-" row's version)
HEADS = {"Fallbacks.tsv": "page\tdeclaration\tmode\twhy the plain reading fails",   # fallbacks.py's header
         "GlossaryFallbacks.tsv": GLOSSARY_HEAD}


LINK = re.compile(r"\]\(([^)#\s:]+)(#[^)]*)?\)")


def rebased(text, src_dir, dst_dir, copy_root):
    """A page's text with its relative links written from dst_dir instead of src_dir; a link into the copy (copy_root)
    goes to the same path under the project's root."""
    def one(m):
        target = (src_dir / m[1])
        absolute = Path(os.path.abspath(target))
        try:
            absolute = root / absolute.relative_to(copy_root)
        except ValueError:
            pass
        if not absolute.exists():
            return m[0]
        return f"]({os.path.relpath(absolute, dst_dir)}{m[2] or ''})"
    return LINK.sub(one, text)


def replace_page(table, page, new_rows):
    """The rows of `page` in project table `table` become `new_rows`. A project without the table yet (a new one) gets
    it, with the tool's header, only when there are rows to write."""
    head, old = rows(project / "Tables" / table)
    if head is None and not new_rows:
        return
    head = GLOSSARY_HEAD if table == "GlossaryFallbacks.tsv" else head or HEADS[table]
    keep = [r for r in old if r.split("\t")[0] != page]
    (project / "Tables" / table).write_text(head + "\n" + "".join(r + "\n" for r in keep + new_rows))


done = {"readings": [], "glossary": [], "shards": [], "cache entries": 0}
unknown = []
for copy in sorted(p for p in work.iterdir() if p.is_dir()):
    m = re.fullmatch(r"[^-]+-(\w+?)(?:-(r|g\d+))?", copy.name)
    if not m:
        unknown.append(copy.name)
        continue
    page, kind = m[1], m[2] or "all"
    there = copy / rel
    if kind in ("all", "r"):
        src = there / "Readings" / f"{page}.md"
        if src.exists():
            (project / "Readings").mkdir(exist_ok=True)   # a new project has none yet
            (project / "Readings" / f"{page}.md").write_text(
                rebased(src.read_text(), src.parent, project / "Readings", copy))
            replace_page("Fallbacks.tsv", page, [r for r in rows(there / "Tables" / "Fallbacks.tsv")[1]
                                                 if r.split("\t")[0] == page])
            done["readings"].append(page)
    if kind == "all":
        src = there / "Readings" / "Glossary" / f"{page}.md"
        if src.exists():
            (project / "Readings" / "Glossary").mkdir(parents=True, exist_ok=True)
            (project / "Readings" / "Glossary" / f"{page}.md").write_text(
                rebased(src.read_text(), src.parent, project / "Readings" / "Glossary", copy))
            replace_page("GlossaryFallbacks.tsv", page, [r for r in rows(there / "Tables" / "GlossaryFallbacks.tsv")[1]
                                                         if r.split("\t")[0] == page])
            done["glossary"].append(page)
    if kind.startswith("g"):
        for shard in (there / "Tables").glob("GlossaryFallbacks.shard-*.tsv"):
            new = rows(shard)[1]
            old = rows(project / "Tables" / "GlossaryFallbacks.tsv")[1]
            head = GLOSSARY_HEAD
            ours = {tuple(r.split("\t")[:2]) for r in new}
            keep = [r for r in old if tuple(r.split("\t")[:2]) not in ours]
            add = [r for r in new if r.split("\t")[2] != "plain"]
            (project / "Tables" / "GlossaryFallbacks.tsv").write_text(head + "\n" + "".join(r + "\n" for r in keep + add))
            done["shards"].append(f"{page} {shard.stem.split('.')[-1]}")
    # The caches: the same context file in every copy; entries are results, so a union is safe.
    for f in (copy / "local" / "ir-cache").rglob("*.json") if (copy / "local" / "ir-cache").exists() else []:
        target = root / "local" / "ir-cache" / f.relative_to(copy / "local" / "ir-cache")
        try:
            data = json.loads(target.read_text()) if target.exists() else {}
            new = json.loads(f.read_text())
        except ValueError:   # a file cut short: skip it (a cache only saves work)
            print(f"unreadable cache file skipped: {f} or {target}")
            continue
        added = {k: v for k, v in new.items() if k not in data}
        if added:
            target.parent.mkdir(parents=True, exist_ok=True)
            part = target.with_suffix(".merging")   # written whole, then renamed: never a file cut short
            part.write_text(json.dumps({**data, **added}, ensure_ascii=False))
            part.replace(target)
            done["cache entries"] += len(added)
print(json.dumps(done, ensure_ascii=False))
if unknown:
    sys.exit(f"not merged: {', '.join(unknown)}: a job's name must be PREFIX-PAGE, PREFIX-PAGE-r or PREFIX-PAGE-gI")
