"""A project's paper statements (optional, recommended when its declarations formalize papers): Papers/<page>.json,
one file per page. The web pages show a declaration's statement in the paper beside its reading ("In the paper"), and
a definition's entry under "Definitions of the labels" the paper's definition of that notion; the reviewers of the
rounds read them as reference: the paper's names and notation are what a reader of the readings knows. Neither the tool nor Lean checks a quotation; a project that wants them checked against the paper
does it in its plugin (`check`), and its plugin's `describe` replaces this module on the web pages.

    {
      "title": "<the paper as it is cited>",                    optional
      "pdf": "<URL of the PDF>",                                optional; a quote's page then links to it
      "preamble": ["\\newcommand{\\cL}{\\mathcal{L}}", …],       optional: the macros of the TeX quotes
      "refs": {"<label or cite key>": "<printed text>", …},      optional: how \\ref and \\cite print
      "setting": [quote, …],                                    optional: the paper's setting, for the reviewers
      "declarations": {
        "<full Lean name>": {"item": "Theorem 2.1" | null, "quotes": [quote, …],
                             "terms": [quote, …], "notes": ["…"]}      terms (the paper's definitions it uses) and
      }                                                                notes optional
    }

A key of "declarations" is a theorem's name or a definition's: a definition's entry ("item": "Definition 2.3", or null
for a definition in the paper's text) is the paper's definition of the notion its label names, and is shown with the
definition's reading on every page that reads it; on a page whose own paper has no entry for it, the entry of another
page's paper (the first in file order) is shown, with that page named.

A quote is a string (plain text), {"text": "…"} or {"tex": "<LaTeX copied from the paper's source>"}, each with an
optional "page" (of the PDF, from 1). Plain text may write L_1 for a subscript. Other keys are ignored, so a file
with more (hashes of the PDF, OCR fixes, …) serves as it is; a file with "unavailable" counts as no file.
"""
from html import escape
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import BASE, CONFIG  # noqa: E402

FOLDER = BASE / "Papers"
OPEN = " open" if CONFIG.get("web", {}).get("expanded") else ""   # [web] expanded: terms and notes shown open
_LOADED = {}
SUBSCRIPT = re.compile(r"(?<!\w)([^\W\d_])_([^\W_]+)")   # L_1, t_C: one letter, then the subscript
# Skips that lose no words: optional arguments (such as enumerate labels) and layout-only commands and environments.
SKIP_OK = re.compile(r"Skipped '(\[|\\(quad|qquad|noindent|centering|raggedright)\b|\\(begin|end)\{(flushleft|flushright|center)\})")
RAW_OK = re.compile(r"Not rendering RawInline \(Format \"latex\"\) \"\\\\cite")


def load(key):
    """The paper statements of page `key`, or None."""
    if key not in _LOADED:
        path = FOLDER / f"{key}.json"
        paper = None
        if path.exists():
            try:
                paper = json.loads(path.read_text())
            except ValueError as e:
                raise SystemExit(f"{path}: not JSON ({e})")
            if not isinstance(paper, dict) or not isinstance(paper.get("declarations", {}), dict):
                raise SystemExit(f"{path}: expected an object with \"declarations\" (see Scripts/papers.py)")
            if paper.get("unavailable"):
                paper = None
        _LOADED[key] = paper
    return _LOADED[key]


def entry(key, name):
    """The paper's entry for declaration `name` on page `key`, or None."""
    paper = load(key)
    return (paper or {}).get("declarations", {}).get(name)


def find(key, name):
    """(page, entry) of declaration `name` for page `key`: the entry of the page's own paper, else the first entry among
    the other pages' papers (a definition made for one paper and read on another page); (None, None) if none."""
    d = entry(key, name)
    if d is not None:
        return key, d
    for path in sorted(FOLDER.glob("*.json")):
        d = entry(path.stem, name) if path.stem != key else None
        if d is not None:
            return path.stem, d
    return None, None


def parts(q):
    """(kind, body, page) of a quote: kind "text" or "tex"."""
    if isinstance(q, str):
        return "text", q, None
    if "tex" in q:
        return "tex", q["tex"], q.get("page")
    return "text", q.get("text", ""), q.get("page")


def plain(q):
    """A quote for a reviewer: its text, or its LaTeX as it is, with its page."""
    kind, body, page = parts(q)
    return (f"(p. {page}) " if page else "") + " ".join(body.split())


def typeset(text):
    """Plain text with L_1 subscripts and t∗ superscripts, escaped for HTML."""
    html = SUBSCRIPT.sub(r"\1<sub>\2</sub>", escape(text, quote=False))
    return re.sub(r"(?<=[^\W\d_])([∗⋆])", r'<sup class="star">\1</sup>', html)


LIST = re.compile(r"\\(begin|end)\{(enumerate|itemize|description)\}(\[(?:[^\[\]]|\[[^\]]*\])*\])?"
                  r"|\\item\b\s*(\[(?:[^\[\]]|\[[^\]]*\])*\])?")


