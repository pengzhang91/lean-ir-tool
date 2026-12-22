"""Generate, save and verify the IR statements.

Default: verify the first page (ir.toml, `[pages] first`) with its negative controls (Tables/Controls.tsv).
`--pages A B …` verifies the pages listed; `--all` verifies every page of Tables/Pages.tsv and
writes the check log Readings/RUN-LOG.md, the reading index and the rule cards. With --write the
selected pages are regenerated, verified as staged copies, and only then published.

Verification reads each saved body from disk, parses it under the reading's grammar (exactly
one complete parse required), compares the parse with the tree selected from the Lean
export, renders the *parsed* tree as a Lean proposition and asks the kernel to compare it
with the declaration's entire type.
"""
import argparse
import bisect
import csv
import hashlib
import json
import os
from pathlib import Path
import random
import re
import sys
import tempfile
from types import SimpleNamespace

sys.dont_write_bytecode = True  # keep the folders free of caches
sys.setrecursionlimit(20000)   # deep statements (the selector and GF trees recurse on them)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import runner
from runner import VOCABULARIES, check_combinations, by_modules, modules_of, plugin, BASE, FIRST, OWN, PAGES_CONFIG, PRELUDE, ROOT, TOOL, Cache, declaration_files, environment, Grammar, KEYS, PAGES, LeanRunaway, abstract_source, build_reader, copy_grammar, grammar_parents, inventory, lean
from selector import CORE_TYPED, LABEL_WORDS, PREPOSITIONS, TYPED, VERBS, label_words, paper_names, select
import cards
import throughout
import unfolding

READINGS = BASE / "Readings"
EXPORTER = "IRTool.Export"
VOCABULARY = "IRTool.Vocabulary"
# How Lean proves a hidden proof argument that is not a hypothesis in scope (see selector.hide_proofs).
# The exporter tries the same tactic on each proof argument (Export.lean, `hiddenTactic`).
# A reading writes ℕ's truncated − and / as natSub and natDiv (Vocabulary.lean); the hidden proofs see through them
# first, so that the tactic proves what it proved on the declaration (Export.lean's hiddenTactic).
# omega proves the bounds of a list access (xs[i] with i : Fin (xs.length − 1)), which Lean's own get_elem_tactic
# proved in the declaration; it comes before simp_all, which can change such a goal without closing it.
TACTIC = "((try simp only [IRStatement.natSub, IRStatement.natDiv] at *); first | assumption | linarith | positivity | omega | simp_all +zetaDelta)"
assert f'def hiddenTactic : String := "{TACTIC}"' in (TOOL / "Lean" / "IRTool" / "Export.lean").read_text()
UNFOLD = [r["definition"] for r in runner.table("Unfold.tsv")]
# ˣ (units, as in ℤˣ) is a modifier letter, so \w would join it to the word before; the grammar writes it
# as a token of its own, glued.
WORD = r"[^\W\d_ˣ][^\W_ˣ]*(?:-[^\W\d_ˣ][^\W_ˣ]*)*'*"
# A raised exponent, a<sup>b</sup>, is delimited by two tokens.
TOKEN = re.compile(rf"</?sup>|{WORD}|[0-9]+|\S")
MARKS = {"GLUE", "PARA", "INMARK", "NEXTMARK", "OUTMARK"}


# ---------- Lean ----------

# The last line of every file the reader gives Lean. A check that Lean accepts prints nothing, so a run that stops
# early (Lean exits after `maxErrors` errors, with the same code as for any error) would leave the later checks
# silent, as if accepted. A run counts only if Lean printed this line, which it reaches only at the end.
END = "IR: Lean read this file to the end"


def lean_file(work, name, lines, imports):
    path = work / name
    path.write_text("".join(f"import {m}\n" for m in imports) + "".join(s + "\n" for s in lines)
                    + f'#print "{END}"\n')
    result = lean(path)
    kept, ended = [], False
    for s in result.stdout.splitlines():
        if s.startswith("{") and json.loads(s).get("data", "").strip() == END:
            ended = True
        else:
            kept.append(s)
    if not ended:
        raise ValueError(f"{name}: Lean stopped before the end of the file\n{result.stdout[-2000:]}")
    result.stdout = "\n".join(kept)
    return result


def messages(result):
    out = [json.loads(s) for s in result.stdout.splitlines() if s.startswith("{")]
    if result.stderr.strip():
        raise ValueError(result.stderr)
    return out


def showing():
    """The `showing` clause of #ir_export: the implicit parameters that Tables/ShowImplicit.tsv makes a label show
    everywhere, where Lean could recover them in principle but does not in the order it elaborates the reading."""
    rows = runner.table("ShowImplicit.tsv")
    return (" showing " + " ".join(f"({r['constant']} {r['parameters']})" for r in rows)) if rows else ""


# The coercions of the grammar extensions, whose applications Export.lean records with their type.
TYPED_OPTION = [f'set_option ir.typed "{" ".join(sorted(TYPED - CORE_TYPED))}"'] if TYPED - CORE_TYPED else []
EXPORT_PRELUDE = ["set_option maxHeartbeats 1000000", "set_option maxRecDepth 10000", *TYPED_OPTION]
_EXPORTS = {}   # page -> {declaration: tree}, from export_pages


def export_lines(key, entries):
    """One #ir_export per entry, with the definitions of Unfold.tsv and the page's `unfold` decisions in
    Unfolding.tsv shown by their bodies."""
    unfold = " ".join(UNFOLD + unfolding.unfolded(key))
    return [f"#ir_export {e.name} unfolding {unfold}{showing()}" for e in entries]


def run_exports(work, name, items):
    """The trees of items [(declaration, #ir_export line)], in order: from earlier runs (Cache), and from one
    Lean run for the rest, or one per set of imported modules (`[lean] separate_pages`)."""
    groups = by_modules([d for d, _ in items])
    if len(groups) <= 1:
        return run_exports_in(work, name, items, list(next(iter(groups), modules_of([]))))
    trees = [None] * len(items)
    for n, (modules, indices) in enumerate(groups.items()):
        part = run_exports_in(work, f"{Path(name).stem}m{n}.lean", [items[i] for i in indices], list(modules))
        for i, tree in zip(indices, part):
            trees[i] = tree
    return trees


def run_exports_in(work, name, items, modules):
    """run_exports for items whose Lean file imports these modules of the project. Every export message must
    belong to a line it exports. A line whose export Lean reports as an error, or as a message that is not an export (a
    panic, even beside an export), gets ["export-error", message]: that declaration has no reading, the others are read
    (not kept in the cache)."""
    imports = [EXPORTER, *modules]
    cache = Cache("exports", *imports, *EXPORT_PRELUDE)
    trees = [cache.get(line) for _, line in items]
    todo = [i for i, tree in enumerate(trees) if tree is None]
    if not todo:
        return trees
    result = lean_file(work, name, EXPORT_PRELUDE + [items[i][1] for i in todo], imports)
    first = len(imports) + len(EXPORT_PRELUDE) + 1
    got, failed = {}, {}
    for m in messages(result):
        if m["severity"] not in ("information", "error"):
            continue
        k = m["pos"]["line"] - first
        if not 0 <= k < len(todo):
            raise ValueError(f"{name}: Lean message outside the exports: {m}")
        exported = None
        if m["severity"] == "information":
            try:
                exported = json.loads(m["data"])
            except ValueError:
                pass
        if not (isinstance(exported, list) and len(exported) == 2 and isinstance(exported[0], str)):
            failed.setdefault(k, " ".join(m["data"].split())[:300])
            continue
        decl, tree = exported
        if decl != items[todo[k]][0] or k in got:
            raise ValueError(f"{name}: line {k + first} exports {decl}, expected {items[todo[k]][0]}")
        got[k] = tree
    if any(k not in got and k not in failed for k in range(len(todo))):
        raise ValueError(f"Export failed ({name}): {result.stdout[:2000]}")
    for k, i in enumerate(todo):
        if k in failed:
            # Even with an export: after a panic, Lean continues with default values, so the export may be wrong.
            trees[i] = ["export-error", failed[k]]
        else:
            trees[i] = got[k]
            cache.put(items[i][1], got[k])
    cache.save()
    return trees


