"""Write RULE-CARDS.md: one card per GF rule, with patterns generated from the grammar itself.

Each rule is linearized on placeholder arguments (P, X, T, …) in both concrete syntaxes,
so a card shows exactly the English and the Lean that the checker uses. Below the patterns,
up to two examples from the checked readings show the rule at work: the sentence of a real
reading that contains it, with the rest of the text as "…", linearized by that reading's own
grammar. A reviewer signs a card in RuleTiers.tsv, with its digest; a theorem is reviewed when every rule its
reading uses is signed for its present card.

The cards cover every checked text: the readings of every page and the glossary definitions. Each full
run saves which rules its texts use, with example candidates linearized by their own lexicons:

    reader.py --all  → Readings/RULE-USAGE.json
    glossary.py     → Readings/Glossary/RULE-USAGE.json

and then rewrites RULE-CARDS.md from both files. `python3 cards.py` rewrites it from the files alone.
"""
import csv
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import BASE, GRAMMAR_CONFIG, GRAMMARS, ROOT, TOOL, Grammar, abstract_source, copy_grammar, grammar_files, grammar_parents, table as project_table  # noqa: E402
from selector import CARD_LEAVES, CARD_SLOTS  # noqa: E402

USAGE = {
    "readings": (BASE / "Readings" / "RULE-USAGE.json", "reader.py --all", "the readings of every page"),
    "glossary": (BASE / "Readings" / "Glossary" / "RULE-USAGE.json", "glossary.py", "the glossary definitions"),
}
TIERS = ["plumbing", "type", "notation", "label", "structure", "hidden", "domain"]
TIER_TEXT = {
    "plumbing": "Glue with no mathematical content.",
    "type": "Types of bound variables.",
    "notation": "Symbols and short predicates with a direct Lean counterpart.",
    "label": "How the label of a Lean constant is used. A label is made from the constant's name by one fixed "
             "rule, so these few conventions cover every constant without a card of its own. A proof argument "
             "that is an assumption in scope is not shown: the label's Lean side passes it as "
             "(h := by assumption).",
    "structure": "Sentences that bind, assume, define and conclude. Their scope convention: "
                 "what a sentence introduces holds for the rest of the text.",
    "hidden": "Rules whose Lean side contains something the English does not show: an unnamed proof, "
              "a checked dependency list, a type-directed choice or a generic definition.",
    # The project's own vocabulary, mostly from its grammar extensions; ir.toml describes it.
    "domain": GRAMMAR_CONFIG.get("domain", "The vocabulary of this project's domain."),
}

