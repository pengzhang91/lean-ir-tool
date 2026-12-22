"""Build the web pages: each checked declaration as the project describes it, as an IR statement,
and in Lean.

Every page is built from files on disk:
- the saved readings (Readings/<page>.md). The check log Readings/RUN-LOG.md must record a pass for
  exactly that file (its SHA-256), so no unchecked reading is shown. A page without such a record is
  listed on the index as not yet checked, and no page is written for it;
- the Lean project: the docstrings, quoted from the files as they are, and the Lean sources for signatures and
  links. A project may describe its declarations otherwise, with its plugin (ir.toml, `plugin`): `describe(key,
  entry)` returns {"where", "html", "title", and optionally "panel", what the description is from: "the paper"} or
  None for the docstring (without a plugin's `describe`, the paper's statement from Papers/<page>.json, see
  papers.py, and else the docstring); optionally `define(key, constant)` gives the paper's definition of a label's
  notion, {"where", "html"} or None, shown in that definition's entry (without it, Papers/<page>.json's entry for the
  constant, see papers.py); optionally `index_source(key, source)` gives the source of a page as the index names it,
  `heading(entry)` a declaration's heading, QUOTED says what the quotations are read from, and `quotations(key)`
  replaces the footer's sentence on them (for quotations checked against another source, such as a paper).

The pages name the project as `[pages] project` says, the site as `[web] brand`, and the index's heading is
`[web] heading`. "How to read the IR statements" lists the conventions of Web/conventions.html, then those of the
project's own file (`[web] conventions`, list items), which explains the vocabulary of its grammar extensions.
With `[web] expanded = true`, the Lean statements and definitions, the paper's terms and notes, and the definitions of
the labels are shown open instead of folded. `[web] main = "PAGE"` (or "PAGE#anchor") ends the index's first
paragraph with a link to the page of the main theorems.

Links to the Lean project go to GitHub at the pinned commit (`[lean] pin`), or else to the project's repository
(`[web] repository`) at `[web] commit` (a Lean project whose files are copies of that commit's, in `[web] folder`)
or at the commit the Lean project is at when the pages are built; links to Mathlib go to its pinned commit. Links to the project's own files (README, rule cards, …) are relative, so open the pages from disk.

Usage, from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Scripts/web.py        # every page; writes Web/
"""
import argparse
import csv
import hashlib
from html import escape
import json
import os
from pathlib import Path
import re
import shutil
from string import Template
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import (BASE, COMMIT, CONFIG, DECL, KEYS, OWN_MODULES, PAGES, PAGES_CONFIG, PROJECT, PROJECT_URL, ROOT, TOOL, Cache,
                    declaration_files, declarations, file_digests, inventory, plugin, run, sha256, table)
import papers
import throughout

WEB = BASE / "Web"
READINGS = BASE / "Readings"
LOG = READINGS / "RUN-LOG.md"
TEMPLATES = TOOL / "Web"
MATHLIB = PROJECT / ".lake" / "packages" / "mathlib"
MATHLIB_URL = "https://github.com/leanprover-community/mathlib4"
WEB_CONFIG = CONFIG.get("web", {})
# `[web] expanded = true`: the Lean statements and definitions, the paper's terms and notes, and the definitions of the
# labels are shown open, not folded.
OPEN = " open" if WEB_CONFIG.get("expanded") else ""
NAME = PAGES_CONFIG.get("project", "the project")   # how the pages name the Lean project
BRAND = WEB_CONFIG.get("brand", "IR statements")    # the site's name, at the top of every page


def lean_links():
    """(repository URL, commit, folder of the Lean project in the repository) for links to the Lean project's files:
    the pinned commit; or `[web] repository` at `[web] commit`, for a Lean project whose files are copies of that
    commit's files under `[web] folder`; or else `[web] repository` at the commit the Lean project is at now."""
    if COMMIT:
        return PROJECT_URL, COMMIT, ""
    url = WEB_CONFIG.get("repository")
    if not url:
        return None, None, None
    if "commit" in WEB_CONFIG:
        folder = WEB_CONFIG.get("folder", "").strip("/")
        return url, WEB_CONFIG["commit"], folder + "/" if folder else ""
    top = Path(run(["git", "rev-parse", "--show-toplevel"], cwd=PROJECT).stdout.strip())
    head = run(["git", "rev-parse", "HEAD"], cwd=PROJECT).stdout.strip()
    folder = PROJECT.resolve().relative_to(top.resolve()).as_posix()
    return url, head, "" if folder == "." else folder + "/"


LINK_URL, LINK_COMMIT, LINK_FOLDER = lean_links()
REPO = re.sub(r"^https?://(www\.)?github\.com/", "", LINK_URL) if LINK_URL else PROJECT.name
# Constants that a page of this project characterizes by a theorem proved here: {constant: page}.
CHARACTERIZED = WEB_CONFIG.get("characterized", {})
# Pages that read the definitions of their labels before their statements, in the order of the Lean file
# (`[web] definitions_first`: true for every page, or a list of pages).
DEFINITIONS_FIRST = WEB_CONFIG.get("definitions_first", False)
REFERENCE = re.compile(r"\[Lean declaration\]\(([^)#]+)#L(\d+)\) · `([^`]+)`")


def mathlib_rev():
    """Mathlib's commit in the Lean project's manifest, for links to Mathlib's sources; None for a project without
    Mathlib (the tool's example), whose pages link only to its own sources."""
    path = PROJECT / "lake-manifest.json"
    if not path.exists():
        return None
    found = [p for p in json.loads(path.read_text())["packages"] if p["name"] == "mathlib"]
    return found[0]["rev"] if found else None


# ---------- inputs ----------

def sections(text):
    """(declaration, body, line, shown, setting) for each reading, the label table, [(declaration, why)]
    for the declarations without a checked reading, and {letter: setting text}."""
    text, settings = throughout.split(text)
    text, _, label_part = text.partition("\n## Labels\n")
    text, _, missing_part = text.partition("\n## Declarations without a checked reading\n")
    missing = re.findall(r"^- `([^`]+)`: (.+)$", missing_part, re.M)
    labels = dict(re.findall(r"^\| \*(.+?)\* \| `([^`]+)` \|$", label_part, re.M))
    out = []
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        _, rest = part.split("\n\n", 1)
        body, reference = rest.rstrip().rsplit("\n\n", 1)
        m = REFERENCE.fullmatch(reference)
        if not m:
            raise ValueError(f"Missing Lean declaration in section {part[:60]!r}")
        full, letter = throughout.expand(body, settings)
        out.append((m[3], full, int(m[2]), body, letter))
    return out, labels, missing, settings


def log_part(text, key):
    """The part of the check log for one page: from its heading to the next page's heading."""
    start = text.index(f"\n## {key}\n")
    nxt = [text.find(f"\n## {k}\n", start + 1) for k in KEYS]
    nxt = [i for i in nxt if i > start]
    return text[start:min(nxt) if nxt else len(text)]


def checked(key, page_bytes):
    """The log's summary line, {name: P′}, and the page's part of the log, if the log records a pass
    for exactly these bytes; otherwise None."""
    if not LOG.exists():
        return None
    text = LOG.read_text()
    if f"\n## {key}\n" not in text:
        return None
    part = log_part(text, key)
    m = re.search(r"SHA-256 of the checked page: `([0-9a-f]{64})`", part)
    if not m or m[1] != hashlib.sha256(page_bytes).hexdigest():
        return None
    m = re.search(r"SHA-256 of the Lean files that declare its statements: `([0-9a-f]{64})`", part)
    if not m or m[1] != declaration_files(inventory(key)):
        # The signatures and docstrings are read from these files: show them only as they were checked.
        print(f"{key}: the Lean files that declare its statements changed after the check", flush=True)
        return None
    terms = {}
    readings = part.split("\n## Negative controls", 1)[0]
    for block in re.split(r"^### ", readings, flags=re.M)[1:]:
        name = re.match(r".+ · `([^`]+)`", block)[1]
        if not ("- GF parses of the saved body: 1 complete\n" in block
                and "Parsed tree equals the tree selected from the Lean export: True" in block
                and "Saved body is the canonical rendering of the parsed tree: True" in block
                and "- Lean: accepted\n" in block):
            print(f"{key}: the check log records a failure for {name}", flush=True)
            return None
        terms[name] = re.search(r"```lean\n(.+?)\n```", block, re.S)[1]
    summary = re.search(rf"^- ({key}: .+)$", text, re.M)
    failed = failed_tests(summary[1]) if summary else []
    if failed:
        print(f"{key}: the check log records a failed test ({'; '.join(failed)})", flush=True)
        FAILED.add(key)
        return None
    return (summary[1] if summary else ""), terms, part


# Pages not built because their check log, or their glossary's, records a failed test (main exits with an error).
FAILED = set()


def failed_tests(line):
    """The tests of a log's summary line that did not all pass: its negative controls, variants and random trees
    ("3/4 negative controls rejected …", "49/50 random trees recovered"), as written there. A page whose readings
    pass but whose controls or random trees do not is not built: its footer would say they passed."""
    return [m[0] for m in re.finditer(r"(\d+)/(\d+) (?:negative controls|variants|random trees)[^;]*", line)
            if m[1] != m[2]]


def log_failed(key):
    """Whether the check log's summary line for a page records a failed test (its controls or random trees)."""
    summary = re.search(rf"^- ({re.escape(key)}: .+)$", LOG.read_text(), re.M) if LOG.exists() else None
    failed = failed_tests(summary[1]) if summary else []
    if failed:
        print(f"{key}: the check log records a failed test ({'; '.join(failed)})", flush=True)
        FAILED.add(key)
    return bool(failed)


def glossary_failed(key):
    """Whether the glossary log's summary line for a page records a failed test (its random trees)."""
    log = GLOSSARY / "RUN-LOG.md"
    summary = re.search(rf"^- ({re.escape(key)}: .+)$", log.read_text(), re.M) if log.exists() else None
    failed = failed_tests(summary[1]) if summary else []
    if failed:
        print(f"{key}: the glossary log records a failed test ({'; '.join(failed)})", flush=True)
        FAILED.add(key)
    return bool(failed)


KERNEL_REJECTS = """Each still parses, and the kernel rejects each one. A text that only parses is not enough
          to pass the check."""
LEAN_REJECTS = "Lean rejects each one, at the stage its hint names: a text that only parses is not enough to pass the check."