def export_pages(work, keys):
    """Export the declarations of all the pages in one Lean run, so that Lean loads the imports once;
    export() then returns these trees. If Lean's memory runs away, each page is exported on its own."""
    pages = [(key, inventory(key)) for key in keys]
    items = [(e.name, line) for key, entries in pages for e, line in zip(entries, export_lines(key, entries))]
    try:
        trees = run_exports(work, "Export.lean", items)
    except LeanRunaway as stop:
        print(f"{stop}; exporting page by page", flush=True)
        return
    i = 0
    for key, entries in pages:
        _EXPORTS[key] = {e.name: trees[i + k] for k, e in enumerate(entries)}
        i += len(entries)


def export(work, key, entries):
    """The Lean export of each entry: from export_pages if it ran, else for this page alone."""
    names = [e.name for e in entries]
    if list(_EXPORTS.get(key, {})) == names:
        return _EXPORTS[key]
    return dict(zip(names, run_exports(work, f"Export{key}.lean", list(zip(names, export_lines(key, entries))))))


# PRELUDE (ir.toml, `[lean] preamble`) starts every file Lean elaborates.
# The statement checks open Classical per check, so that a reading in mode "noclassical" (Tables/Fallbacks.tsv) is
# checked without it: Classical's decidability instances can make Lean choose another instance than the declaration
# (a Fintype of a matrix group through decidable equality, where the source has Fintype.ofFinite).
CHECK_PRELUDE = [line.replace("Classical ", "") for line in PRELUDE]
CLASSICAL = "open scoped Classical in "


# Printed after each check, so that a run that the memory or time limit stops (runner.lean) tells which checks it
# finished; it also restarts the time limit's clock.
DONE = "IR: check done"


def finished(output):
    """The messages of a stopped run, and how many checks it finished (their markers)."""
    out = []
    for s in output.splitlines():
        if s.startswith("{"):
            try:
                out.append(json.loads(s))
            except json.JSONDecodeError:
                pass   # the line Lean was writing when it was stopped
    return out, sum(1 for m in out if m.get("data", "").strip() == DONE)


def kernel(work, name, checks, modules=(), plain=frozenset(), judge=True):
    """Run one #check_statement per (declaration, proposition); return the errors of each line.
    A declaration in `plain` is checked without Classical. `modules` are imported besides the project's. Without
    `judge`, a proposition that passes is not judged as a reading (web.py's expansions, which are Lean source)."""
    return kernel_runs(work, name, [(d, p, d not in plain) for d, p in checks], modules, judge)


def kernel_groups(work, name, groups):
    """One Lean run for several groups of checks [(declaration, proposition, classical)]; the errors per group."""
    flat = [c for g in groups for c in g]
    results = kernel_runs(work, name, flat) if flat else []
    out, i = [], 0
    for g in groups:
        out.append(results[i:i + len(g)])
        i += len(g)
    return out


STOPPED = "stopped while checking this reading"
# A check that passes logs the reading's own tree (Check.lean), which `judged` turns into a refusal or nothing.
TREE = "IR-TREE "


def kept(m):
    """A message that belongs to a check's result: an error, or the tree of a reading that passed."""
    return m["severity"] == "error" or (m["severity"] == "information" and m.get("data", "").startswith(TREE))


def judged(errors):
    """A check's messages with each reading's tree replaced by the reason it is refused (selector.refusal), if any.
    Trees are kept in the cache and judged on every run, with the current allow-lists."""
    from selector import refusal
    out = []
    for e in errors:
        if e.startswith(TREE):
            why = refusal(json.loads(e[len(TREE):]))
            if why:
                out.append(f"refused: the reading writes {why}")
        else:
            out.append(e)
    return out


def kernel_runs(work, name, checks, modules=(), judge=True):
    """The errors of each check (declaration, proposition, classical): from earlier runs (Cache), and from one
    Lean run for the rest, or one per set of the project's modules (`[lean] separate_pages`). `modules` are
    imported besides the project's. A rejection because Lean's memory ran away is not kept for later runs."""
    groups = by_modules([d for d, _, _ in checks])
    if len(groups) <= 1:
        return kernel_runs_in(work, name, checks, [*next(iter(groups), modules_of([])), *modules], judge)
    found = [None] * len(checks)
    for n, (own, indices) in enumerate(groups.items()):
        part = kernel_runs_in(work, f"{Path(name).stem}m{n}.lean", [checks[i] for i in indices], [*own, *modules],
                              judge)
        for i, errors in zip(indices, part):
            found[i] = errors
    return found


def kernel_runs_in(work, name, checks, modules, judge=True):
    """kernel_runs for checks whose Lean file imports these modules."""
    imports = ["IRTool.Check", VOCABULARY, *VOCABULARIES, *dict.fromkeys(modules)]
    cache = Cache("checks", *imports, *CHECK_PRELUDE)
    commands = [f"{CLASSICAL if classical else ''}#check_statement {d} against ({p})" for d, p, classical in checks]
    found = [cache.get(c) for c in commands]
    todo = [i for i, errors in enumerate(found) if errors is None]
    if todo:
        for i, errors in zip(todo, kernel_lean(work, name, [commands[i] for i in todo], imports)):
            found[i] = errors
            if not any(e.endswith(STOPPED) for e in errors):
                cache.put(commands[i], errors)
        cache.save()
    return [judged(f) if judge else [e for e in f if not e.startswith(TREE)] for f in found]


def kernel_lean(work, name, commands, imports):
    """The errors of each #check_statement command, in one Lean run. Every message must belong to a check. If
    Lean's memory runs away after it finished some checks, the check it was on runs again, with the rest, in a
    fresh run; if it runs away on the first check of a run, that check is rejected with that reason and the rest
    run again. So only a reading that makes Lean run away on its own is rejected."""
    lines = list(CHECK_PRELUDE)
    for c in commands:
        lines += [c, f'#print "{DONE}"']
    # The first line of each command; a command may span several lines (an expansion's Lean source, in web.py).
    starts, at = [], len(imports) + len(CHECK_PRELUDE) + 1
    for c in commands:
        starts.append(at)
        at += c.count("\n") + 2

    def place(m):
        line = m["pos"]["line"]
        k = bisect.bisect_right(starts, line) - 1
        if k < 0 or line > starts[k] + commands[k].count("\n"):
            raise ValueError(f"{name}: Lean message outside the checked commands: {m}")
        return k
    found = [[] for _ in commands]
    try:
        result = lean_file(work, name, lines, imports)
    except LeanRunaway as stop:
        out, k = finished(stop.output)
        for m in out:
            if kept(m) and place(m) < k:
                found[place(m)].append(m["data"])
        again = f"{name.removesuffix('.lean')}r{k + 1}.lean"
        if k:
            print(f"{name}: Lean was stopped (memory or time) at check {k + 1} of {len(commands)}; checking it and the rest "
                  "again", flush=True)
            return found[:k] + kernel_lean(work, again, commands[k:], imports)
        print(f"{name}: Lean was stopped (memory or time) at check 1 of {len(commands)}; checking the rest again", flush=True)
        rest = kernel_lean(work, again, commands[1:], imports) if len(commands) > 1 else []
        return [[f"{stop}: {STOPPED}"]] + rest
    for m in messages(result):
        if kept(m):
            found[place(m)].append(m["data"])
    return found


