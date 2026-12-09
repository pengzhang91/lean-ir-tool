"""Join the rows of a sweep's batches into the round's rows (METHOD.md 2.0, step 5; Rounds/LAYER.md).

Run from the project's folder (the one with ir.toml), after the batches' proposers have written their rows:
    python3 path/to/ir-tool/Rounds/join.py ROUND BATCH...

Each BATCH (a folder that extract.py wrote, such as ROUND/b1) holds <table>-rows.tsv files and proposals.md. Writes
ROUND/<table>-rows.tsv, one per table, with the table's header once and each batch's rows in the order of the batches;
a row that two batches give alike is written once. Where two batches give one key different values (a constant's
words, frame or decision), the first batch's row is kept, and the conflict is listed at the end of ROUND/proposals.md,
which is the batches' proposals.md one after the other: decide which row stays (edit ROUND/<table>-rows.tsv) and say why
there. Exit status 1 if there is a conflict. Refuses to write over the round's rows or proposals.md: join once, then
check the rows (checkrows.py, probe.py).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from apply import HEADERS, TABLES, read  # noqa: E402


def main():
    round_dir, batches = Path(sys.argv[1]), [Path(b) for b in sys.argv[2:]]
    if not batches:
        raise SystemExit(__doc__)
    outputs = [round_dir / f"{stem}-rows.tsv" for stem in TABLES] + [round_dir / "proposals.md"]
    there = [str(f) for f in outputs if f.exists()]
    if there:
        raise SystemExit(f"Already written: {', '.join(there)}. Join once; remove them to join again.")
    conflicts, counts = [], []
    for stem, (name, keys, value) in TABLES.items():
        header = HEADERS[name]
        kept, source = {}, {}
        for b in batches:
            f = b / f"{stem}-rows.tsv"
            if not f.exists():
                continue
            for r in read(f, header)[1]:
                k = tuple(r.get(c, "") for c in keys)
                if k not in kept:
                    kept[k], source[k] = r, b.name
                elif any((kept[k].get(c) or "") != (r.get(c) or "") for c in header if c != "reviewed by"):
                    conflicts.append(f"- `{stem}-rows.tsv`, {' / '.join(x for x in k if x)}: kept {source[k]}'s "
                                     f"{value} “{kept[k][value]}”; {b.name} gives “{r[value]}”. Why the kept one: …")
        if kept:
            (round_dir / f"{stem}-rows.tsv").write_text(
                "".join("\t".join(cells) + "\n" for cells in [header] + [[r.get(c, "") or "" for c in header]
                                                                        for r in kept.values()]))
            counts.append(f"{stem} {len(kept)}")
    notes = [f"# Batch {b.name}\n\n" + (b / "proposals.md").read_text().strip() + "\n" for b in batches
             if (b / "proposals.md").exists()]
    if conflicts:
        notes.append("# Conflicts between batches\n\nOne key, two values: the first batch's row was kept. Keep one "
                     "(edit the round's rows) and say why.\n\n" + "\n".join(conflicts) + "\n")
    (round_dir / "proposals.md").write_text("\n".join(notes))
    print(f"{round_dir}: rows {', '.join(counts) or 'none'}; {len(conflicts)} conflicts"
          + (" (listed at the end of proposals.md)" if conflicts else ""))
    sys.exit(1 if conflicts else 0)


if __name__ == "__main__":
    main()
