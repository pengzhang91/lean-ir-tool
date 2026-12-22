"""Shared settings of a reading page (the "Throughout" section).

A setting is a run of leading sentences that several readings on one page share word for word:
introductions (Let …), assumptions (Assume …) and hypotheses (Suppose …). The page states it
once, under "## Throughout", as "### Setting A". A reading that shares it begins with the mark
*Setting A.* in place of those sentences.

The mark is plain text substitution. Before checking, the checker replaces the mark by the
text of the setting, then parses, compares and kernel-checks the full text exactly as if the
page spelled it out. So a setting adds one reading convention and no grammar rule.

A glossary page (Readings/Glossary/PAGE.md) has settings of its own for the definitions it reads, lettered after
those of the page's statements (Readings/PAGE.md), so that one web page, which shows both, never gives two settings
one letter. A definition's setting may be shorter (MIN_GAIN_DEFINITIONS): definitions on one page often begin with
the same two or three sentences (Let V be a type. Let G be …).

The glossary's entry of an inductive property or relation with several constructors lists one item per constructor;
each item may begin with the constructor's name in Lean, as code (“- `insert`: …”): shown, not read. The checker takes
the names out (unname_rules) before it parses the entry. Only names that tell the reader something are shown
(useful_names): in a blind comparison of 47 entries the names helped where the rules have no labels of their own
and the names are words (insert, delete, substitute; weaken, conversion), and hurt on types of data, whose
items already name their constructors by their labels, on Lean's structural names (nil, cons) and on names that only
repeat another type's constructors.
"""
import re

MARK = re.compile(r"\*Setting ([A-Z])\.\*")
OPENERS = ("Let ", "Assume ", "Suppose ")
SECTION = "\n## Throughout\n"
MIN_SENTENCES = 2       # a one-sentence setting costs the reader a lookup and saves little
MIN_GAIN = 200          # characters a setting must save on its page
MIN_GAIN_DEFINITIONS = 50   # on a glossary page, where definitions repeat short openings (Let V be a type. Let G be …)
MAX_SETTINGS = 4
INTRO = ("Each setting below begins several readings on this page. A reading that begins with "
         "“*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the "
         "mark and checks the full reading.")
GLOSSARY_INTRO = ("Each setting below begins several definitions on this page. A definition that begins with "
                  "“*Setting A.*” begins with the text of Setting A: the checker puts the text in place of the "
                  "mark and checks the full definition.")
# The name of a constructor before an item of its type's entry, at the left margin: shown, not read.
RULE_NAME = re.compile(r"^- `([^`\s]+)`: ", re.M)


def cuts(body):
    """The prefixes of `body` that a setting may cover: whole leading sentences that introduce,
    assume or suppose, in plain paragraphs, leaving the rest of the reading non-empty."""
    out, paras = [], body.split("\n\n")
    for i, para in enumerate(paras):
        if "\n" in para:        # a bullet list ends the run
            return out
        sentences = re.split(r"(?<=\.) (?=[A-Z])", para)
        for j, sentence in enumerate(sentences):
            if not sentence.startswith(OPENERS):
                return out
            if i + 1 < len(paras) or j + 1 < len(sentences):
                out.append(("\n\n".join(paras[:i] + [" ".join(sentences[:j + 1])]),
                            sum(len(re.split(r"(?<=\.) (?=[A-Z])", p)) for p in paras[:i]) + j + 1))
    return out


def choose(bodies, min_gain=MIN_GAIN):
    """Settings for a page: [(text, [names])], lettered in the order of their first reading.
    Greedy: each step takes the shared prefix that saves the most text; a reading uses at most one.
    A setting must save min_gain characters of reading text on its page."""
    options = {name: dict(cuts(body)) for name, body in bodies.items()}
    free, chosen = list(bodies), []
    while len(chosen) < MAX_SETTINGS:
        best = None
        for text in sorted({t for n in free for t, k in options[n].items() if k >= MIN_SENTENCES}):
            users = [n for n in free if text in options[n]]
            gain = (len(users) - 1) * len(text) - len(users) * len("*Setting A.*") - len("### Setting A")
            if len(users) >= 2 and (best is None or gain > best[0]):
                best = (gain, text, users)
        if best is None or best[0] < min_gain:
            break
        chosen.append(best)
        free = [n for n in free if n not in best[2]]
    order = list(bodies)
    return sorted(((text, users) for _, text, users in chosen), key=lambda s: order.index(s[1][0]))


