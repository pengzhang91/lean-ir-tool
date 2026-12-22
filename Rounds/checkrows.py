"""Check proposed rows of a project's layer against what the tool accepts, before they go into the tables.

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/checkrows.py DIR...

Each DIR holds <table>-rows.tsv files (labels, frames, renaming, unfolding; see apply.py). Reports, per row, what the
tool would refuse or read badly:
- a frame needs {label} once and {1}, {2}, … each once, at least two of them (one argument: "the {label} of {1}" only),
  and only lower-case words that are not the grammar's logic words (or, not, every, …) and ( ) , - (probe.py then
  tries the frames for ambiguity);
- a label's words (and its plural, if given) must be words the tokenizer reads (letters, digits, hyphens inside a word, a
  final '), unique on every page among all labels (a row with a page applies on that page, before the rows without); a one-argument predicate reads "X is *words*", or "X *words*" when the words begin with one of the
  tool's verbs (satisfies, has, …);
- a display name must be one word (letters and digits, subscripts such as ₁ or ₘ, a final '), not a reserved name, and
  not a letter that an opened namespace of Mathlib makes notation (π under `open Real`: Lean reads it back as the
  constant, not as the variable, and the reading is lost at the build);
- an unfolding decision is "unfold" or "keep";
- a row whose value is "-" removes the table's row with its key (apply.py), and is not checked.
A label row and a frame row of the same constant are one change: when one of them fails, both are reported, since
the other alone reads otherwise than proposed. Rows of two DIRs that give one key different values are reported too.
Exit status 1 if anything is reported.

Warnings, which do not change the exit status: a frame of two or more slots reads only a claim (a constant whose
value is a proposition); a function of several arguments keeps *label*(x, y) whatever its frame (v0.1). So a frame
that reads as a noun phrase (it begins with "the", "a" or "an" and has no "is", "are", "has" or "have") is warned
about, and so is a frame of a constant that the last build read as a value or a type, and never with its frame
(RULE-CARDS.md lists such frames).
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "Scripts"))
sys.path.insert(0, str(HERE))
from apply import HEADERS, TABLES, read  # noqa: E402
from reader import WORD  # noqa: E402
from selector import OF_FRAME, RESERVED, VERBS, frame_arity, frame_tokens  # noqa: E402

LABEL = re.compile(rf"(?:{WORD}|[0-9]+)(?: (?:{WORD}|[0-9]+))*")
# Letters that Mathlib's scoped notations make tokens when their namespace is open, found by binding each Greek letter
# under the namespaces that Lean projects commonly open (Lean 4.34.1 with Mathlib): π (Real.pi, open Real), φ
# (Nat.totient, open Nat), θ and ψ (open Chebyshev), μ, σ, ζ, ω, Ω, Λ (the arithmetic functions of
# ArithmeticFunction and its sub-namespaces). λ, Π and Σ are Lean's own tokens, which reader.py escapes as «…».
NOTATION_LETTERS = {"π", "φ", "θ", "ψ", "μ", "σ", "ζ", "ω", "Ω", "Λ"}


def problem(stem, r):
    if r.get(TABLES[stem][2]) == "-":   # a removal (apply.py): nothing to check
        return None
    if stem == "frames":
        if r["frame"] == OF_FRAME:
            return None
        try:
            frame_arity(r["frame"])
        except ValueError:
            return f"frame {r['frame']!r} is not one the tool accepts"
    elif stem == "labels":
        if not LABEL.fullmatch(r["words"]):
            return f"label words {r['words']!r} are not words the tokenizer reads"
        if r.get("plural") and not LABEL.fullmatch(r["plural"]):
            return f"plural {r['plural']!r} is not words the tokenizer reads"
    elif stem == "renaming":
        if not re.fullmatch(WORD, r["display name"]) or r["display name"] in RESERVED:
            return f"display name {r['display name']!r} is not one word, or is reserved"
        if r["display name"] in NOTATION_LETTERS:
            return (f"display name {r['display name']!r} is Mathlib notation when its namespace is open (π is Real.pi "
                    f"under open Real): Lean would not read it back as the variable")
    elif stem == "unfolding":
        if r["decision"] not in ("unfold", "keep"):
            return f"decision {r['decision']!r}"
    return None


def warning(stem, r, last):
    """Why a frame row that the tool accepts may never be used (see the docstring), or None."""
    if stem != "frames" or r.get("frame") in ("-", OF_FRAME):
        return None
    words = [w for w, _ in frame_tokens(r["frame"])]
    if words[0] in ("the", "a", "an") and not {"is", "are", "has", "have"} & set(words):
        return ("reads as a noun phrase: a frame of two or more slots reads only a claim, and a function keeps "
                "*label*(x, y)")
    if r["constant"] in last and last[r["constant"]][0].startswith(("a value", "a type")):
        return (f"the last build read it as {last[r['constant']][0].split(':')[0].split(',')[0]} in "
                f"{last[r['constant']][1]} texts: a frame of two or more slots reads only a claim")
    return None


def main():
    dirs = [Path(d) for d in sys.argv[1:]]
    report, seen, failed = [], {}, set()
    existing = {(r.get("page", ""), r["constant"]): r["words"] for r in read(Path("Tables/Labels.tsv"))[1]} \
        if Path("Tables/Labels.tsv").exists() else {}
    words = dict(existing)   # (page, constant): words; page "" for every page

    def clash(page, const, w):
        """Another constant with words w on `page` (or, for a row without a page, on any page)."""
        pages = {p for p, _ in words if p} | {""} if not page else {page}
        for pg in pages:
            here = {c: v for (p, c), v in words.items() if not p}
            here.update({c: v for (p, c), v in words.items() if p == pg})
            here[const] = w
            other = [c for c, v in here.items() if v == w and c != const]
            if other:
                return other[0] + (f" on page {pg}" if pg else "")
        return None
    try:
        from cards import frame_use
        last = frame_use()
    except Exception:   # no build yet, or an older one
        last = {}
    warnings = []
    for d in dirs:
        for stem, (name, keys, value) in TABLES.items():
            f = d / f"{stem}-rows.tsv"
            if not f.exists():
                continue
            _, rows = read(f, HEADERS[name])
            for r in rows:
                k = (stem,) + tuple(r.get(c, "") for c in keys)
                why = problem(stem, r)
                if k in seen and seen[k] != r[value]:
                    why = f"another row gives {seen[k]!r}"
                seen[k] = r[value]
                if stem == "labels" and not why:
                    other = clash(r.get("page", ""), r["constant"], r["words"])
                    if other:
                        why = f"the words {r['words']!r} are already those of {other}"
                    words[(r.get("page", ""), r["constant"])] = r["words"]
                if why:
                    report.append(f"{f}: {' / '.join(k[1:])}: {why}")
                    if stem in ("labels", "frames"):
                        failed.add(r["constant"])
                elif warning(stem, r, last):
                    warnings.append(f"{f}: {' / '.join(k[1:])}: {warning(stem, r, last)}")
    # A label and a frame of one constant stand or fall together.
    for d in dirs:
        for stem in ("labels", "frames"):
            f = d / f"{stem}-rows.tsv"
            if f.exists():
                for r in read(f, HEADERS[TABLES[stem][0]])[1]:
                    if r["constant"] in failed and not any(r["constant"] in line and f"{f}:" in line for line in report):
                        report.append(f"{f}: {r['constant']}: another row of this constant fails, and this row "
                                      "alone reads otherwise than proposed")
    for r in report:
        print(r)
    for w in warnings:
        print("warning:", w)
    labels_first = [w for w in words.values() if w.split()[0] in VERBS]
    print(f"{len(report)} problems, {len(warnings)} warnings; {len(labels_first)} labels begin with a verb ({', '.join(sorted(VERBS)[:6])}, …)")
    sys.exit(1 if report else 0)


if __name__ == "__main__":
    main()