# Placeholder arguments: (abstract name, category, English record, Lean string). The second
# slot of a category, when present, is the variant that changes the English layout.
SLOTS = {
    "Var": [("SV1", '"x"', '"x"'), ("SV2", '"y"', '"y"'), ("SV3", '"t"', '"t"'), ("SV4", '"u"', '"u"'),
            ("SV5", '"v"', '"v"')],
    "Lbl": [("SL", '{s = "*" ++ "GLUE" ++ "label" ++ "GLUE" ++ "*" ; pl = "*" ++ "GLUE" ++ "labels" ++ "GLUE" ++ "*" ; '
                   'art = "a" ; v = Copular ; neg = "is" ++ "not" ++ "*" ++ "GLUE" ++ "label" ++ "GLUE" ++ "*" ; nk = DoesNot}', '"c"')],
    "Binds": [("SB", '{s = "b ∈ B" ; n = One}', '"∃ b : B ,"')],  # letters no other slot uses
    "Conds": [("SCnd", '{s = "C" ; a = "C" ; n = One}', '{ex = "∃ ( _ : C ) ," ; all = "∀ ( _ : C ) ,"}')],
    # A comparison with its left side left out: ∼ stands for any of <, ≤, >, ≥, ≠ and ∈.
    "Cmp": [("SCm1", '{s = "∼" ++ "B"}', '{op = "∼" ; b = "B"}'), ("SCm2", '{s = "∼" ++ "C"}', '{op = "∼" ; b = "C"}')],
    "Each": [("SEa", '{s = "r" ++ "GLUE" ++ "," ++ "s" ++ "∼" ++ "B"}', '{s = "(r ∼ B) ∧ (s ∼ B)" ; c = {op = "∼" ; b = "B"}}')],
    "Numeral": [("SNum", '"k"', '"k"')],
    "Prop": [("SP", '{s = "P" ; c = "P" ; k = Atom}', '"P"'), ("SQ", '{s = "Q" ; c = "Q" ; k = Atom}', '"Q"')],
    "Term": [("SX", '{s = "X" ; p = Simple}', '"X"'), ("SY", '{s = "Y" ; p = Simple}', '"Y"'),
             ("SZ", '{s = "Z" ; p = Simple}', '"Z"'), ("SW", '{s = "W" ; p = Simple}', '"W"')],
    "Args": [("SA", '"X₁" ++ "GLUE" ++ "," ++ "…" ++ "GLUE" ++ "," ++ "Xₖ"', '{s = "X₁ … Xₖ" ; c = "X₁ , … , Xₖ"}')],
    "Ty": [("STy", '{sg = "T" ; pl = "Ts" ; compl = [] ; sym = "T" ; bind = [] ; art = "a" ; ref = "T" ; inner = "T" ; has = NoSym ; kind = KOther}', '"T"'),
           ("STy2", '{sg = "U" ; pl = "Us" ; compl = [] ; sym = "U" ; bind = [] ; art = "a" ; ref = "U" ; inner = "U" ; has = NoSym ; kind = KOther}', '"U"')],
    "TyArgs": [("STA", '{s = "A" ; c = "A" ; n = One}', '"A"')],
    "Outline": [("SO", '{s = "…" ; inl = "…" ; afterSup = "…" ; afterSupInl = "…" ; items = [] ; k = KLet}', '"…"')],
    "Items": [("SI", '"I₁" ++ "NEXTMARK" ++ "I₂"', '"(I₁) ∧ (I₂)"')],
    "Concl": [("SC", '"C" ++ "GLUE" ++ "."', '"C"')],
    "Names": [("SN", '{s = "N" ; c = "N" ; n = One}', '{c = "N" ; sp = "N"}')],
    "TyUs": [("STU", '{names = "N" ; univs = "U" ; n = One}', '"( N : Type U )"')],
    "Pred": [(f"SPd{k}", f'{{s = "pred{s}" ; v = Verb ; e = AtArgument}}', f'{{lhs = "(" ++ "p{s}" ; rhs = ")"}}')
             for k, s in ((1, "₁"), (2, "₂"), (3, "₃"), (4, "₄"))],
    "Ref": [("SR", '"r"', '"r"'), ("SR2", '"s"', '"s"')],
    "Doms": [("SDs", '{s = "A and B" ; sym = "A → B"}', '"A → B"')],
    "Val": [("SVa", '"X"', '"X"'), ("SVb", '"Y"', '"Y"'), ("SVc", '"Z"', '"Z"'), ("SVd", '"W"', '"W"')],
    "Made": [("SMd", '{s = "*S*" ++ "whose" ++ "*f*" ++ "is" ++ "X" ; w = "whose" ++ "*f*" ++ "is" ++ "X"}', '"(S.mk (f := X))"')],
    "Pat": [("SPt1", '{s = "a" ; tail = "a"}', '{opening = "(fun" ++ "a" ++ "=>" ; closing = ")" ; s = "a" ; tail = "a"}'),
            ("SPt2", '{s = "b" ; tail = "b"}', '{opening = "(fun" ++ "b" ++ "=>" ; closing = ")" ; s = "b" ; tail = "b"}')],
    "ClassAdj": [("SCA1", '"adj₁"', '"C₁"'), ("SCA2", '"adj₂"', '"C₂"'), ("SCA3", '"adj₃"', '"C₃"')],
    "Case": [("SCase1", '{p = "p₁" ; v = "v₁"}', '"|" ++ "p₁" ++ "=>" ++ "v₁"'),
             ("SCase2", '{p = "p₂" ; v = "v₂"}', '"|" ++ "p₂" ++ "=>" ++ "v₂"'),
             ("SCase3", '{p = "p₃" ; v = "v₃"}', '"|" ++ "p₃" ++ "=>" ++ "v₃"'),
             ("SCase4", '{p = "p₄" ; v = "v₄"}', '"|" ++ "p₄" ++ "=>" ++ "v₄"'),
             ("SCase5", '{p = "p₅" ; v = "v₅"}', '"|" ++ "p₅" ++ "=>" ++ "v₅"'),
             ("SCase6", '{p = "p₆" ; v = "v₆"}', '"|" ++ "p₆" ++ "=>" ++ "v₆"')],
}
SLOTS.update(CARD_SLOTS)   # the categories of the grammar extensions
# Layout variants, keyed by the slot they replace, so that a variant keeps that slot's letter:
# the second argument of Mem reads "X ∈ (the Y)", not "X ∈ (the X)".
VARIANTS = {
    "Outline": {"SO": ("SOl", '{s = "All" ++ "of" ++ "the" ++ "following" ++ "hold" ++ "GLUE" ++ ":" ++ "INMARK" ++ "I₁" ++ "NEXTMARK" ++ "I₂" ++ "OUTMARK" ; '
                       'inl = "…" ; afterSup = "…" ; afterSupInl = "…" ; '
                       'items = "GLUE" ++ ":" ++ "INMARK" ++ "I₁" ++ "NEXTMARK" ++ "I₂" ++ "OUTMARK" ; k = KList}', '"(I₁) ∧ (I₂)"',
                       "the rest is a list")},
    "Prop": {n: (n + "c", f'{{s = "for every y, {p}" ; c = "For every y, {p}" ; k = Quant}}', f'"{p}"', f"{p} is not atomic")
             for n, p in [("SP", "P"), ("SQ", "Q")]},
    "Term": {n: (n + "d", f'{{s = "the {x}" ; p = Described}}', f'"{x}"', f"{x} is a noun phrase")
             for n, x in [("SX", "X"), ("SY", "Y"), ("SZ", "Z"), ("SW", "W")]},
    "Ty": {n: (n + "N", '{sg = "natural number" ; pl = "natural numbers" ; compl = [] ; sym = "ℕ" ; bind = "∈" ++ "ℕ" ; '
                        'art = "a" ; ref = "ℕ" ; inner = "ℕ" ; has = HasSym ; kind = KNat}', '"ℕ"', f"{t} is ℕ")
           for n, t in [("STy", "T"), ("STy2", "U")]},
}


