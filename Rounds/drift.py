"""Compare two rounds' reviews by dimension (review2.json), correcting for the reviewers' drift.

    python3 drift.py round-7/my-project round-8/my-project

Items are matched by page, kind and constant. The drift is the mean change on the items whose text did not change; a
changed item's relative change is its change minus the drift. Changed items are split into readings and pointer entries
(a structure's constructor and fields, which are not read).
"""
import json
import sys
from pathlib import Path
from statistics import mean

DIMS = ["overall", "leak", "notation", "structure", "naming", "first"]


def load(folder):
    key = json.loads(Path(folder, "key.json").read_text())
    rev = json.loads(Path(folder, "review2.json").read_text())["items"]
    return {(v["page"], v["kind"], v["const"]): (v["text"], rev[i]) for i, v in key.items() if i in rev}


def value(r, d):
    return (1.0 if r[d] else 0.0) if d == "first" else float(r[d])


def pointer(text):
    return " is a field of " in text or " is the constructor of " in text


def main():
    a, b = load(sys.argv[1]), load(sys.argv[2])
    same = [k for k in a if k in b and a[k][0] == b[k][0]]
    changed = [k for k in a if k in b and a[k][0] != b[k][0]]
    drift = {d: mean(value(b[k][1], d) - value(a[k][1], d) for k in same) if same else 0.0 for d in DIMS}
    print(f"| group | items | " + " | ".join(DIMS) + " |\n|---|---|" + "---|" * len(DIMS))
    print(f"| drift (unchanged) | {len(same)} | " + " | ".join(f"{drift[d]:+.2f}" for d in DIMS) + " |")
    for name, ks in [("changed readings, relative", [k for k in changed if not pointer(b[k][0])]),
                     ("pointer entries, relative", [k for k in changed if pointer(b[k][0])])]:
        if ks:
            rel = {d: mean(value(b[k][1], d) - value(a[k][1], d) for k in ks) - drift[d] for d in DIMS}
            print(f"| {name} | {len(ks)} | " + " | ".join(f"{rel[d]:+.2f}" for d in DIMS) + " |")
    allb = [r for _, r in b.values()]
    print(f"\n{sys.argv[2]}: overall {mean(value(r, 'overall') for r in allb):.2f}, "
          f"first reading {mean(value(r, 'first') for r in allb):.0%}")


if __name__ == "__main__":
    main()
