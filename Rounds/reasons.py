"""After round 0 (METHOD.md, step 2.0): the declarations and definitions of the project's pages that have no reading,
sorted by their reasons into what the project's own layer can fix (the first rounds' work), what the conventions do
not read by design, and what only the tool can fix (its list for the next version). Reads only the saved pages.

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/reasons.py OUT.md [PAGE...]      (default: every page of Tables/Pages.tsv)

Each declaration or definition counts once (its first page). The sorting is by the reason's words; check the
"project" items before acting: a Lean error may also come from the tool.
"""
import collections
import csv
import re
import sys
import tomllib
from pathlib import Path

project = Path.cwd()
config = tomllib.loads((project / "ir.toml").read_text())
own = config.get("lean", {}).get("own_prefix", "")
out = Path(sys.argv[1])
with (project / "Tables" / "Pages.tsv").open() as source:
    pages = sys.argv[2:] or [r["page"] for r in csv.DictReader(source, delimiter="\t")]

# (category, what to do, pattern on the reason). First match wins; own(T) is a constant of the project.
RULES = [
    ("project", "vouch for the project's class: [arithmetic] exact_classes or division_classes in ir.toml",
     r"from \[(?P<own>[^\]]+)\] is not known to be exact"),
    ("project", "vouch for the project's type: [arithmetic] exact or division in ir.toml",
     r" on (?P<own>\S+) is not known to be exact"),
    ("design", "not read by design: a type that wraps around ({0, …, n − 1}, machine integers)",
     r"wraps around|takes a remainder|on Fin\b|on BitVec\b|on U?Int\d"),
    ("design", "not read by design: ℤ's division, an integer power on ℤ, a matrix's inverse, truncated or inexact "
               "operations the conventions exclude",
     r"/ on Int\b|integer exponent on ℤ|⁻¹ on Matrix|on NNReal|on ENNReal|on EReal|on WithTop|on WithBot"),
    ("design", "not read by design: a private constant, which a reading cannot write",
     r"private"),
    ("project", "Lean does not accept the rendered statement: try Tables/ShowImplicit.tsv or a fallback mode "
                "(Tables/Fallbacks.tsv); if neither helps, it goes to the tool's list",
     r"elaboration error"),
    ("tool", "the tool: an operation on a library type whose instance the allow-list does not know",
     r"is not known to be exact"),
    ("tool", "the tool: a structure's entry", r"structure|fields? (depend|by name)"),
    ("tool", "the tool: the selector has no construction", r"NotInline|No (inline|term) construction"),
    ("tool", "the tool: Lean ran out of memory or time", r"more than \d+ MB|timeout|heartbeats"),
    ("tool", "the tool: other", r""),
]


def listed(path, heading):
    """[(constant, reason)] of a saved page's section of items without a reading."""
    if not path.exists():
        return []
    parts = path.read_text().split(f"## {heading}", 1)
    if len(parts) < 2:
        return []
    found = []
    for line in parts[1].split("\n## ", 1)[0].splitlines():
        m = re.match(r"- (?:\*[^*]+\* )?`([^`]+)`: (.*)", line)
        if m:
            found.append((m[1], m[2]))
    return found


def sort(reason):
    for category, todo, pattern in RULES:
        m = re.search(pattern, reason)
        if not m:
            continue
        if "own" in m.groupdict() and m["own"] not in OWN_NAMES:   # a library's class or type: not the project's
            continue
        return category, todo
    return "tool", "the tool: other"


# The names of the project's own constants, and the components of their namespaces (New.Space.Form: Form, Space),
# as the reasons name a class or type by its last component.
OWN_NAMES = set()
for path in list((project / "Readings").glob("*.md")) + list((project / "Readings" / "Glossary").glob("*.md")):
    for c in re.findall(r"`([^`\s]+)`", path.read_text()):
        if own and c.startswith(own):
            OWN_NAMES |= set(c[len(own):].split("."))
items = {"reading": {}, "definition": {}}
for page in pages:
    for kind, path, heading in (("reading", project / "Readings" / f"{page}.md", "Declarations without a checked reading"),
                                ("definition", project / "Readings" / "Glossary" / f"{page}.md",
                                 "Labels without a checked definition")):
        for constant, reason in listed(path, heading):
            items[kind].setdefault(constant, (page, reason))

groups = collections.defaultdict(list)
for kind, found in items.items():
    for constant, (page, reason) in found.items():
        category, todo = sort(reason)
        groups[(category, todo)].append((kind, page, constant, reason))

names = {"project": "What the project's layer can fix (the first rounds' work)",
         "design": "Not read by design (the conventions refuse it)",
         "tool": "What only the tool can fix (its list for the next version)"}
lines = [f"# Items without a reading, by reason ({len(items['reading'])} declarations, "
         f"{len(items['definition'])} definitions)", ""]
for category in ("project", "design", "tool"):
    entries = [(todo, rows) for (c, todo), rows in groups.items() if c == category]
    total = sum(len(rows) for _, rows in entries)
    lines += [f"## {names[category]}: {total}", ""]
    for todo, rows in sorted(entries, key=lambda e: -len(e[1])):
        r = sum(k == "reading" for k, *_ in rows)
        lines += [f"### {todo} ({r} declarations, {len(rows) - r} definitions)", ""]
        lines += [f"- {kind} `{constant}` ({page}): {reason[:160]}" for kind, page, constant, reason in rows]
        lines.append("")
out.write_text("\n".join(lines))
print(" ; ".join(f"{c}: {sum(len(r) for (cc, _), r in groups.items() if cc == c)}" for c in ("project", "design", "tool")))