def stage(name, errors):
    if not errors:
        return "accepted"
    return "kernel mismatch" if errors[0].startswith(f"statement mismatch for '{name}'") else "elaboration error"


# ---------- tokens and display ----------

def indefinite_article(words):
    """"a" or "an" before label words, by the sound of the first word: "a *one*", "a *unit*", "a *Euclidean* …",
    "an *hour*", "an *L-function*" (a letter by its name), not by its first letter alone."""
    w = words.split()[0] if words.split() else words
    low = w.lower()
    letter = re.match(r"^([A-Za-z])(?:$|[-₀-₉0-9'])", w)
    if letter:   # a letter read by its name: "an L-function", "an f-vector", "a K-theory"
        return "an" if letter[1].lower() in "aefhilmnorsx" else "a"
    if low.startswith(("one", "once", "uni", "use", "usu", "uti", "eu", "ewe", "ufo", "uk")):
        return "a"
    if low.startswith(("hour", "honest", "honor", "honour", "heir")):
        return "an"
    return "an" if low[:1] in "aeiou" else "a"


def plural_label(words):
    """Whether a label is a plural noun, by its head word (the word before its first preposition, else its last
    word): "*edges*" and "*stack alphabets*" are, "*number of vertices*", "*status*" and "*positive*" are not. Only
    the verb after it depends on this ("whose *edges* are E"), not what a reading parses to."""
    ws = words.split()
    i = next((k for k, w in enumerate(ws) if k and w in PREPOSITIONS), len(ws))
    head = ws[i - 1].lower()
    return len(head) > 3 and head.endswith("s") and not head.endswith(("ss", "us", "is"))


def gf_string(display):
    """A display string as GF tokens: words separated by ++, GLUE where the text has no space."""
    out, end = [], None
    for m in TOKEN.finditer(display):
        if end is not None and display[end:m.start()] == "":
            out.append('"GLUE"')
        out.append(json.dumps(m.group(), ensure_ascii=False))
        end = m.end()
    return " ++ ".join(out)


def display(linearized):
    """GF output -> Markdown: paragraphs, bullet lists, and no space at GLUE."""
    lines, words, depth = [], [], 0

    def flush(prefix):
        if words:
            lines.append(prefix + " ".join(words).replace(" GLUE ", ""))
            words.clear()
    prefix = ""
    for t in linearized.split():
        if t not in ("PARA", "INMARK", "NEXTMARK", "OUTMARK"):
            words.append(t)
            continue
        flush(prefix)
        if t == "PARA":
            lines.append("")
            prefix = ""
        elif t == "INMARK":
            depth += 1
            prefix = "  " * (depth - 1) + "- "
        elif t == "NEXTMARK":
            prefix = "  " * (depth - 1) + "- "
        else:
            depth -= 1
            prefix = "  " * (depth - 1) + "- " if depth else ""
    flush(prefix)
    if depth:
        raise ValueError("Unbalanced list in the rendering")
    return "\n".join(lines)


def tokens(body):
    """Visible Markdown body -> GF tokens. GLUE marks adjacency, PARA a blank line, and
    INMARK/NEXTMARK/OUTMARK the bullets of a list."""
    out, depth, blank = [], 0, False
    for k, line in enumerate(body.split("\n")):
        if not line:
            if blank or k == 0:
                raise ValueError("Two blank lines or a leading blank line")
            blank = True
            continue
        indent = len(line) - len(line.lstrip(" "))
        item = line.lstrip(" ").startswith("- ")
        level = indent // 2 + 1 if item else 0
        if indent % 2 or (item and level > depth + 1) or (not item and indent):
            raise ValueError(f"Malformed line {line!r}")
        if k:
            if item:
                if blank:
                    raise ValueError("A blank line inside a list")
                out += ["OUTMARK"] * (depth - level) + ["INMARK" if level > depth else "NEXTMARK"]
            else:
                if not blank:
                    raise ValueError(f"A paragraph must follow a blank line: {line!r}")
                out += ["OUTMARK"] * depth + ["PARA"]
        elif item:
            raise ValueError("A reading cannot begin with a list")
        depth, blank = level, False
        text = line.lstrip(" ")[2:] if item else line
        if text != text.strip() or "  " in text:
            raise ValueError(f"Irregular spacing in {line!r}")
        end = None
        for m in TOKEN.finditer(text):
            if end is not None:
                gap = text[end:m.start()]
                if gap not in ("", " "):
                    raise ValueError(f"Irregular spacing {gap!r} in {line!r}")
                if not gap:
                    out.append("GLUE")
            if m.group() in MARKS:
                raise ValueError("A structural token appeared in the prose")
            out.append(m.group())
            end = m.end()
    return " ".join(out + ["OUTMARK"] * depth)


def lean_text(s):
    return s.replace(" GLUE ", "")


# ---------- lexicon and grammar ----------


def labels(keys):
    """Give each constant its label; when two constants of one page share a label, prefix
    namespace components until the labels differ. If only one of them comes from outside the
    library, it keeps the short label and only the library's constants are prefixed. A key c#h
    (c with a hidden proof argument h) has the label of c."""
    from selector import label_constant
    base = plain_labels(sorted({label_constant(k)[0] for k in keys}))
    return {k: base[label_constant(k)[0]] for k in keys}


# Lean's final ! and ? of a name (xs[i]! is GetElem?.getElem!, with a default value where xs[i]? gives none), which a
# label's words drop: when two names differ only in them, the label says them in words.
NAME_MARKS = {"!": "or default", "?": "or none"}


def plain_labels(consts):
    """Labels from names; on a clash, namespace components are added. Names that differ only in case
    (New.Data.m and New.Data.M) keep their case instead; names that differ only in a final ! or ?
    (GetElem.getElem and GetElem?.getElem!) say it in words (*get elem*, *get elem or default*)."""
    depth = {c: 1 for c in consts}
    exact = set()
    marked = set()

    def make(c):
        if c in LABEL_WORDS:
            return LABEL_WORDS[c]
        parts = c.split(".")
        words = " ".join(label_words(p, keep_case=c in exact) for p in parts[-depth[c]:])
        mark = NAME_MARKS.get(parts[-1][-1:]) if c in marked else None
        return f"{words} {mark}" if mark else words
    while True:
        seen = {}
        for c in consts:
            seen.setdefault(make(c), []).append(c)
        clashes = [cs for cs in seen.values() if len(cs) > 1]
        if not clashes:
            return {c: make(c) for c in consts}
        for cs in clashes:
            if all(depth[c] >= len(c.split(".")) for c in cs):
                if all(c in exact for c in cs):
                    if all(c in marked for c in cs) or not any(c.split(".")[-1][-1:] in NAME_MARKS for c in cs):
                        raise ValueError(f"No distinct labels for {cs}")
                    marked.update(cs)
                    exact.difference_update(cs)
                else:
                    exact.update(cs)
                for c in cs:
                    depth[c] = 1
                continue
            outside = [c for c in cs if not c.startswith(OWN)]
            own = [c for c in cs if c.startswith(OWN)]
            grow = own if len(outside) == 1 and all(depth[c] < len(c.split(".")) for c in own) else cs
            for c in grow:
                depth[c] = min(depth[c] + 1, len(c.split(".")))


from selector import frame_val_slots, label_negation, label_plural, plural, use_page  # noqa: E402,F401  (plural: for web.py and older callers)


# Names Lean reads as plain identifiers. Any other display name (t⋆, 𝒞, Σ, 𝒫: some are Mathlib
# notation) is written «…» in Lean, which is the same identifier.
PLAIN = re.compile(r"[A-Za-z_α-κμ-ωΑ-ΟΡΤ-Ω][A-Za-z0-9_'α-κμ-ωΑ-ΟΡΤ-Ω₀-₉]*")


