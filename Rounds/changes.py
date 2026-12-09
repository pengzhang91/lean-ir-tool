"""Write ROUND/project-changes.md, what the audit of a round's changes reads (METHOD.md 2.3 d′).

Run from the project's folder (the one with ir.toml), after checkrows.py and probe.py pass and before apply.py:
    python3 path/to/ir-tool/Rounds/changes.py ROUND PREV [--notes FILE...] [--only FILE] [--out NAME] [--no-lean]

ROUND holds the round's rows (<table>-rows.tsv, the tables of apply.py); PREV is the previous round's extracted folder
(round-(N-1)/NAME, with key.json and labels.md, as extract.py wrote them). One section
per change, numbered C1, C2, …: the rows of one constant together (its label words, frame, decisions to unfold or keep,
Unfold.tsv, ShowImplicit.tsv and Over.tsv rows; a label and a frame of one constant are one change), and one page's
display names together. Each section gives:
- the rows: the label words before (as the previous round's readings show them) and after, the frame, the decision,
  with the row's meaning and why; a row "-" removes the table's row;
- the Lean definition: for a constant of the project, its declaration in the source file that the glossary links (or
  the file of the module of a page that shows it, never a file of another page), with its docstring; for a structure's
  field or constructor, the structure's declaration; for a library constant, its type and docstring, asked of Lean in
  one run (cached; --no-lean leaves them out);
- the items whose readings it changes: the previous round's items on the sample pages where the constant occurs that
  show its label (or the display name) or define it, and the reading of the first;
- the proposer's notes on it: the entries of the notes that name the constant (or the display name) in backquotes;
  by default ROUND/proposals.md and the proposals.md of ROUND's batch folders (a sweep), or the --notes files.
--only FILE: only the changes whose constants (or PAGE:NAME of a display name) FILE lists, numbered as in the whole
list, for the audit of revised changes; --out NAME: the file in ROUND (default project-changes.md). Then
`prompts.py ROUND NAME` writes the audit's prompt, and `split.py audit` splits a long file into parts.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "Scripts"))
sys.path.insert(0, str(HERE))
from apply import HEADERS, TABLES, read  # noqa: E402
import runner  # noqa: E402
from runner import BASE, OWN, PAGE_MODULES, SEPARATE, ALL_MODULES, Cache, declarations, module_file  # noqa: E402

READINGS = BASE / "Readings"
LONGEST = 60          # lines of a declaration shown
EXAMPLE = 1500        # characters of the example reading
LINK = re.compile(r"\[Lean definition\]\(([^)#]+)#L(\d+)\) · `([^`]+)`(?: · (constructor|field) of `([^`]+)`)?")


def rows_of(round_dir):
    """{stem: [row]} of the round's <table>-rows.tsv."""
    out = {}
    for stem, (name, _, _) in TABLES.items():
        f = round_dir / f"{stem}-rows.tsv"
        if f.exists():
            out[stem] = read(f, HEADERS[name])[1]
    return out


def shown(prev):
    """{constant: label words} of the previous round's readings (PREV/labels.md)."""
    return {m[2]: m[1].strip("*") for m in re.finditer(r"^\| (.+?) \| `([^`]+)` \|$", (prev / "labels.md").read_text(), re.M)}


def forms(c, words):
    """The italic forms of a label in a text: its words, its plural, and the words of its negation."""
    from selector import label_constant, label_negation, label_plural
    return {words, label_plural(label_constant(c)[0], words), (label_negation(words) or (None, words))[1] or words}


def links():
    """{constant: (source file, line, role, owner)} from the glossary pages' links to the Lean definitions; role and
    owner for a constructor or field shown under its type."""
    out = {}
    for f in sorted((READINGS / "Glossary").glob("*.md")):
        for m in LINK.finditer(f.read_text()):
            out.setdefault(m[3], ((f.parent / m[1]).resolve(), int(m[2]), m[4], m[5]))
    return out


