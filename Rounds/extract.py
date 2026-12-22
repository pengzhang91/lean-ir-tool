"""English-only copies of a project's published readings, for LLM reviewers.

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/extract.py OUT PAGE...
writes OUT/english.md (each page's definitions and statements, with item ids, no Lean names),
OUT/labels.md (each label's Lean constant, for back-translation only) and OUT/key.json
(id -> page, kind, constant, the definition's check target, the reading's text) and OUT/conventions.txt (the
conventions as the project's web pages show them, with the project's label words), with OUT/conventions-full.txt (the
project's whole conventions page, for back-translation); and, when the project has paper
statements (Papers/<page>.json, see Scripts/papers.py), OUT/paper.md: the paper's statement of each item it states
and its definition of each label's notion it defines, by item id, and the paper's setting, for the reviewers.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Scripts"))
import papers                                  # noqa: E402
import reader                                  # noqa: E402
import throughout                              # noqa: E402
from runner import BASE, PAGES, CACHE           # noqa: E402

REF = re.compile(r"\[Lean definition\]\([^)#]*(?:#L(\d+))?[^)]*\) · `([^`]+)`(?: · (constructor|field) of `([^`]+)`)?")


def label_table(text):
    """{constant: label} from the page's "## Labels" table."""
    out = {}
    part = text.split("\n## Labels\n", 1)
    if len(part) == 2:
        for m in re.finditer(r"^\| (\*[^|]+\*|[^|*][^|]*?) \| `([^`]+)` \|", part[1], re.M):
            out[m[2]] = m[1].strip()
    return out


def glossary_entries(path):
    """[(label, constant, body, line, role, owner)] of a saved glossary page, in page order. A body is its full text,
    with its setting in place of the mark *Setting A.* (as the statements are); the names of constructors before the
    items of their type's entry stay, as the page shows them."""
    text, settings = throughout.split(path.read_text())
    text = text.split("\n## Labels without a checked definition\n")[0].split("\n## Labels\n")[0]
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    out = []
    for head, section in zip(parts[1::2], parts[2::2]):
        body, ref = section.strip("\n").rsplit("\n\n", 1)
        m = REF.fullmatch(ref)
        if not m:
            continue
        body = throughout.expand(body.strip(), settings)[0]
        out.append((head.strip(), m[2], body, int(m[1] or 0), m[3] or "", m[4] or ""))
    return out


def plain(item):
    """An item of a web page as text with *italics* and raised exponents (<sup>…</sup>, as in the readings)."""
    return html.unescape(re.sub(r"<[^>]+>", lambda m: "*" if m[0] in ("<em>", "</em>")
                                else m[0] if m[0] in ("<sup>", "</sup>") else "", item)).strip()


def conventions(page):
    """The items of "How to read the IR statements" on a built web page."""
    text = (BASE / "Web" / f"{page}.html").read_text()
    part = re.search(r'<details class="conventions".*?<ul>(.*?)</ul>', text, re.S)
    items = re.findall(r"<li>(.*?)</li>", part[1] if part else "", re.S)
    return "\n\n".join("- " + plain(i) for i in items) + "\n"


def full_conventions():
    """The project's whole conventions page (Web/conventions.html, which web.py writes), by section, or None. The
    summary at the top of each page leaves out some forms (the three kinds of “Let”, “Call … if”, “there is x with A
    such that B”); a back-translation that does not know them writes another form, which then fails its check."""
    path = BASE / "Web" / "conventions.html"
    if not path.exists():
        return None
    out = []
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>|<li>(.*?)</li>", path.read_text(), re.S):
        out.append(f"\n## {plain(m[1])}\n" if m[1] is not None else "- " + plain(m[2]))
    return "\n".join(out).strip() + "\n" if any(line.startswith("- ") for line in out) else None


def targets():
    """{constant: what its reading is checked against}, from the glossary's cached exports."""
    out = {}
    for f in (CACHE / "glossary-exports").glob("*.json"):
        for v in json.loads(f.read_text()).values():
            for c, d in v[1].items():
                out[c] = d["target"]
    return out


def main():
    if len(sys.argv) < 3 or any(a.startswith("-") for a in sys.argv[1:]):
        raise SystemExit(__doc__)
    out, pages = Path(sys.argv[1]), sys.argv[2:]
    out.mkdir(parents=True, exist_ok=True)
    tgt = targets()
    english, key, labels, paper = [], {}, {}, []
    quoted_defs = quoted_stmts = 0
    for page in pages:
        title = PAGES[page]["title"] if isinstance(PAGES.get(page), dict) and "title" in PAGES[page] else page
        english.append(f"# Page {page}: {title}\n")
        gpath = BASE / "Readings" / "Glossary" / f"{page}.md"
        rpath = BASE / "Readings" / f"{page}.md"
        labels |= label_table(rpath.read_text())
        def_ids = []
        if gpath.exists():
            labels |= label_table(gpath.read_text())
            entries = glossary_entries(gpath)
            names = {c: lbl for lbl, c, *_ in entries}
            if entries:
                english.append("## Definitions\n")
            # A structure's constructor and data fields only point to its entry (glossary.pointer_body): not readings.
            entries = [e for e in entries if not (e[4] and ": the entry of *" in e[2])]
            for k, (lbl, c, body, line, role, owner) in enumerate(entries, 1):
                i = f"{page}.D{k}"
                of = f" ({role} of {names.get(owner, owner)})" if role else ""
                english.append(f"**{i}** {lbl}{of}\n\n{body}\n")
                def_ids.append((i, c))
                key[i] = {"page": page, "kind": "definition", "const": c, "target": tgt.get(c), "text": body, "label": lbl}
        sections = reader.saved_sections(rpath)
        if sections:
            english.append("## Statements\n")
        for k, (decl, body, _, line, _) in enumerate(sections, 1):
            i = f"{page}.S{k}"
            english.append(f"**{i}**\n\n{body}\n")
            key[i] = {"page": page, "kind": "statement", "const": decl, "text": body}
        setting, stated = papers.reference(page, [d for d, *_ in sections])
        _, defined = papers.reference(page, [c for _, c in def_ids], others=True)
        if setting or stated or defined:
            paper.append(f"# Page {page}: {title}\n" + (f"\n## The paper's setting\n\n{setting}\n" if setting else ""))
            for i, c in def_ids:
                if c in defined:
                    paper.append(f"**{i}** {defined[c]}\n")
                    quoted_defs += 1
            for k, (decl, *_) in enumerate(sections, 1):
                if decl in stated:
                    paper.append(f"**{page}.S{k}** {stated[decl]}\n")
                    quoted_stmts += 1
    (out / "english.md").write_text("\n".join(english))
    (out / "labels.md").write_text("| Label | Lean constant |\n|---|---|\n" +
                                   "".join(f"| {lbl} | `{c}` |\n" for c, lbl in sorted(labels.items(), key=lambda x: x[1].lower())))
    (out / "conventions.txt").write_text(conventions(pages[0]))
    full = full_conventions()
    if full:
        (out / "conventions-full.txt").write_text(full)
    (out / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False))
    if paper:
        (out / "paper.md").write_text("\n".join(paper))
    print(f"{len(key)} items ({sum(v['kind'] == 'definition' for v in key.values())} definitions), {len(labels)} labels"
          f", {sum(1 for v in key.values() if v['kind'] == 'definition' and not v['target'])} definitions without a target"
          + (f", {quoted_stmts} statements and {quoted_defs} definitions quoted from the papers" if paper else ""))


if __name__ == "__main__":
    main()