# Lean's keywords, which a name escapes as «variable».
LEAN_KEYWORDS = {"at", "by", "calc", "class", "def", "deriving", "do", "else", "end", "example", "fun", "have", "if",
                 "import", "in", "inductive", "instance", "let", "match", "mutual", "namespace", "open", "section",
                 "show", "structure", "suffices", "then", "theorem", "universe", "variable", "where", "with", "from",
                 "for", "unless", "return", "mut", "try", "catch", "finally", "break", "continue", "abbrev", "axiom",
                 "opaque", "private", "protected", "noncomputable", "partial", "nomatch", "nofun", "Type", "Prop",
                 "Sort", "forall", "local", "attribute", "set_option", "omit", "include", "termination_by",
                 "decreasing_by"}


def field_name(projection):
    """The field of a projection's name: `initialState` of `Machine.initialState`, `variable` of `Literal.«variable»`."""
    last = re.findall(r"«[^»]*»|[^.]+", projection)[-1]
    return last[1:-1] if last.startswith("«") else last


def lean_ident(v):
    return v if PLAIN.fullmatch(v) and v not in LEAN_KEYWORDS else f"«{v}»"


def compile_grammar(work, name, sels, names):
    """The shared rules plus a lexicon of names: the variables, labels and numerals
    of the given readings. Each reading is parsed with the lexicon of its own Lean statement."""
    copy_grammar(work)
    vars_, consts, nums, frames, negated, predicates = {}, set(), set(), set(), set(), set()
    ctor_fields = {}
    for s in sels:
        ctor_fields.update(getattr(s, "ctor_fields", {}))
        frames |= s.frames
        predicates |= s.pred_frames
        negated |= s.negated
        vars_.update(s.vars)
        consts |= s.consts
        nums |= s.numerals
    from selector import tag
    abstract, english, formal = [], [], []
    for v, t in sorted(vars_.items()):
        abstract.append(f"fun {t} : Var ;")
        english.append(f"lin {t} = {gf_string(v)} ;")
        formal.append(f"lin {t} = {json.dumps(lean_ident(v), ensure_ascii=False)} ;")
    from selector import LEXICONS
    for extension in LEXICONS:   # names of the grammar extensions' own categories
        a, e, f = extension(sels, SimpleNamespace(gf=gf_string, lean=lean_ident))
        abstract += a
        english += e
        formal += f
    from selector import FRAMES, frame_arity, frame_negation, frame_tokens, label_constant, label_pattern

    def frame_english(tokens, words, start=0, vals=()):
        """The GF tokens of a frame from its `start`-th token: the label, a slot (bracketed as an operand, or as a label
        alone when it is next to the frame's label: “*A* (*B*) for X”; see `beside`; a slot in `vals` is a Val, already
        an operand), or a word or ( ) , - (glued to the token before when the frame writes no space)."""
        ws = [w for w, _ in tokens]
        out = []
        for i, (w, glued) in enumerate(tokens):
            if i < start:
                continue
            if glued and i > start:
                out.append('"GLUE"')
            out.append(gf_string("*" + words + "*") if w == "{label}"
                       else f"x{w[1:-1]}" if w.startswith("{") and int(w[1:-1]) in vals
                       else f"{'beside' if '{label}' in ws[max(i - 1, 0):i + 2] else 'operand'} x{w[1:-1]}"
                       if w.startswith("{") else gf_string(w))
        return out
    for c in sorted(consts):
        t = tag("l_", c)
        base, hidden = label_constant(c)
        words = names[c] if c in names else names[base]
        # A hidden proof argument is a named argument that Lean fills from the assumptions.
        # It must be in the same application as the label's other arguments: every rule that applies
        # a label writes "(label args)", and a label with a hidden proof is always applied.
        proofs = [f"({h} := by assumption)" if not h.endswith("!") else f"({h[:-1]} := by {TACTIC})" for h in hidden]
        pattern = label_pattern(c)
        # A label that shows implicit arguments passes them by name (`ir_named%`, Vocabulary.lean); such a label
        # is always applied too.
        lean = " ".join(["ir_named%", base, "[" + ", ".join(p if p == "_" else lean_ident(p) for p in pattern) + "]",
                         *proofs] if pattern else [base, *proofs])
        art = indefinite_article(words)
        verbal = "Verb" if words.split()[0] in VERBS else "Copular"
        abstract.append(f"fun {t} : Lbl ;")
        negation = label_negation(words)
        if negation is None:   # "it is false that X *is P*"
            neg, nk = gf_string("*" + words + "*"), "ItIsFalse"
        else:
            aux, negated_words = negation
            neg = (" ++ ".join([gf_string(aux), gf_string("*" + negated_words + "*")]) if negated_words
                   else gf_string(aux))
            nk = "DoesNot"
        english.append(f'lin {t} = {{s = {gf_string("*" + words + "*")} ; pl = {gf_string("*" + label_plural(base, words) + "*")} ; '
                       f'art = "{art}" ; v = {verbal} ; neg = {neg} ; nk = {nk}}} ;')
        formal.append(f"lin {t} = {json.dumps(lean, ensure_ascii=False)} ;")
        if c in frames:
            # The label read as a sentence: English puts the arguments in the frame's slots, Lean applies
            # the constant to them in its own order. The kernel check covers the order; the words are the table's.
            frame = FRAMES[base]
            xs = [f"x{k}" for k in range(1, frame_arity(frame) + 1)]
            # A frame with many slots takes the slots away from the label as Vals (frame_val_slots: GF's limit).
            vals = frame_val_slots(frame)
            cats = {x: "Val" if k in vals else "Term" for k, x in enumerate(xs, 1)}
            s_t = tag("s_", c)
            applied = f"par ({json.dumps(lean, ensure_ascii=False)} ++ {' ++ '.join(xs)})"
            # The negated frame ("X is not *label* for Y") is the same entry with "¬" in Lean.
            for t_, f_, how, lean_ in ((s_t, frame, "atom", applied),
                                       ("sn_" + s_t[2:], frame_negation(frame) if c in negated else None, "denied",
                                        f'par ("¬" ++ {applied})')):
                if f_ is None:
                    continue
                eng = frame_english(frame_tokens(f_), words, vals=vals)
                abstract.append(f"fun {t_} : {' -> '.join(cats[x] for x in xs)} -> Prop ;")
                english.append(f"lin {t_} {' '.join(xs)} = {how} ({' ++ '.join(eng)}) ;")
                formal.append(f"lin {t_} {' '.join(xs)} = {lean_} ;")
            if c in predicates:
                # The frame as a predicate of its first slot, for one subject with several predicates (Preds2 …):
                # "*decides* x2 …" (Verb), or "*disjoint* from x2" after a copula (Copular). Lean leaves a hole for
                # the subject between the arguments before and after it.
                tokens = frame_tokens(frame)
                ws = [w for w, _ in tokens]
                k = int(ws[0][1:-1])
                copular = len(ws) > 2 and ws[1] in ("is", "are") and ws[2] != "not"
                start = 2 if copular else 1
                eng = frame_english(tokens, words, start, vals)
                others = [x for x in xs if x != f"x{k}"]
                before, after = xs[:k - 1], xs[k:]
                pre = " ++ ".join(['"("', json.dumps(lean, ensure_ascii=False), *before])
                post = " ++ ".join([*after, '")"'])
                p_t = "sp_" + s_t[2:]
                abstract.append(f"fun {p_t} : {' -> '.join([cats[x] for x in others] + ['Pred'])} ;")
                english.append(f"lin {p_t} {' '.join(others)} = {{s = {' ++ '.join(eng)} ; "
                               f"v = {'Copular' if copular else 'Verb'} ; e = {'AtLabel' if ws[-1] == '{label}' else 'AtArgument'}}} ;")
                formal.append(f"lin {p_t} {' '.join(others)} = {{lhs = {pre} ; rhs = {post}}} ;")
    for c, fields in sorted(ctor_fields.items()):
        # A structure's constructor with its fields' labels: "the *configuration* whose *state* is X₁ and whose *input
        # pos* is X₂" is the constructor applied to X₁, X₂ in Lean, by name ((state := X₁) (inputPos := X₂)), so that
        # the kernel check covers which label goes with which argument. The labels come from Lean's projections; the
        # structure's own label (a constructor is named S.k in Lean) only in a term, since a structure's entry states
        # the type itself (Make).
        t = tag("sf_", c)
        xs = [f"x{k}" for k in range(1, len(fields) + 1)]
        base, hidden = label_constant(c)
        structure = gf_string("*" + names[base.rsplit(".", 1)[0]] + "*")
        # The values are Vals (FieldVal), without the parameters of a Term: one rule, not 13^k.
        parts = [f'"whose" ++ {gf_string("*" + names[f] + "*")} ++ "{"are" if plural_label(names[f]) else "is"}" ++ {x}'
                 for f, x in zip(fields, xs)]
        whose = parts[0] if len(parts) == 1 else " ++ comma ++ ".join(parts[:-1]) + ' ++ "and" ++ ' + parts[-1]
        abstract.append(f"fun {t} : {' -> '.join(['Val'] * len(xs))} -> Made ;")
        english.append(f"lin {t} {' '.join(xs)} = {{s = {structure} ++ {whose} ; w = {whose}}} ;")
        proofs = [f"({h} := by assumption)" if not h.endswith("!") else f"({h[:-1]} := by {TACTIC})" for h in hidden]
        lean = json.dumps(" ".join([base, *proofs]), ensure_ascii=False)
        named = ' ++ '.join(f'"(" ++ {json.dumps(lean_ident(field_name(f)), ensure_ascii=False)} ++ ":=" ++ {x} ++ ")"'
                            for f, x in zip(fields, xs))
        formal.append(f"lin {t} {' '.join(xs)} = par ({lean} ++ {named}) ;")
    for k in sorted(nums):
        t = tag("n_", str(k))
        abstract.append(f"fun {t} : Numeral ;")
        english.append(f'lin {t} = "{k}" ;')
        formal.append(f'lin {t} = "{k}" ;')
    runner.checked_grammar()
    check_combinations("\n".join(abstract), name)
    (work / f"{name}.gf").write_text(f"abstract {name} = {grammar_parents()} ** {{\n" + "\n".join(abstract) + "\n}\n")
    for suffix, rules in (("Eng", english), ("Lean", formal)):
        (work / f"{name}{suffix}.gf").write_text(
            f"concrete {name}{suffix} of {name} = {grammar_parents(suffix)} ** {{\n" + "\n".join(rules) + "\n}\n")
    return Grammar(work, name, (name + "Eng", name + "Lean"), work)