def controls(part):
    """The negative controls and variants recorded in a page's part of the log: (title, English, outcome, expected,
    the declaration it was checked against if not the edited one)."""
    if "\n## Negative controls" not in part:
        return []
    text = part.split("\n## Negative controls", 1)[1].split("\nGrammar regression", 1)[0]
    out = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        title = block.split("\n", 1)[0]
        english = re.search(r"```text\n(.+?)\n```", block, re.S)[1]
        outcome = re.search(r"^- Outcome: (.+)$", block, re.M)
        expected = re.search(r"^- Expected: (.+)$", block, re.M)
        against = re.search(r"^- Checked against `([^`]+)`$", block, re.M)
        out.append((title, english, outcome[1] if outcome else "no unique parse",
                    expected[1] if expected else "kernel mismatch", against[1] if against else None))
    return out


GLOSSARY = READINGS / "Glossary"


# The words of a pointer entry (glossary.pointer_body): a structure's constructor or data field, stated in its entry.
POINTER = ": the entry of *"


def anchor_name(const):
    """A constant's name in an HTML id, one id per name: a dot is written -, a letter, digit or _ stays, and a name
    with any other character (GetElem?.getElem?, Turing.FinTM2.Γ, f') is written with - for those characters and
    the first 6 hex digits of its hash, so that it shares no id with GetElem.getElem, Turing.FinTM2 or f."""
    if re.fullmatch(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*", const):
        return const.replace(".", "-")
    slug = re.sub(r"[^A-Za-z0-9_]+", "-", const).strip("-")
    return f"{slug}-{hashlib.sha1(const.encode()).hexdigest()[:6]}"


def def_anchor(const):
    return "def-" + anchor_name(const)


def glossary(key):
    """[(label, constant, body, link, line, part, shown, setting)], the glossary's label table and its settings
    ({letter: text}), from Readings/Glossary/<page>.md, if the glossary log records a pass for that page's exact bytes;
    otherwise ([], {}, {}). The body is the full text, with its setting in place of the mark (`shown` has the mark,
    `setting` its letter or None); an item of an inductive type's entry may begin with its constructor's name."""
    path, log = GLOSSARY / f"{key}.md", GLOSSARY / "RUN-LOG.md"
    if not path.exists() or not log.exists() or f"\n## {key}\n" not in log.read_text():
        return [], {}, {}
    data = path.read_bytes()
    text = log.read_text()
    start = text.index(f"\n## {key}\n")
    part = text[start:].split("\n## ", 2)[1]
    if f"`{hashlib.sha256(data).hexdigest()}`" not in part:
        return [], {}, {}
    for block in re.split(r"^### ", part, flags=re.M)[1:]:
        if "- Lean: accepted\n" not in block or ": 1 complete\n" not in block or block.count(": True") != 2:
            raise ValueError(f"The glossary log does not record a pass for {block.splitlines()[0]}")
    page, settings = throughout.split(data.decode())
    labels = dict(re.findall(r"^\| \*(.+?)\* \| `([^`]+)` \|$", page.partition("\n## Labels\n")[2], re.M))
    body = page.split("\n## Labels without a checked definition\n")[0].split("\n## Labels\n")[0]
    out = []
    for section in re.split(r"^## ", body, flags=re.M)[1:]:
        heading, rest = section.split("\n\n", 1)
        text_, ref = rest.rstrip().rsplit("\n\n", 1)
        m = re.fullmatch(r"\[Lean definition\]\(([^)#]+)#L(\d+)\) · `([^`]+)`(?: · (constructor|field) of `([^`]+)`)?", ref)
        full, letter = throughout.expand(text_, settings)
        out.append((heading.strip("*"), m[3], full, (GLOSSARY / m[1]).resolve(), int(m[2]),
                    (m[4], m[5]) if m[4] else None, text_, letter))
    return out, labels, settings


def control_declarations(key):
    """The declarations of a page whose readings have negative controls (Tables/Controls.tsv)."""
    path = BASE / "Tables" / "Controls.tsv"
    if not path.exists():
        return []
    with path.open() as source:
        return sorted({r["declaration"] for r in csv.DictReader(source, delimiter="\t") if r["page"] == key})


def edited(key, noun):
    """What the negative controls of a page edit, in words: "the reading of <code>c</code>"."""
    names = control_declarations(key)
    if len(names) == 1:
        return f"the {noun} of <code>{escape(names[0])}</code>"
    return f"one of the {noun}s of this page"


def find_definitions(consts):
    """{constant: (path, line)} for the constants declared in the Lean project or in Mathlib by a line
    that the declaration scanner recognizes (structure fields and Lean core are not found).
    A constant's place is kept for later runs while no scanned file changes; only new constants are searched."""
    if not consts:
        return {}
    # The Lean project's own sources: its src/ folder, or else the folders of its own modules; and Mathlib.
    own = [PROJECT / "src"] if (PROJECT / "src").is_dir() else [PROJECT / m for m in OWN_MODULES if (PROJECT / m).is_dir()]
    tops = (*own, MATHLIB / "Mathlib")
    files = sorted(f for top in tops for f in top.rglob("*.lean"))
    digests = file_digests(files)
    cache = Cache("definitions", sha256("".join(f"{f}\0{digests[f]}\n" for f in files).encode()), lean=False)
    found, todo = {}, []
    for c in sorted(consts):
        place = cache.get(c)
        if place is None:
            todo.append(c)
        elif place:
            found[c] = (Path(place[0]), place[1])
    if todo:
        wanted = set(todo)
        shorts = sorted({c.rsplit(".", 1)[-1] for c in todo})
        pattern = r"(theorem|lemma|def|abbrev|instance|structure|class|inductive)\s+(\S+\.)?(" + \
            "|".join(re.escape(s) for s in shorts) + r")(\s|$|:)"
        new = {}
        for top in tops:
            result = subprocess.run(["grep", "-rlE", "--include=*.lean", pattern, str(top)],
                                    capture_output=True, text=True)
            for name in sorted(result.stdout.splitlines()):
                for full, line in declarations(Path(name)).items():
                    if full in wanted:
                        new.setdefault(full, (Path(name), line))
        for c in todo:
            cache.put(c, [str(new[c][0]), new[c][1]] if c in new else [])
        cache.save()
        found.update(new)
    return found


# ---------- links ----------

def source_url(path, line=None, rev=None):
    """GitHub at the pinned commit for the Lean project and Mathlib; a relative link for this project."""
    path = Path(path).resolve()
    anchor = f"#L{line}" if line else ""
    if path.is_relative_to(MATHLIB.resolve()):
        return f"{MATHLIB_URL}/blob/{rev}/{path.relative_to(MATHLIB.resolve()).as_posix()}{anchor}"
    if path.is_relative_to(PROJECT.resolve()) and LINK_URL:
        return f"{LINK_URL}/blob/{LINK_COMMIT}/{LINK_FOLDER}{path.relative_to(PROJECT.resolve()).as_posix()}{anchor}"
    return os.path.relpath(path, WEB) + anchor


def place(path):
    """A file's name as the reader knows it: relative to the Lean project, Mathlib or this project."""
    path = Path(path).resolve()
    for base in (MATHLIB, PROJECT, ROOT):
        if path.is_relative_to(base.resolve()):
            return path.relative_to(base.resolve()).as_posix()
    return path.name


# ---------- Lean source ----------

def signature(lines, index, short):
    # The name, not inside a longer one: \b would miss a name that ends in a prime (foo' : …), and accept foo in foo'.
    if not (DECL.match(lines[index]) and re.search(rf"(?<![\w']){re.escape(short)}(?![\w'])", lines[index])):
        raise ValueError(f"Line {index + 1} does not declare {short}")
    text = "\n".join(lines[index:index + 80])
    end = signature_end(text)
    if end is None:
        raise ValueError(f"No end of signature for {short}")
    return text[:end].rstrip()


def signature_end(text):
    """Where a declaration's signature ends: at the first := outside brackets that no let or have of the statement
    takes. A statement may hold its own := in `(∀ᶠ n in atTop, let p := …)`, `let A := …; P A` or `(x : ℕ := 3)`."""
    depth, lets = 0, 0
    for m in re.finditer(r"[(\[{⟨⦃]|[)\]}⟩⦄]|(?<![\w'.])(?:let|have)(?![\w'])|\s:=(?=\s|$)", text):
        token = m.group().strip()
        if token in "([{⟨⦃":
            depth += 1
        elif token in ")]}⟩⦄":
            depth = max(depth - 1, 0)
        elif token in ("let", "have"):
            lets += depth == 0
        elif depth == 0:
            if not lets:
                return m.start()
            lets -= 1
    return None


def docstring(lines, index):
    i = index - 1
    while i >= 0 and lines[i].startswith("@["):
        i -= 1
    if i < 0 or not lines[i].rstrip().endswith("-/"):
        return ""
    end = i
    while i >= 0 and not lines[i].lstrip().startswith("/--"):
        i -= 1
    if i < 0:
        return ""
    text = " ".join(l.strip() for l in lines[i:end + 1])
    return text.removeprefix("/--").removesuffix("-/").strip()


def definition_text(lines, index):
    """A definition's source: from its declaring line to the first blank line."""
    out = []
    for line in lines[index:index + 40]:
        if not line.strip():
            break
        out.append(line)
    return "\n".join(out)


def declaring_line(lines, index):
    """The line that declares, at or after `index`: Lean's range of a declaration begins at its doc comment and its
    attributes."""
    i = index
    while i < len(lines):
        s = lines[i].lstrip()
        if s.startswith("/--"):
            while i < len(lines) and "-/" not in lines[i]:
                i += 1
            i += 1
        elif s.startswith("@["):
            i += 1
        else:
            return i
    return index


def declaration_source(lines, index, limit=60):
    """The source of the declaration at `index`: a top-level declaration up to the next line at column 0 after a
    blank line or that starts another item; a constructor or a field (an indented line) with its deeper-indented
    continuation lines. At most `limit` lines; a cut is marked with "…"."""
    first = lines[index]
    indent = len(first) - len(first.lstrip())
    out = [first]
    for k in range(index + 1, min(len(lines), index + limit)):
        line = lines[k]
        if not line.strip():
            following = next((l for l in lines[k + 1:] if l.strip()), "")
            if indent or not following or not following[0].isspace():
                break
            out.append(line)
            continue
        if (len(line) - len(line.lstrip())) <= indent:
            break
        out.append(line)
    else:
        if index + limit < len(lines):
            out.append("…")
    return "\n".join(out).rstrip()


def glossary_terms(key):
    """{constant: the proposition P′ the checker recovered from the definition's reading}, from the glossary log."""
    log = GLOSSARY / "RUN-LOG.md"
    if not log.exists() or f"\n## {key}\n" not in log.read_text():
        return {}
    part = log.read_text().split(f"\n## {key}\n", 1)[1].split("\n## ", 1)[0]
    return {m[1]: m[2] for m in re.finditer(r"^### .*? · `([^`]+)`\n.*?Recovered proposition P′:\n\n```lean\n(.*?)\n```",
                                            part, re.M | re.S)}


def definition_body(text):
    """The body of a definition `def C : Prop :=` followed by its body, dedented."""
    head, _, body = text.partition(":=")
    lines = body.strip("\n").splitlines()
    indent = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "\n".join(l[indent:] for l in lines).strip()


def expansions(ready, defs):
    """{declaration: (constant, expanded signature)} for the theorems whose whole type is one definition of
    Tables/Unfold.tsv, such as `theorem main_result : MainClaim`. The expanded signature puts the
    definition's body in place of its name; the kernel checks that it states the same proposition, in one Lean
    run for all pages, and only checked expansions are returned."""
    import reader
    unfold = {r["definition"] for r in table("Unfold.tsv")}
    found = {}
    for key in ready:
        entries = {e.name: e for e in inventory(key)}
        for name, _, line, _, _ in sections((READINGS / f"{key}.md").read_text())[0]:
            e = entries[name]
            short = name.rsplit(".", 1)[-1]
            sig = signature(e.path.read_text().splitlines(), line - 1, short)
            m = re.fullmatch(rf"theorem {re.escape(short)} : ([\w.']+)", sig)
            if m and m[1] in unfold and m[1] in defs:
                path, dline = defs[m[1]]
                body = definition_body(definition_text(path.read_text().splitlines(), dline - 1))
                found[name] = (m[1], body, short, e.module)
    if not found:
        return {}
    import tempfile
    with tempfile.TemporaryDirectory(prefix="ir-web-") as temp:
        checks = [(n, b) for n, (_, b, _, _) in found.items()]
        # Not judged as readings: an expansion is Lean source, shown as such.
        errors = reader.kernel(Path(temp), "Expanded.lean", checks, sorted({m for *_, m in found.values()}),
                               judge=False)
    out = {}
    for (name, _), errs in zip(checks, errors):
        if errs:
            raise ValueError(f"The expanded statement of {name} is not its type: {errs[0][:300]}")
        const, body, short, _ = found[name]
        out[name] = (const, f"theorem {short} :\n" + "\n".join("    " + l for l in body.splitlines()))
    return out


# ---------- rendering ----------

def code(text):
    """Markdown-ish text from the project: `code`, **bold**."""
    html = re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(text, quote=False))
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", html)


