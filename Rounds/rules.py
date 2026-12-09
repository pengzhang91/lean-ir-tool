"""Collect rule cards and grammar source for the rule auditor.

Run from a project folder with RULE-CARDS.md:  python3 path/to/ir-tool/Rounds/rules.py OUT.md RULE...
"""
import re
import sys
from pathlib import Path

GRAMMAR = Path(__file__).resolve().parents[1] / "Grammar"


def card(lines, rule):
    i = next((k for k, l in enumerate(lines) if l.startswith(f"| `{rule}` |")), None)
    if i is None:
        return [f"(no card for {rule}: not used by any checked text)"]
    j = i + 1
    while j < len(lines) and lines[j].startswith("| ↳"):
        j += 1
    return lines[i:j]


def source(rule):
    out = []
    for f in ("IR.gf", "IREng.gf", "IRLean.gf"):
        src = Path(GRAMMAR, f).read_text().splitlines()
        for k, l in enumerate(src):
            if re.match(rf"\s*{rule}\b", l):
                c = k
                while c > 0 and src[c - 1].strip().startswith("--"):
                    c -= 1
                m = k + 1
                while not src[m - 1].rstrip().endswith(";") and m < len(src):
                    m += 1
                out += [f"-- {f}", *src[c:m]]
    return out


def main():
    out, rules = Path(sys.argv[1]), sys.argv[2:]
    lines = Path("RULE-CARDS.md").read_text().splitlines()
    text = ["# Rules to audit\n", "Rule cards (RULE-CARDS.md). Columns: rule or variant, English, Lean, texts using it, "
            "what to check, signed. Placeholders X, Y, Z, W stand for terms, P and Q for propositions, x for a new "
            "variable; \"↳ if X is a noun phrase\" shows how a compound argument is bracketed.\n",
            "| Rule | English | Lean | Texts | Check | Signed |", "|---|---|---|---|---|---|"]
    for r in rules:
        text += card(lines, r)
    text.append("\nGrammar source (GF): the abstract signature, the English and the Lean linearization.\n```")
    for r in rules:
        text += source(r)
    text.append("```")
    out.write_text("\n".join(text) + "\n")
    print(f"{out}: {len(rules)} rules")


if __name__ == "__main__":
    main()