def parse(g, name, body):
    try:
        toks = tokens(body)
    except ValueError as error:
        return [f"The tokenizer rejected the body: {error}"]
    [result] = g.batch([f"p -lang={name}Eng -cat=Doc {json.dumps(toks, ensure_ascii=False)}"], name)
    return result


def complete(parses):
    return [t for t in parses if not t.startswith(("The parser failed", "The tokenizer")) and "?" not in t]


# ---------- pages ----------

def heading(e):
    """Section heading: the project plugin's (ir.toml, `plugin`), or the declaration's name without its namespace."""
    p = plugin()
    if p and hasattr(p, "heading"):
        return p.heading(e)
    return f"`{e.name.rsplit('.', 1)[-1]}`"


def page_path(key):
    return READINGS / f"{key}.md"


def reference(e, base):
    return f"[Lean declaration]({os.path.relpath(e.path, base)}#L{e.line}) · `{e.name}`"


def page(key, entries, bodies, names, missing, base):
    title, source = PAGES[key]["title"], PAGES[key]["source"]
    links = (f"[How it is checked]({os.path.relpath(ROOT / 'README.md', READINGS)}) · [Reading index](README.md) · "
             "[Check log](RUN-LOG.md)")
    intro = (f"# {title}\n\nDeclarations: {source}. "
             "IR statements, generated directly from the full Lean types. "
             "The checker parses each body below as displayed, renders the parse as a Lean proposition "
             f"and asks the kernel to compare it with the declaration's entire type. {links}")
    # Leading sentences that several readings share are stated once, under "Throughout".
    settings = throughout.choose({e.name: b for e, b in zip(entries, bodies)})
    shown = {e.name: b for e, b in zip(entries, bodies)}
    for letter, (text, users) in zip(throughout.letters(settings), settings):
        for name in users:
            shown[name] = throughout.shorten(shown[name], text, letter)
    parts = [intro, *([throughout.section(settings)] if settings else []),
             *(f"## {heading(e)}\n\n{shown[e.name]}\n\n{reference(e, base)}" for e in entries)]
    if missing:
        parts.append("## Declarations without a checked reading\n\n" +
                     "\n".join(f"- `{e.name}`: {why}" for e, why in missing))
    from selector import label_constant
    def forms(c):   # the label's words, its plural and the italic words of its negation (“does not *have* …”)
        words = names[c]
        return {words, label_plural(label_constant(c)[0], words), (label_negation(words) or (None, words))[1] or words}
    used = sorted({(names[c], label_constant(c)[0]) for c in names
                   if any(f"*{w}*" in b for w in forms(c) for b in bodies)})
    from selector import FRAMES, OF_FRAME, frame_arity, frame_sentence
    framed = [(label, FRAMES[c]) for label, c in used if c in FRAMES and FRAMES[c] != OF_FRAME]
    phrased = [label for label, c in used if FRAMES.get(c) == OF_FRAME]
    if framed:
        label, frame = min(framed, key=lambda f: frame_arity(f[1]))
        slots = "XYZWV"[:frame_arity(frame)]
        sentence = frame_sentence(frame, label, slots)
        framed = (f" Some labels read as a short sentence instead: “{sentence}” stands for *{label}*({', '.join(slots)}). "
                  "Frames.tsv lists these sentences, and the glossary states each definition in the same form.")
    if phrased:
        framed = (framed or "") + f" Some functions read as a noun phrase: “the *{phrased[0]}* of X” stands for *{phrased[0]}*(X)."
    if used:
        parts.append("## Labels\n\nEach label in italics stands for one Lean constant. Its words are the project's "
                     "(`Tables/Labels.tsv`) or, where it gives none, made from the constant's name by a fixed rule. A "
                     "property of one argument reads “X is *label*”; other labels, functions of one argument among "
                     f"them, read “*label*(X, Y, …)”, with the arguments in Lean's order.{framed or ''} A proof "
                     "argument that is an assumption of the statement, or that a fixed tactic proves, is not shown: "
                     "Lean supplies it. Any other proof argument is shown.\n\n"
                     "| Label | Lean constant |\n|---|---|\n" +
                     "\n".join(f"| *{label}* | `{c}` |" for label, c in used))
    return "\n\n".join(parts) + "\n"


def saved_sections(path):
    """Return (declaration name, body, link, line, setting) for each reading on the visible page.
    The body is the full text: a leading mark *Setting A.* is replaced by the text of Setting A."""
    text, settings = throughout.split(path.read_text())
    text = text.split("\n## Declarations without a checked reading\n")[0].split("\n## Labels\n")[0]
    parts = re.split(r"^## (.+)$", text, flags=re.MULTILINE)
    out, used = [], set()
    for section in parts[2::2]:
        body, ref = section.strip("\n").rsplit("\n\n", 1)
        m = re.fullmatch(r"\[Lean declaration\]\(([^)#]+)#L(\d+)\) · `([^`]+)`", ref)
        if not m:
            raise ValueError(f"Missing declaration reference: {ref!r}")
        body, letter = throughout.expand(body, settings)
        used.add(letter)
        out.append((m[3], body, m[1], int(m[2]), letter))
    if set(settings) - used:
        raise ValueError(f"Settings used by no reading: {sorted(set(settings) - used)}")
    return out