def typeset_plain(text):
    """Text of a reading: *labels* in italics, and the raised exponents (<sup>…</sup>) kept as HTML."""
    html = escape(text, quote=False).replace("&lt;sup&gt;", "<sup>").replace("&lt;/sup&gt;", "</sup>")
    return re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", html)


def typeset(text, display=False):
    """A reading's line as HTML (`typeset_plain`), with sums and products as ∑ and ∏ and a call f((i ↦ e)) as
    f(i ↦ e) (`notation`); in a displayed formula (`display`) the range of ∑ and ∏ stands below and above them."""
    return notation(text, display)


# A long formula is set on a line of its own, centred, as in a paper; a longer one is broken before its relation signs.
# Only the layout changes: the words and symbols are the checked text's, in its order.
DISPLAY_MIN, DISPLAY_BREAK = 70, 110   # visible characters
DISPLAY_RELATIONS = ("=", "≠", "≤", "<", "≥", ">", "∈", "∉", "⊆", "⊂", "∣", "≡")
DISPLAY_LEADS = ("Then ", "Suppose that ", "By definition, ", "")


def outside(text):
    """The text with everything inside brackets, labels (*…*) and exponents (<sup>…</sup>) blanked out, same length."""
    out, depth, italic, i = [], 0, False, 0
    while i < len(text):
        for tag, step in (("<sup>", 1), ("</sup>", -1)):
            if text.startswith(tag, i):
                depth += step
                out.append(" " * len(tag))
                i += len(tag)
                break
        else:
            ch = text[i]
            if ch == "*":
                italic = not italic
            elif ch in "([{⟨":
                depth += 1
            elif ch in ")]}⟩":
                depth -= 1
            out.append(ch if depth == 0 and not italic and ch not in "*)]}⟩" else " ")
            i += 1
    return "".join(out)


def formula(text):
    """Whether a sentence's text (without its period) is one formula: a relation, at the top level only symbols,
    variables, labels and function names, no words, commas or clauses."""
    top = outside(text)
    if not any(f" {r} " in top for r in DISPLAY_RELATIONS) or "," in top or ":" in top:
        return False
    return all(m[0] == "mod" or text[m.end():m.end() + 1] == "(" for m in re.finditer(r"[^\W\d_]{2,}", top))


def sentences(line):
    """The sentences of a line, each with its period and the space after it, split at the top level."""
    top, out, start = outside(line), [], 0
    for m in re.finditer(r"\. (?=\S)", top):
        out.append(line[start:m.end()])
        start = m.end()
    return out + [line[start:]]


RELATION_SIGN = re.compile(r" (" + "|".join(map(re.escape, DISPLAY_RELATIONS)) + r") ")


BINDER_WORDS = re.compile(r"\b(such that|for every|for all|over all|there is|there are)\b")


def free_relation(top):
    """Whether the top level of a side (`outside`) holds a relation sign that no binder before it governs: "(a ≤ b)"
    keeps its brackets; in "(the number of i such that f(i) ≠ 0)" the sign belongs to the binder's condition, which
    reaches to the end anyway."""
    sign = RELATION_SIGN.search(top)
    if not sign:
        return False
    binder = BINDER_WORDS.search(top)
    return not (binder and binder.start() < sign.start())


def unbracketed(part):
    """The last part of a displayed formula, "R (X)" for a relation sign R, as "R X": on a line of its own X reaches
    to the end of the line, as a binder in it reaches to the end of its sentence anyway. Not a pair (a, b) or a typed
    term (x : T), whose brackets are notation. Unchanged otherwise. Putting the brackets back gives `part` again."""
    m = re.match(r"(" + "|".join(map(re.escape, DISPLAY_RELATIONS)) + r") (\(.*\))$", part, re.S)
    if not m or not one_group(m[2]):   # the bracket that opens the side closes at its end: not (σ · τ)(x)
        return part
    inner = outside(m[2][1:-1])
    if "," in inner or " : " in inner or free_relation(inner):   # a pair, a typed term, a relation of its own
        return part
    m = [None, m[1], m[2][1:-1]]
    shown = f"{m[1]} {m[2]}"
    if f"{m[1]} ({m[2]})" != part:
        raise ValueError(f"Removing the brackets of {part!r} changed it")
    return shown


def drop_brackets(core):
    """A formula that is a whole sentence (without its period), with the brackets around the whole right side of its
    one relation sign left out (`unbracketed`); unchanged with several relation signs."""
    signs = list(RELATION_SIGN.finditer(outside(core)))
    if len(signs) != 1:
        return core
    cut = signs[0].start() + 1
    return core[:cut] + unbracketed(core[cut:])


def display(text):
    """A formula on a line of its own: centred, or broken before each top-level relation sign when long. With one
    relation sign, the brackets around its whole right side are left out (`unbracketed`)."""
    core = text[:-1] if text.endswith(".") else text
    nested = nested_cases(core)
    if nested:
        before, rows, after = nested
        end = text[len(core):]
        op = op_before_cases(before, after)
        if op:   # the cases are a sum's body: ∑ with its range, then the cases
            return (f'<div class="display broken"><div>{op[0]} {op[1]}</div>'
                    f'<div class="case-row">{case_table(rows, end)}</div></div>')
        if not after:   # the cases end the formula: its period ends the last case
            return (f'<div class="display broken"><div>{typeset(before, True)}</div>'
                    f'<div class="case-row">{case_table(rows, end)}</div></div>')
        return (f'<div class="display broken"><div>{typeset(before, True)}</div><div class="case-row">{case_table(rows)}</div>'
                f'<div>{typeset(after + end, True)}</div></div>')
    top, cuts = outside(core), [0]
    for m in RELATION_SIGN.finditer(top):
        cuts.append(m.start() + 1)
    parts = [core[a:b].strip() for a, b in zip(cuts, cuts[1:] + [len(core)])]
    if len(parts) == 2:
        parts[1] = unbracketed(parts[1])
    parts[-1] += text[len(core):]
    if len(re.sub(r"</?sup>|\*", "", text)) < DISPLAY_BREAK:
        return f'<div class="display">{typeset(" ".join(parts), True)}</div>'
    return '<div class="display broken">' + "".join(f"<div>{typeset(p, True)}</div>" for p in parts) + "</div>"


CASE_ENDS = (" otherwise", " in all other cases")


def case_rows(group):
    """A bracket group "(v₁ if P₁, and v₂ if P₂, …, and vₙ otherwise)" that is one case analysis, as [(v, words)]
    with words "if P", "otherwise" or "in all other cases"; else None. Not a nested one ("and otherwise (…)"), whose
    cases are tried in order. The group is exactly "(" + the parts joined by ", and " + ")"."""
    if not one_group(group):
        return None
    inner = group[1:-1]
    inner_top, parts, start = outside(inner), [], 0
    for m in re.finditer(r", and ", inner_top):
        parts.append(inner[start:m.start()])
        start = m.end()
    parts.append(inner[start:])
    out = []
    for k, part in enumerate(parts):
        ptop = outside(part)
        end = next((e for e in CASE_ENDS if part.endswith(e) and ptop.endswith(e)), None)
        cut = ptop.find(" if ")
        if end and k == len(parts) - 1:
            out.append((part[:-len(end)], end.strip()))
        elif cut > 0:
            out.append((part[:cut], "if " + part[cut + 4:]))
        else:
            return None
    if len(out) < 2 or "(" + ", and ".join(f"{v} {w}" for v, w in out) + ")" != group:
        return None
    return out