def roman(n):
    out = ""
    for value, digits in ((10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= value:
            out, n = out + digits, n - value
    return out


def counter(template, k):
    """The printed label of item k (from 1) for an enumerate label template such as (\\roman*) or (a)."""
    forms = {r"\roman*": roman(k), r"\Roman*": roman(k).upper(), r"\alph*": chr(96 + k),
             r"\Alph*": chr(64 + k), r"\arabic*": str(k)}
    for key, value in forms.items():
        if key in template:
            return template.replace(key, value)
    m = re.search(r"[aAiI1]", template)   # enumerate-package short form, e.g. [(a)] or [i.]
    if not m:
        return template
    value = {"a": chr(96 + k), "A": chr(64 + k), "i": roman(k), "I": roman(k).upper(), "1": str(k)}[m[0]]
    return template[:m.start()] + value + template[m.end():]


def labelled_lists(tex):
    """Printed item labels made explicit for pandoc, which drops \\item[...] and enumerate label options."""
    out, stack, last = [], [], 0
    for m in LIST.finditer(tex):
        out.append(tex[last:m.start()])
        last = m.end()
        if m[1] == "begin":
            option = (m[3] or "")[1:-1]
            template = None
            if m[2] == "enumerate" and option:
                lab = re.search(r"label\s*=\s*(\{[^{}]*\}|[^,]+)", option)
                template = lab[1].strip().strip("{}") if lab else option if "=" not in option else None
            stack.append([m[2], template, 0])
            out.append(f"\\begin{{{m[2]}}}")
        elif m[1] == "end":
            if stack:
                stack.pop()
            out.append(m[0])
        else:
            if stack:
                stack[-1][2] += 1
            label = m[4][1:-1] if m[4] else None
            if label is None and stack and stack[-1][1]:
                label = counter(stack[-1][1], stack[-1][2])
            out.append(f"\\item {{}}ITEMLABEL{label}ENDLABEL " if label is not None else m[0] + " ")
    out.append(tex[last:])
    return "".join(out)


def math_italics(tex):
    """Inside $…$, \\emph{…} as \\textit{…} and \\textit{\\text{…}} as \\textit{…}: LaTeX sets them in italics there,
    pandoc's math reader reads only the plain \\textit (the VC dimension's $\\emph{\\text{VC}}(\\mathcal{H})$). What pandoc
    reads already is left as it is."""
    out, inside = [], False
    for part in re.split(r"((?<!\\)\$\$?)", tex):
        if re.fullmatch(r"\$\$?", part):
            inside = not inside
        elif inside:
            part = re.sub(r"\\emph\{", r"\\textit{", part)
            part = re.sub(r"\\textit\{\\text\{([^{}]*)\}\}", r"\\textit{\1}", part)
        out.append(part)
    return "".join(out)


def pandoc(paper, tex):
    """LaTeX → HTML with MathML: (html, problems). Pandoc 3.8 renders more of LaTeX's math than 3.1; a quote it
    cannot render fully is shown as its LaTeX."""
    if not shutil.which("pandoc"):
        return "", ["pandoc is not installed"]
    source = "\n".join(paper.get("preamble", []) + [e["tex"] for e in paper.get("preamble_extra", [])])
    # \Cref{x} prints as refs[x] either way; pandoc before 3.2 skips \Cref but reads \ref.
    tex = math_italics(re.sub(r"\\[cC]ref\{([^{},]*)\}", r"\\ref{\1}", tex))
    result = subprocess.run(["pandoc", "--verbose", "-f", "latex", "-t", "html", "--mathml", "--wrap=none"],
                            input=source + "\n\n" + labelled_lists(tex), capture_output=True, text=True)
    problems = [line for line in result.stderr.splitlines()
                if ("Skipped" in line and not SKIP_OK.search(line)) or "Could not" in line
                or ("Not rendering" in line and not RAW_OK.search(line)) or "[WARNING]" in line or "[ERROR]" in line]
    if result.returncode:
        problems.append(result.stderr.strip()[:300])
    html, refs = result.stdout, paper.get("refs", {})

    def ref(m):
        if m[2] not in refs:
            problems.append(f"no entry in refs for \\ref{{{m[2]}}}")
            return "??"
        return f"({refs[m[2]]})" if m[1] == "eqref" else refs[m[2]]

    html = re.sub(r'<span class="citation" data-cites="([^"]*)">.*?</span>',
                  lambda m: "[" + "; ".join(refs.get(k, k) for k in m[1].split()) + "]", html, flags=re.S)
    html = re.sub(r'<a href="#[^"]*" data-reference-type="([^"]+)"\s+data-reference="([^"]*)">.*?</a>',
                  ref, html, flags=re.S)
    html = re.sub(r'<a href="#fn[0-9]+" class="footnote-ref"[^>]*>(.*?)</a>', r"\1", html, flags=re.S)
    html = re.sub(r'<a href="#fnref[0-9]+" class="footnote-back"[^>]*>.*?</a>', "", html, flags=re.S)
    html = re.sub(r'\s(?:id|label)="[^"]*"', "", html)
    html = re.sub(r"ITEMLABEL(.*?)ENDLABEL", r'<span class="item-label">\1</span>', html, flags=re.S)
    if "ITEMLABEL" in html or "ENDLABEL" in html:
        problems.append("an item label did not survive pandoc")
    html = re.sub(r"<annotation encoding=\"application/x-tex\">.*?</annotation>", "", html, flags=re.S)
    return html.strip(), problems


def render(paper, q, where=""):
    """A quote as HTML. A TeX quote that pandoc cannot render fully is shown as its LaTeX, with a warning."""
    kind, body, _ = parts(q)
    if kind == "text":
        return "<p>" + typeset(body) + "</p>"
    html, problems = pandoc(paper, body)
    if problems:
        print(f"warning: {where}: shown as LaTeX ({'; '.join(problems)})", file=sys.stderr)
        return f'<pre class="tex"><code>{escape(body)}</code></pre>'
    return html


def page_link(paper, q):
    page = parts(q)[2]
    if not page:
        return ""
    return f'<a href="{escape(paper["pdf"])}#page={page}">p. {page}</a>' if paper.get("pdf") else f"p. {page}"


def describe(key, e):
    """The paper's statement of declaration `e` for web.py, or None (the docstring is shown instead)."""
    paper, d = load(key), entry(key, e.name)
    if d is None:
        return None
    quotes = d.get("quotes", [])
    pages = []
    for q in quotes:
        link = page_link(paper, q)
        if link and link not in pages:
            pages.append(link)
    where = ", ".join([escape(d.get("item") or "Unnumbered")] + pages)
    body = "".join(f"<blockquote>{render(paper, q, f'{key} {e.name}')}</blockquote>" for q in quotes)
    if not quotes:
        body = '<p class="missing">The paper has no single statement of this declaration.</p>'
    terms = "".join(f"<li>{render(paper, t, f'{key} {e.name}')} {page_link(paper, t)}</li>" for t in d.get("terms", []))
    if terms:
        body += (f'<details class="terms"{OPEN}><summary>Terms from the paper ({len(d["terms"])})</summary>'
                 f"<ul>{terms}</ul></details>")
    notes = "".join(f"<li>{typeset(n)}</li>" for n in d.get("notes", []))
    if notes:
        body += (f'<details class="notes"{OPEN}><summary>Paper and IR statement: notes (not checked by Lean)</summary>'
                 f"<ul>{notes}</ul></details>")
    return {"where": where, "html": body, "title": None, "panel": "the paper"}


def define(key, const):
    """The paper's definition of constant `const` for the definitions section of page `key`, or None: {"where": the
    item, its pages and, from another page's paper, that page; "html": the quotes and notes}."""
    source, d = find(key, const)
    if d is None or not d.get("quotes"):
        return None
    paper = load(source)
    pages = []
    for q in d["quotes"]:
        link = page_link(paper, q)
        if link and link not in pages:
            pages.append(link)
    where = ", ".join(([escape(d["item"])] if d.get("item") else []) + pages)
    if source != key:
        where += f' · the paper of <a href="{escape(source)}.html">{escape(source)}</a>'
    body = "".join(f"<blockquote>{render(paper, q, f'{source} {const}')}</blockquote>" for q in d["quotes"])
    notes = "".join(f"<li>{typeset(n)}</li>" for n in d.get("notes", []))
    if notes:
        body += (f'<details class="notes"{OPEN}><summary>Paper and IR definition: notes (not checked by Lean)</summary>'
                 f"<ul>{notes}</ul></details>")
    return {"where": where, "html": body}


def heading(key, e):
    """The paper's number of the statement, such as "Theorem 2.1", or None."""
    d = entry(key, e.name)
    return d.get("item") if d else None


def quotations(key):
    """The footer's sentence on the paper's statements of a page, or None."""
    paper = load(key)
    if not paper:
        return None
    cited = f" ({escape(paper['title'])})" if paper.get("title") else ""
    return (f"The statements and definitions under “In the paper” are quoted from the paper{cited} as the project "
            f"copied them (Papers/{key}.json, or the named page's file); neither the tool nor Lean checks them. A "
            "declaration the paper does not state shows its docstring instead, and a definition the paper does not "
            "make shows its reading alone.")


def reference(key, names, others=False):
    """The paper statements of page `key` for a reviewer, as Markdown: {declaration name: text}, and the setting. With
    `others` (for definitions), an entry of another page's paper serves when the page's own has none, as on the web."""
    paper = load(key)
    if not paper and not others:
        return "", {}
    setting = "\n\n".join(f"> {plain(q)}" for q in (paper or {}).get("setting", []))
    out = {}
    for name in names:
        source, d = find(key, name) if others else (key, entry(key, name))
        if not d or (others and not d.get("quotes")):
            continue
        item = d.get("item") or ("Unnumbered" if not others else "In the text")
        text = [f"*{item}*" + (f" (the paper of {source})" if source != key else "")] + \
            [f"> {plain(q)}" for q in d.get("quotes", [])]
        if d.get("terms"):
            text += ["Terms:"] + [f"- {plain(t)}" for t in d["terms"]]
        out[name] = "\n\n".join(text)
    return setting, out