# ---------- negative controls and variants ----------

# Edits of a saved reading (Tables/Controls.tsv). A negative control changes the meaning: it must still parse, and the
# kernel must reject it, so the check is not satisfied by any English that merely parses. A variant (expected
# "accepted") keeps the meaning in other words, and the kernel must accept it: a test of how the conventions read.
EXPECTED = ("kernel mismatch", "elaboration error", "rejected", "no unique parse", "accepted")


def controls(key):
    """The controls of one page, in table order: [{"declaration", "label", "edits": [(old, new)], "expected",
    "against"}]. `edit` is `replace:old|new`; old must occur once in the text, and \\n in old or new stands for a
    line break. Rows with the same declaration and label are one control, whose edits apply in order. `against`
    (optional) is the declaration the edited text is checked against, by default the edited one."""
    path = BASE / "Tables" / "Controls.tsv"
    if not path.exists():
        return []
    out = {}
    with path.open() as source:
        for r in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE):
            if r["page"] != key:
                continue
            kind, _, edit = r["edit"].partition(":")
            if kind != "replace" or edit.count("|") != 1 or r["expected"] not in EXPECTED:
                raise ValueError(f"Controls.tsv: unsupported control {r}")
            old, new = (x.replace("\\n", "\n") for x in edit.split("|"))
            c = out.setdefault((r["declaration"], r["label"]), {
                "declaration": r["declaration"], "label": r["label"], "edits": [], "expected": r["expected"],
                "against": r.get("against") or r["declaration"]})
            if (c["expected"], c["against"]) != (r["expected"], r.get("against") or r["declaration"]):
                raise ValueError(f"Controls.tsv: the rows of control {r['label']} disagree")
            c["edits"].append((old, new))
    return list(out.values())


def control_prepare(g, gname, body, items):
    """For each control: the control, the edited text, its parses, and P′ if the parse is unique."""
    out = []
    for c in items:
        edited = body
        for old, new in c["edits"]:
            if edited.count(old) != 1:
                raise ValueError(f"Control {c['label'] or '(no label)'} of {c['declaration']}: {old!r} occurs "
                                 f"{edited.count(old)} times in the text; "
                                 "when a new version of the tool words the reading differently, write the new words "
                                 "in the row of Tables/Controls.tsv")
            edited = edited.replace(old, new)
        trees = complete(parse(g, gname, edited))
        term = lean_text(g.render(trees, gname, gname + "Lean")[0]) if len(trees) == 1 else None
        out.append((c, edited, trees, term))
    return out


def control_finish(e, prepared, results, log):
    """The outcome of each control of one declaration from the kernel's results for its P′ (in order), written to
    the log: [(control, outcome, as expected)]."""
    variants = any(c["expected"] == "accepted" for c, *_ in prepared)
    log.append(f"## Negative controls and variants · `{e.name}`, edited\n" if variants else
               f"## Negative controls · `{e.name}` with its meaning changed\n")
    out, results = [], iter(results)
    for c, edited, trees, term in prepared:
        entry = f"### {c['label']}\n\nEdited English (temporary copy):\n\n```text\n{edited}\n```\n\n" \
                f"- GF parses: {len(trees)} complete\n"
        if c["against"] != e.name:
            entry += f"- Checked against `{c['against']}`\n"
        if c["expected"] != "kernel mismatch":
            entry += f"- Expected: {c['expected']}\n"
        if term is not None:
            errors = next(results)
            # A check that Lean did not finish (a time or memory limit) is no outcome: it never counts as the
            # expected rejection.
            got = "stopped" if any(e.endswith(STOPPED) for e in errors) else stage(c["against"], errors)
            negative = c["expected"] != "accepted"
            outcome = {"accepted": "ACCEPTED (control failed)" if negative else "accepted by the kernel",
                       "kernel mismatch": "kernel: statement mismatch",
                       "stopped": "STOPPED before Lean finished (no outcome)",
                       "elaboration error": "elaboration: " + ((errors or [""])[0].splitlines() or [""])[0]}[got]
            expected = got != "stopped" and (c["expected"] == got or (c["expected"] == "rejected" and got != "accepted"))
            entry += f"- Outcome: {outcome}\n\nRecovered proposition P′:\n\n```lean\n{term}\n```\n"
        else:
            outcome, expected = "no unique parse", c["expected"] == "no unique parse"
        log.append(entry)
        out.append((c, outcome, expected))
        print(f"Control {c['label'].split('.')[0]}: {outcome}" + ("" if expected else f" (expected: {c['expected']})"),
              flush=True)
    return out


# ---------- grammar regression ----------

def roundtrip(g, work, name, seed=0, sizes=((("Prop", 4, 400), ("Term", 4, 200), ("Doc", 5, 300), ("Doc", 7, 200)))):
    """Random well-formed trees (not only the readings) must each come back as the only
    parse of their own English."""
    signatures = {}
    source = abstract_source() + re.sub(r"--.*", "", (work / f"{name}.gf").read_text())
    for block in re.findall(r"\bfun\b(.*?)(?=\bfun\b|\bcat\b|\}|$)", source, re.S):
        for decl in block.split(";"):
            if ":" in decl:
                names, ty = decl.split(":")
                *args, result = [p.strip() for p in ty.split("->")]
                for n in filter(None, (n.strip() for n in names.split(","))):
                    signatures.setdefault(result, []).append((n, args))
    for options in signatures.values():   # by name, so that the trees do not depend on where a rule is written
        options.sort()
    height = {}
    for _ in range(len(signatures) + 1):
        for cat, options in signatures.items():
            for _, args in options:
                if all(a in height for a in args):
                    height[cat] = min(height.get(cat, 99), 1 + max((height[a] for a in args), default=0))
    rng = random.Random(seed)

    def tree(cat, depth):
        # Only constructors whose argument categories have trees in this reading's lexicon.
        options = [o for o in signatures[cat] if all(a in height for a in o[1])]
        if depth <= 0:
            options = [o for o in options if 1 + max((height[a] for a in o[1]), default=0) == height[cat]]
        f, args = rng.choice(options)
        return f if not args else "(" + " ".join([f, *(tree(a, depth - 1) for a in args)]) + ")"

    def bare(t):  # GF prints the root application without parentheses
        return t[1:-1] if t.startswith("(") else t

    trees = sorted({(cat, bare(tree(cat, depth))) for cat, depth, n in sizes for _ in range(n)})
    texts = g.batch([f"l -lang={name}Eng {t}" for _, t in trees], name)
    parses = g.batch([f"p -lang={name}Eng -cat={c} {json.dumps(x[0], ensure_ascii=False)}"
                      for (c, _), x in zip(trees, texts)], name)
    failures = [(t, p) for (_, t), p in zip(trees, parses) if p != [t]]
    return len(trees), failures


# ---------- one page ----------

def fallbacks(key):
    """{declaration: modes} for the readings of a page that Lean cannot elaborate in the plain form
    (Tables/Fallbacks.tsv, filled by fallbacks.py). Mode "typed" writes each coercion and pair with its type,
    (↑X : T) and ((A, B) : T); mode "unshared" names no repeated term ("Let K = …"); mode "numerals" writes each
    numeral of another type than ℕ with its type, (1 : T), with "few" only the first of each arithmetic
    expression, (1 : T) / 3, and with "fewer" none in an expression that has a variable as an operand, 2 · x; mode
    "binders" writes the type of every λ's variable;
    mode "implicit" also shows the implicit arguments of other libraries' constants that Lean cannot recover, and
    writes a partial application that leaves one to missing arguments as a λ with typed variables."""
    return {r["declaration"]: set(r["mode"].split()) for r in runner.table("Fallbacks.tsv") if r["page"] == key}