def letters(settings, start=0):
    """{letter: text}, from the letter after the first `start` (a glossary's settings follow its page's)."""
    return {chr(ord("A") + start + k): text for k, (text, _) in enumerate(settings)}


def shorten(body, text, letter):
    """The body as shown: the setting's text replaced by its mark."""
    rest = body[len(text):]
    if not body.startswith(text) or not rest.startswith((" ", "\n\n")):
        raise ValueError(f"Setting {letter} is not a prefix of the reading")
    return f"*Setting {letter}.*" + rest


def section(settings, start=0, intro=INTRO):
    if not settings:
        return ""
    parts = [f"### Setting {letter}\n\n{text}" for letter, text in letters(settings, start).items()]
    return "## Throughout\n\n" + intro + "\n\n" + "\n\n".join(parts)


def split(page_text):
    """(page without its Throughout section, {letter: text})."""
    if SECTION not in page_text:
        return page_text, {}
    head, rest = page_text.split(SECTION, 1)
    block, sep, tail = rest.partition("\n## ")
    found = re.split(r"^### Setting ([A-Z])\n\n", block.strip("\n"), flags=re.M)
    if found[0].strip() not in (INTRO, GLOSSARY_INTRO):
        raise ValueError("The Throughout section must begin with its fixed introduction")
    settings = {}
    for letter, text in zip(found[1::2], found[2::2]):
        text = text.strip("\n")
        if letter in settings or not text or MARK.search(text):
            raise ValueError(f"Malformed Setting {letter}")
        settings[letter] = text
    return head + sep + tail, settings


def expand(body, settings):
    """(full text of a shown body, letter of its setting or None). The mark may only open the body,
    followed by a space (same paragraph) or a blank line (new paragraph)."""
    m = MARK.match(body)
    if MARK.search(body, m.end() if m else 0):
        raise ValueError("A setting mark may only open a reading")
    if not m:
        return body, None
    rest = body[m.end():]
    if m[1] not in settings or not rest.startswith((" ", "\n\n")) or rest.startswith(("  ", "\n\n\n")):
        raise ValueError(f"Malformed use of Setting {m[1]}")
    return settings[m[1]] + rest, m[1]


STRUCTURAL_NAMES = {"nil", "cons", "snoc", "refl", "trans", "zero", "succ", "mk", "intro"}


def useful_names(names, data_names=()):
    """Whether the constructors' names of an inductive property are worth showing: none is one of Lean's structural
    names (STRUCTURAL_NAMES), and they are not just the constructors' names of a type of data on the same page
    (`data_names`: one set per such type), as when a relation “evaluates to” has a rule per constructor of formulas,
    and none is a letter or two, as w, c, p and a (an abbreviation tells the reader nothing)."""
    return (len(names) >= 2 and not STRUCTURAL_NAMES & set(names) and all(len(n) >= 3 for n in names)
            and not any(set(names) == set(d) for d in data_names))


def name_rules(body, names):
    """The entry of an inductive property with each item of its list preceded by its constructor's name, “- `insert`:
    …”, when the entry ends with one list at the left margin after “All of the following hold:”, of exactly one item
    per constructor (`names`, in Lean's order, which the statement keeps). Otherwise (a list that the reading split or
    merged) the body as it is."""
    if len(names) < 2 or RULE_NAME.search(body) or any("`" in n or " " in n for n in names):
        return body
    heads = [m.end() for m in re.finditer(r"^All of the following hold:\n", body, re.M)]
    if len(heads) != 1:
        return body
    lines = body[heads[0]:].split("\n")
    items = [k for k, line in enumerate(lines) if line.startswith("- ")]
    if len(items) != len(names) or items[0] != 0 or not all(l.startswith(("- ", "  ")) for l in lines):
        return body
    for k, name in zip(items, names):
        lines[k] = f"- `{name}`: " + lines[k][2:]
    return body[:heads[0]] + "\n".join(lines)


def unname_rules(body):
    """The entry as read and checked: without the constructors' names (the inverse of name_rules)."""
    return RULE_NAME.sub("- ", body)
