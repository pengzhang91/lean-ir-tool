"""Find the readings that Lean can elaborate only in a fallback form, and record them in Tables/Fallbacks.tsv.

A plain reading writes no type conversion, as in exact arithmetic, and a pair as (A, B), and lets Lean place the
conversions and infer the types; it also names a repeated term once ("Let K = …"). Where the context does not determine those types (inside a sum, in an
exponent, under ↥, …), or where a name comes before an instance it needs or stands for two terms that differ
only in implicit arguments, Lean cannot elaborate the reading. For each reading of the given pages that parses
but that Lean rejects, this script selects the reading again in each fallback mode, in this order, and checks it:

    typed            each type conversion and pair written with its type, (X : T) and ((A, B) : T); with "bare"
                     (tried first) only the conversions'; with "intcast" (tried after "typed numerals") only a
                     conversion of an integer written, as (↑X : T)
    casts            each type conversion written, ↑X
    unshared         no repeated term named
    typed unshared   both
    implicit         also the implicit arguments of other libraries' constants that Lean cannot recover, and a
                     partial application that leaves one to missing arguments written as a λ with typed variables
    binders          the type of every λ's variable
    numerals         each numeral of another type than ℕ written with its type, (1 : T); with "few" (tried first),
                     only the first of each arithmetic expression, (1 : T) / 3, which gives the others their type;
                     with "fewer" (tried before that), none in an expression that has a variable as an operand, 2 · x
    noclassical      checked without Classical, whose instances can make Lean choose another instance than the
                     declaration does
    universes        a type in a universe parameter written with it, Type u ("a type in universe u")
    proofs           every proof argument shown, not left to a tactic or an assumption
    typed casts      both: (↑X : T), where Lean elaborates X before it converts it (X ∈ S, S a subring of T)
and the combinations in MODES (selector.py).

The first mode that Lean accepts is added to the table, with the plain reading's error; `reader.py --write`
then publishes that reading. A reading already in the table that Lean rejects in its mode is tried again,
first plain (its row is then removed), then in each mode.

Usage, from the project's folder (the one with ir.toml), with PAGE a page's key in Tables/Pages.tsv (each run
elaborates the page once in each mode it tries, until every reading it searches for has one):
    python3 path/to/ir-tool/Scripts/fallbacks.py PAGE
    python3 path/to/ir-tool/Scripts/fallbacks.py --retry PAGE   # also try every reading of the table plain first,
                                                                # and then in each mode (after the selector changed)
"""
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reader
from runner import BASE, build_reader
from selector import MODES

TABLE = BASE / "Tables" / "Fallbacks.tsv"

# The export depends on the page only, not on the modes: make it once per page.
_export = reader.export
_exports = {}


def cached_export(work, key, entries):
    k = (key, tuple(e.name for e in entries))
    if k not in _exports:
        _exports[k] = _export(work, key, entries)
    return _exports[k]


reader.export = cached_export


def lean_errors(work, key, readings):
    """{name: errors} for the readings whose rendered text parses back to their tree (errors empty when Lean
    accepts)."""
    checks = []
    for r in readings:
        body = reader.display(reader.render(r, "Eng"))
        trees = reader.complete(reader.parse(r["g"], r["gname"], body))
        if len(trees) == 1 and trees[0] == r["tree"]:
            checks.append((r["entry"].name, reader.lean_text(r["g"].render(trees, r["gname"], r["gname"] + "Lean")[0])))
    modules = sorted({r["entry"].module for r in readings})
    plain = frozenset(r["entry"].name for r in readings if "noclassical" in r["modes"])
    results = reader.kernel(work, f"Fallbacks{key}.lean", checks, modules, plain) if checks else []
    return {name: errors for (name, _), errors in zip(checks, results)}


def first_line(errors):
    lines = errors[0].splitlines()
    return (lines[0] + (" " + lines[1].strip() if len(lines) > 1 else "")).strip()[:200]


def main():
    build_reader()
    retry = "--retry" in sys.argv[1:]
    for key in [a for a in sys.argv[1:] if a != "--retry"]:
        known = reader.fallbacks(key)
        with tempfile.TemporaryDirectory(prefix="ir-fallbacks-") as temp:
            _, readings, _, _, _ = reader.build(Path(temp), key, known)
            plain = lean_errors(Path(temp), key, readings)
        # A reading of the table that Lean now rejects in its mode (the selector or the export changed) is tried
        # again in every mode, the plain one first; its row is replaced.
        left = {n for n, errors in plain.items() if errors or (retry and n in known)}
        if not left:
            print(f"{key}: no rejected reading to try", flush=True)
            continue
        found = {}
        for mode in [(), *MODES]:
            if not left:
                break
            tried = {n for n in left if n in known} if not mode else left
            if not tried:
                continue
            trial = {**{n: m for n, m in known.items() if n not in left}, **{n: set(mode) for n in tried}}
            with tempfile.TemporaryDirectory(prefix="ir-fallbacks-") as temp:
                _, readings, _, _, _ = reader.build(Path(temp), key, trial)
                errors = lean_errors(Path(temp), key, [r for r in readings if r["entry"].name in tried])
            for n in sorted(tried):
                if n in errors and not errors[n]:
                    found[n] = mode
                elif n in errors and not mode:
                    plain[n] = errors[n]   # the plain reading's error, for the table
            left -= set(found)
        rows = TABLE.read_text().splitlines() if TABLE.exists() else ["page\tdeclaration\tmode\twhy the plain reading fails"]
        rows = [rows[0]] + [r for r in rows[1:] if r.split("\t")[:2] not in ([key, n] for n in found)]
        rows += [f"{key}\t{n}\t{' '.join(mode)}\tLean: {first_line(plain[n])}" for n, mode in sorted(found.items()) if mode]
        TABLE.write_text("\n".join(rows) + "\n")
        print(f"{key}: {len(found)} of {len(found) + len(left)} rejected readings pass in a fallback mode"
              + "".join(f"\n  {n}: {' '.join(m) or 'plain (row removed)'}" for n, m in sorted(found.items())), flush=True)
        for n in sorted(left):
            print(f"  still rejected: {n}: {first_line(plain[n])[:150]}", flush=True)


if __name__ == "__main__":
    main()
