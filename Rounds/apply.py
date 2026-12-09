"""Write a round's proposed rows into the project's tables (METHOD.md, step 2.4).

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/apply.py ROUND

ROUND/<table>-rows.tsv (labels, frames, renaming, unfolding, unfold, showimplicit, over; with or without the table's header
line, which may be an older one with fewer columns) go into Tables/<Table>.tsv: a row with the key of an existing row replaces it, a new key is appended, and a row
whose value is "-" removes the row with its key. The tables as they were are kept in ROUND/tables-before/ (once), so
a round is undone by copying them back, and one change by putting back only its rows (METHOD.md 2.4).
"""
import shutil
import sys
from pathlib import Path

TABLES = {  # file stem: (table, key columns, value column)
    "labels": ("Labels.tsv", ["page", "constant"], "words"),
    "frames": ("Frames.tsv", ["constant"], "frame"),
    "renaming": ("Renaming.tsv", ["page", "Lean name"], "display name"),
    "unfolding": ("Unfolding.tsv", ["page", "constant"], "decision"),
    "unfold": ("Unfold.tsv", ["definition"], "definition"),
    "showimplicit": ("ShowImplicit.tsv", ["constant"], "parameters"),
    "over": ("Over.tsv", ["constant"], "why"),
}
HEADERS = {
    "Labels.tsv": ["constant", "words", "meaning", "plural", "page", "reviewed by"],
    "Frames.tsv": ["page", "constant", "frame", "why", "reviewed by"],
    "Renaming.tsv": ["page", "Lean name", "display name", "why"],
    "Unfolding.tsv": ["page", "constant", "decision", "paper page", "evidence (TeX, verbatim from the paper)", "reason"],
    "Unfold.tsv": ["definition", "local word", "why the reader needs its body"],
    "ShowImplicit.tsv": ["constant", "parameters", "why"],
    "Over.tsv": ["constant", "why", "reviewed by"],
}


def read(path, header=None):
    lines = [line for line in path.read_text().splitlines() if line.strip()]
    if not lines:
        return header or [], []
    first = lines[0].split("\t")
    # A header line: the table's, or an older one with fewer columns (columns are only ever added at the end).
    if header is None or first == header or set(first) <= set(header):
        header, lines = first, lines[1:]
    rows = []
    for n, line in enumerate(lines, 2):
        cells = line.split("\t")
        if len(cells) > len(header):
            raise SystemExit(f"{path}, line {n}: {len(cells)} cells, the header has {len(header)}")
        rows.append(dict(zip(header, cells + [""] * (len(header) - len(cells)))))
    return header, rows


def main():
    round_dir = Path(sys.argv[1])
    tables = Path("Tables")
    before = round_dir / "tables-before"
    if not before.exists():
        shutil.copytree(tables, before)
    for stem, (name, keys, value) in TABLES.items():
        rows_file = round_dir / f"{stem}-rows.tsv"
        if not rows_file.exists():
            continue
        path = tables / name
        header, rows = read(path) if path.exists() else (HEADERS[name], [])
        if set(header) < set(HEADERS[name]):   # an older table: written back with the columns added since
            header = HEADERS[name]
        _, new = read(rows_file, header)
        at = {tuple(r.get(k, "") for k in keys): i for i, r in enumerate(rows)}
        replaced = added = removed = 0
        for r in new:
            k = tuple(r.get(c, "") for c in keys)
            if r[value] == "-":
                if k in at:
                    rows[at.pop(k)] = None
                    removed += 1
            elif k in at:
                old = rows[at[k]]
                if all((old.get(c) or "") == (r.get(c) or "") for c in header if c != "reviewed by"):
                    r["reviewed by"] = old.get("reviewed by", "")   # the same row: its signature stays
                rows[at[k]] = r
                replaced += 1
            else:
                at[k] = len(rows)
                rows.append(r)
                added += 1
        rows = [r for r in rows if r is not None]
        if name == "Labels.tsv":
            # On each page (its own rows before the rows without a page), no two constants have the same words.
            general = {r["constant"]: r["words"] for r in rows if not r.get("page")}
            for page in [""] + sorted({r["page"] for r in rows if r.get("page")}):
                words = list({**general, **{r["constant"]: r["words"] for r in rows if r.get("page") == page}}.values())
                twice = sorted({w for w in words if words.count(w) > 1})
                if twice:
                    raise SystemExit(f"{rows_file}: words given to two constants{f' on page {page}' if page else ''}: "
                                     + ", ".join(twice))
        for r in rows:
            if r.get(header[0], "").startswith('"') or any("\n" in (r.get(c) or "") for c in header):
                raise SystemExit(f"{rows_file}: a cell starts with a quotation mark or holds a line break: {r}")
        path.write_text("".join("\t".join(cells) + "\n" for cells in
                                [header] + [[r.get(c, "") or "" for c in header] for r in rows]))
        print(f"{name}: {added} added, {replaced} replaced, {removed} removed")


if __name__ == "__main__":
    main()
