"""Write Tables/Pages.tsv and Tables/Inventory.tsv for the proof of the sensitivity separation (result 132).

The proof is openai/math's lean/OAI/Combinatorics/Sensitivity at commit 3344da5, copied into the TCS Lean project
(../tcs/lean). A page is one file of the proof, in the order of its imports (a file after every file it imports);
its declarations are the file's theorems, in source order. The file Model.lean has definitions only, and Main.lean
imports only: they have no page; the glossary reads the definitions.

    python3 adapter.py            # write both tables
    python3 adapter.py --check    # fail if they differ from what would be written
"""
import argparse
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
FOLDER = BASE.parent / "tcs" / "lean" / "OAI" / "Combinatorics" / "Sensitivity"
MODULE = "OAI.Combinatorics.Sensitivity"
THEOREM = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected)\s+)*(?:theorem|lemma)\s+([^\s:({\[]+)")


def import_order():
    """The files of the proof, each after the files it imports (ties by name)."""
    files = {p.stem: p.read_text() for p in FOLDER.glob("*.lean")}
    deps = {m: re.findall(rf"^import {re.escape(MODULE)}\.(\w+)", t, re.M) for m, t in files.items()}
    order = []

    def visit(m):
        if m not in order:
            for d in deps[m]:
                visit(d)
            order.append(m)
    for m in sorted(files):
        visit(m)
    return order, files


def theorems(text):
    """The full names of a file's theorems, in source order: namespaces and sections are followed."""
    out, scopes = [], []
    for s in text.splitlines():
        if m := re.fullmatch(r"namespace ([\w.']+)\s*", s):
            scopes.append(m[1])
        elif re.fullmatch(r"(?:noncomputable\s+)?section(?:\s+[\w.']+)?\s*|mutual\s*", s):
            scopes.append("")
        elif re.fullmatch(r"end(?:\s+[\w.']+)?\s*", s):
            if scopes:
                scopes.pop()
        elif m := THEOREM.match(s):
            if s.lstrip().startswith("private"):
                continue
            name = m[1].removesuffix(".")
            out.append(name[len("_root_."):] if name.startswith("_root_.") else ".".join([*filter(None, scopes), name]))
    return out


def title(text, stem):
    """The first sentence of the file's module docstring, or its name."""
    m = re.search(r"/-!\s*(.*?)\s*-/", text, re.S)
    if not m:
        return stem
    first = re.split(r"(?<=\.)\s", " ".join(m[1].split()), maxsplit=1)[0]
    return first.rstrip(".")


def tables():
    order, files = import_order()
    pages, inventory = ["page\ttitle\tsource"], ["page\tdeclaration\tmodule"]
    for stem in order:
        names = theorems(files[stem])
        if not names:
            continue
        pages.append(f"{stem}\t{title(files[stem], stem)} ({stem}.lean)\tOAI/Combinatorics/Sensitivity/{stem}.lean")
        inventory += [f"{stem}\t{n}\t{MODULE}.{stem}" for n in names]
    return {BASE / "Tables" / "Pages.tsv": "\n".join(pages) + "\n",
            BASE / "Tables" / "Inventory.tsv": "\n".join(inventory) + "\n"}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    files = tables()
    if args.check:
        stale = [p.name for p, text in files.items() if not p.exists() or p.read_text() != text]
        if stale:
            raise SystemExit(f"Out of date: {', '.join(stale)}; run adapter.py")
    else:
        for path, text in files.items():
            path.write_text(text)