def build(work, key, modes=None):
    use_page(key)
    entries = inventory(key)
    modes = fallbacks(key) if modes is None else modes
    exported = export(work, key, entries)
    chosen, missing = [], []
    avoid = paper_names(exported.values(), key)
    for e in entries:
        try:
            m = modes.get(e.name, set())
            tree, sel = select(exported[e.name], avoid, paper=key, typed_casts="typed" in m,
                               share_terms="unshared" not in m, modes=frozenset(m))
        except Exception as error:  # the selector reports what it cannot read yet
            missing.append((e, f"no reading yet ({type(error).__name__}: {str(error)[:160]})"))
            continue
        chosen.append((e, tree, sel, m))
    names = labels(sorted(set().union(*(sel.consts for _, _, sel, _ in chosen)) if chosen else set()))
    folder = work / key
    folder.mkdir()
    readings = []
    for k, (e, tree, sel, m) in enumerate(chosen):
        gname = f"R{key}x{k}"
        readings.append({"entry": e, "tree": tree, "sel": sel, "gname": gname, "modes": m,
                         "g": compile_grammar(folder, gname, [sel], names)})
    return entries, readings, missing, names, folder


def render(r, lang):
    return r["g"].render([r["tree"]], r["gname"], r["gname"] + lang)[0]


def verify_prepare(key, readings, path):
    """Parse each saved body with its own lexicon, compare trees and render P′; the checks for the kernel."""
    sections = saved_sections(path)
    by_name = {r["entry"].name: r for r in readings}
    if [s[0] for s in sections] != [r["entry"].name for r in readings]:
        raise ValueError(f"{path.name} must contain the selected declarations in source order")
    checks, status = [], {}
    for name, body, link, line, letter in sections:
        r = by_name[name]
        e, g, gname = r["entry"], r["g"], r["gname"]
        if (page_path(key).parent / link).resolve() != e.path.resolve() or line != e.line:
            raise ValueError(f"The link for {name} does not open its declaring line")
        parses = parse(g, gname, body)
        trees = complete(parses)
        unique = len(trees) == 1
        same = unique and trees[0] == r["tree"]
        canonical = unique and display(g.render(trees, gname, gname + "Eng")[0]) == body
        status[name] = {"parses": len(trees), "same": same, "canonical": canonical, "lean": "not run",
                        "why": "" if trees else parses[0][:200], "setting": letter}
        if unique:
            checks.append((name, lean_text(g.render(trees, gname, gname + "Lean")[0]),
                           "noclassical" not in r["modes"]))
    return {"by_name": by_name, "status": status, "checks": checks}


def verify_finish(state, results, log):
    """The kernel's results for the checks of verify_prepare; the status of each reading, written to the log."""
    by_name, status = state["by_name"], state["status"]
    for (name, term, _), errors in zip(state["checks"], results):
        status[name]["lean"] = stage(name, errors)
        status[name]["errors"] = errors
        status[name]["term"] = term
    for name, s in status.items():
        e = by_name[name]["entry"]
        log.append(f"### {heading(e)} · `{name}`\n\n"
                   + (f"- The body begins with Setting {s['setting']}; the check reads the setting's text in "
                      "place of the mark\n" if s["setting"] else "")
                   + f"- GF parses of the saved body: {s['parses']} complete"
                   + (f" ({s['why']})" if s["why"] else "") + "\n"
                   f"- Parsed tree equals the tree selected from the Lean export: {s['same']}\n"
                   f"- Saved body is the canonical rendering of the parsed tree: {s['canonical']}\n"
                   f"- Lean: {s['lean']}" + (": " + " | ".join(x[:300] for x in s.get("errors", []))
                                              if s.get("errors") else "") + "\n" +
                   (f"\nRecovered proposition P′:\n\n```lean\n{s['term']}\n```\n" if "term" in s else ""))
    return status


def why_rejected(s):
    """One line on why a staged reading was not accepted."""
    if s["parses"] != 1 or not s["same"] or not s["canonical"]:
        return f"GF: {s['parses']} complete parses, same tree {s['same']}, canonical {s['canonical']}"
    first = next(iter((s.get("errors") or [""])[0].splitlines()), "")
    return f"Lean: {s['lean']}: {first[:160]}"