def block(path, line):
    """The declaration at `line` of a file, with its docstring and attributes: up to the next line at the left margin
    after a blank line, or the next declaration."""
    lines = path.read_text().splitlines()
    start = line - 1
    while start > 0 and lines[start - 1].lstrip().startswith("@["):
        start -= 1
    if start > 0 and lines[start - 1].rstrip().endswith("-/"):
        k = start - 1
        while k > 0 and "/--" not in lines[k]:
            k -= 1
        if "/--" in lines[k]:
            start = k
    end = line
    while end < len(lines):
        s = lines[end]
        if runner.DECL.match(s) or re.match(r"(namespace|end|section|open|variable)\b|#|/--|@\[", s):
            break
        if s and not s[0].isspace() and not s.startswith(("|", "deriving", "where", "--")) and not lines[end - 1].strip():
            break
        end += 1
    while end > line and not lines[end - 1].strip():
        end -= 1
    shown_lines = lines[start:end]
    more = len(shown_lines) > LONGEST
    return "\n".join(shown_lines[:LONGEST] + (["  …"] if more else [])), f"{path.name}, line {line}"


def own_source(c, pages, linked):
    """The declaration of a project's constant: (text, where), or None."""
    if c in linked and linked[c][0].exists():
        path, line, role, owner = linked[c]
        if owner in linked:   # a constructor or field: its type's declaration, which shows it among the others
            text, where = block(*linked[owner][:2])
            return f"-- `{c.rsplit('.', 1)[1]}` is a {role} of `{owner}`:\n{text}", where
        return block(path, line)
    for p in pages:
        for m in sorted(PAGE_MODULES.get(p, ())):
            try:
                path = module_file(m)
            except ValueError:
                continue
            decls = declarations(path)
            if c in decls:
                return block(path, decls[c])
            parent = c.rsplit(".", 1)[0]
            if parent in decls:
                text, where = block(path, decls[parent])
                return f"-- `{c.rsplit('.', 1)[1]}` is a field or constructor of `{parent}`:\n{text}", where
    return None


ABOUT = '''open Lean Meta in
#eval show MetaM Unit from do
  for s in [{names}] do
    match (← getEnv).find? s.toName with
    | none => logInfo (Json.compress (Json.arr #["about", toJson s, Json.null, Json.null]))
    | some c =>
      let t ← ppExpr c.type
      let d ← findDocString? (← getEnv) s.toName
      logInfo (Json.compress (Json.arr #["about", toJson s, toJson (toString t), toJson d]))'''


def library(consts, pages_of):
    """{constant: (type, docstring)} of library constants, from one Lean run per set of imported modules."""
    import tempfile
    from reader import lean_file, messages
    groups = {}
    for c in consts:   # each constant asked with the modules of one page that shows it: few Lean runs
        mods = tuple(sorted(PAGE_MODULES.get(pages_of[c][0], ()))) if SEPARATE and pages_of[c] else tuple(ALL_MODULES)
        groups.setdefault(mods, []).append(c)
    out = {}
    with tempfile.TemporaryDirectory(prefix="ir-changes-") as temp:
        for mods, cs in groups.items():
            imports = ["Lean", *mods]
            cache = Cache("library-about", *imports)
            command = ABOUT.format(names=", ".join(json.dumps(c, ensure_ascii=False) for c in sorted(cs)))
            kept = cache.get(command)
            if kept is None:
                kept = {}
                for m in messages(lean_file(Path(temp), "About.lean", command.splitlines(), imports)):
                    if m["severity"] == "information" and m["data"].startswith('["about"'):
                        _, c, t, d = json.loads(m["data"])
                        kept[c] = (t, d)
                    elif m["severity"] == "error":
                        print(f"Lean: {m['data'][:300]}", file=sys.stderr)
                cache.put(command, kept)
                cache.save()
            out |= kept
    return out


def notes_on(name, notes):
    """The entries of the notes that name `name` in backquotes: list items and paragraphs."""
    found = []
    for text in notes:
        for entry in re.split(r"\n(?=- |\* |#)|\n\s*\n", text):
            entry = entry.strip()
            if f"`{name}`" in entry and entry not in found:
                found.append(entry)
    return found


