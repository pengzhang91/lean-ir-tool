"""Write and verify the glossary: an IR reading of the definition behind each label.

For each page, the constants named in its readings (the page's label table) that the project
defines (its own modules, `[lean] own_modules` in ir.toml; `#ir_module` says where each constant is) are
looked up in Lean. For a plain definition `c`, `#ir_glossary c` (Glossary.lean) adds the
theorem `IRGlossary.c : ∀ x…, c x… ↔ body` (or `= body`), proved by `Iff.rfl` or `rfl`,
so the kernel confirms that `body` is the definition of `c` unfolded once. That theorem is then
read like any declaration: the saved body must have one parse, equal to the tree selected
from the theorem's export, and the kernel compares the parse's Lean rendering with the
theorem's type. A label keeps the wording it has on the reading page; labels that occur only
inside definitions get labels by the same rule, avoiding the page's labels.

`--write` regenerates the glossary pages (Readings/Glossary/<page>.md) before verifying them.
By default every reading page is processed, and the run writes the check log
Readings/Glossary/RUN-LOG.md and the rule cards; `--pages B1` checks only those and writes no log.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cards
import reader
import throughout
from reader import (KEYS, READINGS, EXPORTER, VOCABULARY, PRELUDE, TYPED_OPTION, CHECK_PRELUDE, CLASSICAL, compile_grammar, complete,
                   display, inventory, lean_file, lean_text, messages, page_path, parse, roundtrip, stage)
from runner import BASE, OWN, OWN_MODULES, VOCABULARIES, PAGES, PAGES_CONFIG, GLOSSARY_CONFIG, VERSION, Cache, LeanRunaway, build_reader, module_file
from selector import LABEL_WORDS, MODES, label_words, paper_names, select, use_page

GLOSSARY = READINGS / "Glossary"
MODULE = "IRTool.Glossary"
# The fallback modes of the definitions that Lean accepts only in one (see fallbacks.py); filled by --write.
FALLBACKS = BASE / "Tables" / "GlossaryFallbacks.tsv"


def glossary_modes(key):
    """{constant: modes} of a page's definitions in GlossaryFallbacks.tsv. Mode "-" marks a definition that no mode
    made Lean accept, with the tool's version (column "tool"): that version does not search again (delete the row to
    search again); a mark of another version, or of none, is dropped, so that an improved tool searches again."""
    if not FALLBACKS.exists():
        return {}
    rows = [(r.split("\t") + [""])[:4] for r in FALLBACKS.read_text().splitlines()[1:] if r.strip()]
    return {c: set(m.split()) for k, c, m, tool in rows if k == key and (m != "-" or tool == VERSION)}


def save_glossary_modes(key, modes, failed=()):
    rows = FALLBACKS.read_text().splitlines()[1:] if FALLBACKS.exists() else []
    rows = [r for r in rows if r.split("\t")[0] != key]
    rows += [f"{key}\t{c}\t{' '.join(sorted(m))}" for c, m in sorted(modes.items()) if m and c not in failed]
    rows += [f"{key}\t{c}\t-\t{VERSION}" for c in sorted(failed)]
    FALLBACKS.write_text("page\tconstant\tmode\ttool\n" + "".join(r + "\n" for r in rows))


def choose(tree, avoid, c, kind, m, page):
    """The tree and selection of a definition statement in the modes m, on page `page` (its display names of
    Tables/Renaming.tsv, as for the page's statements). A projection onto a proof field is read like a theorem: its
    type is the field's statement."""
    return select(tree, avoid, defines=None if kind in ("theorem", "structure") else (c, kind), paper=page,
                  typed_casts="typed" in m,
                  share_terms="unshared" not in m, modes=frozenset(m) | ({"typedlet"} if kind == "structure" else set()))
# Only the project's own definitions get a glossary entry; Mathlib's have their own documentation.
SAMPLE = (("Prop", 3, 20), ("Term", 3, 10), ("Doc", 4, 20))


def inductive_body(c, ctors, names):
    """The entry of an inductive type of data with several constructors, whose constructors have entries of their own
    (read from Lean's list of the constructors, not checked by the kernel)."""
    listed = [f"*{names[k]}*" for k in ctors]
    words = ", ".join(listed[:-1]) + " and " + listed[-1]
    return (f"*{names[c]}* is an inductive type: its elements are exactly what its constructors {words} make, each "
            "with an entry of its own; different constructors, or one constructor with different arguments, make "
            "different elements.")


def pointer_body(k, c, part, names):
    """The entry of a constructor or a data field of a structure whose own entry states them all (kind "structure",
    Glossary.lean): a pointer to that entry, not read."""
    if part.startswith("constructor:"):
        return (f"*{names[k]}* is the constructor of *{names[c]}*: the entry of *{names[c]}* states what it takes and "
                "what it makes.")
    return f"*{names[k]}* is a field of *{names[c]}*: the entry of *{names[c]}* states its value on each element."


def tree_consts(n):
    """The constants of an export tree."""
    if not isinstance(n, list):
        return set()
    out = {n[1]} if len(n) > 1 and n[0] == "const" and isinstance(n[1], str) else set()
    for x in n:
        out |= tree_consts(x)
    return out


def ident(c):
    """A constant's name as Lean source: a component that is not a plain identifier is written «…»."""
    return ".".join(p if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*", p) else f"«{p}»" for p in c.split("."))


def page_labels(key):
    """{constant: label} from the label table of the page's saved readings."""
    text = page_path(key).read_text()
    return {c: l for l, c in re.findall(r"^\| \*([^*]+)\* \| `([^`]+)` \|$", text, re.M)}


def more_labels(fixed, extra):
    """Labels for constants that occur only inside definitions: the same rule as for readings
    (reader.plain_labels), with the page's labels fixed. Namespace components are added until no label
    repeats one of the page's or another's; names that still clash, such as New.Data.ChosenPlace beside
    the page's New.Data.chosenPlace, keep their case instead."""
    depth = {c: 1 for c in extra}
    exact, primed = set(), set()

    def make(c):
        if c in LABEL_WORDS:
            return LABEL_WORDS[c]
        label = " ".join(label_words(p, keep_case=c in exact) for p in c.split(".")[-depth[c]:])
        # Last resort: names that differ only in their primes (MonoidHom.mk, MonoidHom.mk') keep the primes.
        return label + "'" * (len(c) - len(c.rstrip("'"))) if c in primed else label
    taken = set(fixed.values())
    while True:
        seen = {}
        for c in extra:
            seen.setdefault(make(c), []).append(c)
        clashes = [cs for label, cs in seen.items() if len(cs) > 1 or label in taken]
        if not clashes:
            return {**fixed, **{c: make(c) for c in extra}}
        for cs in clashes:
            if all(depth[c] >= len(c.split(".")) for c in cs):
                if all(c in primed for c in cs):
                    raise ValueError(f"No distinct labels for {cs}")
                (primed if all(c in exact for c in cs) else exact).update(cs)
                for c in cs:
                    depth[c] = 1
                continue
            for c in cs:
                if depth[c] < len(c.split(".")):
                    depth[c] += 1


def export(work, key, consts, modules):
    """Locate each constant, add its definition statement and export it. Returns {c: module} for every
    constant, {c: (kind, module, line, tree)} for the definitions, and {c: why} for the constants that have
    no definition statement."""
    lines = []
    for c in consts:
        lines += [f"#ir_module {ident(c)}", f"#ir_glossary {ident(c)}", f"#ir_glossary_export {ident(c)}"]
    imports = [EXPORTER, MODULE, *modules]
    # The whole file's result is kept for later runs: it depends only on the environment and on the file.
    prelude = PRELUDE + TYPED_OPTION
    cache = Cache("glossary-exports", *imports, *prelude)
    kept = cache.get(chr(0).join(lines))
    if kept is not None:
        return kept
    msgs = messages(lean_file(work, f"Glossary{key}.lean", prelude + lines, imports))
    first = len(imports) + len(prelude) + 1
    found, why, where = {}, {}, {}
    k = 0
    for m in msgs:
        # A message without a position in the commands (Lean reports some limits at the file's start) belongs to
        # the command that came last.
        if m["pos"]["line"] >= first:
            k = (m["pos"]["line"] - first) // 3
        c = consts[k]
        if m["severity"] == "error":
            why.setdefault(c, m["data"].splitlines()[0][:160])
        elif m["severity"] == "information":
            data = json.loads(m["data"])
            if data[0] == "module":
                where[c] = data[2]
            elif data[0] == "definition":
                found.setdefault(c, {}).update(kind=data[2], module=data[3], line=data[4], target=data[5],
                                               ctors=data[6] if len(data) > 6 else [],
                                               part=data[7] if len(data) > 7 else "",
                                               rules=data[8] if len(data) > 8 else [])
            else:
                found.setdefault(c, {})["tree"] = data[1]
    good = {c: v for c, v in found.items() if c not in why and "tree" in v and "kind" in v}
    out = where, good, {c: why.get(c, "not exported") for c in consts if c not in good}
    cache.put(chr(0).join(lines), out)
    cache.save()
    return out


def source_path(module):
    return module_file(module)


def heading(label):
    return f"*{label}*"


# A constructor or a field shown under its type begins with "*As in* *T*." in place of the leading sentences (Let …,
# Assume …, Suppose …) that it shares with the type's entry; the checker puts them back before parsing.
OWNER_MARK = re.compile(r"\*As in\* \*([^*]+)\*\.")


def owner_prefix(body):
    """The leading sentences of a type's entry that its constructors and fields may share: all its opening Let,
    Assume and Suppose sentences, at least two of them; None if there are fewer."""
    found = throughout.cuts(body)
    return found[-1][0] if found and found[-1][1] >= 2 else None


def shorten_part(body, owner_body, owner_label):
    """A part's body as shown: the owner's leading sentences replaced by the mark, if it begins with exactly them."""
    prefix = owner_prefix(owner_body)
    if prefix and body.startswith(prefix) and body[len(prefix):].startswith((" ", "\n\n")):
        return f"*As in* {heading(owner_label)}." + body[len(prefix):]
    return body


def expand_part(body, owner_body, owner_label):
    """The full text of a shown part body (the inverse of shorten_part)."""
    m = OWNER_MARK.match(body)
    if OWNER_MARK.search(body, m.end() if m else 0):
        raise ValueError("The mark *As in* may only open a constructor's or a field's entry")
    if not m:
        return body
    prefix = owner_prefix(owner_body) if owner_body is not None else None
    rest = body[m.end():]
    if m[1] != owner_label or prefix is None or not rest.startswith((" ", "\n\n")) or rest.startswith(("  ", "\n\n\n")):
        raise ValueError(f"Malformed mark *As in* *{m[1]}*")
    return prefix + rest


def page_data_names(entries):
    """For each type of data on a page (an entry with constructors), its constructors' names (useful_names)."""
    return [[k.rsplit(".", 1)[-1] for k in e["ctors"]] for e in entries if e.get("ctors")]


def rule_names(e, data_names):
    """The names shown before the items of the entry e (write_page): its constructors', when e is an inductive
    property whose names tell the reader something (throughout.useful_names); else []. verify checks the saved names
    against these: it takes out only these names, in their places."""
    rules = [k.rsplit(".", 1)[-1] for k in e.get("rules") or []]
    return rules if rules and not e.get("ctors") and throughout.useful_names(rules, data_names) else []


def write_page(key, entries, names, missing):
    parts = [f"# Glossary · {PAGES[key]['title']}\n\n"
             f"Definitions of the labels in [the {key} readings](../{page_path(key).name}), "
             "read from Lean. Each body is checked like a reading against what Lean says the constant `c` is: "
             "for a definition, `IRGlossary.c`, a theorem that states the definition unfolded once and is proved by "
             "`Iff.rfl` or `rfl`, compared with `c` opaque (the kernel does not unfold `c` itself, so a body that "
             "restates `c` does not pass); for a structure of propositions, the theorem that it holds exactly when its "
             "fields do; for a structure of data (or a class), `IRGlossary.S : ∀ ps fs, IsElement (S ps) (mk ps fs)`, "
             "proved by `IsElement.intro`, its constructor applied to its fields by name, which the entries of its "
             "constructor and data fields point to; for another structure without data fields or another inductive "
             "type with one constructor, the type of its constructor (what makes an element); "
             "for a field that is a proof, the field's statement; for another field, `IRGlossary.c`, its value on the "
             "constructor, proved by `rfl`; for a constructor `k` of a type `T`, `IRGlossary.k : ∀ xs, IsElement T (k xs)`, "
             "what it takes and what it makes. An inductive type with several constructors: the theorem `IRGlossary.T`, "
             "its constructors' statements (that they are the only ways to make an element is what an inductive type is, "
             "as the conventions say); a mutual or nested one is described by its constructors, from Lean's list of them. "
             "[Glossary log](RUN-LOG.md)"]
    listed = {e["const"] for e in entries}
    bodies = {e["const"]: e["body"] for e in entries}
    data_names = page_data_names(entries)
    shown = {}
    for e in entries:
        # A constructor or a field of a type on this page is shown under that type (web.py), and begins with
        # "*As in* *T*." where it shares the type's leading sentences.
        role, _, owner = e.get("part", "").partition(":")
        # The mark is off: `as_in` is not among the settings that runner.py accepts, since in an LLM review entries
        # that begin with it read worse alone than with the type's sentences repeated (-0.42 on 42 items).
        body = (shorten_part(e["body"], bodies[owner], names[owner]) if owner in listed and GLOSSARY_CONFIG.get("as_in")
                else e["body"])
        # The entry of an inductive property with several constructors: each item begins with its constructor's name
        # (such as insert, delete and substitute, the rules of a single edit), where the names tell the reader
        # something (throughout.useful_names). A type of data gets none: its items already name its
        # constructors by their labels.
        rules = rule_names(e, data_names)
        if rules:
            body = throughout.name_rules(body, rules)
        shown[e["const"]] = body
    # Leading sentences that several definitions share are stated once, under “Throughout”, lettered after the
    # settings of the page's statements.
    page = page_path(key)
    start = len(throughout.split(page.read_text())[1]) if page.exists() else 0
    settings = throughout.choose(shown, throughout.MIN_GAIN_DEFINITIONS)
    if start + len(settings) > 26:
        settings = settings[:max(0, 26 - start)]
    for letter, (text, users) in zip(throughout.letters(settings, start), settings):
        for c in users:
            shown[c] = throughout.shorten(shown[c], text, letter)
    if settings:
        parts.append(throughout.section(settings, start, throughout.GLOSSARY_INTRO))
    for e in entries:
        link = os.path.relpath(source_path(e["module"]), GLOSSARY)
        role, _, owner = e.get("part", "").partition(":")
        of = f" · {role} of `{owner}`" if owner in listed else ""
        parts.append(f"## {heading(names[e['const']])}\n\n{shown[e['const']]}\n\n"
                     f"[Lean definition]({link}#L{e['line']}) · `{e['const']}`{of}")
    if missing:
        parts.append("## Labels without a checked definition\n\n" +
                     "\n".join(f"- *{names[c]}* `{c}`: {why}" for c, why in sorted(missing.items(),
                                                                         key=lambda x: names[x[0]])))
    from selector import label_constant, label_negation, label_plural

    def forms(c):   # the label's words, its plural and the italic words of its negation (“does not *have* …”)
        words = names[c]
        return {words, label_plural(label_constant(c)[0], words), (label_negation(words) or (None, words))[1] or words}
    used = sorted({c for c in names if any(f"*{w}*" in e["body"] for w in forms(c) for e in entries)},
                  key=lambda c: names[c])
    if used:
        parts.append("## Labels\n\n| Label | Lean constant |\n|---|---|\n" +
                     "\n".join(f"| *{names[c]}* | `{c}` |" for c in used))
    return "\n\n".join(parts) + "\n"


def unnamed(body, names):
    """body without the constructors' names before its items, when they are exactly `names` (rule_names) in Lean's
    order, one per item, where name_rules puts them; else body as it is, names and all, which then fails the checks
    of verify like any other text that is not the reading's own (a name moved, swapped, added or made up)."""
    stripped = throughout.unname_rules(body)
    return stripped if names and stripped != body and throughout.name_rules(stripped, names) == body else body


def saved(path, expected={}):
    """[(constant, body)] from a saved glossary page, with the marks *Setting A.* replaced by the settings' text, the
    names of constructors before the items of their type's entry taken out (only the names `expected[constant]`, where
    write_page puts them: `unnamed`), and the marks *As in* *T* replaced by T's leading sentences."""
    text, settings = throughout.split(path.read_text())
    text = text.split("\n## Labels without a checked definition\n")[0].split("\n## Labels\n")[0]
    found, used = [], set()
    for head, section in zip(*[iter(re.split(r"^## (.+)$", text, flags=re.M)[1:])] * 2):
        body, ref = section.strip("\n").rsplit("\n\n", 1)
        m = re.fullmatch(r"\[Lean definition\]\([^)]+\) · `([^`]+)`(?: · (?:constructor|field) of `([^`]+)`)?", ref)
        if not m:
            raise ValueError(f"Missing definition reference: {ref!r}")
        body, letter = throughout.expand(body, settings)
        used.add(letter)
        found.append((m[1], unnamed(body, expected.get(m[1], [])), m[2], head.strip().strip("*")))
    if set(settings) - used:
        raise ValueError(f"{path.name}: a setting that no definition uses")
    entries = {c: (body, label) for c, body, _, label in found}
    out = []
    for c, body, owner, _ in found:
        if owner in entries and OWNER_MARK.match(entries[owner][0]):
            raise ValueError(f"The entry of {owner} has constructors or fields and may not begin with *As in*")
        if owner not in entries and OWNER_MARK.match(body):
            raise ValueError(f"{c}: the mark *As in* needs the entry of {owner} on the page")
        out.append((c, expand_part(body, *entries[owner]) if owner in entries else body))
    return out


def verify(work, key, path, readings, modules, targets, described={}, found={}):
    """Parse each saved body, compare trees, render P′ and ask the kernel. Returns {c: status}. The entry of an
    inductive type (`described`) is the tool's sentence about its constructors, and must be exactly that. `found`:
    each constant's export (its constructors), for the names before the items (rule_names)."""
    shown = [found[c] for c in [*readings, *described] if c in found]
    data_names = page_data_names(shown)
    sections = saved(path, {c: rule_names(found[c], data_names) for c in [*readings, *described] if c in found})
    for c, body in sections:
        if c in described and body != described[c]:
            raise ValueError(f"{path.name}: the entry of {c} must be the sentence about its constructors")
    sections = [(c, body) for c, body in sections if c not in described]
    if [c for c, _ in sections] != list(readings):
        raise ValueError(f"{path.name} must contain the readable definitions in order")
    status, checks = {}, []
    for c, body in sections:
        r = readings[c]
        trees = complete(parse(r["g"], r["gname"], body))
        unique = len(trees) == 1
        same = unique and trees[0] == r["tree"]
        canonical = unique and display(r["g"].render(trees, r["gname"], r["gname"] + "Eng")[0]) == body
        status[c] = {"parses": len(trees), "same": same, "canonical": canonical, "lean": "not run"}
        if unique:
            checks.append((c, lean_text(r["g"].render(trees, r["gname"], r["gname"] + "Lean")[0])))
    if checks:
        plain = frozenset(k for k, (c, _) in enumerate(checks) if "noclassical" in readings[c].get("modes", ()))
        results = [reader.judged(e) for e in check_bodies(work, f"GlossaryChecked{key}", checks, modules, plain, targets)]
        for (c, term), errs in zip(checks, results):
            status[c].update(lean=stage(targets[c], errs), errors=errs, term=term)
    return status


STATEMENT_DONE = "IR: statement done"   # printed after each definition statement of a check file


CHUNK = 60   # checks per Lean file: a file with hundreds of definition statements fills Lean's memory by itself


def check_bodies(work, stem, checks, modules, plain=frozenset(), targets=None):
    """check_bodies_once on chunks of at most CHUNK checks, each in its own Lean run."""
    if len(checks) <= CHUNK:
        return check_bodies_once(work, stem, checks, modules, plain, targets)
    out = []
    for start in range(0, len(checks), CHUNK):
        part = checks[start:start + CHUNK]
        out += check_bodies_once(work, f"{stem}c{start // CHUNK}", part, modules,
                                 frozenset(k - start for k in plain if start <= k < start + CHUNK), targets)
    return out


def check_command(k, c, p, plain, targets):
    """The check of a reading P′ of c against its target. A target that the glossary generates (IRGlossary.c) is compared
    with c opaque (#check_definition: Lean abstracts c when it is a definition), so that the kernel cannot unfold c on
    either side: "*double*(n) = *double*(n)" or "left = left" would otherwise match `double n = n + n` or
    `left (mk l r) = l`."""
    command = f"#check_definition {ident(c)} " if targets[c] != c else "#check_statement "
    return f"{'' if k in plain else CLASSICAL}{command}{ident(targets[c])} against ({p})"


def check_bodies_once(work, stem, checks, modules, plain=frozenset(), targets=None):
    """check_bodies_run, or its result from an earlier run of the same file. A check's result depends on the
    environment, the imports, the lines before the checks (the definition statements of all the file's
    constants) and its own text; the file is reused only when every check is known, and a run in which Lean's
    memory ran away is not kept (its later checks ran in other files)."""
    imports = ["IRTool.Check", VOCABULARY, *VOCABULARIES, MODULE, *modules]
    consts = list(dict.fromkeys(c for c, _ in checks))
    cache = Cache("glossary-checks", *imports, *CHECK_PRELUDE, *(f"#ir_glossary {ident(c)}" for c in consts))
    commands = [check_command(k, c, p, plain, targets) for k, (c, p) in enumerate(checks)]
    known = [cache.get(cmd) for cmd in commands]
    if all(k is not None for k in known):
        return known
    found = check_bodies_run(work, stem, checks, modules, plain, targets)
    if not any("stopped while" in e for errors in found for e in errors):
        for cmd, errors in zip(commands, found):
            cache.put(cmd, errors)
        cache.save()
    return found


def check_bodies_run(work, stem, checks, modules, plain=frozenset(), targets=None):
    """The errors of each (constant, P′): its definition statement, then #check_statement (with Classical, unless the
    check's index is in `plain`, mode "noclassical"). A constant may come with several P′ (one per fallback mode);
    its definition statement is added once. A marker after each statement and each check tells, when Lean's memory
    guard stops a run, where it was. Lean's memory grows with every statement and check of a file, so, as in
    reader.kernel_lean, only a definition whose statement, or a check that, makes Lean run away in a run of its own is
    rejected with that reason (a rejected check takes the later checks of its definition, its other modes, with it);
    otherwise the checks are split where Lean stopped and run again in fresh runs."""
    imports = ["IRTool.Check", VOCABULARY, *VOCABULARIES, MODULE, *modules]
    consts = list(dict.fromkeys(c for c, _ in checks))
    lines = []
    for c in consts:
        lines += [f"#ir_glossary {ident(c)}", f'#print "{STATEMENT_DONE}"']
    for k, (c, p) in enumerate(checks):
        lines += [check_command(k, c, p, plain, targets), f'#print "{reader.DONE}"']
    base = len(imports) + len(CHECK_PRELUDE) + 1
    top = 2 * len(consts)   # the lines of the definition statements

    head = [[] for _ in consts]
    errors = [[] for _ in checks]

    def collect(msgs, upto):
        for m in msgs:
            if reader.kept(m):
                line = m["pos"]["line"] - base
                if line < top:
                    head[max(0, line) // 2].append(m["data"])
                elif (line - top) // 2 < upto:
                    errors[(line - top) // 2].append(m["data"])
    try:
        result = lean_file(work, f"{stem}.lean", CHECK_PRELUDE + lines, imports)
    except LeanRunaway as stop:
        out, k = reader.finished(stop.output)
        made = sum(1 for m in out if m.get("data", "").strip() == STATEMENT_DONE)

        def again(tag, part):
            """The checks `part` (indices into checks) in fresh runs."""
            return check_bodies(work, f"{stem}{tag}", [checks[j] for j in part], modules,
                                frozenset(i for i, j in enumerate(part) if j in plain), targets) if part else []
        if made < len(consts) and len(consts) > 1:
            # The statements before it count too: the definitions before the one Lean was on (or that one alone, when
            # it was the first) and the others are checked in two runs.
            cut = max(made, 1)
            print(f"{stem}: Lean was stopped (memory or time) at the definition statement of {consts[made]}; checking the "
                  "definitions again in two runs", flush=True)
            first = [j for j, (c, _) in enumerate(checks) if c in consts[:cut]]
            second = [j for j, (c, _) in enumerate(checks) if c not in consts[:cut]]
            found = dict(zip(first, again(f"a{cut}", first))) | dict(zip(second, again(f"b{cut}", second)))
            return [found[j] for j in range(len(checks))]
        if made < len(consts):
            # The statement of the run's only definition made Lean run away: its checks are rejected.
            print(f"{stem}: Lean was stopped (memory or time) at the definition statement of {consts[0]}", flush=True)
            return [[f"{stop}: stopped while stating this definition"] for _ in checks]
        collect(out, k)
        done = [head[consts.index(c)] + errors[j] for j, (c, _) in enumerate(checks[:k])]
        if k:
            print(f"{stem}: Lean was stopped (memory or time) at check {k + 1} of {len(checks)}; checking it and the rest again",
                  flush=True)
            return done + again(f"r{k + 1}", list(range(k, len(checks))))
        bad = checks[0][0]
        if len(consts) > 1:
            # The first check, after the statements of all the run's definitions: it runs again with its own only.
            print(f"{stem}: Lean was stopped (memory or time) at check 1 of {len(checks)} ({bad}); checking it alone", flush=True)
            first = again("a1", [0])[0]
            if not any("stopped while" in e for e in first):
                return [first] + again("r1", list(range(1, len(checks))))
        else:
            print(f"{stem}: Lean was stopped (memory or time) at check 1 of {len(checks)} ({bad})", flush=True)
            first = [f"{stop}: stopped while checking this definition"]
        # The check made Lean run away on its own: the other modes of its definition are rejected with it.
        keep = [j for j in range(1, len(checks)) if checks[j][0] != bad]
        found = dict(zip(keep, again("r1", keep)))
        return [first] + [found.get(j, [f"{stop}: stopped while checking this definition in another mode"])
                          for j in range(1, len(checks))]
    collect(messages(result), len(checks))
    return [head[consts.index(c)] + errors[k] for k, (c, _) in enumerate(checks)]


SEARCHES = __import__("itertools").count()   # distinct grammar names across the rounds of a page


def search_modes(work, key, items, fixed, modules, targets):
    """For each definition c with candidates {c: [(modes, tree, sel)]} (in the order of MODES), the first candidate
    whose rendering parses back to its tree and that Lean accepts; all candidates are checked in one Lean run."""
    from selector import label_constant
    extra = sorted({label_constant(k)[0] for cands in items.values() for _, _, s in cands for k in s.consts} - set(fixed))
    names = more_labels(fixed, extra)
    folder = work / f"S{key}"
    folder.mkdir(exist_ok=True)
    checks, plain, owner, seen = [], set(), [], set()
    for c, cands in items.items():
        for i, (m, tree, sel) in enumerate(cands):
            gname = f"S{key}x{next(SEARCHES)}"
            g = compile_grammar(folder, gname, [sel], names)
            body = display(g.render([tree], gname, gname + "Eng")[0])
            trees = complete(parse(g, gname, body))
            if len(trees) != 1 or trees[0] != tree:
                continue
            term = lean_text(g.render(trees, gname, gname + "Lean")[0])
            if (c, term, "noclassical" in m) in seen:
                continue   # the same P′ as an earlier mode
            seen.add((c, term, "noclassical" in m))
            if "noclassical" in m:
                plain.add(len(checks))
            checks.append((c, term))
            owner.append((c, i))
    if not checks:
        return {}
    errs = [reader.judged(e) for e in check_bodies(work, f"GlossaryModes{key}", checks, modules, frozenset(plain), targets)]
    out = {}
    for (c, i), e in zip(owner, errs):
        if not e and (c not in out or i < out[c][0]):
            out[c] = (i, items[c][i])
    return {c: cand for c, (_, cand) in out.items()}


# An auxiliary theorem that Lean makes of a proof inside a definition: `OAI.f._proof_1`.
AUX_PROOF = re.compile(r"\._proof_\d+$")


def one_page(work, key, write, log, shard=None):
    """The glossary of one page. With shard (i, n), only every n-th of its definitions, from the i-th, looks for a
    fallback mode (the slow part); the others keep their recorded modes. Shards run in copies of the project, and
    their Tables/GlossaryFallbacks.tsv rows are merged before a last run without shards."""
    use_page(key)
    fixed = page_labels(key)
    labelled = sorted(fixed, key=lambda c: (fixed[c].lower(), c))
    modules = sorted({e.module for e in inventory(key)})
    # The project's own constants; Mathlib's and Lean's are documented there. With `[glossary] closure`, also the
    # project's constants that those definitions show, and theirs, until none is left.
    known = glossary_modes(key)
    consts, found, missing, frontier, tried = [], {}, {}, labelled, set()
    while frontier:
        tried |= set(frontier)
        where, more, lacking = export(work, f"{key}_{len(consts)}" if consts else key, frontier, modules)
        own = [c for c in frontier if where.get(c, "").split(".")[0] in OWN_MODULES]
        consts += own
        found |= {c: v for c, v in more.items() if c in own}
        missing |= {c: why for c, why in lacking.items() if c in own}
        # An inductive type of data with several constructors: its constructors have entries of their own too.
        shown = {k for c in own if c in found and found[c].get("ctors") for k in found[c]["ctors"]}
        if GLOSSARY_CONFIG.get("closure"):
            from selector import label_constant
            for c in own:
                if c in found and found[c]["kind"] != "inductive":
                    try:
                        sel = choose(found[c]["tree"], frozenset(), c, found[c]["kind"],
                                     known.get(c, set()) - {"-"}, key)[1]
                        shown |= {label_constant(k)[0] for k in sel.consts}
                    except Exception:   # a definition without a reading: the constants of its definition statement
                        shown |= tree_consts(found[c]["tree"])
        # Not the auxiliary theorems Lean makes of the proofs inside a definition (`f._proof_1`): they are proofs.
        frontier = sorted({k for k in shown if k.startswith(OWN) and not AUX_PROOF.search(k)} - tried)
    inductive = {c: found[c]["ctors"] for c in consts if c in found and found[c]["kind"] == "inductive"}
    avoid = paper_names([v["tree"] for v in found.values()])
    targets = {c: v["target"] for c, v in found.items()}
    # A structure of data states its constructor and data fields in its own entry; theirs point to it.
    pointers = {k: c for c in consts if c in found and found[c]["kind"] == "structure" for k in found[c]["ctors"]
                if k in found and k in consts}
    picks = {}
    for c in [c for c in consts if found.get(c, {}).get("kind") == "structure"] + consts:
        if c not in found or c in inductive or c in picks or c in pointers:
            continue
        m = known.get(c, set()) - {"-"}
        try:
            tree, sel = choose(found[c]["tree"], avoid, c, found[c]["kind"], m, key)
        except Exception as error:
            missing[c] = f"no reading yet ({type(error).__name__}: {str(error)[:120]})"
            continue
        picks[c] = (tree, sel, m)
    # Without a reading of the structure, its parts are read by themselves.
    for k in [k for k, c in pointers.items() if c in missing]:
        del pointers[k]
        try:
            m = known.get(k, set()) - {"-"}
            picks[k] = (*choose(found[k]["tree"], avoid, k, found[k]["kind"], m, key), m)
        except Exception as error:
            missing[k] = f"no reading yet ({type(error).__name__}: {str(error)[:120]})"
    if write:
        # Definitions that cannot be selected, or that Lean rejects, in their recorded modes: try every mode (plain
        # first), all in one Lean run, and record the first that Lean accepts (Tables/GlossaryFallbacks.tsv).
        given_up = {c for c, m in known.items() if m == {"-"}}
        mine = (lambda c: True) if shard is None else (lambda c: consts.index(c) % shard[1] == shard[0])
        first = search_modes(work, key, {c: [(m, t, s)] for c, (t, s, m) in picks.items()
                                         if c not in given_up and mine(c)}, fixed, modules, targets)
        left = [c for c in consts if c in found and c not in first and c not in given_up and c not in inductive
                and c not in pointers and mine(c)]
        order = [(), *MODES]
        items = {}
        for c in left:
            cands = []
            for k, m in enumerate(order):
                try:
                    cands.append((k, set(m), *choose(found[c]["tree"], avoid, c, found[c]["kind"], set(m), key)))
                except Exception:
                    continue
            if cands:
                items[c] = cands
        # In rounds of about six modes, in order, each round for the definitions still without one: a mode whose
        # reading makes Lean's memory run away then slows down only its own small round.
        done = set()
        for start in range(0, len(order), 6):
            batch = {c: [(m, t, sl) for k, m, t, sl in cands if start <= k < start + 6]
                     for c, cands in items.items() if c not in done}
            batch = {c: v for c, v in batch.items() if v}
            if not batch:
                continue
            for c, (m, tree, sel) in search_modes(work, key, batch, fixed, modules, targets).items():
                picks[c] = (tree, sel, m)
                done.add(c)
                missing.pop(c, None)
        failed = given_up | {c for c in left if c not in done}
        if shard is None:
            save_glossary_modes(key, {c: m for c, (_, _, m) in picks.items()}, failed)
        else:
            # Only this shard's definitions, each with its mode ("plain": none), for the merge.
            rows = [f"{key}\t{c}\t{' '.join(sorted(picks[c][2])) or 'plain'}" for c in consts if mine(c) and c in picks]
            rows += [f"{key}\t{c}\t-\t{VERSION}" for c in consts if mine(c) and c not in picks and c in failed]
            (FALLBACKS.parent / f"GlossaryFallbacks.shard-{shard[0]}-of-{shard[1]}.tsv").write_text(
                "page\tconstant\tmode\ttool\n" + "".join(r + "\n" for r in rows))
    chosen = [(c, *picks[c]) for c in consts if c in picks]
    from selector import label_constant   # a key c#h (a hidden proof argument) has the label of c
    # Every constant the page lists has a label: those its readings show, those it reads, and those it lists without one.
    extra = sorted(({label_constant(k)[0] for _, _, s, _ in chosen for k in s.consts} | {c for c, *_ in chosen} | set(missing)
                    | set(inductive) | {k for ks in inductive.values() for k in ks} | set(pointers)) - set(fixed))
    names = more_labels(fixed, extra)
    folder = work / f"G{key}"
    folder.mkdir()
    readings = {}
    for k, (c, tree, sel, m) in enumerate(chosen):
        gname = f"G{key}x{k}"
        readings[c] = {"tree": tree, "gname": gname, "g": compile_grammar(folder, gname, [sel], names), "modes": m,
                       "sel": sel}
    path = GLOSSARY / f"{key}.md"
    described = {c: inductive_body(c, ks, names) for c, ks in inductive.items()}
    described |= {k: pointer_body(k, c, found[k].get("part", ""), names) for k, c in pointers.items()}
    order = {c: k for k, c in enumerate(consts)}
    if write:
        entries = sorted([{"const": c, "body": display(r["g"].render([r["tree"]], r["gname"], r["gname"] + "Eng")[0]),
                           **found[c]} for c, r in readings.items()] +
                         [{"const": c, "body": body, **found[c]} for c, body in described.items()],
                         key=lambda e: order[e["const"]])
        path = folder / f"{key}.md"
        path.write_text(write_page(key, entries, names, missing))
    if write:
        # A definition Lean rejects is listed with the reason, and the page is published with the rest.
        trial = verify(work, key, path, readings, modules, targets, described, found)
        rejected = [c for c, st in trial.items() if st["lean"] != "accepted"]
        for c in rejected:
            missing[c] = f"no checked reading yet ({reader.why_rejected(trial[c])})"
            del readings[c]
        if rejected:
            entries = [e for e in entries if e["const"] not in rejected]
            path.write_text(write_page(key, entries, names, missing))
    if not write:
        # A definition the saved page lists without a checked reading (Lean rejected it in every mode when the page was
        # written) has no saved body, as in reader.py.
        listed = dict(re.findall(r"^- \*[^*\n]*\* `([^`]+)`: (no checked reading yet.*)$", path.read_text(), re.M))
        for c in listed.keys() & set(readings):
            del readings[c]
        # It is counted as without a definition, with the page's reason, as in the run that wrote the page.
        for c, why in listed.items():
            missing.setdefault(c, why)
    log.append(f"## {key}\n\nSHA-256 of the checked page: `{hashlib.sha256(path.read_bytes()).hexdigest()}`\n")
    status = verify(work, key, path, readings, modules, targets, described, found)
    recovered = total = 0
    for c, r in readings.items():
        count, failures = roundtrip(r["g"], folder, r["gname"], sizes=SAMPLE)
        total += count
        recovered += count - len(failures)
        for tree, parses in failures[:3]:   # say which tree came back wrong, and as what (as reader.py does)
            print(f"{key}: random tree {tree} parsed as {parses}", flush=True)
    for c, s in status.items():
        log.append(f"### *{names[c]}* · `{c}`\n\n- GF parses of the saved body: {s['parses']} complete\n"
                   f"- Parsed tree equals the tree selected from the definition statement: {s['same']}\n"
                   f"- Saved body is the canonical rendering of the parsed tree: {s['canonical']}\n"
                   f"- Lean: {s['lean']}" + (": " + " | ".join(x[:300] for x in s.get("errors", []))
                                              if s.get("errors") else "") + "\n" +
                   (f"\nRecovered proposition P′:\n\n```lean\n{s['term']}\n```\n" if "term" in s else ""))
    good = [c for c, s in status.items() if s["parses"] == 1 and s["same"] and s["canonical"] and s["lean"] == "accepted"]
    for c, s in status.items():
        if c not in good:
            print(f"{key} {c}: parses {s['parses']}, same {s['same']}, canonical {s['canonical']}, "
                  f"Lean {s['lean']} {(s.get('errors') or [''])[0][:300]}", flush=True)
    # An inductive type of data counts as defined when all its constructors are.
    covered = [c for c, ks in inductive.items() if all(k in good for k in ks)]
    # A constructor or a data field of a structure counts as defined when the structure's entry is checked.
    covered += [k for k, c in pointers.items() if c in good]
    line = (f"{key}: {len(good) + len(covered)}/{len(consts)} labels of {PAGES_CONFIG.get('project', 'the project')} have a "
            "checked definition; "
            f"{len(missing)} without; {recovered}/{total} random trees recovered")
    print(line, flush=True)
    ok = len(good) == len(status) and recovered == total
    if write and ok:
        GLOSSARY.mkdir(parents=True, exist_ok=True)
        (GLOSSARY / f"{key}.md").write_text(path.read_text())
    # For the rule cards: the trees of the checked definitions, keyed like the readings in reader.py.
    usage = {(key, f"glossary *{names[c]}*", c): readings[c]["tree"] for c in good}
    sources = {(key, f"glossary *{names[c]}*", c): (readings[c]["g"], readings[c]["gname"], folder, readings[c]["sel"])
               for c in good}
    return line, ok, {c: why for c, why in missing.items()}, usage, sources


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("--write", action="store_true", help="regenerate the glossary pages, verify them, then publish")
    cli.add_argument("--pages", nargs="+", choices=KEYS, help="pages to check (default: all; writes the log)")
    cli.add_argument("--shard", help="I/N: with --write and one page, only every N-th definition from the I-th "
                                     "looks for a fallback mode (for parallel runs; see one_page)")
    args = cli.parse_args()
    shard = None
    if args.shard:
        i, n = map(int, args.shard.split("/"))
        if not (args.write and args.pages and len(args.pages) == 1 and 0 <= i < n):
            raise SystemExit("--shard I/N needs --write, one page and 0 <= I < N")
        shard = (i, n)
    full = args.pages is None
    if full:
        args.pages = [k for k in KEYS if page_path(k).exists()]
    log = ["# Glossary check log\n\nWritten by `glossary.py` from the saved glossary pages; do not edit.\n"]
    summary, ok, reasons, usage, sources = [], True, {}, {}, {}
    with tempfile.TemporaryDirectory(prefix="ir-glossary-") as temp:
        work = Path(temp)
        build_reader()
        for key in args.pages:
            try:
                line, good, missing, used, where = one_page(work, key, args.write, log, shard)
            except LeanRunaway as stop:
                # Only the export can get here (the checks split themselves); the page is left out.
                print(f"{key}: {stop}; no glossary for this page", flush=True)
                ok = False
                continue
            usage.update(used)
            sources.update(where)
            summary.append(line)
            ok &= good
            for why in missing.values():
                kind = ("an inductive type with several constructors" if "constructors" in why else
                        "a constructor (its type says what makes an element)" if "is a constructor of" in why else
                        "a recursor" if "is a recursor" in why else
                        "an axiom or an opaque constant" if "is an axiom" in why or "is opaque" in why else
                        "a structure whose fields depend on each other" if "depends on another field" in why else
                        "not a definition (a structure, class or inductive type)" if "is not a definition" in why else
                        "a structure projection" if "structure projection" in why else
                        "defined by recursion or pattern matching" if "recursion or pattern" in why else
                        "uses an internal constant" if "internal constant" in why else
                        "rejected by Lean" if "no checked reading" in why else
                        "no selector construction" if "no reading yet" in why else why[:60])
                reasons[kind] = reasons.get(kind, 0) + 1
        if full:
            cards.save_usage("glossary", usage, {k: v[:3] for k, v in sources.items()}, "glossary",
                             {k: v[3] for k, v in sources.items()})
            total, used_rules = cards.write_cards(work)
            print(f"Rule cards: {used_rules} of {total} rules used by the checked texts; see RULE-CARDS.md", flush=True)
    log.insert(1, "\n".join(f"- {s}" for s in summary) + "\n")
    if full:
        GLOSSARY.mkdir(parents=True, exist_ok=True)
        (GLOSSARY / "RUN-LOG.md").write_text("\n".join(log))
    print("Reasons without a definition:", json.dumps(reasons, indent=1, ensure_ascii=False))
    if not ok:
        raise SystemExit("Glossary verification failed; see the messages above.")


if __name__ == "__main__":
    main()
