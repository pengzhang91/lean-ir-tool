"""Blind pairwise comparison of the items that changed between two rounds (prompt-pairwise.md).

    python3 pairs.py make OLD NEW OUT [PROJECT]   # OUT/pairs.md, OUT/pairs-key.json: changed items, A and B in random
                                                  # order; OUT/left.md: OLD's items that NEW lacks (the gate)
    python3 pairs.py score OUT             # after the review wrote OUT/pairwise.json: new better, old better, same

Items are matched by page, kind and constant (item ids are positions, which shift when definitions change). Each pair
names its item's id in NEW, under which NEW/paper.md (if any) gives the paper's statement.

The gate (METHOD.md 2.1) asks that no item lose its checked reading. OLD and NEW list only items with a checked
reading, so an item of OLD that NEW lacks either lost it or left the page, as a definition does when the round unfolds
it (its body is then in the checked readings that use it). left.md lists them, each marked by the PROJECT's tables
(Tables/Unfolding.tsv, a row `unfold` for its page; Tables/Unfold.tsv, every page): unfolded, or not, which fails the
gate unless CHANGES.md shows why it is no lost reading.
"""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path


def by_constant(folder):
    key = json.loads(Path(folder, "key.json").read_text())
    return {(v["page"], v["kind"], v["const"]): (i, v["text"]) for i, v in key.items()}


def unfolded(project):
    """{(page, constant)} unfolded on a page and {constant} unfolded on every page, by the project's tables."""
    def rows(name, quoting):
        path = Path(project, "Tables", name)
        if not path.exists():
            return []
        with path.open() as f:
            return list(csv.DictReader(f, delimiter="\t", quoting=quoting))
    return ({(r["page"], r["constant"]) for r in rows("Unfolding.tsv", csv.QUOTE_NONE) if r["decision"] == "unfold"},
            {r["definition"] for r in rows("Unfold.tsv", csv.QUOTE_MINIMAL)})


def left(a, b, out, project):
    """Write OUT/left.md (OLD's items that NEW lacks) and say how many; see the module's docstring."""
    gone = sorted(set(a) - set(b))
    on_page, everywhere = unfolded(project) if project else (set(), set())
    lines, lost = [], 0
    for page, kind, const in gone:
        unf = (page, const) in on_page or const in everywhere
        lost += not unf
        why = (f"unfolded{' on ' + page if (page, const) in on_page else ' on every page'}" if unf else
               "not unfolded" if project else "(no project given: not looked up)")
        lines.append(f"- `{a[page, kind, const][0]}` {kind} `{const}`: {why if unf else '**' + why + '**'}")
    Path(out, "left.md").write_text(
        "# Items of the previous round that this round lacks\n\nThe gate (METHOD.md 2.1): each is a definition that "
        "this round unfolds, whose body is then in the checked readings that use it; any other is a lost reading, "
        "unless CHANGES.md shows why not.\n\n" + ("\n".join(lines) or "None.") + "\n")
    if not gone:
        return "no item of the previous round lacking"
    return (f"{len(gone)} items of the previous round lacking (left.md): {len(gone) - lost} unfolded, {lost} not"
            if project else f"{len(gone)} items of the previous round lacking (left.md)")


def make(old, new, out, project=None):
    a, b = by_constant(old), by_constant(new)
    rng = random.Random(20261203)
    pairs, key = [], {}
    for k in sorted(set(a) & set(b)):
        (i, t_old), (j, t_new) = a[k], b[k]
        if t_old == t_new:
            continue
        pid = f"P{len(key) + 1}"
        new_is_a = rng.random() < 0.5
        key[pid] = {"item": i, "new_item": j, "page": k[0], "kind": k[1], "const": k[2], "A": "new" if new_is_a else "old"}
        first, second = (t_new, t_old) if new_is_a else (t_old, t_new)
        pairs += [f"**{pid}** (item {j})", "", "A:", "", first, "", "B:", "", second, ""]
    Path(out).mkdir(parents=True, exist_ok=True)
    Path(out, "pairs.md").write_text("\n".join(["# Pairs", ""] + pairs))
    Path(out, "pairs-key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False))
    print(f"{len(key)} changed items of {len(set(a) & set(b))} matched ({len(a)} old, {len(b)} new); "
          + left(a, b, out, project))


def score(out):
    key = json.loads(Path(out, "pairs-key.json").read_text())
    verdicts = json.loads(Path(out, "pairwise.json").read_text())
    tally, rows = Counter(), []
    for pid, k in key.items():
        v = verdicts.get(pid, {}).get("better")
        other = "old" if k["A"] == "new" else "new"
        result = {"same": "same", "A": k["A"], "B": other}.get(v, "missing")
        tally[result] += 1
        rows.append((result, k["item"], verdicts.get(pid, {}).get("why", "")))
    Path(out, "pairwise-scored.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print(dict(tally))
    for result, item, why in rows:
        if result != "new":
            print(f"  {result}: {item}: {why}")


if __name__ == "__main__":
    {"make": lambda: make(*sys.argv[2:6]), "score": lambda: score(sys.argv[2])}[sys.argv[1]]()