def signatures():
    source = abstract_source()
    out = []
    for block in re.findall(r"\bfun\b(.*?)(?=\bfun\b|\bcat\b|\}|$)", source, re.S):
        for decl in block.split(";"):
            if ":" in decl:
                names, ty = decl.split(":")
                *args, result = [p.strip() for p in ty.split("->")]
                out += [(n.strip(), args, result) for n in names.split(",") if n.strip()]
    return out


def extension_rules():
    """The rules of the project's grammar extensions (not the core's)."""
    core = (TOOL / "Grammar").resolve()
    out = set()
    for folder, name in GRAMMARS:
        if Path(folder).resolve() == core:
            continue
        source = re.sub(r"--.*", "", (Path(folder) / f"{name}.gf").read_text())
        for block in re.findall(r"\bfun\b(.*?)(?=\bfun\b|\bcat\b|\}|$)", source, re.S):
            for decl in block.split(";"):
                if ":" in decl:
                    out |= {n.strip() for n in decl.split(":")[0].split(",") if n.strip()}
    return out


def tiers():
    """Each rule's tier, what to check and signature: the core's rules from the tool's Grammar/RuleTiers.tsv, unsigned;
    the project's Tables/RuleTiers.tsv gives its own rules and the signatures (its row of a core rule replaces the
    core's). A core rule added since the project's table was made is listed, unsigned, without a new row there."""
    with (TOOL / "Grammar" / "RuleTiers.tsv").open() as source:
        rows = {r["rule"]: r for r in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE)}
    rows |= {r["rule"]: r for r in project_table("RuleTiers.tsv", csv.QUOTE_NONE)}
    for r in rows.values():  # an empty last column may be missing from the line
        r["reviewed by"] = r.get("reviewed by") or ""
    # A core rule whose English the project overrides reads differently: its signature (given to the core's English)
    # does not count, and its card says so, until the project's row is signed again with the override in its text.
    from runner import ENGLISH_OVERRIDES
    for name in ENGLISH_OVERRIDES:
        if name in rows and "English overridden by the project" not in rows[name].get("what to check", ""):
            rows[name]["reviewed by"] = ""
    return rows


def statements(text):
    """The statements of a GF module's body, split at the semicolons outside brackets, strings and `let … in`, with
    comments removed and spaces normalized."""
    text = re.sub(r"--.*", "", re.sub(r"\{-.*?-\}", "", text, flags=re.S))
    body = text[text.index("{") + 1:text.rindex("}")] if "{" in text else ""
    out, current, depth, lets = [], [], 0, 0
    for m in re.finditer(r'"(?:\\.|[^"\\])*"|[{}()\[\];]|\b(?:let|in)\b|[^\s{}()\[\];"]+', body):
        tok = m[0]
        if tok in "{([" and len(tok) == 1:
            depth += 1
        elif tok in "})]" and len(tok) == 1:
            depth -= 1
        elif tok == "let":
            lets += 1
        elif tok == "in" and lets:
            lets -= 1
        elif tok == ";" and depth == 0 and not lets:
            out.append(" ".join(current))
            current = []
            continue
        current.append(tok)
    return [s for s in out + [" ".join(current)] if s]