def cases(text):
    """A formula "L = (…)" whose whole right side is one case analysis: (L, rows of `case_rows`), else None."""
    signs = list(RELATION_SIGN.finditer(outside(text)))
    if len(signs) != 1 or signs[0][1] != "=":
        return None
    left, right = text[:signs[0].start()], text[signs[0].end():]
    rows = case_rows(right)
    return (left, rows) if rows else None


def one_group(text):
    """Whether `text` is one bracket group: the "(" it begins with closes at its last character."""
    return text.startswith("(") and top_groups(text) == [(0, len(text))]


def top_groups(text):
    """(start, end) of each bracket group "(…)" at the top level of `text`, end just after its ")"."""
    out, depth, start, i = [], 0, 0, 0
    while i < len(text):
        for tag, step in (("<sup>", 1), ("</sup>", -1)):
            if text.startswith(tag, i):
                depth += step
                i += len(tag)
                break
        else:
            if text[i] in "([{⟨":
                start = i if depth == 0 else start
                depth += 1
            elif text[i] in ")]}⟩":
                depth -= 1
                if depth == 0 and text[i] == ")" and text[start] == "(":
                    out.append((start, i + 1))
            i += 1
    return out


# Sums and products as in a paper, on the web pages only (the readings keep the words): "(the sum of b over all x ∈ S)"
# is set as ∑ with "x ∈ S" below it and b after it (also for "elements x of S", "members x of S" and "pairs x in S"), and over all j ∈ {0, …, m} or {0, 1, …, m} with "j = 0" below and
# m above. Their brackets are left out where only a relation, a comma, a closing bracket, the end, or a word other than
# "if", "otherwise" or "in" follows (then the sum is a case's value: "(∑ … v) if P" keeps them). A call
# whose only argument is a function, f((i ↦ e)), is set as f(i ↦ e). Each is checked: the words and brackets put back
# from what the page shows (the kind of range is kept in the ∑'s title) give the checked text again.
BIG_OPS = {"the sum of ": "∑", "the product of ": "∏"}
FREE_AFTER = re.compile(r"$|[.,;:)\]}⟩]|\s(?:" + "|".join(map(re.escape, DISPLAY_RELATIONS))
                        + r"|and|or|for|is|are|such|with|holds|does)(?=[\s.,]|$)")   # not if: a case's value
BARE_OP = re.compile(r"(?:^|\s)(?:" + "|".join(map(re.escape, DISPLAY_RELATIONS + ("↦", "be"))) + r") (the (?:sum|product) of )")
BARE_IN_GROUP = re.compile(r"\s↦ (the (?:sum|product) of )")   # a function's body: to the closing bracket
RANGES = ((re.compile(r"elements (\S+) of (.+)", re.S), "elements {} of {}"),
          (re.compile(r"members (\S+) of (.+)", re.S), "members {} of {}"),
          (re.compile(r"pairs (\S+) in (.+)", re.S), "pairs {} in {}"),
          (re.compile(r"(\S+) ∈ (.+)", re.S), "{} ∈ {}"))
CALL_BEFORE = re.compile(r"[\w*)′'⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]$")


def all_groups(text):
    """(start, end) of each top-level bracket group of any kind — ( [ { ⟨ — end just after its closing bracket; a group
    inside an exponent (<sup>…</sup>) is not at the top level."""
    out, depth, start, i = [], 0, 0, 0
    while i < len(text):
        for tag, step in (("<sup>", 1), ("</sup>", -1)):
            if text.startswith(tag, i):
                depth += step
                i += len(tag)
                break
        else:
            if text[i] in "([{⟨":
                start = i if depth == 0 else start
                depth += 1
            elif text[i] in ")]}⟩":
                depth -= 1
                if depth == 0:
                    out.append((start, i + 1))
            i += 1
    return out


def symbolic(text):
    """Whether the top level of `text` holds no words, only symbols, variables, labels and function names."""
    top = outside(text)
    return all(text[m.end():m.end() + 1] == "(" for m in re.finditer(r"[^\W\d_]{2,}", top))


def big_op(text):
    """"the sum of b over all R" (all of `text`) as {sign, body, below, above, words}: R is "x ∈ S", "elements x of S",
    "members x of S" or "pairs x in S" with S symbolic (`symbolic`); below is "x ∈ S", or "j = 0" with m above for a range
    {0, …, m} or {0, 1, …, m}. None for any other text, or when the parts do not give `text` back."""
    lead = next((w for w in BIG_OPS if text.startswith(w)), None)
    if not lead:
        return None
    rest = text[len(lead):]
    over = re.search(r" over all ", outside(rest))
    if not over or not rest[:over.start()].strip():
        return None
    body, where = rest[:over.start()], rest[over.end():]
    icc = re.fullmatch(r"(\S+) ∈ ℕ with (.+) ≤ (\S+) ≤ (.+)", where, re.S)
    if icc and icc[1] == icc[3] and not re.search(r"[()\[\]{}⟨⟩,]", icc[1]) and symbolic(icc[2]) and symbolic(icc[4]) \
            and " ≤ " not in outside(icc[2]) + outside(icc[4]):
        # "over all k ∈ ℕ with 1 ≤ k ≤ 35" (FinSumIcc): "k = 1" below the sign and 35 above it, as in a paper.
        op = {"sign": BIG_OPS[lead], "body": body, "below": f"{icc[1]} = {icc[2]}", "above": icc[4],
              "words": "over all " + where}
        return op if f"{lead}{body} {op['words']}" == text else None
    for pattern, words in RANGES:
        m = pattern.fullmatch(where)
        if m:
            break
    else:
        return None
    var, s = m[1], m[2]
    if re.search(r"[()\[\]{}⟨⟩,]", var) or not symbolic(s):
        return None
    lim = re.fullmatch(r"\{0, (1, )?…, (.+)\}", s, re.S) if words == "{} ∈ {}" else None
    if lim and all_groups(s) == [(0, len(s))] and "," not in outside(lim[2]):
        below, above, back = f"{var} = 0", lim[2], f"{var} ∈ {{0, {lim[1] or ''}…, {lim[2]}}}"
    else:
        below, above, back = f"{var} ∈ {s}", None, words.format(var, s)
    op = {"sign": BIG_OPS[lead], "body": body, "below": below, "above": above, "words": "over all " + back}
    # Putting the words back: the sign's words, the body, and the range as the title keeps it.
    if f"{lead}{body} {op['words']}" != text:
        return None
    return op


def plain_powers(text):
    """text with each raised exponent, innermost first, written after ^: bracketed unless it is one name or number."""
    while True:
        new = re.sub(r"<sup>((?:(?!</?sup>).)*)</sup>",
                     lambda m: "^" + (m[1] if re.fullmatch(r"\w+", m[1]) else f"({m[1]})"), text, flags=re.S)
        if new == text:
            return new
        text = new


def show_op(op, display):
    """∑ or ∏ with its range: below and above the sign in a displayed formula, else at its side; the title gives the
    range in words. Then a thin space and the body (a single term, or bracketed: the reading's own `tight`), unless
    the body is None (set as cases after it: `op_before_cases`)."""
    above = f'<span class="above">{notation(op["above"], display, False)}</span>' if op["above"] else ""
    below = f'<span class="below">{notation(op["below"], display, False)}</span>'
    sign = f'<span class="sign">{op["sign"]}</span>'
    # Plain text: a raised exponent is written with ^, 2<sup>n</sup> as 2^n and 2<sup>n + 1</sup> as 2^(n + 1), not
    # 2n.
    title = escape(re.sub(r"\*", "", plain_powers(op["words"])), quote=True)
    if display:
        shown = f'<span class="bigop big" title="{title}">{above}{sign}{below}</span>'
    else:
        shown = f'<span class="bigop" title="{title}">{sign}<span class="limits">{above}{below}</span></span>'
    return shown if op["body"] is None else f"{shown} {notation(op['body'], display, False)}"


def op_before_cases(before, after):
    """A displayed formula "L = the sum of (case analysis) over all R" (`nested_cases`: `before` ends with the sum's
    words, `after` is its range): (L =, the ∑ with its range) to set the cases after, else None."""
    for lead in BIG_OPS:
        words = lead.rstrip()
        if before.endswith(" " + words) and BARE_OP.search(outside(before) + " "):
            op = big_op(f"{lead}(□) {after}")
            if op and op["body"] == "(□)":
                return typeset(before[:-len(words)].rstrip(), True), show_op({**op, "body": None}, True)
    return None


def notation(text, display=False, whole=True):
    """`text` as HTML (`typeset_plain`), with sums and products as ∑ and ∏ (`big_op`) and f((i ↦ e)) as f(i ↦ e).
    A sum without brackets reaches to the end: in a whole line or formula (`whole`), one that is the whole right side
    of a relation sign (`drop_brackets`) to the end of its sentence; the body of a function "x ↦ …" to its closing
    bracket."""
    top = outside(text)
    bare = (BARE_OP if whole else BARE_IN_GROUP).search(top)
    if bare:
        start = bare.start(1)
        end = re.search(r"\.(?=\s|$)", top[start:])
        end = start + end.start() if end else len(text.rstrip())
        op = big_op(text[start:end])
        if op:
            return notation(text[:start], display) + show_op(op, display) + notation(text[end:], display)
    out, pos = [], 0
    for a, b in all_groups(text):
        out.append(typeset_plain(text[pos:a]))
        group, inner = text[a:b], text[a + 1:b - 1]
        op = big_op(inner) if group[0] == "(" else None
        lam = inner[1:-1] if group[0] == "(" and one_group(inner) else None
        if op:
            shown = show_op(op, display)
            out.append(shown if FREE_AFTER.match(text[b:]) else f"({shown})")
        elif (lam is not None and CALL_BEFORE.search(text[:a]) and " ↦ " in outside(lam)
              and "," not in outside(lam)):
            out.append(f"({notation(lam, display, False)})")   # f((i ↦ e)): the call's brackets are the function's
        else:
            out.append(escape(group[0]) + notation(inner, display, False) + escape(group[-1]))
        pos = b
    out.append(typeset_plain(text[pos:]))
    return "".join(out)