def quote(text):
    return "\n".join("> " + s if s else ">" for s in text.splitlines())


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("round", type=Path)
    cli.add_argument("prev", type=Path)
    cli.add_argument("--notes", nargs="+", type=Path)
    cli.add_argument("--only", type=Path)
    cli.add_argument("--out", default="project-changes.md")
    cli.add_argument("--no-lean", action="store_true")
    args = cli.parse_args()
    rows = rows_of(args.round)
    key = json.loads((args.prev / "key.json").read_text())
    pages = sorted({v["page"] for v in key.values()})
    labels = shown(args.prev)
    current = {(r.get("page", ""), r["constant"]): r["words"] for r in read(BASE / "Tables" / "Labels.tsv")[1]} \
        if (BASE / "Tables" / "Labels.tsv").exists() else {}
    shown_names = {(r["page"], r["Lean name"]): r["display name"] for r in read(BASE / "Tables" / "Renaming.tsv")[1]} \
        if (BASE / "Tables" / "Renaming.tsv").exists() else {}
    note_files = args.notes if args.notes is not None else \
        [f for f in [args.round / "proposals.md", *sorted(args.round.glob("*/proposals.md"))] if f.exists()]
    notes = [f.read_text() for f in note_files]

    # The changes: one per constant, and one per page's display names.
    changes = {}
    for stem, rs in rows.items():
        for r in rs:
            if stem == "renaming":
                changes.setdefault(("names", r["page"]), []).append((stem, r))
            else:
                c = r.get("constant") or r.get("definition")
                changes.setdefault(("const", c), []).append((stem, r))
    order = sorted(changes, key=lambda k: (k[0] == "names", not k[1].startswith(OWN) if k[0] == "const" else False, k[1]))
    ids = {k: f"C{i}" for i, k in enumerate(order, 1)}
    only = set(args.only.read_text().split()) if args.only else None

    def wanted(k):
        if only is None:
            return True
        if k[0] == "const":
            return k[1] in only
        return any(f"{k[1]}:{r['Lean name']}" in only for _, r in changes[k])
    def looks(c):
        return {f"*{f}*" for f in forms(c, labels[c])} if c in labels else set()
    # The sample pages where a constant occurs: those whose label tables list it (two constants of two pages may have
    # had the same words), or where an item defines it.
    listed = {p: "".join(f.read_text() for f in (READINGS / f"{p}.md", READINGS / "Glossary" / f"{p}.md") if f.exists())
              for p in pages}
    pages_of = {k[1]: sorted({p for p in pages if f"`{k[1]}`" in listed[p]} | {v["page"] for v in key.values() if v["const"] == k[1]})
                for k in order if k[0] == "const"}
    asked = {c: on or pages[:1] for c, on in pages_of.items()}   # where Lean looks for a library constant
    linked = links()
    lib = [k[1] for k in order if k[0] == "const" and wanted(k) and not k[1].startswith(OWN)]
    about = {} if args.no_lean or not lib else library(lib, asked)

    out = [f"# Project changes of {args.round.name}", "",
           "Each change, numbered C1, C2, …: the rows of one constant (a label and a frame of one constant are one "
           "change) or one page's display names; the words before (as the previous round's readings show them) and "
           "after; the Lean definition; the items whose readings it changes (ids of the previous round's English, "
           f"{args.prev}), with the reading of the first; the proposer's notes. Written by `changes.py`.", ""]
    counted = 0
    for k in order:
        if not wanted(k):
            continue
        counted += 1
        lines = []
        if k[0] == "const":
            c = k[1]
            lines += [f"## {ids[k]}: `{c}`", ""]
            on = pages_of[c]
            before = [f"*{labels[c]}*"] if c in labels else []
            words = {}
            for stem, r in changes[k]:
                gone = r.get(TABLES[stem][2]) == "-"
                if stem == "labels":
                    where = f"on page {r['page']} only" if r.get("page") else "every page"
                    old = current.get((r.get("page", ""), c)) or current.get(("", c))
                    was = ", ".join(before) or (f"*{old}*" if old else "made from the Lean name")
                    if gone:
                        lines.append(f"- Label words ({where}): the row is removed; the label was {was}.")
                    else:
                        words[r.get("page", "")] = r["words"]
                        plural = f"; plural *{r['plural']}*" if r.get("plural") else ""
                        lines.append(f"- Label words ({where}): {was} → *{r['words']}*{plural}. "
                                     f"Meaning shown to readers: {r.get('meaning') or '(none)'}")
                elif stem == "frames":
                    lines.append(f"- Frame: the row is removed." if gone else
                                 f"- Frame: `{r['frame']}` ({{label}} is the label; {{1}}, {{2}}, … are the "
                                 f"constant's explicit arguments in Lean's order). Why: {r.get('why') or '(none)'}")
                elif stem == "unfolding":
                    lines.append(f"- On page {r['page'] or '(every page)'}: " +
                                 ("the decision is removed." if gone else
                                  "unfold: the readings show the definition's body in place of the label. "
                                  if r["decision"] == "unfold" else "keep the label. ") +
                                 " ".join(f"{h.capitalize()}: {r[h]}." for h in ("paper page", "reason") if r.get(h)) +
                                 (f" Evidence: {r[HEADERS['Unfolding.tsv'][4]]}" if r.get(HEADERS['Unfolding.tsv'][4]) else ""))
                elif stem == "unfold":
                    lines.append(f"- Unfolded on every page (Unfold.tsv), local word {r.get('local word') or '(none)'}. "
                                 f"Why: {r.get('why the reader needs its body') or '(none)'}")
                elif stem == "showimplicit":
                    lines.append(f"- The label shows its implicit parameters {r['parameters']}. Why: {r.get('why') or '(none)'}")
                elif stem == "over":
                    lines.append("- Over.tsv: the row is removed." if gone else
                                 f"- Over.tsv: an element reads “a *label* over X” in place of “an element of "
                                 f"*label*(X)”. Why: {r.get('why') or '(none)'}")
            items = [i for i, v in key.items() if v["const"] == c or (v["page"] in on and any(f in v["text"] for f in looks(c)))]
            if c.startswith(OWN):
                src = own_source(c, on, linked)
                definition = (f"Lean definition ({src[1]}):\n\n```lean\n{src[0]}\n```" if src else
                              "Lean definition: not found in the files of the pages that show it.")
            elif c in about and about[c][0] is not None:
                t, d = about[c]
                definition = f"Library constant; its type:\n\n```lean\n{t[:1500]}\n```\n\nIts docstring: {d or '(none)'}"
            else:
                definition = "Library constant" + ("; its type was not asked of Lean (--no-lean)." if args.no_lean
                                                   else "; Lean did not find it.")
            name = c
        else:
            page = k[1]
            lines += [f"## {ids[k]}: display names on page {page or '(every page)'}", ""]
            on = [page] if page else pages
            look = set()
            for _, r in changes[k]:
                was = shown_names.get((page, r["Lean name"])) or shown_names.get(("", r["Lean name"])) or r["Lean name"]
                look.add(was)
                lines.append(f"- `{r['Lean name']}`: shown as {was} → " +
                             ("the Lean name (the row is removed)" if r["display name"] == "-" else r["display name"]) +
                             f". Why: {r.get('why') or '(none)'}")
            items = [i for i, v in key.items() if v["page"] in on and
                     any(re.search(rf"(?<![\w']){re.escape(x)}(?![\w'₀-₉])", v["text"]) for x in look)]
            definition = ""
            name = None
        lines.append(f"- Items it changes ({len(items)}): {', '.join(items) or '(none in the sample)'}")
        names = [name] if name else [r["Lean name"] for _, r in changes[k]]
        found = [e for n in names for e in notes_on(n, notes)]
        if found:
            lines += ["", "The proposer's notes:", ""] + [quote(e) + "\n" for e in found]
        if definition:
            lines += ["", definition]
        if items:
            text = key[items[0]]["text"]
            lines += ["", f"The reading of {items[0]} in the previous round:", "",
                      quote(text[:EXAMPLE] + (" …" if len(text) > EXAMPLE else ""))]
        out += lines + [""]
    target = args.round / args.out
    target.write_text("\n".join(out))
    print(f"{target}: {counted} changes, {len(target.read_text().split())} words"
          + (f"; {sum(1 for c in lib if c in about and about[c][0] is not None)}/{len(lib)} library constants found "
             "by Lean" if lib and not args.no_lean else ""))


if __name__ == "__main__":
    main()