@lru_cache(maxsize=None)
def grammar_parts():
    """The concrete grammar's parts that a signature covers: each rule's own lin definitions (English and Lean, of the
    core and the extensions), and everything they share (lincats, params, opers, of every concrete module, and the
    Lean definitions the readings' Lean side names, Lean/IRTool/Vocabulary.lean)."""
    lins, shared = {}, hashlib.sha256()
    for path in grammar_files():
        if path.stem.endswith(("Eng", "Lean")):
            section = None
            for s in statements(path.read_text()):
                word = s.split()[0]
                if word in ("lin", "lincat", "oper", "param", "flags", "lindef", "linref", "printname"):
                    section, s = word, s[len(word):].strip()
                if section == "lin":
                    lins.setdefault(s.split()[0], []).append(f"{path.stem}: {s}")
                else:
                    shared.update(f"{path.stem}: {s}\n".encode())
    # The Lean definitions a reading's Lean side names (the tool's and the project's own Lean files), and the
    # conventions a reader is told.
    for path in sorted((TOOL / "Lean" / "IRTool").glob("*.lean")):
        shared.update(path.read_bytes())
    from runner import CONFIG
    for folder in CONFIG.get("lean", {}).get("extra", []):
        for path in sorted((BASE / folder).glob("*.lean")):
            shared.update(path.read_bytes())
    shared.update((TOOL / "Web" / "conventions.html").read_bytes())
    if "conventions" in CONFIG.get("web", {}):
        shared.update((BASE / CONFIG["web"]["conventions"]).read_bytes())
    return lins, shared.hexdigest()


def card_digest(name, args, result, rows):
    """What a signature is given to, as eight hex digits: the rule's type, its card (its English and Lean on placeholder
    arguments), its own definitions and everything they share (`grammar_parts`). A change to any of these, a helper
    that brackets differently say, makes the signature lapse; a change to a shared part makes every signature lapse."""
    lins, shared = grammar_parts()
    text = (f"{name} : {' -> '.join([*args, result])}\n" + "".join(f"{e}\t{l}\n" for _, e, l in rows)
            + "\n".join(lins.get(name, [])) + "\n" + shared)
    return hashlib.sha256(text.encode()).hexdigest()[:8]


def signature_counts(given, digest):
    """Whether a `reviewed by` entry signs the card with this digest: a name, then the digest."""
    words = given.split()
    return len(words) >= 2 and words[-1] == digest


# The project's tables whose rows say what words mean, which the kernel check does not cover: a label's words, a frame's
# sentence, a type read "a *label* over A". Each row is signed like a card, in its last column `reviewed by`
# ("Ada 3f2a9c1d"), for the digest of its other cells; a changed row needs signing again.
SIGNED_TABLES = {"Labels.tsv": ["page", "constant"], "Frames.tsv": ["page", "constant"], "Over.tsv": ["constant"]}


def row_digest(row):
    """What a table row's signature is given to: its cells other than `reviewed by` that are not empty, by column
    name (so that a column added to the table, empty in the row, leaves the signature as it is)."""
    text = "\t".join(f"{k}={v}" for k, v in sorted(row.items()) if k != "reviewed by" and v)
    return hashlib.sha256(text.encode()).hexdigest()[:8]


def table_rows():
    """{table: [(key, row, digest, signed)]} for the project's tables that are signed row by row."""
    out = {}
    for name, keys in SIGNED_TABLES.items():
        rows = project_table(name)
        out[name] = [(" / ".join(r.get(k) or "" for k in keys if r.get(k)), r, row_digest(r),
                      signature_counts(r.get("reviewed by") or "", row_digest(r))) for r in rows]
    return out


def compile_cards(work):
    slots = [(n, cat, e, l) for cat, xs in SLOTS.items() for n, e, l in xs] + \
            [(n, cat, e, l) for cat, vs in VARIANTS.items() for n, e, l, _ in vs.values()]
    (work / "IRCards.gf").write_text(
        f"abstract IRCards = {grammar_parents()} ** {{\n" + "".join(f"fun {n} : {c} ;\n" for n, c, _, _ in slots) + "}\n")
    (work / "IRCardsEng.gf").write_text(
        f"concrete IRCardsEng of IRCards = {grammar_parents('Eng')} ** {{\n" +
        "".join(f"lin {n} = {e} ;\n" for n, _, e, _ in slots) + "}\n")
    (work / "IRCardsLean.gf").write_text(
        f"concrete IRCardsLean of IRCards = {grammar_parents('Lean')} ** {{\n" +
        "".join(f"lin {n} = {l} ;\n" for n, _, _, l in slots) + "}\n")
    return Grammar(work, "IRCards", ("IRCardsEng", "IRCardsLean"), work)