def nested_cases(core):
    """A displayed formula "L R w (case analysis) w′" with one relation sign R whose right side holds exactly one
    case analysis among its top-level bracket groups (the maximum of (…) over all blocks), as (L R w, rows, w′);
    else None. The brackets around the whole right side are left out first (`unbracketed`)."""
    signs = list(RELATION_SIGN.finditer(outside(core)))
    if len(signs) != 1:
        return None
    cut = signs[0].start() + 1
    sign, rest = unbracketed(core[cut:]).split(" ", 1)
    found = [(a, b, case_rows(rest[a:b])) for a, b in top_groups(rest)]
    found = [f for f in found if f[2]]
    if len(found) != 1:
        return None
    a, b, rows = found[0]
    if rest[b:] and not rest[b:].startswith(" "):   # applied or raised ((…)(y), (…)²): not set as cases
        return None
    return f"{core[:cut]}{sign} {rest[:a]}".rstrip(), rows, rest[b:].lstrip()


def case_table(rows, last=""):
    """The rows of a case analysis after a brace, one case per line."""
    body = "".join(f"<tr><td>{typeset(v, True)}</td><td>{typeset(w, True)}{last if k == len(rows) - 1 else ','}</td></tr>"
                   for k, (v, w) in enumerate(rows))
    # The brace spans the lines the cases take; a long condition wraps at about 75 characters (34em).
    lines = sum(max(1, -(-len(re.sub(r"</?sup>|\*", "", w)) // 75)) for _, w in rows)
    return (f'<span class="brace" style="transform:scaleY({0.8 * lines + 0.2:.1f})">{{</span>'
            f'<table>{body}</table>')


def display_cases(text):
    """A case analysis set as cases, one per line with a brace, as in a paper; `text` ends with its period. A long
    left side stands on a line of its own, the cases below it."""
    left, rows = cases(text[:-1])
    if len(re.sub(r"</?sup>|\*", "", left)) > 40:
        return (f'<div class="display broken"><div>{typeset(left, True)} =</div>'
                f'<div class="case-row">{case_table(rows, ".")}</div></div>')
    return f'<div class="display cases"><span>{typeset(left, True)} =</span>{case_table(rows, ".")}</div>'


def typeset_line(line):
    """A line of a reading as [(kind, text)]: "display" a long formula, "cases" an equation whose right side is a
    case analysis (set as cases without its brackets and ", and", which `cases` checks it can put back), "inline" the
    rest, where a formula that is a whole sentence loses the brackets around its right side (`drop_brackets`, also
    checked). Together the texts, with what was left out put back, are the line."""
    pieces, inline, original = [], "", ""   # original: the inline text as checked
    for s in sentences(line):
        body, tail = s.rstrip(), s[len(s.rstrip()):]
        mark = re.match(r"\*Setting [A-Z]\.\* ", body)   # a statement's leading setting mark stays inline
        if mark:
            inline, original, body = inline + mark[0], original + mark[0], body[mark.end():]
        lead = next((l for l in DISPLAY_LEADS if body.startswith(l)), "")
        core_ = body[len(lead):-1] if body.endswith(".") else None
        if core_ is not None and formula(core_) and (cases(core_) or len(re.sub(r"</?sup>|\*", "", core_)) >= DISPLAY_MIN):
            pieces.append(("inline", inline + lead.rstrip(), original + lead.rstrip()))
            pieces.append(("cases" if cases(core_) else "display", core_ + ".", core_ + "."))
            inline = original = ""
        elif core_ is not None and formula(core_):
            inline, original = inline + lead + drop_brackets(core_) + "." + tail, original + body + tail
        else:
            inline, original = inline + body + tail, original + body + tail
    pieces.append(("inline", inline, original))
    pieces = [(kind, shown, text) for kind, shown, text in pieces if text.strip()]
    if " ".join(" ".join(text.split()) for _, _, text in pieces) != " ".join(line.split()):
        raise ValueError(f"The layout of a reading changed its text: {line}")
    return [(kind, shown) for kind, shown, _ in pieces]


def reading(body, rules=None):
    """The saved Markdown body: paragraphs, each a line of text and possibly nested bullets. An item at the left
    margin of an inductive type's entry may begin with its constructor's name (“- `insert`: …”, glossary.py): shown as
    code, then the project's description of it from `rules` ({name: description}) where there is one."""
    def one(line, wrap):
        shown = {"display": display, "cases": display_cases}
        return "".join(shown[kind](t) if kind in shown else (f"<p>{typeset(t)}</p>" if wrap else typeset(t))
                       for kind, t in typeset_line(line))
    blocks = []
    for paragraph in body.split("\n\n"):
        html, depth = [], 0
        for line in paragraph.split("\n"):
            stripped = line.lstrip(" ")
            if not stripped.startswith("- "):
                html.append(one(line, True) or "<p></p>")
                continue
            level = (len(line) - len(stripped)) // 2 + 1
            if level > depth:
                html.append("<ul><li>")
            else:
                html.append("</li></ul>" * (depth - level) + "</li><li>")
            depth = level
            name = throughout.RULE_NAME.match(stripped) if level == 1 else None
            if name:
                note = (rules or {}).get(name[1], "")
                note = re.sub(r"[*]([^*]+)[*]", r"<em>\1</em>", escape(note, quote=False))
                html.append(f'<span class="rule"><code>{escape(name[1])}</code>'
                            + (f' <span class="rule-note">{note}</span>' if note else "") + "</span> ")
                html.append(one(stripped[name.end():], False))
                continue
            html.append(one(stripped[2:], False))
        html.append("</li></ul>" * depth)
        blocks.append("".join(html))
    return "\n".join(blocks)


def label_anchor(const):
    return "label-" + anchor_name(const)


def with_plurals(labels):
    """The labels {words: constant} with their plurals and the italic words of their negations (“does not *have* …”),
    as the readings make them for the page in hand."""
    from selector import label_negation, label_plural
    out = dict(labels)
    for l, c in labels.items():
        out.setdefault(label_plural(c, l), c)
        negated = (label_negation(l) or (None, None))[1]
        if negated:
            out.setdefault(negated, c)
    return out


def link_labels(html, labels, defined=frozenset(), skip=None):
    """Each italic label names its Lean constant on hover. It links to the label's definition when the page reads
    it (the glossary), else to the page's label table; `skip` is a definition's own label."""
    by_text = {escape(l, quote=False): c for l, c in labels.items()}

    def one(m):
        c = by_text.get(m[1])
        if c is None:
            return m[0]
        if c == skip:
            return f'<em title="{escape(c)}">{m[1]}</em>'
        owner = defined.get(c, c) if isinstance(defined, dict) else c
        target = def_anchor(owner) if c in defined else label_anchor(c)
        return f'<a class="label" href="#{target}" title="{escape(c)}"><em>{m[1]}</em></a>'
    return re.sub(r"<em>([^<]+)</em>", one, html)


def setting_anchor(letter):
    return f"throughout-{letter.lower()}"


def shown_reading(r):
    """The reading as shown: a leading setting mark links to the setting, and the full text is one click away."""
    if not r["setting"]:
        return reading(r["body"])
    letter = r["setting"]
    mark = f"<em>Setting {letter}.</em>"
    html = reading(r["shown"])
    if not html.startswith("<p>" + mark):
        raise ValueError(f"Unexpected rendering of the mark of Setting {letter}")
    html = html.replace(mark, f'<a class="mark" href="#{setting_anchor(letter)}">Setting {letter}.</a>', 1)
    return (f'{html}<details class="full"><summary>Full statement, with Setting {letter} in place</summary>'
            f'<div class="reading">{reading(r["body"])}</div></details>')


def title_of(doc, described):
    """A short title: the bold opening of the docstring, else the one the project's description gives."""
    m = re.match(r"\*\*(.+?)\.?\*\*", doc)
    if m:
        return m[1]
    return described.get("title") if described else None


def status(summary, key):
    """The log's summary line, split into the sidebar's count and the footer's tests."""
    m = re.fullmatch(r"\w+: (\d+)/(\d+) readings checked(?:; (\d+) without a reading)?"
                     r"(?:; (\d+)/(\d+) negative controls rejected (by the kernel|as expected))?"
                     r"(?:; (\d+)/(\d+) variants accepted by the kernel)?"
                     r"; (\d+)/(\d+) random trees recovered", summary)
    if not m:
        raise ValueError(f"Unexpected summary line in the check log: {summary}")
    side = f"{m[1]} of {m[2]} statement{'s' if m[2] != '1' else ''} checked by Lean"
    foot = (f"Ambiguity test: {m[9]} of {m[10]} random sentences made from the same rules parse back to their own "
            "tree and to no other.")
    if m[4]:
        foot += (f" Negative controls: {m[4]} of {m[5]} edits of {edited(key, 'reading')} "
                 "that change its meaning still parse, and the kernel rejects each of them (see the end of the page)."
                 if m[6] == "by the kernel" else
                 f" Negative controls: {m[4]} of {m[5]} edits of {edited(key, 'reading')} that change its meaning are "
                 "rejected by Lean as expected (see the end of the page).")
    if m[7]:
        foot += (f" Variants: {m[7]} of {m[8]} rewordings of {edited(key, 'reading')} are accepted by the kernel "
                 "as the statement they are checked against (see the end of the page).")
    return side, foot, int(m[1]), int(m[2])


def article(r, labels, defined=frozenset()):
    anchor = r["anchor"]
    title = r["title"]
    label = escape(title) if title else f'<code>{escape(r["short"])}</code>'
    toc = f'<a href="#{anchor}"><span>·</span>{label}</a>'
    same = "".join(f'<a href="#{o["anchor"]}"><code>{escape(o["short"])}</code></a>' for o in r["same_as"])
    same = (f'<p class="same">Word for word the same as {same}. The two Lean statements are written differently '
            '(compare them under “Lean statement”), and the kernel accepted this one text for both: they state the '
            'same proposition.</p>') if same else ""
    if r["described"]:
        where, described = r["described"]["where"], r["described"]["html"]
        doc_in_lean = r["doc"]
    elif r["doc"]:
        where = f'docstring, <a href="{escape(r["url"])}">{escape(place(r["path"]))}, line {r["line"]}</a>'
        described = f"<blockquote><p>{code(r['doc'])}</p></blockquote>"
        doc_in_lean = ""
    else:
        where, described, doc_in_lean = "", '<p class="missing">The project has no description of this declaration.</p>', ""
    doc = f'<p class="doc"><span>Docstring.</span> {code(doc_in_lean)}</p>' if doc_in_lean else ""
    expanded = ""
    if r["expanded"]:
        const, text = r["expanded"]
        expanded = (f'<p class="hint">With <a href="#{label_anchor(const)}-body"><code>{escape(const)}</code></a> written '
                    f'out by its definition. The kernel checked that this is the same statement:</p>'
                    f'<pre><code>{escape(text)}</code></pre>')
    unfolded = ""
    if r["unfolded"]:
        names = ", ".join(f'<a href="#unfolded"><code>{escape(c)}</code></a>' for c in r["unfolded"])
        unfolded = f'<p class="hint">The IR statement shows the body of {names}.</p>'
    locator = escape(r["heading"]) if r["heading"] else f'<code>{escape(r["short"])}</code>'
    panel = (r["described"] or {}).get("panel") or NAME
    html = f'''<article id="{anchor}" aria-labelledby="{anchor}-title">
  <h2 id="{anchor}-title"><span class="locator">{locator}</span>{f' <span class="title">{escape(title)}</span>' if title else ""}</h2>
  <section class="form paper" aria-label="As the project describes it">
    <h3 class="form-label">In {escape(panel)} <span class="where">{where}</span></h3>
    {described}
  </section>
  <section class="form ir" aria-label="IR statement">
    <h3 class="form-label">IR statement <span class="chips" title="The saved text has exactly one parse, it is the tree selected from the Lean export, and the kernel accepts it as the declaration's type.">checked by Lean</span></h3>
    <div class="reading" data-declaration="{escape(r["name"])}">{link_labels(shown_reading(r), labels, defined)}</div>
    {same}
  </section>
  <details class="form lean" aria-label="Lean statement"{OPEN}>
    <summary><span class="form-label">Lean statement</span> <code class="name">{escape(r["short"])}</code></summary>
    <div class="source"><code class="name">{escape(r["name"])}</code>{doc}<pre><code>{escape(r["signature"])}</code></pre>
      <a href="{escape(r["url"])}">{escape(place(r["path"]))}, line {r["line"]}</a>
      {expanded}
      {unfolded}
      <p class="hint">The IR statement in Lean, as the checker recovered it from the English. The kernel checked that it
      is definitionally equal to the declaration's whole type, including arguments declared earlier in the file by
      <code>variable</code>, or equivalent to it by a <code>push_cast</code> or <code>norm_cast</code> proof that only moves type conversions,
      which the kernel checks too.</p>
      <pre><code>{escape(r["term"])}</code></pre></div>
  </details>
</article>'''
    return toc, html


def definitions_section(definitions, glossary_labels, labels, defined, rev, first, terms=None, paper=None,
                        meanings=None):
    """The readings of the definitions of a page's labels: folded after the statements, or, for a page that reads
    them first (`[web] definitions_first`), open before them in the order of the Lean file. The constructors and
    fields of a type on the page are shown inside that type's entry, folded: each is checked, but says little more
    than the type's own reading. `paper(constant)` gives the paper's definition of the notion ({"where", "html"}, or
    None), shown above the reading as the statements show the paper's statement. An item of an inductive property's
    entry may show its constructor's name and, from `meanings` (the project's label lexicon), its description."""
    terms = terms or {}
    meanings = meanings or {}
    # A definition may use labels that occur only inside definitions; the glossary page names them.
    glabels = {**with_plurals(glossary_labels), **labels}
    consts = {d[1] for d in definitions}
    parts = {}
    for d in definitions:
        if d[5] and d[5][1] in consts:
            parts.setdefault(d[5][1], []).append(d)

    sources = {}
    quoted_of = {d[1]: paper(d[1]) for d in definitions} if paper else {}

    def lean_block(const, path, line):
        """The definition's Lean source and the proposition the checker recovered from its reading, folded."""
        if path not in sources:
            sources[path] = Path(path).read_text().splitlines()
        lines = sources[path]
        start = declaring_line(lines, line - 1)
        code = declaration_source(lines, start)
        doc = docstring(lines, start)
        doc = f'<p class="doc"><span>Docstring.</span> {escape(doc)}</p>' if doc else ""
        term = terms.get(const)
        checked = (f'''<p class="hint">The reading in Lean, as the checker recovered it from the English. The kernel
              checked it against what Lean says the constant is: its definition unfolded once, the equations of a
              definition by cases, or the type of a constructor.</p>
              <pre><code>{escape(term)}</code></pre>''' if term else "")
        return f'''
            <details class="form lean" aria-label="Lean definition"{OPEN}>
              <summary><span class="form-label">Lean definition</span> <code class="name">{escape(const.rsplit(".", 1)[-1])}</code></summary>
              <div class="source"><code class="name">{escape(const)}</code>{doc}<pre><code>{escape(code)}</code></pre>
              <a href="{escape(source_url(path, line, rev))}">{escape(place(path))}, line {line}</a>
              {checked}</div>
            </details>'''

    def entry(d, inner=""):
        label, const, body, path, line, _, shown_body, letter = d
        rules = {n: meanings.get(f"{const}.{n}", "") for n in throughout.RULE_NAME.findall(body)}
        html = reading(shown_body, rules)
        if letter:   # a leading setting mark links to the setting, and the full text is one click away
            mark = f"<em>Setting {letter}.</em>"
            if not html.startswith("<p>" + mark):
                raise ValueError(f"Unexpected rendering of the mark of Setting {letter}")
            html = (html.replace(mark, f'<a class="mark" href="#{setting_anchor(letter)}">Setting {letter}.</a>', 1)
                    + f'<details class="full"><summary>Full definition, with Setting {letter} in place</summary>'
                    f'<div class="reading">{reading(body, rules)}</div></details>')
        shown = f'<div class="reading">{link_labels(html, glabels, defined, skip=const)}</div>'
        quoted = quoted_of.get(const)
        if quoted:
            shown = f'''<section class="form paper" aria-label="The paper's definition">
              <h4 class="form-label">In the paper <span class="where">{quoted["where"]}</span></h4>
              {quoted["html"]}
            </section>
            <section class="form ir" aria-label="IR definition">
              <h4 class="form-label">IR definition <span class="chips">checked by Lean</span></h4>
              {shown}
            </section>'''
        return f'''<div class="definition" id="{def_anchor(const)}">
            <h3><em>{escape(label)}</em> <code>{escape(const)}</code></h3>
            {shown}{lean_block(const, path, line)}{inner}
          </div>'''

    def named(ds):
        words = [f"<em>{escape(d[0])}</em>" for d in ds]
        return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]

    entries = []
    for d in definitions:
        if d[5] and d[5][1] in consts:
            continue
        inner = ""
        if d[1] in parts:
            ctors = [m for m in parts[d[1]] if m[5][0] == "constructor"]
            fields = [m for m in parts[d[1]] if m[5][0] == "field"]
            what = ([f"constructor{'s' if len(ctors) > 1 else ''} {named(ctors)}"] if ctors else []) + \
                   ([f"field{'s' if len(fields) > 1 else ''} {named(fields)}"] if fields else [])
            inner = (f'''
            <details class="parts"><summary>Its {" and its ".join(what)}</summary>
            {"".join(entry(m) for m in parts[d[1]])}
            </details>''')
        entries.append(entry(d, inner))
    where = (" that the statements below use, directly or through other definitions, in the order of the Lean files "
             "and their lines: in one file Lean declares a constant before any use, but a definition may use a label of "
             "another file that comes later here" if first else ", read like the statements above")
    paper_hint = (" Where the paper defines the notion a label names, its definition is quoted above the reading "
                  "(“In the paper”), as the project copied it; neither the tool nor Lean checks the quotation."
                  if any(quoted_of.values()) else "")
    rule_hint = (" An item of the entry of an inductive property may begin with its constructor's name in Lean, in code, and"
                 " the project's description of it where the project gives one; neither is part of the reading, and"
                 " the checker takes them out before it reads the entry."
                 if any(throughout.RULE_NAME.search(d[2]) for d in definitions) else "")
    setting_hint = (" A definition that begins with “Setting A.” begins with the sentences of Setting A, listed under"
                    " “Throughout”; the checker puts them in place of the mark."
                    if any(d[7] for d in definitions) else "")
    return f'''<details class="definitions folded" id="definitions"{" open" if first or OPEN else ""}>
          <summary><h2 id="definitions-title">Definitions of the labels ({len(entries)})</h2></summary>
          <p class="hint">The checked definitions of the labels of {escape(NAME)}{where}. A label without one is
          not here; the table of labels links its Lean source where it can. A definition
          reads like a statement that opens with “By definition,” (“By definition, … if and only if …”, “By definition, … = …”, or “By definition, … if and only if the following holds.”); Lean checks it against a theorem that states the
          definition unfolded once and is proved by Iff.rfl or rfl. A structure of propositions reads the same way, its
          fields being the conditions; a structure of data reads an element made by its constructor and the value of
          each field on it, which Lean checks by rfl; another structure or inductive type reads what makes an element
          of it (its constructor's type, which Lean checks). Constructors and fields are folded under their type: a
          field that is a proof reads its statement, the constructor and data fields of a structure of data point to its
          entry, and a constructor of another type reads what it takes and makes. Mathlib's and Lean's constants are not read here;
          the label table links their sources.{paper_hint}{rule_hint}{setting_hint}</p>
          {"".join(entries)}
        </details>'''


def build_page(key, order, rev, describer, defs, expanded):
    from selector import use_page
    use_page(key)
    page = READINGS / f"{key}.md"
    page_bytes = page.read_bytes()
    found = checked(key, page_bytes)
    if found is None:
        raise ValueError(f"No check log records a pass for the current {key} page")
    summary, terms, part = found
    side, tests, good, total = status(summary, key)
    items, labels, unread, settings = sections(page_bytes.decode())
    labels = with_plurals(labels)
    entries = {e.name: e for e in inventory(key)}
    unfold = table("Unfold.tsv")
    sources, rows = {}, []
    for name, body, line, shown, letter in items:
        e = entries[name]
        if e.line != line:
            raise ValueError(f"{name}: the page says line {line}, the source has it at line {e.line}")
        if e.path not in sources:
            sources[e.path] = e.path.read_text().splitlines()
        lines = sources[e.path]
        short = name.rsplit(".", 1)[-1]
        sig = signature(lines, line - 1, short)
        doc = docstring(lines, line - 1)
        # The plugin's description, else the paper's statement (Papers/<page>.json), else the docstring.
        described = (describer.describe(key, e) if describer and hasattr(describer, "describe")
                     else papers.describe(key, e))
        heading = (describer.heading(e) if describer and hasattr(describer, "heading")
                   else papers.heading(key, e))
        rows.append({"name": name, "short": short, "heading": heading, "body": body, "shown": shown, "setting": letter,
                     "line": line, "path": e.path, "url": source_url(e.path, line, rev),
                     "signature": sig, "doc": doc, "described": described,
                     "title": title_of(doc, described),
                     "term": terms.pop(name), "expanded": expanded.get(name),
                     "unfolded": [u["definition"] for u in unfold
                                  if re.search(rf"(?<![\w.]){re.escape(u['definition'])}(?![\w.])", sig)]})
    if terms:
        raise ValueError(f"{key}: the log checks declarations missing from the page: {sorted(terms)}")
    seen = {}
    for r in rows:
        base = r["short"].replace("_", "-")
        seen[base] = seen.get(base, 0) + 1
        r["anchor"] = base if seen[base] == 1 else f"{base}-{seen[base]}"
    for i, r in enumerate(rows):
        r["same_as"] = [o for o in rows[:i] if o["body"] == r["body"]]
    k = order.index(key)
    pager = "".join([f'<a href="{order[k - 1]}.html">← {order[k - 1]}</a>' if k else "<span></span>",
                     '<a href="index.html">All pages</a>',
                     f'<a href="{order[k + 1]}.html">{order[k + 1]} →</a>' if k + 1 < len(order) else "<span></span>"])
    nav, articles = [], []
    definitions, glossary_labels, glossary_settings = glossary(key)
    # The glossary's settings are lettered after the statements' (glossary.py): one Throughout section shows both.
    if set(settings) & set(glossary_settings):
        raise ValueError(f"{key}: a setting of the statements and one of the definitions have the same letter; "
                         "run glossary.py again after reader.py")
    if settings or glossary_settings:
        nav.append('<a href="#throughout"><span>∀</span>Throughout</a>')
    # The paper's definition of a label's notion: the plugin's, else Papers/<page>.json (or another page's file).
    paper = ((lambda c: describer.define(key, c)) if describer and hasattr(describer, "define")
             else (lambda c: papers.define(key, c)))
    # A label links to its definition; the constructor and data fields of a structure of data link to the structure's
    # entry, which states them (their own entries only point there).
    defined = {d[1]: (d[5][1] if d[5] and POINTER in d[2] else d[1]) for d in definitions}
    first = bool(definitions) and (DEFINITIONS_FIRST is True or key in (DEFINITIONS_FIRST or []))
    if first:
        # The order of the Lean file, which declares a constant before any use; a structure before its constructor.
        definitions = sorted(definitions, key=lambda d: (str(d[3]), d[4], len(d[1])))
        nav.append('<a href="#definitions"><span>≡</span>Definitions of the labels</a>')
        articles.append(definitions_section(definitions, glossary_labels, labels, defined, rev, first, glossary_terms(key),
                                            paper, label_meanings(key)))
    for r in rows:
        toc, html = article(r, labels, defined)
        nav.append(toc)
        articles.append(html)
    if unread:
        nav.append('<a href="#unread"><span>–</span>Without an IR statement</a>')
        items_html = "".join(f"<li><code>{escape(n)}</code>: {escape(why)}</li>" for n, why in unread)
        articles.append(f'''<section class="setting" id="unread" aria-labelledby="unread-title">
          <h2 id="unread-title">Declarations without an IR statement</h2>
          <p class="hint">These declarations of the page have no checked IR statement yet, for the reason given.</p>
          <ul>{items_html}</ul>
        </section>''')
    shown_defs = [u for u in unfold if any(u["definition"] in r["unfolded"] for r in rows)]
    if shown_defs:
        nav.append('<a href="#unfolded"><span>↧</span>Definitions shown by their bodies</a>')
        blocks = []
        for u in shown_defs:
            c = u["definition"]
            if c not in defs:
                raise ValueError(f"No source for the unfolded definition {c}")
            path, line = defs[c]
            text = definition_text(path.read_text().splitlines(), line - 1)
            blocks.append(f'''<div class="definition" id="{label_anchor(c)}-body">
            <h3 class="def-name"><code>{escape(c)}</code></h3>
            <p class="hint">{escape(u["why the reader needs its body"])}</p>
            <pre><code>{escape(text)}</code></pre>
            <p class="hint"><a href="{escape(source_url(path, line, rev))}">{escape(place(path))}, line {line}</a></p>
          </div>''')
        articles.append(f'''<details class="definitions folded" id="unfolded">
          <summary><h2 id="unfolded-title">Definitions shown by their bodies ({len(shown_defs)})</h2></summary>
          <p class="hint">The type of some theorems above is a name for a proposition. Their IR statements read the
          proposition that the name stands for, and the kernel unfolds the name when it compares the two.</p>
          {"".join(blocks)}
        </details>''')
    found_controls = [c for c in controls(part) if c[3] != "accepted"]
    variants = [c for c in controls(part) if c[3] == "accepted"]
    names = control_declarations(key)
    what = f"<code>{escape(names[0])}</code>" if len(names) == 1 else "its declaration"

    def against(a):
        return f" (checked against <code>{escape(a)}</code>)" if a else ""
    if found_controls:
        nav.append('<a href="#controls"><span>✗</span>Negative controls</a>')
        blocks = "".join(f'''<div class="definition">
            <h3>{escape(t)}</h3>
            <div class="reading control">{link_labels(reading(english), labels)}</div>
            <p class="hint">{"One parse. " if o != "no unique parse" else ""}{f"Rejected by the kernel: the proposition it reads is not the type of {what}." if o == "kernel: statement mismatch" and not a else escape(o)}{against(a)}</p>
          </div>''' for t, english, o, _, a in found_controls)
        articles.append(f'''<details class="definitions folded" id="controls">
          <summary><h2 id="controls-title">Negative controls ({len(found_controls)})</h2></summary>
          <p class="hint">Each text below is {edited(key, "IR statement")} with one edit that
          changes its meaning. {KERNEL_REJECTS if all(c[3] == "kernel mismatch" for c in found_controls) else LEAN_REJECTS}</p>
          {blocks}
        </details>''')
    if variants:
        nav.append('<a href="#variants"><span>✓</span>Variants</a>')
        blocks = "".join(f'''<div class="definition">
            <h3>{escape(t)}</h3>
            <div class="reading control">{link_labels(reading(english), labels)}</div>
            <p class="hint">{escape(o[:1].upper() + o[1:])}{against(a)}.</p>
          </div>''' for t, english, o, _, a in variants)
        articles.append(f'''<details class="definitions folded" id="variants">
          <summary><h2 id="variants-title">Variants ({len(variants)})</h2></summary>
          <p class="hint">Each text below is {edited(key, "IR statement")} worded differently. Each parses, and the
          kernel accepts it as the statement of the same declaration, or of the one it names: a test of how the scope
          conventions read.</p>
          {blocks}
        </details>''')
    if definitions and not first:
        nav.append('<a href="#definitions"><span>≡</span>Definitions of the labels</a>')
        articles.append(definitions_section(definitions, glossary_labels, labels, defined, rev, first, glossary_terms(key),
                                            paper, label_meanings(key)))
    # The readings' labels, and the labels that occur only inside the definitions of labels.
    page_labels = sections(page_bytes.decode())[1]
    only_in_definitions = {l: c for l, c in glossary_labels.items() if c not in set(page_labels.values())}
    used = sorted({**page_labels, **only_in_definitions}.items(), key=lambda x: x[0].lower())
    # The implicit parameters that a label shows (Export.lean, `shownImplicits`), read off the checked P′, where the
    # Lean side passes them by name: `ir_named% c [D, _] …`.
    implicit = {}
    for t in (r["term"] for r in rows):
        for c, ps in re.findall(r"ir_named% (\S+) \[([^\]]*)\]", t):
            for q in (q.strip().strip("«»") for q in ps.split(",")):
                if q != "_" and q not in implicit.setdefault(c, []):
                    implicit[c].append(q)
    if used:
        nav.append('<a href="#labels"><span>≔</span>Labels</a>')
        rows_html = []
        meanings = label_meanings(key)
        with_meaning = any(c in meanings for _, c in used)
        meaning_head = '<th scope="col">Meaning</th>' if with_meaning else ""
        meaning_hint = (" The meaning, where the project gives one, says in words what the label stands for; it is the "
                        "project's own description, which Lean does not check." if with_meaning else "")
        for label, c in used:
            link = ""
            if c in defs:
                path, line = defs[c]
                link = f'<a href="{escape(source_url(path, line, rev))}">{escape(place(path))}, line {line}</a>'
            if c in defined:
                link = f'<a href="#{def_anchor(c)}">IR definition</a> · ' + link
            if c in CHARACTERIZED and CHARACTERIZED[c] in order:
                link += (f'<br>What it is: <a href="{CHARACTERIZED[c]}.html">a characterization checked by Lean</a>')
            shown_c = escape(c).replace(".", ".<wbr>")
            note = ""
            if implicit.get(c):
                ps = implicit[c]
                note = (f'<br><span class="implicit">shows the implicit argument{"s" if len(ps) > 1 else ""} '
                        + ", ".join(f"<code>{escape(q)}</code>" for q in ps) + "</span>")
            words = re.sub(r"[*]([^*]+)[*]", r"<em>\1</em>", escape(meanings.get(c, ""), quote=False))
            meaning = f"<td>{words}</td>" if with_meaning else ""
            rows_html.append(f'<tr id="{label_anchor(c)}"><td><em>{escape(label)}</em></td>{meaning}'
                             f'<td><code>{shown_c}</code>{note}</td><td>{link}</td></tr>')
        articles.append(f'''<details class="definitions folded labels" id="labels">
          <summary><h2 id="labels-title">Labels ({len(used)})</h2></summary>
          <p class="hint">Each label in italics stands for one Lean constant, named in the project's words or, where it
          gives none, by a fixed rule from the constant's name. The label is a name, not a definition: what the
          constant means is its Lean definition, linked here at the pinned commit where the source has a declaring
          line for it. A label's arguments are the constant's
          explicit arguments in Lean's order, together with any implicit argument that Lean cannot recover from them;
          the table names those. The table also lists the labels that occur only in the definitions of labels.{meaning_hint}</p>
          <table class="label-table"><thead><tr><th scope="col">Label</th>{meaning_head}<th scope="col">Lean constant</th><th scope="col">Definition</th></tr></thead>
          <tbody>{"".join(rows_html)}</tbody></table>
        </details>''')
    setting = ""
    if settings or glossary_settings:
        blocks = []
        glabels = {**with_plurals(glossary_labels), **labels}
        for letter, text in [*settings.items(), *glossary_settings.items()]:
            words = labels if letter in settings else glabels
            blocks.append(f'''<div class="ir-setting" id="{setting_anchor(letter)}">
            <h3>Setting {letter}</h3>
            <div class="reading">{link_labels(reading(text), words, defined)}</div>
          </div>''')
        which = ("A statement or a definition" if settings and glossary_settings
                 else "A statement" if settings else "A definition")
        setting = f'''<section class="setting throughout" id="throughout" aria-labelledby="throughout-title">
          <h2 id="throughout-title">Throughout</h2>
          <p class="hint">{which} that begins with “Setting A.” begins with these sentences.</p>
          {"".join(blocks)}
        </section>'''
    meta = PAGES[key]
    # A summary of the conventions, then the project's own (`[web] conventions`), which are few and specific to it, so
    # that a reader of the page (and a review, which reads this summary: Rounds/extract.py) meets them without
    # following the link; all of them are on the conventions page (build_conventions).
    conventions = (TEMPLATES / "conventions-summary.html").read_text() + (
        (BASE / WEB_CONFIG["conventions"]).read_text().rstrip("\n") + "\n" if "conventions" in WEB_CONFIG else "") + (
        '            <li><a href="conventions.html">All the conventions</a>: sentences and binders, labels, numbers and '
        "Lean's conventions, notation, case analyses, and types, structures and inductive definitions"
        + (", and this project's own" if "conventions" in WEB_CONFIG else "") + ".</li>\n")
    quoted = getattr(describer, "QUOTED", None) or "the project's Lean files"
    if describer and hasattr(describer, "quotations"):   # the plugin says where its quotations come from
        quotations = describer.quotations(key)
    else:
        at = ("at the pinned commit" if COMMIT else f"at commit {LINK_COMMIT[:7]}" if LINK_URL else "in the working tree")
        quotations = (f"The quotations under “In {escape(NAME, quote=False)}” are read from {escape(quoted, quote=False)} "
                      f"{at}; they are not checked by Lean.")
        if not (describer and hasattr(describer, "describe")) and papers.quotations(key):
            quotations += " " + papers.quotations(key)
    html = Template((TEMPLATES / "template.html").read_text()).substitute(
        conventions=conventions, name=escape(NAME, quote=False), quotations=quotations,
        key=key, title=escape(meta["title"]), source=code(meta["source"]),
        **commit_links(),
        count="1 statement," if len(rows) == 1 else f"{len(rows)} statements, each",
        nav="\n".join(nav), setting=setting, articles="\n".join(articles),
        summary=escape(side), tests=tests, page_link=escape(os.path.relpath(page, WEB)),
        page_sha=hashlib.sha256(page_bytes).hexdigest()[:12], pager=pager, **project_links())
    (WEB / f"{key}.html").write_text(html)
    return {"key": key, "count": good, "total": total, "unread": len(unread)}


def build_about(built):
    """about.html: the project's README as a web page, with its figures. Links to the reading pages go to their
    web pages when built; other links to this project's files become relative to Web/."""
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", str(ROOT / "README.md")],
                          capture_output=True, text=True, check=True).stdout
    here = Path(os.path.relpath(BASE, ROOT)).as_posix() + "/"   # this folder, as the README's links name it
    figures = []

    def link(m):
        attr, target = m[1], m[2]
        if re.match(r"[a-z]+:|#", target):
            return m[0]
        path, _, anchor = target.partition("#")
        page = re.fullmatch(re.escape(here) + r"Readings/(\w+)\.md", path)
        if page and page[1] in built:
            new = f"{page[1]}.html"
        elif path == here + "Web/index.html":
            new = "index.html"
        elif path.startswith(here) and path.endswith(".svg") and "/" not in path[len(here):]:
            new = path[len(here):]   # a figure of this folder is copied next to the pages
            figures.append(new)
        else:
            new = os.path.relpath(ROOT / path, WEB)
        return f'{attr}="{new}{"#" + anchor if anchor else ""}"'
    html = re.sub(r'(href|src)="([^"]+)"', link, html)
    for svg in figures:
        shutil.copyfile(BASE / svg, WEB / svg)
    # The README's title is the page's title.
    html = re.sub(r"<h1[^>]*>.*?</h1>", "", html, count=1, flags=re.S)
    page = Template((TEMPLATES / "about-template.html").read_text()).substitute(
        body=html, title=escape(PAGES_CONFIG.get("title", BRAND), quote=False), **commit_links(), **project_links())
    (WEB / "about.html").write_text(page)


def build_conventions():
    """The conventions page: the tool's conventions in sections (Web/conventions.html), then the project's own
    (`[web] conventions`: the vocabulary of its extensions, …). Each page has a summary that links here."""
    body = (TEMPLATES / "conventions.html").read_text()
    if "conventions" in WEB_CONFIG:
        body += ('          <section id="project" aria-labelledby="project-title">\n'
                 "            <h2 id=\"project-title\">This project's conventions</h2>\n            <ul>\n"
                 + (BASE / WEB_CONFIG["conventions"]).read_text() + "            </ul>\n          </section>\n")
    page = Template((TEMPLATES / "conventions-template.html").read_text()).substitute(
        body=body, title="How to read the IR statements", **commit_links(), **project_links())
    (WEB / "conventions.html").write_text(page)


def label_meanings(key):
    """{constant: meaning} of the project's label lexicon (Tables/Labels.tsv, column meaning) for page `key`: the
    page's own row where it has one, else the row for every page."""
    path = BASE / "Tables" / "Labels.tsv"
    if not path.exists():
        return {}
    out = {}
    with path.open() as source:
        for r in csv.DictReader(source, delimiter="\t"):
            if r.get("meaning") and r.get("page", "") in ("", key):
                if r.get("page") or r["constant"] not in out:
                    out[r["constant"]] = r["meaning"]
    return out


def commit_links():
    """The commit of the Lean project that the pages show, and a link to its tree."""
    if not LINK_URL:
        return {"commit": "working tree", "project_url": escape(os.path.relpath(PROJECT, WEB))}
    return {"commit": LINK_COMMIT[:7], "project_url": f"{LINK_URL}/tree/{LINK_COMMIT}/{LINK_FOLDER}".rstrip("/")}


def project_links():
    """The links and names that every page shows."""
    return {"brand": escape(BRAND, quote=False), "repo": escape(REPO, quote=False), "readme_url": "about.html",
            "cards_url": escape(os.path.relpath(BASE / "RULE-CARDS.md", WEB)),
            "log_url": escape(os.path.relpath(LOG, WEB))}


def build_index(results, describer):
    rows = []
    for key in KEYS:
        meta = PAGES[key]
        r = results.get(key)
        if r:
            title = f'<a href="{key}.html">{escape(meta["title"])}</a>'
            head = f'<a href="{key}.html">{escape(key)}</a>'
            count = f'{r["count"]} / {r["total"]}'
        else:
            title, head, count = escape(meta["title"]), escape(key), '<span class="by">not yet checked</span>'
        source = meta["source"]
        if describer and hasattr(describer, "index_source"):
            source = describer.index_source(key, source)
        rows.append(f'''<tr><th scope="row">{head}</th>
  <td>{title}<span class="by">{code(source)}</span></td>
  <td class="num">{count}</td></tr>''')
    checked_total = sum(r["count"] for r in results.values())
    main_page = WEB_CONFIG.get("main", "")   # [web] main: the page ("PAGE" or "PAGE#anchor") of the main theorems
    if main_page and main_page.split("#")[0] not in results:
        raise SystemExit(f"ir.toml: [web] main names no built page: {main_page}")
    page, _, anchor = main_page.partition("#")
    main = (f' The main theorems are on the page <a href="{escape(page)}.html{"#" + escape(anchor) if anchor else ""}">'
            f'{escape(page)}</a>.' if main_page else "")
    html = Template((TEMPLATES / "index-template.html").read_text()).substitute(
        rows="\n".join(rows), pages=len(results), statements=checked_total, **commit_links(), name=escape(NAME, quote=False),
        main=main,
        heading=escape(WEB_CONFIG.get("heading", PAGES_CONFIG.get("title", BRAND)), quote=False),
        **project_links())
    (WEB / "index.html").write_text(html)


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.parse_args()
    rev = mathlib_rev()
    sys.modules.setdefault("web", sys.modules[__name__])   # a plugin may import from this module, also when run
    describer = plugin()
    # A page whose check log or glossary log records a failed test is not built, and main ends with an error, whatever
    # the page's file: a page that failed when it was written is not saved, and an older one may be there.
    failing = {k for k in KEYS if log_failed(k) | glossary_failed(k)}
    ready = [k for k in KEYS if k not in failing and (READINGS / f"{k}.md").exists()
             and checked(k, (READINGS / f"{k}.md").read_bytes()) is not None]
    # Where each label's constant and each unfolded definition is declared, looked up once for all pages.
    consts = {u["definition"] for u in table("Unfold.tsv")}
    for key in ready:
        consts |= set(sections((READINGS / f"{key}.md").read_text())[1].values())
        consts |= set(glossary(key)[1].values())
    defs = find_definitions(consts)
    expanded = expansions(ready, defs)
    results = {}
    WEB.mkdir(exist_ok=True)
    for key in ready:
        results[key] = build_page(key, ready, rev, describer, defs, expanded)
        r = results[key]
        print(f"{key}: {r['count']} of {r['total']} statements"
              + (f", {r['unread']} without an IR statement" if r["unread"] else ""), flush=True)
    for key in KEYS:
        if key not in results and key not in FAILED:
            print(f"{key}: no page (the check log records no pass for the current page)", flush=True)
    # The web folder holds only the pages built now: a page that is not checked, or no longer exists, is removed.
    keep = {*results, "index", "about", "conventions"}
    for old in WEB.glob("*.html"):
        if old.stem not in keep:
            old.unlink()
            print(f"Removed {old.name}", flush=True)
    build_index(results, describer)
    build_about(set(results))
    build_conventions()
    shutil.copyfile(TEMPLATES / "style.css", WEB / "style.css")
    print(f"Built {len(results)} pages, the index and the about page in {WEB}")
    if FAILED:
        raise SystemExit(f"Not built, as a test failed (see above): {', '.join(sorted(FAILED))}")


if __name__ == "__main__":
    main()