def write_index(keys, summary):
    """Readings/README.md: one row per page, from this run's results."""
    rows, total = [], [0, 0]
    for key, line in zip(keys, summary):
        m = re.match(rf"{key}: (\d+)/(\d+)", line)
        rows.append(f"| [{key}]({key}.md) | {PAGES[key]['title']} | {m[1]} / {m[2]} |")
        total = [total[0] + int(m[1]), total[1] + int(m[2])]
    READINGS.mkdir(exist_ok=True)
    (READINGS / "README.md").write_text(
        f"# {PAGES_CONFIG['title']}\n\n"
        f"{PAGES_CONFIG['intro']} "
        "(Tables/Pages.tsv, Tables/Inventory.tsv). Every reading listed here was parsed back from the saved page "
        "and accepted by the Lean kernel as definitionally equal to its declaration's entire type, or equivalent to it "
        "by a kernel-checked `push_cast` or `norm_cast` proof that only moves type conversions. "
        f"[How it is checked]({os.path.relpath(ROOT / 'README.md', READINGS)}) · [Rule cards](../RULE-CARDS.md) · "
        "[Check log](RUN-LOG.md)\n\n"
        "| Page | Title | Checked readings |\n|---|---|---:|\n" + "\n".join(rows) +
        f"\n| **Total** | | **{total[0]} / {total[1]}** |\n")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--write", action="store_true", help="regenerate the selected pages, verify them, then publish")
    cli.add_argument("--pages", nargs="+", choices=KEYS, default=[FIRST], help="pages to process (default: the first page)")
    cli.add_argument("--all", action="store_true", help="process every page and write the log")
    cli.add_argument("--page", type=Path, help="verify another copy of the first page (for trying edits)")
    cli.add_argument("--fresh", action="store_true", help="reuse no result of earlier runs (before publishing)")
    args = cli.parse_args()
    runner.FRESH |= args.fresh
    keys = list(KEYS) if args.all else args.pages
    if args.all and not args.write:
        # A page that has not been written yet (`--write`) is left out of the log and the index; `--write --all`
        # writes it, as on a project's first run.
        for key in [k for k in keys if not page_path(k).exists()]:
            print(f"{key}: not written yet; left out of the log", flush=True)
        keys = [k for k in keys if page_path(k).exists()]
    if args.page and (args.write or keys != [FIRST]):
        cli.error("--page verifies an edited copy of the first page only")
    summary, ok, stale = [], True, []
    log = ["# Check log\n\nWritten by `reader.py` from the saved pages; do not edit.\n"]
    usage, sources, selectors = {}, {}, {}
    with tempfile.TemporaryDirectory(prefix="ir-reader-") as temp:
        work = Path(temp)
        build_reader()
        export_pages(work, keys)
        pages = []
        for key in keys:
            problems = plugin().check(key) if plugin() and hasattr(plugin(), "check") else []
            if problems:
                raise SystemExit(f"{key}: the project's plugin reports problems:\n  " + "\n  ".join(problems))
            entries, readings, missing, names, folder = build(work, key)
            target = page_path(key)
            path = args.page.resolve() if args.page else target
            if args.write:
                bodies = [display(render(r, "Eng")) for r in readings]
                path = folder / target.name
                path.write_text(page(key, [r["entry"] for r in readings], bodies, names, missing, target.parent))
            if not args.write:
                # The page lists the readings Lean rejected when it was written; verify the rest.
                listed = set(re.findall(r"^- `([^`]+)`: no checked reading yet", path.read_text(), re.M))
                missing += [(r["entry"], "listed on the page without a checked reading")
                            for r in readings if r["entry"].name in listed]
                readings = [r for r in readings if r["entry"].name not in listed]
                if args.all and [s[0] for s in saved_sections(path)] != [r["entry"].name for r in readings]:
                    # The grammar or the selector changed since the page was written.
                    print(f"{key}: the saved page does not list what the selector reads now; rewrite it with "
                          f"--write --pages {key}; left out of the log", flush=True)
                    stale.append(key)
                    continue
            pages.append({"key": key, "entries": entries, "readings": readings, "missing": missing,
                          "names": names, "folder": folder, "target": target, "path": path})
        if args.write:
            # A reading Lean rejects is listed as not yet readable, with the reason, and the page is
            # published with the rest. The same rule holds for every page. One Lean run checks all pages.
            states = [verify_prepare(q["key"], q["readings"], q["path"]) for q in pages]
            for q, state, results in zip(pages, states, kernel_groups(work, "Trial.lean", [t["checks"] for t in states])):
                trial = verify_finish(state, results, [])
                rejected = {n for n, t in trial.items() if t["lean"] != "accepted"}
                if rejected:
                    q["missing"] += [(r["entry"], f"no checked reading yet ({why_rejected(trial[r['entry'].name])})")
                                     for r in q["readings"] if r["entry"].name in rejected]
                    q["missing"].sort(key=lambda m: q["entries"].index(m[0]))
                    q["readings"] = [r for r in q["readings"] if r["entry"].name not in rejected]
                    bodies = [display(render(r, "Eng")) for r in q["readings"]]
                    q["path"].write_text(page(q["key"], [r["entry"] for r in q["readings"]], bodies, q["names"],
                                              q["missing"], q["target"].parent))
        # The readings and the negative controls of all pages, checked in one Lean run.
        states = [verify_prepare(q["key"], q["readings"], q["path"]) for q in pages]
        for q in pages:
            items = controls(q["key"]) if not args.page else []
            q["controls"] = []
            bodies_c = dict((t[0], t[1]) for t in saved_sections(q["path"])) if items else {}
            for decl in dict.fromkeys(c["declaration"] for c in items):   # in table order
                found = [r for r in q["readings"] if r["entry"].name == decl]
                if not found:
                    why = next((str(m[1]) for m in q["missing"] if m[0].name == decl), "not on the page")
                    raise ValueError(f"Tables/Controls.tsv: {decl} has a negative control on page {q['key']}, but no "
                                     f"reading ({why})")
                [rc] = found
                q["controls"].append((rc["entry"], control_prepare(rc["g"], rc["gname"], bodies_c[decl],
                                                                   [c for c in items if c["declaration"] == decl])))
        control_checks = [[(c["against"], term, True) for _, prepared in q["controls"] for c, _, _, term in prepared
                           if term is not None] for q in pages]
        results = kernel_groups(work, "Checked.lean", [t["checks"] for t in states] + control_checks)
        for q, state, checked, control_results in zip(pages, states, results, results[len(pages):]):
            key, readings, entries, missing, folder = q["key"], q["readings"], q["entries"], q["missing"], q["folder"]
            path, target = q["path"], q["target"]
            log.append(f"## {key}\n\nSHA-256 of the checked page: `{hashlib.sha256(path.read_bytes()).hexdigest()}`\n"
                       f"SHA-256 of the Lean files that declare its statements: `{declaration_files(entries)}`\n")
            status = verify_finish(state, checked, log)
            good = [n for n, s in status.items() if s["parses"] == 1 and s["same"] and s["canonical"]
                    and s["lean"] == "accepted"]
            for n, s in status.items():
                if n not in good:
                    print(f"{key} {n}: parses {s['parses']}, same {s['same']}, canonical {s['canonical']}, "
                          f"Lean {s['lean']} {(s.get('errors') or [''])[0][:300]}", flush=True)
            for r in readings:
                if r["entry"].name in good:   # the rule cards count only checked readings
                    usage[(key, heading(r["entry"]), r["entry"].name)] = r["tree"]
                    sources[(key, heading(r["entry"]), r["entry"].name)] = (r["g"], r["gname"], folder)
                    selectors[(key, heading(r["entry"]), r["entry"].name)] = r["sel"]
            line = f"{key}: {len(good)}/{len(entries)} readings checked"
            if missing:
                line += f"; {len(missing)} without a reading"
            recovered = total = 0
            sample = ((("Prop", 4, 400), ("Term", 4, 200), ("Doc", 5, 300), ("Doc", 7, 200)) if key == FIRST else
                      (("Prop", 3, 40), ("Term", 3, 20), ("Doc", 4, 40)))
            for r in readings:
                count, failures = roundtrip(r["g"], folder, r["gname"], sizes=sample)
                total += count
                recovered += count - len(failures)
                for tree, parses in failures[:3]:  # say which tree came back wrong, and as what
                    print(f"{key} {r['entry'].name}: random tree {tree} parsed as {parses}", flush=True)
            # The page is written only when all its checks pass: its readings, its random trees and its controls
            # (v0.1 wrote it when its readings passed).
            page_ok = recovered == total
            if q["controls"]:
                results_c, outcomes = iter(control_results), []
                for e_c, prepared in q["controls"]:
                    n = sum(term is not None for *_, term in prepared)
                    outcomes += control_finish(e_c, prepared, [next(results_c) for _ in range(n)], log)
                negative = [x for c, _, x in outcomes if c["expected"] != "accepted"]
                variant = [x for c, _, x in outcomes if c["expected"] == "accepted"]
                page_ok &= all(negative) and all(variant)
                if negative:
                    how = ("rejected by the kernel" if all(c["expected"] == "kernel mismatch" for c, *_ in outcomes
                                                           if c["expected"] != "accepted") else "rejected as expected")
                    line += f"; {sum(negative)}/{len(negative)} negative controls {how}"
                if variant:
                    line += f"; {sum(variant)}/{len(variant)} variants accepted by the kernel"
            line += f"; {recovered}/{total} random trees recovered"
            log.append(f"Grammar regression for {key}: {recovered}/{total} random trees of the readings' "
                       "grammars (fixed seed) came back as the unique parse of their own English.\n")
            print(line, flush=True)
            summary.append(line)
            ok &= page_ok and len(good) == len(status)
            if args.write and page_ok and len(good) == len(status):
                target.parent.mkdir(exist_ok=True)
                target.write_text(path.read_text())
            elif args.write:
                print(f"{key}: not published, because " + ("some readings failed" if len(good) != len(status) else
                                                           "random trees or controls failed"), flush=True)
        if args.page:
            raise SystemExit(0 if ok else "Verification of the edited page failed.")
        log.insert(1, "\n".join(f"- {s}" for s in summary) + "\n")
        log.insert(2, f"Lean environment (Lean's version, the packages and every compiled file): `{environment()}`\n")
        if args.all:
            # The whole corpus: index, log and rule cards for all readings. A partial run writes no log.
            write_index([k for k in keys if k not in stale], summary)
            (READINGS / "RUN-LOG.md").write_text("\n".join(log))
            cards.save_usage("readings", usage, sources, "reading", selectors)
            total, used = cards.write_cards(work)
            print(f"Rule cards: {used} of {total} rules used by the checked texts; see RULE-CARDS.md", flush=True)
    print("Results: " + "; ".join(f"{kind} {n['run']} run now, {n['reused']} from earlier runs"
                                for kind, n in Cache.used.items()), flush=True)
    if not ok:
        raise SystemExit("Verification failed; see the messages above.")


if __name__ == "__main__":
    main()