def patterns(name, args, result=None):
    """The plain card and one layout variant per argument whose category has one."""
    used = {c: 0 for c in SLOTS}
    base = []
    for a in args:
        base.append(SLOTS[a][used[a] % len(SLOTS[a])][0])
        used[a] += 1
    trees = [(None, base)]
    for k, a in enumerate(args):
        # The list variant of an outline changes only the wording of a choice.
        if base[k] in VARIANTS.get(a, {}) and (a != "Outline" or name.startswith("There")):
            variant, _, _, note = VARIANTS[a][base[k]]
            v = list(base)
            v[k] = variant
            trees.append((note, v))
    out = [(note, f"({name} {' '.join(v)})" if v else name) for note, v in trees]
    if result == "Ty":  # a type has no sentence of its own; show it in "Let v be …"
        out = [(note, f"(LetTy SV5 {t} SO)") for note, t in out]
    if result == "ClassAdj":  # a class adjective is shown in "Assume that v is … and adj₂."
        out = [(note, f"(AssumeIsTwo SV5 {t} SCA2 SO)") for note, t in out]
    return out


# ---------- examples from the readings ----------

LEAVES = {"v_": "Var", "l_": "Lbl", "n_": "Numeral", **CARD_LEAVES}
EXAMPLES = 2            # per card
CANDIDATES = 6          # smallest example trees per rule that are linearized before choosing
LONGEST = 420           # characters; a second example longer than this is left out


def tree_of(text):
    """A GF tree as printed (root application without brackets) -> (head, [children])."""
    tokens = re.findall(r"\(|\)|[^\s()]+", "(" + text + ")")
    pos = 0

    def node():
        nonlocal pos
        token = tokens[pos]
        pos += 1
        if token != "(":
            return (token, [])
        head, pos = tokens[pos], pos + 1
        children = []
        while tokens[pos] != ")":
            children.append(node())
        pos += 1
        return (head, children)
    root = node()
    if pos != len(tokens):
        raise ValueError(f"Malformed tree {text[:80]}")
    return root


def text_of(node):
    head, children = node
    return head if not children else "(" + " ".join([head, *map(text_of, children)]) + ")"


def size(node):
    return 1 + sum(map(size, node[1]))


def sentence_trees(root, sigs):
    """For each rule node of a reading: the nearest enclosing outline (the sentence that contains it), with
    the rest of the text replaced by the placeholder SO. Yields (rule, example tree)."""
    kinds = {n: (args, result) for n, args, result in sigs}
    rest = {n for n, args, result in sigs if result == "Outline" and args[-1:] == ["Outline"] and args[0] != "Outline"}

    def cut(node):
        head, children = node
        return (head, children[:-1] + [("SO", [])]) if head in rest else node

    def walk(node, sentence):
        head, children = node
        if head in kinds:
            if kinds[head][1] == "Outline":
                sentence = cut(node)
            if sentence is not None:
                yield head, sentence
        for child in children:
            yield from walk(child, sentence)
    yield from walk(root, None)


def grammar_sha():
    h = hashlib.sha256()
    for f in grammar_files():
        h.update(f.read_bytes())
    return h.hexdigest()


def order(paper):
    """Pages in the order of Tables/Pages.tsv; any other key after them."""
    from runner import KEYS
    return (KEYS.index(paper) if paper in KEYS else len(KEYS), paper)


def rank(o):
    """A fixed order on example candidates: smaller trees first, then by page, readings before glossaries."""
    return (o["size"], order(o["paper"]), o["part"] != "reading", o["heading"], o["name"], o["tree"])


def shortlist(options):
    """The smallest sentence trees, at most two from one page."""
    picked, per_paper = [], {}
    for o in sorted(options, key=rank):
        if len(picked) == CANDIDATES:
            break
        if per_paper.get(o["paper"], 0) < 2:
            picked.append(o)
            per_paper[o["paper"]] = per_paper.get(o["paper"], 0) + 1
    return picked


