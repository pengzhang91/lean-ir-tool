"""Style metrics of STYLE.md for the items of round folders (key.json from extract.py): no LLM, no Lean.

    python3 metrics.py round-0/my-project round-3/my-project round-4/my-project ...

prints one row per folder (mean per item; "per 100" counts are per 100 items) and writes metrics.json into each,
and long.md: the items over the thresholds below (a sentence of more than LONG_WORDS words or LONG_CHARS characters,
a label application of REPEATED characters or more written twice), worst first, for the round's step "decide what to
change" (METHOD.md).
"""
import json
import os
import re
import sys
from pathlib import Path

# S11 needs a list of English words, one per line: the file IR_WORDS names, or the system's. Without one, S11 is not
# measured, and the other metrics are.
WORDS_FILE = Path(os.environ.get("IR_WORDS", "/usr/share/dict/words"))
WORDS = {w.strip().lower() for w in WORDS_FILE.read_text().splitlines()} if WORDS_FILE.exists() else None
if WORDS is not None:
    WORDS |= {"lim", "sup", "inf", "max", "min", "log", "exp", "sqrt", "mod", "gcd", "lcm", "det", "id", "iff",
              "pos", "neg", "succ", "pred", "num", "denom", "prob", "deg", "dim", "card", "init", "config", "eq"}
# Labels that are Lean's plumbing rather than mathematics (S10).
LEAN_ONLY = {"dite", "ite", "cases", "cases on", "rec", "rec on", "mk", "some", "none", "get elem", "get", "bind",
             "elim", "elim 0", "of nat", "cast", "val", "univ", "to finset", "coe", "fn", "of fn", "decide", "fin mk",
             "out", "pure", "map", "seq", "to list", "fold", "foldl", "foldr", "lt", "le", "eq", "ne"}
LABEL = re.compile(r"\*([^*]+)\*")
# Thresholds for long.md: a sentence a reader cannot take in at once, and a large subterm that wants a local name.
LONG_WORDS, LONG_CHARS, REPEATED = 60, 350, 40
SENTENCE_END = re.compile(r"(?<=[.:])\s+(?=[A-Z*(\-])|\n+")


def depth(text):
    d = best = 0
    for ch in text:
        if ch == "(":
            d += 1
            best = max(best, d)
        elif ch == ")":
            d = max(d - 1, 0)
    return best


def one_argument_applications(text):
    """*label*(X) with one argument at its top level (S5: "the *label* of X")."""
    n = 0
    for m in re.finditer(r"\*[^*]+\*\(", text):
        i, d, commas = m.end(), 1, 0
        while i < len(text) and d:
            if text[i] == "(":
                d += 1
            elif text[i] == ")":
                d -= 1
            elif text[i] == "," and d == 1:
                commas += 1
            i += 1
        n += commas == 0
    return n


def applications(text):
    """The label applications *label*(…) of a text, each with its balanced brackets."""
    out = []
    for m in re.finditer(r"\*[^*]+\*\(", text):
        i, d = m.end(), 1
        while i < len(text) and d:
            d += {"(": 1, ")": -1}.get(text[i], 0)
            i += 1
        out.append(text[m.start():i])
    return out


def repeated(text):
    """The label applications of REPEATED characters or more written at least twice, largest first, without those
    inside a larger one listed."""
    counts = {}
    for a in applications(text):
        if len(a) >= REPEATED:
            counts[a] = counts.get(a, 0) + 1
    big = sorted((a for a, k in counts.items() if k >= 2), key=len, reverse=True)
    return [a for k, a in enumerate(big) if not any(a in b for b in big[:k])]


def sentences_of(text):
    return [s for s in (x.strip(" -") for x in SENTENCE_END.split(text)) if s]


def long_sentences(text):
    return [s for s in sentences_of(text) if len(s.split()) > LONG_WORDS or len(s) > LONG_CHARS]


def item_metrics(text):
    sentences = [s for s in (x.strip(" -") for x in SENTENCE_END.split(text)) if s]
    words = text.split()
    labels = LABEL.findall(text)
    label_words = [w for lab in labels for w in re.findall(r"[A-Za-z]+", lab)]
    return {
        "words": len(words),
        "words per sentence (max)": max((len(s.split()) for s in sentences), default=0),
        "bracket depth": depth(text),
        "such that (max per sentence)": max((s.count("such that") for s in sentences), default=0),
        "S1 repeated subject": len(re.findall(r"\b(\w+) (?:is \*[^*]+\*|\*[^*]+\*)[^.;]*? and \1 (?:is|\*)", text)),
        "S2 repeated predicate": len(re.findall(r"\b\w+ is (\*[^*]+\*) and \w+ is \1", text)),
        "S5 one-argument label": one_argument_applications(text),
        "S7 it is false that": text.count("it is false that") + text.count("It is false that") + text.count("does not hold"),
        "S8 sentence starts with a symbol": sum(1 for s in sentences if re.match(r"[^A-Za-z*]", s)),
        "S10 Lean-only labels": sum(1 for lab in labels if lab.lower() in LEAN_ONLY) + text.count("↑"),
        **({"S11 labels with non-English words": sum(1 for lab in set(labels)
                                                     if any(w.lower() not in WORDS for w in re.findall(r"[A-Za-z]+", lab)))}
           if WORDS is not None else {}),
        "labels": len(labels),
        "label words": len(label_words),
        "long sentences": len(long_sentences(text)),
        "repeated large subterms": len(repeated(text)),
    }


def main():
    if WORDS is None:
        print(f"S11 is not measured: no word list at {WORDS_FILE} (IR_WORDS names one)", file=sys.stderr)
    rows = []
    for folder in sys.argv[1:]:
        key = json.loads(Path(folder, "key.json").read_text())
        for v in key.values():   # measured as seen: a raised exponent's tags are not text
            v["text"] = re.sub(r"</?sup>", "", v["text"])
        per = {i: item_metrics(v["text"]) for i, v in key.items()}
        Path(folder, "metrics.json").write_text(json.dumps(per, indent=1, ensure_ascii=False))
        flagged = sorted(((i, long_sentences(v["text"]), repeated(v["text"])) for i, v in key.items()),
                         key=lambda x: -max([len(s) for s in x[1]] + [len(a) * 2 for a in x[2]] + [0]))
        flagged = [f for f in flagged if f[1] or f[2]]
        Path(folder, "long.md").write_text(
            f"# Long items ({len(flagged)} of {len(key)})\n\nA sentence of more than {LONG_WORDS} words or {LONG_CHARS} "
            f"characters, or a label application of {REPEATED} characters or more written twice.\n\n" +
            "".join(f"## {i}\n\n" + "".join(f"- long sentence ({len(t.split())} words, {len(t)} characters): {t[:160]}…\n"
                                              for t in ls) +
                    "".join(f"- written {key[i]['text'].count(a)} times: {a}\n" for a in rs) + "\n"
                    for i, ls, rs in flagged))
        names = list(next(iter(per.values())))
        mean = {k: sum(p[k] for p in per.values()) / len(per) for k in names}
        rows.append((folder, len(per), mean))
    names = list(rows[0][2])
    print("| metric | " + " | ".join(f"{f} ({n})" for f, n, _ in rows) + " |")
    print("|---|" + "---|" * len(rows))
    for k in names:
        print(f"| {k} | " + " | ".join(f"{m[k]:.2f}" for _, _, m in rows) + " |")


if __name__ == "__main__":
    main()