def save_usage(kind, usage, sources, part, selectors=None):
    """Save which rules each checked text of one full run uses, and each rule's example candidates.
    usage maps (page, heading, declaration) to a GF tree; sources maps the same keys to (grammar,
    grammar name, folder); part is "reading" or "glossary". selectors maps the same keys to the selector of each
    text, for the frames of Tables/Frames.tsv that the texts use and those they read without their frame (see
    `frame_use`)."""
    sigs = signatures()
    names = [n for n, _, _ in sigs]
    texts = [{"paper": k[0], "heading": k[1], "name": k[2], "part": part,
              "rules": sorted(n for n in names if re.search(rf"\b{n}\b", tree))} for k, tree in usage.items()]
    found = {}
    for k, tree in usage.items():
        for rule, sentence in sentence_trees(tree_of(tree), sigs):
            o = {"size": size(sentence), "paper": k[0], "part": part, "heading": k[1], "name": k[2],
                 "tree": text_of(sentence)}
            old = found.setdefault(rule, {}).get(o["tree"])
            if old is None or rank(o) < rank(old):
                found[rule][o["tree"]] = o
    wanted = {rule: shortlist(options.values()) for rule, options in found.items()}
    # Linearize every candidate with its own text's lexicon, extended by the placeholder SO.
    by_text = {}
    for picked in wanted.values():
        for o in picked:
            by_text.setdefault((o["paper"], o["heading"], o["name"]), set()).add(o["tree"])
    lin = {}
    _, so_eng, so_lean = SLOTS["Outline"][0]
    for k, trees in by_text.items():
        g, gname, folder = sources[k]
        x = "X" + gname
        (folder / f"{x}.gf").write_text(f"abstract {x} = {gname} ** {{ fun SO : Outline ; }}\n")
        (folder / f"{x}Eng.gf").write_text(f"concrete {x}Eng of {x} = {gname}Eng ** {{ lin SO = {so_eng} ; }}\n")
        (folder / f"{x}Lean.gf").write_text(f"concrete {x}Lean of {x} = {gname}Lean ** {{ lin SO = {so_lean} ; }}\n")
        gx = Grammar(folder, x, (x + "Eng", x + "Lean"), folder)
        trees = sorted(trees)
        eng = gx.batch([f"l -lang={x}Eng {t}" for t in trees], x)
        lean = gx.batch([f"l -lang={x}Lean {t}" for t in trees], x)
        for t, e, l in zip(trees, eng, lean):
            lin[(k, t)] = (shown(e[0]), shown(l[0]))
    for picked in wanted.values():
        for o in picked:
            o["eng"], o["lean"] = lin[((o["paper"], o["heading"], o["name"]), o["tree"])]
    path = USAGE[kind][0]
    path.parent.mkdir(parents=True, exist_ok=True)
    used, missed = set(), {}
    for k, s in (selectors or {}).items():
        if k in usage:
            used |= s.frames | getattr(s, "of_frames", set())
            for c, why in s.frames_missed.items():
                missed.setdefault(c, {"why": why, "texts": 0})["texts"] += 1
    path.write_text(json.dumps({"grammar_sha256": grammar_sha(), "texts": texts, "examples": wanted,
                                "frames": {"used": sorted(used), "missed": missed}},
                               ensure_ascii=False, indent=1) + "\n")


def frame_use():
    """The frames of Tables/Frames.tsv that no checked text uses, though their constant occurs in one, from the saved
    runs: {constant: (why, number of texts)}. A frame of two or more slots reads only a claim, and "the {label} of
    {1}" only a value of one argument: a function's frame of several slots is never used (v0.1)."""
    used, missed = set(), {}
    for path, _, _ in USAGE.values():
        if path.exists():
            data = json.loads(path.read_text()).get("frames", {})
            used |= set(data.get("used", []))
            for c, m in data.get("missed", {}).items():
                why, n = missed.get(c, (m["why"], 0))
                missed[c] = (why, n + m["texts"])
    return {c: m for c, m in sorted(missed.items()) if c not in used}


def load_usage():
    """All saved runs: (texts, {rule: candidates}, one note per run)."""
    texts, options, notes = [], {}, []
    current = grammar_sha()
    for path, command, what in USAGE.values():
        if not path.exists():
            notes.append(f"{what}: missing, run `{command}`")
            continue
        data = json.loads(path.read_text())
        texts += data["texts"]
        for rule, found in data["examples"].items():
            options.setdefault(rule, []).extend(found)
        notes.append(f"{what} (`{command}`" +
                     (")" if data["grammar_sha256"] == current else "; checked with an older grammar, run it again)"))
    return texts, options, notes


def examples(options):
    """{rule: [(where, English, Lean)]}: the shortest sentences that use each rule, from different pages."""
    result = {}
    for rule, found in options.items():
        unique = {}
        for o in found:
            if o["tree"] not in unique or rank(o) < rank(unique[o["tree"]]):
                unique[o["tree"]] = o
        rows = sorted(shortlist(unique.values()), key=lambda o: (len(o["eng"]),) + rank(o)[1:])
        chosen = []
        for o in rows:
            if len(chosen) == EXAMPLES:
                break
            if chosen and (o["paper"] == chosen[0]["paper"] or o["eng"] == chosen[0]["eng"] or len(o["eng"]) > LONGEST):
                continue
            chosen.append(o)
        result[rule] = [(f"{o['paper']} {o['heading']}", o["eng"], o["lean"]) for o in chosen]
    return result


def shown(s):
    s = f" {s} ".replace(" PARA ", " ¶ ").replace(" INMARK ", " [– ").replace(" NEXTMARK ", " – ")
    s = s.replace(" OUTMARK ", " ] ").replace(" GLUE ", "").strip()
    return s.replace("|", "\\|")


def write_cards(work):
    """Rewrite RULE-CARDS.md from the saved usage of all runs. work is a scratch folder."""
    copy_grammar(work)
    g = compile_cards(work)
    table = tiers()
    sigs = signatures()
    names = [n for n, _, _ in sigs]
    missing, extra = sorted(set(names) - set(table)), sorted(set(table) - set(names))
    if missing:
        raise ValueError(f"Tables/RuleTiers.tsv has no row for these rules of the grammar extensions: {missing}")
    if extra:
        raise ValueError(f"RuleTiers.tsv lists rules the grammar does not have (renamed or removed?): {extra}")
    if any(table[n]["tier"] not in TIERS for n in names):
        raise ValueError(f"RuleTiers.tsv: unknown tiers {sorted({table[n]['tier'] for n in names} - set(TIERS))}")
    texts, options, notes = load_usage()
    uses = [(x, set(x["rules"]) & set(names)) for x in texts]
    readings = {n: [x for x, u in uses if n in u] for n in names}
    cards = {}
    for name, args, result in sigs:
        rows = patterns(name, args, result)
        eng = g.batch([f"l -lang=IRCardsEng {t}" for _, t in rows], "IRCards")
        lean = g.batch([f"l -lang=IRCardsLean {t}" for _, t in rows], "IRCards")
        seen, out = set(), []
        for (note, _), e, l in zip(rows, eng, lean):
            if e[0] not in seen:
                seen.add(e[0])
                out.append((note, shown(e[0]), shown(l[0])))
        cards[name] = out
    found = examples(options)
    digests = {name: card_digest(name, args, result, cards[name]) for name, args, result in sigs}

    def valid(n):
        return signature_counts(table[n]["reviewed by"], digests[n])

    def signed(rules):
        return sum(valid(n) for n in rules)

    def signature(n):
        given, d = table[n]["reviewed by"].strip(), digests[n]
        if valid(n):
            return given
        return f"— card `{d}`" + (f" (signed for card `{given.split()[-1]}`)" if given else "")

    lines = ["# Rule cards", "",
             "Generated by `cards.py` from the grammar and the saved rule usage of the checked texts; do not edit. "
             "Each card shows the English and the Lean "
             "of one rule on placeholder arguments (P, Q: claims; X, Y: terms; T: a type; x, y, t: variables; "
             "b ∈ B: a chosen object; …: the rest of the text). To review a rule, check that a mathematician reads the English as the "
             "Lean says, then put your name and the card's digest (in its Signed column) in the `reviewed by` "
             "column of `RuleTiers.tsv`, as “Ada 3f2a9c1d”. A signature counts only for the card it names: when a "
             "rule's English or Lean changes, so does its digest, and the rule needs signing again. "
             "A reading is reviewed when every rule it uses is signed. Labels of Lean constants need no card: "
             "their words are the project's (`Tables/Labels.tsv`, which has its own `reviewed by` column) or, where "
             "it gives none, made by one fixed rule (`label_words` in `selector.py`). Rows marked “e.g.” are real "
             "examples: the shortest sentences of the checked readings and glossary definitions that use the "
             "rule, with the rest of the text as “…”, from two pages where possible. "
             f"[How it is checked]({os.path.relpath(ROOT / 'README.md', BASE)})", "",
             "Built from: " + "; ".join(notes) + ".", "",
             "## Review status by page", "",
             "| Page | Texts | Rules used | New rules | " + " | ".join(TIERS) + " | Signed |",
             "|---|---:|---:|---:|" + "---:|" * len(TIERS) + "---:|"]
    papers = sorted({x["paper"] for x, _ in uses if x["part"] == "reading"}, key=order)
    groups = [(p, [u for x, u in uses if x["part"] == "reading" and x["paper"] == p]) for p in papers]
    groups.append(("Glossary", [u for x, u in uses if x["part"] == "glossary"]))
    seen = set()
    for label, group in groups + [("All", [u for _, u in uses])]:
        rules = set().union(*group) if group else set()
        counts = [sum(table[n]["tier"] == tier for n in rules) for tier in TIERS]
        new = "" if label == "All" else str(len(rules - seen))
        seen |= rules
        lines.append(f"| {label} | {len(group)} | {len(rules)} | {new} | " + " | ".join(map(str, counts)) +
                     f" | {signed(rules)} |")
    used = [n for n in names if readings[n]]
    # A rule of the project's own extension that no checked text uses is a warning: a selector hook may have been
    # lost (as happened in a test project's round), or the rule never applies.
    idle = sorted(n for n in extension_rules() if n in readings and not readings[n])
    if idle:
        print(f"warning: rules of the project's grammar extensions that no checked text uses: {', '.join(idle)} "
              "(a lost selector hook, or a rule that never applies)", flush=True)
    unused = frame_use()
    if unused:
        print("warning: frames of Tables/Frames.tsv that no checked text uses: " +
              "; ".join(f"{c} ({why}; {n} texts)" for c, (why, n) in unused.items()), flush=True)
    per = sorted(len(u) for _, u in uses)
    lines += ["", "“Texts” counts the checked readings of a page; the glossary row counts the checked "
              "definitions of all glossary pages. “New rules” counts the rules a row uses that no earlier row used. "
              f"The grammar has {len(names)} rules; {len(names) - len(used)} are used by no checked text"
              + (f" ({', '.join(f'`{n}`' for n in names if not readings[n])})" if len(used) < len(names) else "")
              + ". " + (f"A text uses between {per[0]} and {per[-1]} rules (median {per[len(per) // 2]})." if per else "")
              + (f" **Rules of the project's grammar extensions that no checked text uses: {', '.join(f'`{n}`' for n in idle)}** "
                 "(a lost selector hook, or a rule that never applies)." if idle else "")
              + (" **Frames of `Tables/Frames.tsv` that no checked text uses, though their constant occurs:** " +
                 "; ".join(f"`{c}` ({why}; {n} texts)" for c, (why, n) in unused.items()) + "." if unused else ""),
              ""]
    for tier in TIERS:
        lines += [f"## {tier.capitalize()}", "", TIER_TEXT[tier], "",
                  "| Rule | English | Lean | Texts | Check | Signed |", "|---|---|---|---:|---|---|"]
        for name in names:
            if table[name]["tier"] != tier:
                continue
            count = len(readings[name])
            papers_n = len({x["paper"] for x in readings[name]})
            for k, (note, e, l) in enumerate(cards[name]):
                first = k == 0
                label = f"`{name}`" if first else f"↳ if {note}"
                lines.append(f"| {label} | {e} | `{l}` | " + (f"{count} ({papers_n} pages)" if first else "") +
                             " | " + table[name]["what to check"].replace("|", "\\|") * first + " | " +
                             signature(name) * first + " |")
            if name != "Reading":   # the whole reading is its own example
                for where, e, l in found.get(name, []):
                    lines.append(f"| ↳ e.g. {where} | {e} | `{l}` |  |  |  |")
        lines.append("")
    rows = table_rows()
    if any(rows.values()):
        lines += ["## The project's tables", "",
                  "Rows that say what words mean, which the kernel check does not cover (a label's words, a frame's "
                  "sentence, a type read “a *label* over A”). Sign a row like a card: your name and the row's digest "
                  "in its last column, `reviewed by`. A changed row needs signing again.", "",
                  "| Table | Rows | Signed |", "|---|---:|---:|"]
        lines += [f"| `{name}` | {len(rs)} | {sum(ok for *_, ok in rs)} |" for name, rs in rows.items() if rs]
        for name, rs in rows.items():
            todo = [(k, r, d) for k, r, d, ok in rs if not ok]
            if todo:
                cells = [c for c in (todo[0][1].keys()) if c not in ("reviewed by",) + tuple(SIGNED_TABLES[name])]
                lines += ["", f"### Unsigned rows of `{name}`", "", "| Row | " + " | ".join(cells) + " | Digest |",
                          "|---|" + "---|" * len(cells) + "---|"]
                lines += [f"| `{k}` | " + " | ".join((r.get(c) or "").replace("|", "\\|") for c in cells) + f" | `{d}` |"
                          for k, r, d in todo]
        lines.append("")
    (BASE / "RULE-CARDS.md").write_text("\n".join(lines))
    return len(names), len(used)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="ir-cards-") as temp:
        total, used = write_cards(Path(temp))
    print(f"Rule cards: {used} of {total} rules used by the checked texts; see RULE-CARDS.md")
