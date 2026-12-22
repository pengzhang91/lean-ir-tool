"""Select a GF tree from the structural Lean export (Export.lean).

Constructions are chosen by the shape of the expression: binder types, hypotheses,
logical connectives and the head constants of atoms. The theorem name is never consulted.
Constants with a construction of their own come first; every other constant is shown by its label, a phrase made
from its Lean name by `label_words`, with its arguments in Lean's order, or in the words that
Frames.tsv gives it.

The constructions here are the core's. A grammar extension X of the project (runner.GRAMMARS) adds its own in X.py,
next to X.gf, with `construction` and `notation`, which X.py imports from this module:

    @construction("term", "Inner.inner")
    def inner(s, n, scope):
        args = n[2]
        if len(args) == 3 and s.is_type(args[0]):
            return node("InnerT", s.ty(args[0]), s.term(args[1], scope), s.term(args[2], scope))

    notation("Inner.inner")

A construction gets the selector `s` and an application `n` of its constant, ["const", c, args, …]. It returns a
GF tree, or None to leave `n` to the other constructions. An extension's constructions are tried first, so each
must take only what the core would read otherwise as a label. Kinds: "term" and "prop" (s, n, scope), "type" (s, n)
and "instance" (s, class application, scope, rest), for an instance argument [C …]: `rest()` reads the rest of the
outline and must be called, before anything else is read, by a construction that returns a tree.

An extension whose vocabulary changes how a whole reading is laid out (names of a category of its own, definitions
it introduces, binders it reads) subclasses Selector, decorated with `@selector_class`, and overrides the methods
it needs, calling super() for the rest: the hooks prepare, retry, name_before, name_after, bound_kind, define,
shows_proofs and ref, or step, ty, prop and term themselves. `lexicon` adds the names of its own categories to a
reading's lexicon, `card_slots` gives the rule cards placeholders for its categories, and notation(binds=True)
marks constants whose claim introduces a variable of its own (see `introduces`).
"""
import csv
import hashlib
import importlib.util
from pathlib import Path
import inspect
import math
import re
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import BASE, CONFIG, GRAMMARS, MAX_COMBINATIONS, OWN_MODULES, parameter_sizes, table  # noqa: E402

NAT = ["const", "Nat", []]
# Display names for bound variables. Renaming is α-equivalence, so the kernel check covers it.
# A row with a paper applies to that paper only. A row whose Lean name is a constant gives the
# name of a named term headed by that constant ("Let t⋆ = …"), in place of its first letter.
_rows = table("Renaming.tsv")
RENAMING = {r["Lean name"]: r["display name"] for r in _rows if not r["page"]}
# The project's label lexicon: words for constants whose names do not read as English (*s inf* → *infimum*). A label
# is a name; the kernel check does not depend on it, so the table is reviewed for names that mislead. A row with a
# page applies on that page only, before the row without one (papers that name one notion differently: Angluin's
# "Condition 2" is "Angluin's condition" in later papers); "plural" gives the plural where `plural` would get it wrong.
# LABEL_WORDS and LABEL_PLURALS are those of the page in hand (`use_page`; every page's at first).
_label_rows = table("Labels.tsv")
_GENERAL_WORDS = {r["constant"]: r["words"] for r in _label_rows if not r.get("page")}
_GENERAL_PLURALS = {r["constant"]: r["plural"] for r in _label_rows if not r.get("page") and r.get("plural")}
_PAGE_WORDS, _PAGE_PLURALS = {}, {}
for _r in _label_rows:
    if _r.get("page"):
        _PAGE_WORDS.setdefault(_r["page"], {})[_r["constant"]] = _r["words"]
        if _r.get("plural"):
            _PAGE_PLURALS.setdefault(_r["page"], {})[_r["constant"]] = _r["plural"]
LABEL_WORDS, LABEL_PLURALS = dict(_GENERAL_WORDS), dict(_GENERAL_PLURALS)
_IN_HAND = [None]


def use_page(page):
    """Make LABEL_WORDS and LABEL_PLURALS those of page `page` (in place: the modules that import them see the change):
    its own rows of Tables/Labels.tsv before the rows without a page."""
    if _IN_HAND[0] == page:
        return
    words = {**_GENERAL_WORDS, **_PAGE_WORDS.get(page, {})}
    plurals = {c: p for c, p in _GENERAL_PLURALS.items() if c not in _PAGE_WORDS.get(page, {})}
    LABEL_WORDS.clear()
    LABEL_WORDS.update(words)
    LABEL_PLURALS.clear()
    LABEL_PLURALS.update({**plurals, **_PAGE_PLURALS.get(page, {})})
    _IN_HAND[0] = page


for _page in [None, *_PAGE_WORDS]:
    _words = {**_GENERAL_WORDS, **_PAGE_WORDS.get(_page, {})}
    _twice = sorted({w for w in _words.values() if list(_words.values()).count(w) > 1})
    if _twice:
        raise SystemExit(f"Tables/Labels.tsv: two constants with the same words{f' on page {_page}' if _page else ''}: "
                         + ", ".join(_twice))
PAPER_RENAMING, PREFERRED = {}, {}
for _r in _rows:
    if _r["page"]:
        (PREFERRED if "." in _r["Lean name"] else PAPER_RENAMING).setdefault(_r["page"], {})[_r["Lean name"]] = \
            _r["display name"]
# A label with several arguments may read as a short sentence: {label} is the label in italics and
# {1}, {2}, … are the shown arguments in Lean's order, e.g. "{1} {label} {3} on {2}". A function of one
# argument may instead have the frame OF_FRAME: "the {label} of {1}" (the rule LblOf). An empty paper
# means every paper.
FRAMES = {r["constant"]: r["frame"] for r in table("Frames.tsv")}
# Types whose label names what an element of the type is, applied to one or two types: "a *language family* over α"
# (TLblOver), not "an element of *language family*(α)". Not every type: an element of *ring of integers*(K) is an
# integer of K, not a ring; so a project lists them (Tables/Over.tsv: constant, why), and the list is audited.
OVER_TYPES = {r["constant"] for r in table("Over.tsv")}
OF_FRAME = "the {label} of {1}"
FRAME_WORD = re.compile(r"[a-z]+")
# A frame's tokens: {label}, a slot {k}, a lower-case word (with hyphens inside, as the reader's tokenizer reads
# "perfect-matching": one word), or one of ( ) , - (written with or without spaces: "({2}, {3})", "{2}-{label}").
FRAME_TOKEN = re.compile(r"\{label\}|\{[1-9]\}|[a-z]+(?:-[a-z]+)*|[(),\-]")
# Words a frame may not add: the grammar's own connectives and quantifier words, which would make the
# sentence ambiguous or look like logic the label does not have. "and" and "the" may join a frame's slots and nouns
# ("{1} and {2} are {label}", "{2} is the {label} of {1}"); a frame whose sentence another rule also reads has two
# parses, and the reading fails its check (checkrows.py tries each frame).
FRAME_STOP = {"or", "not", "if", "then", "iff", "only", "every", "some", "each", "all", "any", "no", "there",
              "exists", "holds", "hold", "does", "such", "that", "let", "be", "suppose", "it", "case", "false", "true",
              "following", "where", "when", "always", "eventually", "never"}


def frame_tokens(frame):
    """[(token, glued)]: the frame's tokens, each with whether it is written right after the one before (no space)."""
    out, pos = [], 0
    for m in FRAME_TOKEN.finditer(frame):
        if frame[pos:m.start()].strip():
            raise ValueError(f"Malformed frame {frame!r}")
        out.append((m.group(), bool(out) and m.start() == pos))
        pos = m.end()
    if frame[pos:].strip():
        raise ValueError(f"Malformed frame {frame!r}")
    return out


def frame_arity(frame):
    """The number of arguments of a frame; raises unless {label} and each {k} occur exactly once, there are at least
    two, and its words are not the grammar's own."""
    tokens = [t for t, _ in frame_tokens(frame)]
    slots = [int(t[1:-1]) for t in tokens if re.fullmatch(r"\{[1-9]\}", t)]
    bad = [t for t in tokens if FRAME_WORD.fullmatch(t) and t in FRAME_STOP]
    if tokens.count("{label}") != 1 or sorted(slots) != list(range(1, len(slots) + 1)) or len(slots) < 2 or bad:
        raise ValueError(f"Malformed frame {frame!r}")
    return len(slots)


def frame_sentence(frame, label, slots):
    """The frame with its label and slots filled in: "{1} is {label} for {2}" ↦ "X is *label* for Y"."""
    return re.sub(r"\{([1-9])\}", lambda m: slots[int(m[1]) - 1], frame.replace("{label}", f"*{label}*"))


for _f in FRAMES.values():
    if _f != OF_FRAME:
        frame_arity(_f)


def frame_negation(frame):
    """The frame of the negation when a copula comes before the label: "is" → "is not", "are" → "are not",
    "has" → "does not have". None otherwise (the negation then reads "it is not the case that …")."""
    words = frame.split()
    for i, w in enumerate(words[:next(k for k, u in enumerate(words) if "{label}" in u)]):
        if w in ("is", "are"):
            return " ".join(words[:i + 1] + ["not"] + words[i + 1:])
        if w == "has":
            return " ".join(words[:i] + ["does", "not", "have"] + words[i + 1:])
    return None


def frame_val_slots(frame):
    """The slots of a frame that take a Val (FieldVal: the term as an operand, the same words) instead of a Term. None,
    unless the frame's Term slots would combine into more rules than GF can compile (runner.MAX_COMBINATIONS: a
    Term carries a precedence with 13 values, so six slots make 13^6). Then every slot except those next to the
    label, in the frame or in its negation: those are bracketed as a label alone (`beside`), which needs the Term's
    precedence."""
    n = frame_arity(frame)
    if parameter_sizes().get("Term", 1) ** n <= MAX_COMBINATIONS:
        return set()
    near = set()
    for f in filter(None, (frame, frame_negation(frame))):
        ws = [w for w, _ in frame_tokens(f)]
        near |= {int(w[1:-1]) for i, w in enumerate(ws)
                 if re.fullmatch(r"\{[1-9]\}", w) and "{label}" in ws[max(i - 1, 0):i + 2]}
    return set(range(1, n + 1)) - near
COMPREHENSIONS = {"setOf": "ABCDEFH", "Set.ofPred": "ABCDEFH", "Finset.filter": "IJKMN"}
SYMBOLIC = {"LE.le", "Membership.mem", "HasSubset.Subset"}
# A label beginning with one of these words is a verb phrase: "H has …", not "H is has …".
VERBS = {'identifies', 'decides', 'have', 'learns', 'stabilizes', 'extends', 'presents', 'admits', 'belongs', 'achieves', 'has', 'lies', 'matches', 'can', 'holds', 'is', 'contains', 'solves', 'agrees', 'realizes', 'dominates', 'separates', 'satisfies', 'covers', 'are', 'generates'}


def label_negation(words):
    """(words before the italics, words in italics) of a verb label's negation: *satisfies C* → does not *satisfy C*,
    *has P* → does not *have P*, *can P* → cannot *P*; a copular label → is not *words*. None for a label that begins with
    "is" or "are" (*is VNP*), whose negation stays "it is false that X *is VNP*": "X is not *VNP*" denies the label
    *VNP*, which a project may have beside it."""
    first, _, rest = words.partition(" ")
    if first not in VERBS:
        return "is not", words
    if first in ("is", "are"):
        return None
    if first == "can":
        return "cannot", rest
    if first in ("has", "have"):
        return ("do not" if first == "have" else "does not"), " ".join(["have", rest]).strip()
    if first.endswith("ies") and first != "lies":
        base = first[:-3] + "y"
    elif first.endswith(("ches", "shes", "sses", "xes", "zzes")):   # realizes → realize, not realiz
        base = first[:-2]
    elif first.endswith("s"):
        base = first[:-1]
    else:
        return "does not", words
    return "does not", " ".join([base, rest]).strip()


# Names that would collide with English words of the grammar or with formal binders.
RESERVED = {"a", "an", "it", "i", "n", "c", "subject", "the", "is", "be", "if", "or", "and", "on", "at", "to", "of",
            "o"}   # o( ) is little o (LittleOTop)
RELATIONS = {"Eq": "Eq", "Ne": "Ne", "LE.le": "Le", "LT.lt": "Lt", "GE.ge": "Ge", "GT.gt": "Gt", "Dvd.dvd": "Dvd"}
OPERATORS = {"HAdd.hAdd": "Add", "HSub.hSub": "Minus", "HMul.hMul": "Mul", "HDiv.hDiv": "Div", "HPow.hPow": "Pow",
             "Union.union": "Union", "Inter.inter": "Inter", "SDiff.sdiff": "Diff", "HSMul.hSMul": "SMul",
             "HMod.hMod": "Mod", "HAppend.hAppend": "Append"}
# The types whose arithmetic wraps around and that a reading shows as numbers ({0, …, n − 1}) or by a type name: a
# number converted to them takes a remainder, and a numeral of them may be another number. Not ZMod: ℤ/nℤ, whose
# elements are residue classes and whose operations, numerals and conversions are those of the classes (conventions).
MODULAR = {"Fin", "BitVec", "UInt8", "UInt16", "UInt32", "UInt64", "USize", "Int8", "Int16", "Int32", "Int64",
           "ISize"}
# Numbers with infinities added, whose operations follow conventions at the infinities (structure path excluded).
EXTENDED = {"EReal", "ENat", "ENNReal", "WithTop", "WithBot"}

# Exact arithmetic is an allow-list (Web/conventions.html). Export.lean records the roots of an operation's instance
# (`instanceRoots`): an assumption of the statement (with the assumed class and all the classes it extends), or an
# instance with its class and carriers. The operation is read only if every root is
# - an assumption whose classes make it exact (ASSUMED: − and negation in an additive group, / and ⁻¹ in a group, a
#   group with zero or a division ring, ^ with a natural exponent in a monoid and with an integer exponent where ⁻¹ is
#   exact, n • a in an action, an algebra or as repeated addition (a natural or integer n: as repeated addition, in a
#   module or an algebra, not in a bare action of ℕ or ℤ, which need not agree with the addition), + and · when
#   associative, ∑ ∏ in any; not a bare [Sub α] or [Div α], truncated subtraction (OrderedSub), a Euclidean domain's /
#   and mod, or x ^ (n : ℤ) and (n : ℤ) • a in a DivInvMonoid or SubNegMonoid, whose ⁻¹ and negation are not inverses),
# - an instance on a number type that allows it (EXACT; on ℕ, − and / are written (a − b)₊ and ⌊a / b⌋), or a library
#   instance whose operation the conventions page states (STATED: on linear maps, permutations),
# - a lift (Prod, Finsupp, Matrix, Polynomial, MvPolynomial, WithLp, …; functions are followed as generic instances: +
#   − · ^ • ∑ ∏, not / ⁻¹ mod or an integer power, which are not those of the entries: A ^ (−1 : ℤ) is a matrix's
#   inverse), or a measure's + and • (setwise),
# - or one on a type or from a class the project vouches for in ir.toml ([arithmetic] exact and exact_classes for
#   + − · ^ • ∑ ∏ and negation, division and division_classes
#   for / ⁻¹ and mod).
OPERATION = {"HAdd.hAdd": "+", "HSub.hSub": "−", "HMul.hMul": "·", "HDiv.hDiv": "/", "Neg.neg": "negation",
             "HPow.hPow": "^", "HSMul.hSMul": "•", "Inv.inv": "⁻¹", "Finset.sum": "∑", "Finset.prod": "∏",
             "HMod.hMod": "mod", "Dvd.dvd": "∣"}
# A power with an integer exponent and a multiple by an integer: x ^ (−1 : ℤ) = x⁻¹ and (−1 : ℤ) • a = −a.
BY_INTEGER = {"^": "zpow", "•": "zsmul"}
NUMBERS = {"Nat", "Int", "Rat", "NNRat", "Real", "Complex", "NNReal", "ENNReal"}
EXACT = {**{op: NUMBERS for op in ("+", "·", "^", "•", "∑", "∏")},
         "−": {"Int", "Rat", "Real", "Complex"}, "negation": {"Int", "Rat", "Real", "Complex"},
         "/": {"Rat", "NNRat", "Real", "Complex", "NNReal", "ENNReal"},
         "⁻¹": {"Rat", "NNRat", "Real", "Complex", "NNReal", "ENNReal"},
         "mod": {"Nat", "Int"}, "∣": {"Nat", "Int"}}
EXACT |= {"zpow": EXACT["⁻¹"] | {"Int"}, "zsmul": EXACT["negation"]}   # the class Pow ℝ ℤ also names ℤ
# The unit group's own inverse and division (Export follows its other operations to those of the monoid).
for _op in ("⁻¹", "/", "zpow"):
    EXACT[_op] = EXACT[_op] | {"Units"}
ASSUMED = {"∑": None, "∏": None,   # None: any assumption
           "+": {"AddSemigroup"}, "·": {"Semigroup"},   # associative, so that a · b · c needs no brackets
           "−": {"AddGroup"}, "negation": {"AddGroup"},
           "/": {"Group", "GroupWithZero", "DivisionRing"}, "⁻¹": {"Group", "GroupWithZero", "DivisionRing"},
           "^": {"Monoid"}, "zpow": {"Group", "GroupWithZero", "DivisionRing"},
           "•": {"MulAction", "Algebra", "AddMonoid"}, "zsmul": {"AddGroup", "Module", "Algebra"}, "mod": set(),
           "∣": {"Semigroup"}}   # d ∣ q: there is c with q = d · c
# n • a by a natural number n from an assumption: as repeated addition or in a module or an algebra, where it is the
# same; not in a bare action of ℕ, which a second assumed structure of the type need not agree with.
NAT_MULTIPLE = {"AddMonoid", "Module", "Algebra"}
LIFTS = {"Prod", "Finsupp", "Matrix", "Polynomial", "MvPolynomial", "AddMonoidAlgebra", "MonoidAlgebra", "WithLp"}
# Measures add and scale setwise: (μ + ν)(s) = μ(s) + ν(s), (c • μ)(s) = c · μ(s).
for _op in ("+", "•", "∑"):
    EXACT[_op] = EXACT[_op] | {"MeasureTheory.Measure"}
# Library instances that Mathlib defines one at a time (bare Sub, SMul, Mul, Pow) before it builds a group or module from
# them, so that their roots name no structure, and whose operations the conventions page states: on linear maps
# (continuous ones too) +, − and r • f pointwise and f · g = f ∘ g; on permutations (Equiv.Perm) σ · τ = σ ∘ τ and σ^n
# the n-fold composition. By instance, not by type: Mathlib also has other instances on these types (the coextension
# of scalars acts on linear maps by precomposition), and a project may declare its own. Export records the instance of
# each root; a name of Mathlib's cannot be declared again by a project, which imports Mathlib.
STATED = {"LinearMap.instSMul": {"•", "zsmul"}, "LinearMap.instAdd": {"+"}, "LinearMap.instSub": {"−"},
          "LinearMap.instNeg": {"negation"}, "Module.End.instMul": {"·"},
          "ContinuousLinearMap.instSMul": {"•", "zsmul"}, "ContinuousLinearMap.add": {"+"},
          "ContinuousLinearMap.sub": {"−"}, "ContinuousLinearMap.neg": {"negation"},
          "ContinuousLinearMap.instMul": {"·"},
          "Equiv.Perm.instMul": {"·"}, "Equiv.Perm.instPowNat": {"^"}}
RING_OPERATIONS = {"+", "−", "·", "^", "•", "zsmul", "∑", "∏", "negation"}
_ARITHMETIC = CONFIG.get("arithmetic", {})
PROJECT_EXACT = {op: set(_ARITHMETIC.get("division" if op in ("/", "⁻¹", "mod", "zpow") else "exact", []))
                 for op in EXACT}
# Classes of the project whose operations it vouches for, assumed or as instances ([arithmetic] exact_classes,
# division_classes): its own structures (a lattice with a twist, say), which extend none that the allow-list knows.
# Like the types above, each is a claim about meaning: it is audited and signed like a rule.
PROJECT_CLASSES = {op: set(_ARITHMETIC.get("division_classes" if op in ("/", "⁻¹", "mod", "zpow") else "exact_classes",
                                           [])) for op in EXACT}


def inexact(c, n, roots, by=None, ambiguous=None, reading=False):
    """Why the operation c (an export node n with the roots of its instance; by: the head of a power's exponent type
    or a multiple's scalar type; ambiguous: an assumed action of ℕ or ℤ that could supply n • a too; reading: n is in a
    reading's own tree, where ℕ's truncated − and / are written natSub and natDiv) is not known to be
    exact arithmetic, or None when it is."""
    op = OPERATION.get(c)
    if op is None:
        return None
    if by == "Int" and op in BY_INTEGER:
        op = BY_INTEGER[op]
    # A power on a lift only with a natural exponent (Monoid.npow, the repeated product).
    lifts = op in RING_OPERATIONS and not (op == "^" and by not in (None, "Nat"))
    if op in ("−", "/") and len(n) > 3 and n[3] == "Nat" and not reading:
        return None   # NatSub, NatDiv
    shown = {"zpow": "^ with an integer exponent", "zsmul": "• by an integer"}.get(op, op)
    if not roots:   # every root skipped (a proof, a class of otherClasses) or none found: not known, so not read
        return f"{shown} by an instance whose origin is not known"
    for kind, heads, *more in roots:
        parents = set(more[0]) if more else set()
        if len(more) > 1 and op in STATED.get(more[1], ()):
            continue   # a library instance whose operation the conventions state (its other roots are judged too)
        if op == "zpow" and kind != "assumption" and heads and not any(h != "Int" for h in heads):
            return "^ with an integer exponent on ℤ is not known to be exact arithmetic"
        if kind == "assumption":
            allowed = NAT_MULTIPLE if op == "•" and by == "Nat" else ASSUMED[op]
            if allowed is None or allowed & set(heads) or PROJECT_CLASSES[op] & set(heads):
                continue
            assumed = heads[0].rsplit('.', 1)[-1] if heads else "an assumed operation"
            return f"{shown} from [{assumed}] is not known to be exact arithmetic"
        if kind == "unknown":
            return f"{op} by an instance whose origin is not known"
        if kind == "projectInstance":   # carriers all variables: the project's own operation, whatever it is built from
            return f"{shown} by the project's own instance of {heads[0].rsplit('.', 1)[-1]} is not known to be exact arithmetic"
        # An instance of a structure (a concrete CommRing, Group, Module, …): its operations are the structure's, exact
        # where an assumption of it would be; not on a type that wraps around (Fin: {0, …, n − 1} reads as numbers)
        # or that adds infinities to numbers (EReal: ⊥ + ⊤ = ⊥ by convention), whose operations a reader takes as those of
        # the numbers (the allow-list above names those that are, with the conventions page).
        allowed = NAT_MULTIPLE if op == "•" and by == "Nat" else ASSUMED[op]
        structural = bool(parents) and (allowed is None or bool(allowed & (parents | {kind}))) \
            or bool(PROJECT_CLASSES[op] & (parents | {kind}))
        for h in heads:
            if h in EXACT[op] or h in PROJECT_EXACT[op] or (lifts and h in LIFTS):
                continue
            if structural and h not in MODULAR and h not in EXTENDED:
                continue
            return f"{shown} on {h.rsplit('.', 1)[-1]} is not known to be exact arithmetic"
    if ambiguous:
        if op in ("^", "zpow"):
            return (f"x ^ n could be the repeated product or the assumed [{ambiguous.rsplit('.', 1)[-1]}], which need "
                    "not agree")
        return (f"n • a could be the repeated sum or the assumed [{ambiguous.rsplit('.', 1)[-1]}], which need not "
                "agree")
    return None


# x⁻¹ in ℤ/mℤ (v0.2). Mathlib defines it for every x (ZMod.inv): the inverse of x when x is a unit, and for another x
# a value no reader would guess (2⁻¹ = 1 in ℤ/4ℤ). A reading writes x⁻¹ only where it is the inverse: in ℤ/pℤ for a
# prime number p, a field, where 0⁻¹ = 0 as in ℝ (the conventions page); in ℤ/pℤ for a variable p that the statement
# assumes prime (Nat.Prime p or Fact (Nat.Prime p), a leading hypothesis); and for x a number prime to m.
ZMOD_INV = "ZMod.instInv"
LARGEST_TESTED = 10 ** 12   # a prime modulus is tested by trial division up to its square root


def prime_assumptions(n):
    """The variables p that the statement n assumes prime in its leading hypotheses: Nat.Prime p, Fact (Nat.Prime p)."""
    out = set()
    n = core(n) if is_node(n) else n
    while is_node(n) and n[0] == "forall":
        if n[3]:
            h = core(n[5])
            if is_const(h, "Fact") and len(h[2]) == 1:
                h = core(h[2][0])
            if is_const(h, "Nat.Prime") and len(h[2]) == 1 and core(h[2][0])[0] == "var" and not core(h[2][0])[2]:
                out.add(core(h[2][0])[1])
        n = core(n[6]) if is_node(n[6]) else n[6]
    return out


def closed_number(n, natural=False):
    """The value of a closed expression of numerals with +, −, ·, natural powers and negation, or None. Only for the
    modulus of ℤ/mℤ and a number in ℤ/mℤ, where − is that of residue classes. natural: n is a natural number (the
    modulus), whose − is truncated: a difference below 0 makes the value None (not known), as ordinary arithmetic
    would give another value (4 + (1 − 2) is 4 in ℕ)."""
    n = core(n)
    if n[0] == "nat":
        return n[1]
    if n[0] != "const":
        return None
    args = [a for a in n[2] if is_node(a) and a[0] != "named"]
    if n[1] in ("Nat.cast", "Int.cast", "Neg.neg") and args:
        v = closed_number(args[-1], natural)
        return None if v is None or (natural and n[1] == "Neg.neg") else -v if n[1] == "Neg.neg" else v
    if n[1] in ("HAdd.hAdd", "HSub.hSub", "HMul.hMul", "HPow.hPow") and len(args) == 2:
        a, b = closed_number(args[0], natural), closed_number(args[1], natural)
        if a is None or b is None or (n[1] == "HPow.hPow" and not 0 <= b <= 64):
            return None
        if natural and n[1] == "HSub.hSub" and a < b:
            return None
        return {"HAdd.hAdd": a + b, "HSub.hSub": a - b, "HMul.hMul": a * b}.get(n[1]) if n[1] != "HPow.hPow" else a ** b
    return None


def zmod_modulus(n, types):
    """The modulus m of the ℤ/mℤ that the term n lies in, as the export shows it inside n (a numeral's type, a
    conversion's target type) or a variable's binder type; None when n shows none. It looks inside n only through
    the operations of the ring itself (+, −, ·, /, negation, inverse, and the base of a power), whose operands lie in
    the same ℤ/mℤ: an argument of another function may lie in another (f : ZMod 5 → ZMod 4 applied to x : ZMod 5)."""
    stack = [n]
    while stack:
        x = stack.pop()
        if not is_node(x):
            continue
        x = core(x)
        ty = None
        if x[0] == "nat" and len(x) > 2 and isinstance(x[2], dict):
            ty = x[2].get("type")
        elif x[0] == "const" and x[1] in ("Nat.cast", "Int.cast") and len(x) > 3:
            ty = x[3].get("type") if isinstance(x[3], dict) else x[3] if is_node(x[3]) else None
        elif x[0] == "var" and not x[2]:
            ty = types.get(x[1])
        if is_node(ty) and is_const(ty, "ZMod") and len(core(ty)[2]) == 1:
            return core(ty)[2][0]
        if x[0] == "const" and x[1] in SAME_RING:
            args = [a for a in x[2] if is_node(a) and a[0] != "named"]
            stack.extend(args[:1] if x[1] == "HPow.hPow" else args)
    return None


# The operations whose explicit operands lie in the ring of their result (zmod_modulus).
SAME_RING = {"HAdd.hAdd", "HSub.hSub", "HMul.hMul", "HDiv.hDiv", "Neg.neg", "Inv.inv", "HPow.hPow"}


def zmod_inverse(n, roots, types, primes):
    """Whether n, an x⁻¹ whose instance is ZMod's own (roots), is the inverse of x in ℤ/mℤ (ZMOD_INV)."""
    if not roots or any(len(r) < 4 or r[3] != ZMOD_INV for r in roots):
        return False
    args = [a for a in n[2] if is_node(a) and a[0] != "named"]
    m = zmod_modulus(args[-1], types) if args else None
    if m is None:
        return False
    k = closed_number(m, natural=True)
    if k is not None:
        if 1 < k <= LARGEST_TESTED and all(k % d for d in range(2, math.isqrt(k) + 1)):
            return True
        x = closed_number(args[-1])
        return x is not None and k > 1 and math.gcd(x % k, k) == 1
    m = core(m)
    return m[0] == "var" and not m[2] and m[1] in primes
def refusal(tree):
    """Why a reading's own tree (the export of the proposition its Lean side elaborates to, `#check_statement`) writes
    something its words do not say, or None: arithmetic not known to be exact (`inexact`; ℕ's truncated − and / appear
    as natSub and natDiv, so a − or / on ℕ is refused), a numeral of a type that wraps around, or a conversion to one.
    The selector makes the same judgements before it writes a reading; this one covers every reading, however it was
    made (a project's constructions too)."""
    stack = [stow_cast_types(tree)]   # a cast's target type in a dict, as the selector sees it
    types, primes = binder_types(stack[0]), prime_assumptions(stack[0])
    while stack:
        x = stack.pop()
        if not isinstance(x, list) or not x or x[0] == "proof":
            continue   # a proof is not read (proof irrelevance): its inside (a tactic's term) writes nothing
        if x[0] == "const" and len(x) > 2:
            info = next((y for y in x[3:] if isinstance(y, dict) and "arith" in y), None)
            if info is not None:
                why = inexact(x[1], x, info["arith"], info.get("by"), info.get("ambiguous"), reading=True)
                if why and x[1] == "Inv.inv" and zmod_inverse(x, info["arith"], types, primes):
                    why = None
                if why:
                    return why
            if x[1] in ("Nat.cast", "Int.cast") and len(x) > 3 and isinstance(x[3], dict) and wraps(x[3]):
                return "a conversion to a type that wraps around takes a remainder"
        if x[0] == "nat" and len(x) > 2 and isinstance(x[2], dict) \
                and not exact_numeral(x[1], x[2]["type"], x[2].get("head", "")):
            return f"the numeral {x[1]} of a type that wraps around may be another number"
        stack.extend(y for y in x if isinstance(y, list))
        # The types a typed reading shows, (X : T) and (k : T), are written too.
        stack.extend(v for y in x if isinstance(y, dict) for k, v in y.items() if k == "type" and isinstance(v, list))
    return None


NAME = r"[^\W\d_][^\W_]*(?:_[^\W_]+)*'*[⋆∗]?"   # a star as in t⋆ is a superscript
# The types that a reading writes with a symbol ("x ∈ ℕ", "A ⊆ T"), as the selector's Ty trees begin.
SYMBOL_TYPES = ("TNat", "TReal", "TInt", "TComplex", "TRat", "TNonnegReal", "TPosNat", "(TFin ", "(TFinUpTo ", "(TFinset ",
                "(TSet ")


class NotInline(Exception):
    pass


def without_elem_proofs(n, modes):
    """n without the proofs in ⟨X⟩ (Fin.mk, Subtype.mk), which a reading leaves to Lean unless in mode "proofs"."""
    if not is_node(n) or "proofs" in modes:
        return n
    if n[0] == "const" and n[1] in ("Fin.mk", "Subtype.mk") and len(n[2]) == 2:
        return ["const", n[1], [without_elem_proofs(n[2][0], modes)], *n[3:]]
    return [without_elem_proofs(x, modes) if is_node(x) else
            [without_elem_proofs(y, modes) for y in x] if isinstance(x, list) else x for x in n]


def nat_value(t):
    """The value of a closed sum of numerals (2, 1 + 1, …), else None."""
    t = core(t)
    if t[0] == "nat":
        return t[1]
    if is_const(t, "HAdd.hAdd") and len(t[2]) == 2:
        a, b = nat_value(t[2][0]), nat_value(t[2][1])
        return a + b if a is not None and b is not None else None
    return None


def wraps(info):
    """Whether a recorded type ({"type": T, "head": H}) wraps around: T's head, or H, the head after unfolding
    reducible definitions (`abbrev Digit := Fin 10`), is MODULAR."""
    ty = core(info["type"])
    return (ty[0] == "const" and ty[1] in MODULAR) or info.get("head", "") in MODULAR


def exact_numeral(k, ty, head=""):
    """Whether the numeral k of the type ty means k: always, unless ty wraps around (MODULAR); there only 0, and k in
    Fin m or Fin (x + m) with k < m (m a closed sum of numerals: {0, …, 1} is Fin (1 + 1)). `head`: ty's head after
    unfolding reducible definitions; a synonym of a type that wraps around shows no bound, so only 0."""
    ty = core(ty)
    name = ty[1] if ty[0] == "const" else ""
    if k == 0:
        return True
    if head in MODULAR and head != name:
        return False
    if name not in MODULAR:
        return True
    if ty[1] != "Fin" or len(ty[2]) != 1:
        return False
    m = core(ty[2][0])
    if nat_value(m) is not None:
        return k < nat_value(m)
    return is_const(m, "HAdd.hAdd") and nat_value(m[2][1]) is not None and k < nat_value(m[2][1])


def node(op, *args):
    return op if not args else "(" + " ".join([op, *args]) + ")"


def tag(prefix, key):
    return prefix + hashlib.sha256(key.encode()).hexdigest()[:12]


# Classes named by an adjective ("Γ is *inhabited*"); the others are named by a noun ("F is a *field*").
ADJECTIVE_CLASSES = {"Inhabited", "Nonempty", "Nontrivial", "Countable", "Finite", "Infinite", "Unique", "IsEmpty",
                     "Denumerable", "Encodable", "Fintype"}


# Plurals the rule cannot make, of a label's head word (also at the end of a hyphenated word: sub-basis → sub-bases).
IRREGULAR_PLURALS = {"hypothesis": "hypotheses", "basis": "bases", "analysis": "analyses", "axis": "axes",
                     "thesis": "theses", "criterion": "criteria", "phenomenon": "phenomena", "matrix": "matrices",
                     "vertex": "vertices", "index": "indices", "simplex": "simplices", "radius": "radii",
                     "locus": "loci", "child": "children", "datum": "data", "automaton": "automata",
                     "data": "data", "series": "series", "species": "species"}
# A label's head word is the word before its first preposition (*method of presenting languages*, *CM field with
# root 5040*), else its last word.
PREPOSITIONS = {"of", "for", "with", "in", "on", "over", "to", "from", "at", "by", "under", "into", "between",
                "modulo", "without", "along", "per"}


def plural_word(w):
    if w in IRREGULAR_PLURALS:
        return IRREGULAR_PLURALS[w]
    head, sep, last = w.rpartition("-")
    if sep and last in IRREGULAR_PLURALS:
        return head + "-" + IRREGULAR_PLURALS[last]
    if w.isupper():
        return w + "s"
    if w.endswith("y") and len(w) > 1 and w[-2] not in "aeiou":
        return w[:-1] + "ies"
    if w.endswith(("s", "x", "z", "ch", "sh")):
        return w + "es"
    return w + "s"


def plural(words):
    """English plural of a label: its head word (the word before its first preposition, else its last word) gets -s,
    -es or -ies, or its irregular plural (hypothesis → hypotheses)."""
    ws = words.split()
    i = next((k for k, w in enumerate(ws) if k and w in PREPOSITIONS), len(ws))
    ws[i - 1] = plural_word(ws[i - 1])
    return " ".join(ws)


def label_plural(c, words):
    """The plural of constant c's label `words`: the lexicon's, when it gives one for these words, else `plural`."""
    return LABEL_PLURALS[c] if c in LABEL_PLURALS and LABEL_WORDS.get(c) == words else plural(words)


def starts_with_article(c):
    """Whether a class's label words begin with an article of their own ("a probability measure")."""
    return (LABEL_WORDS.get(c) or label_words(c)).split()[0] in ("a", "an", "the")


def noun_class(c):
    """A class whose label is a noun: "Assume that X is a *noun*" (AssumeClassNoun adds the article). Label words that
    begin with an article of their own ("a probability measure", which a one-argument predicate needs: "μ is *a
    probability measure*") are read without a second one, by AssumeClass: "Assume that μ is *a probability measure*",
    not "Assume that μ is an *a probability measure*"."""
    words = (LABEL_WORDS.get(c) or label_words(c)).split()
    return (c not in ADJECTIVE_CLASSES and words[0] not in VERBS and not starts_with_article(c)
            and not words[-1].endswith(("ed", "able", "ible", "ive", "ous", "al", "ic")))


def label_words(name, keep_case=False):
    """The label of a Lean constant: its last name component, split into lower-case words.
    Acronyms keep their capitals, also a one-letter acronym before a capitalized word, and a one-letter name:
    DirichletCharacter.LFunction ↦ L function, riemannZeta ↦ riemann zeta, MvPolynomial.C ↦ C."""
    words = []
    for piece in name.split(".")[-1].split("_"):
        for m in re.finditer(r"(?P<acronym>[A-Z]+(?=[A-Z][a-z]))|[A-Z]?[a-z]+[^\W_A-Za-z0-9]*|[A-Z]+[^\W_A-Za-z0-9]*"
                             r"|[0-9]+|[^\W_]+", piece):
            w = m.group()
            words.append(w if keep_case or (w.isupper() and (len(w) > 1 or w == piece)) or m.group("acronym")
                         else w.lower())
    return " ".join(words)


def core(n):
    while n[0] == "unfolded":
        n = n[3]
    return n


def is_const(n, *names):
    n = core(n)
    return n[0] == "const" and (not names or n[1] in names)


def var_name(n):
    n = core(n)
    if n[0] != "var" or n[2]:
        raise NotInline(f"expected a variable, found {n}")
    return n[1]


def is_node(c):
    return isinstance(c, list) and bool(c) and isinstance(c[0], str)


def children_of(n):
    for c in n[1:]:
        if is_node(c):
            yield c
        elif isinstance(c, list):
            yield from (a for a in c if is_node(a))


def proof_conds(body):
    """The existentials over proofs at the top of body, ∃ (_ : P), ∃ (_ : Q), R, as a set-builder {f x | (x : T)
    (h : P x)} elaborates to: ([P, Q], R). One whose proof the rest uses (as a hidden proof argument) ends the run."""
    conds, b = [], core(body)
    while b[0] == "exists" and b[2] and b[1] not in free_vars(b[4]):
        conds.append(b[3])
        body = b[4]
        b = core(body)
    return conds, body


def free_vars(n, bound=frozenset(), hidden=True):
    """Free variables of a node. With hidden=False, a hypothesis passed as a hidden proof argument
    (see `hide_proofs`) does not count: it is used, but not shown."""
    t = n[0]
    if t == "var":
        out = set() if n[1] in bound else {n[1]}
        for a in n[2]:
            out |= free_vars(a, bound, hidden)
        return out
    if t == "const":
        out = set().union(*(free_vars(a, bound, hidden) for a in n[2])) if n[2] else set()
        if hidden:
            for extra in n[3:]:
                if isinstance(extra, tuple):
                    out |= {v for v in extra if v not in bound}
        return out
    if t == "unfolded":
        return free_vars(n[3], bound, hidden)
    if t == "named":
        return free_vars(n[2], bound, hidden)
    if t == "using":
        return set().union(free_vars(n[2], bound, hidden), *(free_vars(i, bound, hidden) for i in n[1]))
    if t == "match":   # the matcher application it stands for (Export.lean)
        return free_vars(n[3], bound, hidden)
    if t in ("forall", "exists", "lam", "let"):
        if t == "forall":
            parts, body = [n[5]], n[6]
        elif t == "exists":
            parts, body = [n[3]], n[4]
        elif t == "lam":
            parts, body = [n[2]], n[3]
        else:
            parts, body = [n[2], n[3]], n[4]
        out = set().union(*(free_vars(p, bound, hidden) for p in parts))
        return out | free_vars(body, bound | {n[1]}, hidden)
    if t in ("and", "or", "iff"):
        return free_vars(n[1], bound, hidden) | free_vars(n[2], bound, hidden)
    if t == "not":
        return free_vars(n[1], bound, hidden)
    return set()


def binder_types(n, out=None):
    """The type of each bound name; None for a name bound with two different types. A reading may use
    this only where its Lean side states the type again, so that a wrong guess fails the check."""
    out = {} if out is None else out
    if is_node(n):
        if n[0] in ("forall", "exists", "lam", "pvar"):
            dom = n[5] if n[0] == "forall" else n[3] if n[0] == "exists" else n[2]
            out[n[1]] = dom if out.get(n[1], dom) == dom else None
        for c in children_of(n):
            binder_types(c, out)
    return out


TYPE_CONSTS = {"Nat", "Int", "Real", "Complex", "Bool", "Prop", "Rat", "NNReal", "PNat"}
# Library functions with notation of their own: the rule and the number of explicit arguments.
LIBRARY_NOTATION = {"Int.floor": ("Floor", 1), "Int.ceil": ("Ceil", 1), "Nat.factorial": ("Factorial", 1),
                    "Nat.choose": ("Choose", 2), "Real.logb": ("Logb", 2), "Complex.im": ("ImPart", 1),
                    "Set.Icc": ("IntervalCC", 2), "Set.Ico": ("IntervalCO", 2), "Set.Ioc": ("IntervalOC", 2),
                    "Set.Ioo": ("IntervalOO", 2), "Set.preimage": ("Preimage", 2), "Polynomial.eval": ("PolyEval", 2)}


def binder_names(n):
    out = {n[1]} if n[0] in ("forall", "exists", "lam", "let", "pvar") else set()
    for c in children_of(n):
        out |= binder_names(c)
    return out


def visible_names(n):
    """Names that can be displayed. Arrow-type binders (ℕ → ℕ), instance binders and proof
    binders never appear in the English or in P′, so they cannot clash with a display name."""
    hidden = n[0] == "forall" and ((not n[3] and not n[4]) or n[3] or n[2] == "inst")
    out = {n[1]} if n[0] in ("forall", "exists", "lam", "let", "pvar") and not hidden else set()
    for c in children_of(n):
        out |= visible_names(c)
    return out


def rename(n, old, new):
    """n with the variable `old` named `new`, also in the trees that the traversals do not enter (stow_cast_types,
    stow_uses: a coercion's target type, which mode "typed" writes as (X : T), and the variables an application uses
    without showing them), so that a written type names the variable as the reading does (in a test project,
    "(x : (List Alpha))" with Alpha shown as α left Alpha unknown to Lean)."""
    if not isinstance(n, list):
        return n
    if n and n[0] == "var" and n[1] == old:
        return ["var", new, [rename(a, old, new) for a in n[2]]]
    if n and n[0] in ("forall", "exists", "lam", "let", "pvar") and n[1] == old:
        n = [n[0], new, *n[2:]]
    return [rename(c, old, new) if isinstance(c, list) else tuple(new if v == old else v for v in c)
            if isinstance(c, tuple) else {k: rename(v, old, new) if isinstance(v, list) else v for k, v in c.items()}
            if isinstance(c, dict) else c for c in n]


def replace(n, target, new):
    if n == target:
        return new
    if not isinstance(n, list):
        return n
    return [replace(c, target, new) if isinstance(c, list) else c for c in n]


def tidy(value, taken):
    """Restore the source names of bound variables that Lean suffixed to avoid a capture."""
    for name in sorted(binder_names(value)):
        m = re.fullmatch(r"(.+)_\d+", name)
        if m and m[1] not in taken and m[1] not in binder_names(value) | free_vars(value):
            value = rename(value, name, m[1])
    return value


def subst_var(n, x, v):
    """n with the variable x replaced by the tree v; an application x(a, …) becomes v applied to a, …, β-reduced
    when v is a λ. A binder of x hides it in its scope."""
    if not isinstance(n, list):
        return n
    if is_node(n) and n[0] == "var" and n[1] == x:
        return apply_tree(v, [subst_var(a, x, v) for a in n[2]])
    if is_node(n) and n[0] in ("forall", "exists", "lam", "let") and n[1] == x:
        # The binder's type (and a let's value) is outside its scope.
        outside = {"forall": (5,), "exists": (3,), "lam": (2,), "let": (2, 3)}[n[0]]
        return [subst_var(c, x, v) if k in outside else c for k, c in enumerate(n)]
    if is_node(n) and n[0] == "alt" and any(p[1] == x for p in n[1]):
        return n
    return [subst_var(c, x, v) if isinstance(c, list) else c for c in n]


def apply_tree(v, args):
    if not args:
        return v
    if v[0] == "lam":
        return apply_tree(subst_var(v[3], v[1], args[0]), args[1:])
    if v[0] in ("var", "const"):
        return [v[0], v[1], v[2] + args, *v[3:]]
    raise NotInline(f"Cannot apply {v[0]} to arguments")


def zeta(n):
    """A `let` inside a term or a condition, where a reading cannot introduce a name: its body with the value in
    place of the name (Lean's ζ-reduction, which the kernel's comparison allows)."""
    while is_node(n) and n[0] == "let":
        n = subst_var(n[4], n[1], n[3])
    return n


def shown_binders(n):
    """The names a reading binds in n: as binder_names, but a match counts by its discriminants and alternatives, not
    by the matcher application it stands for (which repeats the alternatives' bodies)."""
    if not is_node(n):
        return set()
    if n[0] == "match" and len(n) > 3:
        return set().union(*(shown_binders(x) for x in n[1]), *(shown_binders(x) for x in n[2]))
    out = {n[1]} if n[0] in ("forall", "exists", "lam", "let", "pvar") else set()
    for c in children_of(n):
        out |= shown_binders(c)
    return out


def proj_path(n, x):
    """The path of a projection chain of the variable x ("12": the second component of the first component of x), ""
    for x itself, None for anything else."""
    n = core(n)
    if n[0] == "var" and n[1] == x and not n[2]:
        return ""
    if n[0] == "const" and n[1] in ("Prod.fst", "Prod.snd") and len(n[2]) == 1:
        inner = proj_path(n[2][0], x)
        if inner is not None:
            return inner + ("1" if n[1] == "Prod.fst" else "2")
    return None


def nested_projection(n, types):
    """Whether n takes a component of a second component, (x.2).1 or (x.2).2, of a variable x (or of f(a, …) for a
    variable f) whose type is a product whose second factor is a product (types: binder_types). Such a reading, if it writes "the first component of (the
    second component of x)" (see attempt_once), keeps its tuples and products nested, (a, (b, c)) and A × (B × C),
    which show what that component is; other readings write them flat, (a, b, c) and A × B × C, as Lean does."""
    if n[0] == "const" and n[1] in ("Prod.fst", "Prod.snd") and len(n[2]) == 1 and is_node(n[2][0]):
        a = core(n[2][0])
        if a[0] == "const" and a[1] == "Prod.snd" and len(a[2]) == 1 and is_node(a[2][0]):
            x = core(a[2][0])
            t = types.get(x[1]) if x[0] == "var" else None
            for _ in (x[2] if t is not None else []):   # f(a, b): the codomain of f's type
                t = core(t)[6] if is_node(t) and core(t)[0] == "forall" else None
            if is_node(t) and is_const(t, "Prod") and len(core(t)[2]) == 2 and is_const(core(t)[2][1], "Prod"):
                return True
    return any(nested_projection(c, types) for c in children_of(n))


def map_chains(n, x, f):
    """n with every maximal projection chain of x (a path, see proj_path) replaced by f(path)."""
    if is_node(n):
        p = proj_path(n, x)
        if p:
            return f(p)
        return [n[0]] + [map_chains(a, x, f) if isinstance(a, list) else a for a in n[1:]]
    return [map_chains(a, x, f) if isinstance(a, list) else a for a in n]


def hoist_let(n):
    """A claim with a `let` in one of its terms, as `let x := v; claim` (ζ-reduction makes the two the same for the
    kernel), so that the reading says "Let x = v." before the claim instead of writing v at each use of x; None if
    the claim has no such let. Only a let reached through applications, or through an alternative of a case analysis
    whose pattern variables v does not use, moves: no binder that v uses lies between it and the claim, so v means
    the same before the claim. A claim that uses or binds another x elsewhere keeps its let (zeta)."""
    found = []

    def walk(t):
        if not is_node(t) or found:
            return t
        if t[0] == "let":
            found.append(t)
            return t[4]
        if t[0] in ("const", "var"):
            return [t[0], t[1], [walk(a) for a in t[2]], *t[3:]]
        if t[0] == "match" and len(t) > 2:
            alts = []
            for alt in t[2]:
                if found or not (is_node(alt) and alt[0] == "alt" and len(alt) > 3):
                    alts.append(alt)
                    continue
                value = walk(alt[3])
                if found and free_vars(found[0][3]) & {v[1] for v in alt[1] if is_node(v)}:
                    found.clear()   # v uses the alternative's pattern variables: the let stays
                    alts.append(alt)
                    continue
                alts.append([*alt[:3], value, *alt[4:]])
            return [t[0], t[1], alts, *t[3:]]
        return t
    rest = walk(n)
    # The moved name is in scope for the whole claim: not if the claim binds the same name elsewhere (a pattern
    # variable of another alternative would read as the existing one).
    if not found or found[0][1] in free_vars(n) or found[0][1] in shown_binders(rest):
        return None
    _, x, ty, value, _ = found[0]
    return ["let", x, ty, value, rest]


def pattern(p):
    """A pattern as a reading writes it: Lean states `k + 2` as `Nat.succ (Nat.succ k)`."""
    p = core(p)
    k = 0
    while is_const(p, "Nat.succ") and len(p[2]) == 1:
        p, k = core(p[2][0]), k + 1
    if k == 0:
        return p if not is_node(p) or p[0] != "const" else ["const", p[1], [pattern(a) for a in p[2]], *p[3:]]
    return ["const", "HAdd.hAdd", [pattern(p), ["nat", k]]]


MATCH_MAX = 6   # the most alternatives of a match that a reading states (rules Match1 … Match6)
CASE_SPLITS = {"IfThenElse", "IfElseCases", "EntryCases"}   # with Match… and MatchElse…: terms that split into cases


def name_list(refs):
    out = node("OneName", refs[-1])
    for r in reversed(refs[:-1]):
        out = node("MoreNames", r, out)
    return out


def chain(ctor_one, ctor_more, items):
    out = node(ctor_one, items[-1])
    for x in reversed(items[:-1]):
        out = node(ctor_more, x, out)
    return out


def sup_where(n):
    """(variables, P, v) when n is a maximum over whole types (up to three nested Finset.sup Finset.univ, read as one)
    of a body "(v if P, and 0 otherwise)" with the natural number 0, else None: "the maximum of v over all q, q′ and x
    such that P, or 0 if there are none"; on ℕ, 0 is the least element and the maximum of no values. Without the
    condition the maxima stay nested (a rule audit: Finset.sup of another type is not always one of the values)."""
    def over_univ(t):
        return is_const(t, "Finset.sup") and len(core(t)[2]) == 2 and is_const(core(t)[2][0], "Finset.univ") \
            and not core(core(t)[2][0])[2] and core(core(t)[2][1])[0] == "lam"
    if not over_univ(n):
        return None
    xs, body = [], core(core(n)[2][1])
    while True:
        xs.append(body[1])
        body = core(body[3])
        if len(xs) == 3 or not over_univ(body):
            break
        body = core(body[2][1])
    if is_const(body, "ite") and len(body[2]) == 3 and core(body[2][2])[:2] == ["nat", 0] and len(core(body[2][2])) == 2:
        return xs, body[2][0], body[2][1]
    return None


# The operations through which Lean gives a conversion the type of the whole side (its binop%, unop% and the base of
# rightact%). Not x⁻¹ or a power's exponent: Lean elaborates those on their own, in ℕ when nothing says otherwise.
ARITHMETIC = {"HAdd.hAdd", "HSub.hSub", "HMul.hMul", "HDiv.hDiv", "Neg.neg"}
IN_TYPES = {"TInt", "TReal", "TComplex"}   # the types T of "in T, a ≤ b" (InLe…)
# Functions whose arguments are real numbers: Lean converts a natural number or an integer there to ℝ by itself, so
# inside "in ℝ, a ≤ b" their arguments' conversions are left out too (√M, not √(M : ℝ)).
REAL_FUNCTIONS = {"Real.sqrt", "Real.log", "Real.logb", "Real.exp"}


def arith_casts(n, out, numerals=False):
    """Append to `out` the conversions (Nat.cast, Int.cast, with the target type Export records) that n reaches
    through +, −, ·, /, negation and the base of a power: those that give a relation's side its type; with
    `numerals` (mode "numerals"), also the numerals of another type than ℕ, which that mode writes (k : T)."""
    n = core(n)
    if numerals and n[0] == "nat" and len(n) > 2 and isinstance(n[2], dict) and "type" in n[2]:
        out.append(n)
    if n[0] != "const":
        return
    if n[1] in ("Nat.cast", "Int.cast") and len(n) > 3 and isinstance(n[3], dict) and "type" in n[3]:
        out.append(n)
    elif n[1] in ARITHMETIC:
        for a in n[2]:
            arith_casts(a, out, numerals)
    elif n[1] == "HPow.hPow" and n[2]:
        arith_casts(n[2][0], out, numerals)


def real_casts(n, out, numerals=False):
    """Append to `out` the conversions that arith_casts finds in the arguments of a real function (REAL_FUNCTIONS)
    anywhere in n, also under a ceiling, a maximum or a conversion (⌈√M⌉): Lean converts a natural number or an
    integer in such an argument to ℝ by itself, wherever the function stands."""
    if not is_node(n):
        return
    if n[0] == "const" and n[1] in REAL_FUNCTIONS:
        for a in n[2]:
            arith_casts(a, out, numerals)
    for c in children_of(n):
        real_casts(c, out, numerals)


def conjuncts(n):
    """The right spine of a conjunction."""
    items, n = [], core(n)
    while n[0] == "and":
        items.append(n[1])
        n = core(n[2])
    return items + [n]


def simple_claim(n):
    """A claim that reads as one clause: no quantifier, implication, or nested connective."""
    n = core(n)
    if n[0] == "not":
        return simple_claim(n[1])
    return n[0] in ("const", "var")


def opens_with_universal(n):
    """Whether the property of a choice opens by introducing a variable for all its values: a "Let …"
    sentence or a leading "for every", possibly after local definitions and assumptions. Only then
    does the choice show its dependency list, which tells the reader that the chosen object does not
    depend on that variable. A variable inside a bullet or a later clause is plainly introduced after
    the choice."""
    n = core(n)
    while n[0] == "let" or (n[0] == "forall" and (n[3] or n[2] == "inst")):
        n = core(n[4] if n[0] == "let" else n[6])
    return n[0] == "forall"


def below(h, x):
    """Whether the hypothesis h reads x < n, for the variable x."""
    h = core(h)
    return h[0] == "const" and h[1] == "LT.lt" and len(h[2]) == 2 and h[2][0] == ["var", x, []]


# A comparison read with its left side left out (the Cmp rules), forwards and with its sides swapped: GT.gt and GE.ge
# are LT.lt and LE.le with the sides swapped, by definition, so x > 0 and 0 < x are one proposition to the kernel.
CMP_RULES = {"LT.lt": ("CmpLt", "CmpGt"), "LE.le": ("CmpLe", "CmpGe"), "GT.gt": ("CmpGt", "CmpLt"),
             "GE.ge": ("CmpGe", "CmpLe")}
ASCENDING, DESCENDING = {"CmpLt", "CmpLe"}, {"CmpGt", "CmpGe"}


def comparison_forms(p):
    """The ways to read the proposition p as `s ∼ b` with a Cmp rule ∼: [(s, rule, b)]. x < y is also y > x; x ≠ y
    (Ne, which is not symmetric to the kernel) and x ∈ S only as they are."""
    m = core(p)
    if m[0] != "const" or len(m[2]) != 2:
        return []
    a, b = m[2]
    if m[1] in CMP_RULES:
        forwards, backwards = CMP_RULES[m[1]]
        return [(a, forwards, b), (b, backwards, a)]
    if m[1] == "Ne":
        return [(a, "CmpNe", b)]
    if m[1] == "Membership.mem":
        return [(b, "CmpMem", a)]
    return []


def plain_var(t):
    """The name of t when t is a variable without arguments, else None."""
    c = core(t)
    return c[1] if c[0] == "var" and not c[2] else None


def quantified_claim(n):
    """A universal claim that reads as one clause, "P for every x ∈ T" (or "for every x ∈ X", "for every
    t ≥ T"), with P a simple claim."""
    n = core(n)
    if n[0] != "forall" or n[3] or n[2] == "inst":
        return False
    b = core(n[6])
    if b[0] == "forall" and b[3] and not b[4]:
        h = core(b[5])
        bound = h[0] == "const" and h[1] in ("LE.le", "Membership.mem") and len(h[2]) == 2 \
            and h[2][1] == ["var", n[1], []]
        return (bound or (below(h, n[1]) and n[5] == NAT)) and simple_claim(b[6])
    while b[0] == "forall" and not b[3] and b[2] != "inst" and b[5] == n[5]:
        b = core(b[6])
    return simple_claim(b)


def introduces(n):
    """Whether a claim introduces a variable of its own: a universal or existential binder, or
    "for infinitely many" and "for all sufficiently large". A choice followed by such a
    variable shows its dependency list, so the reader sees that it does not depend on it."""
    n = core(n)
    t = n[0]
    if t == "forall":
        return (n[2] != "inst" and not n[3]) or introduces(n[6])
    if t == "exists":
        return not n[2] or introduces(n[4])
    if t in ("and", "or", "iff"):
        return introduces(n[1]) or introduces(n[2])
    if t == "not":
        return introduces(n[1])
    if t == "let":
        return introduces(n[4])
    return t == "const" and n[1] in BINDERS


# Constants that the selector shows by a construction of its own; only label applications are named.
SPECIAL = (set(COMPREHENSIONS) | SYMBOLIC | set(LIBRARY_NOTATION) | {"Insert.insert", "Rat", "NNReal", "PNat"}
           | set(RELATIONS) | set(OPERATORS) | {"Nat.cast", "Int.cast", "Neg.neg", "Finset.toSet", "Set.range", "Finset.card",
              "List.length", "List.IsPrefix", "Set.univ", "Function.Injective", "Set.Infinite", "Prod.mk", "Subtype.mk",
              "Subtype.val", "List.cons", "List.nil", "Unit.unit", "PUnit.unit", "Filter.Frequently",
              "Filter.Eventually", "Filter.atTop", "MeasureTheory.ae", "Bool.true", "Bool.false", "Option.some", "Option.none",
              "List", "Set", "Finset", "Option", "Prod", "Sum", "Fin", "Multiset",
              "Complex", "Complex.re", "Bool.or", "Bool.and", "Bool.not", "DFunLike.coe", "Nat.ModEq", "Norm.norm", "abs", "Inv.inv", "iSup", "Set.image",
              "Real.sqrt", "Max.max", "Min.min", "IRStatement.Glossary.IsElement", "Decidable.decide",
              "Top.top", "Fact", "Complex.ofReal", "Real", "Nat", "Int", "Finset.sum", "Finset.prod", "Finset.univ",
              "Fintype.card", "Singleton.singleton", "Bot.bot", "Finset.sup", "Finset.inf", "Filter.Tendsto", "Nat.succ", "dite",
              "Function.comp", "Compl.compl", "Fin.val", "Fin.mk", "Set.Elem",
              "Function.update", "Nat.iterate", "Prod.fst", "Prod.snd", "List.range", "List.map", "Option.getD",
              "Option.map"})


def only_coerced(x, n):
    """Whether every use of the variable x in n is under a coercion, so that its type cannot be inferred."""
    def uses(m, under):
        if not is_node(m):
            return 0, 0
        if m[0] == "var" and m[1] == x and not m[2]:
            return 1, int(under)
        coercion = m[0] == "const" and m[1] in CASTS
        total = hidden = 0
        for c in children_of(m):
            a, b = uses(c, under or coercion)
            total, hidden = total + a, hidden + b
        return total, hidden
    total, hidden = uses(n, False)
    return total > 0 and total == hidden


def plain(n):
    """A term made only of applications of constants and variables, and numerals."""
    if not is_node(n):
        return False
    if n[0] == "nat":
        return True
    return n[0] in ("const", "var") and all(plain(a) for a in n[2])


def width(n):
    """About how many characters the term takes in the English: label, name, brackets and commas.
    An unfolded application counts as its label application, which its body is never shorter than."""
    if n[0] == "nat":
        return len(str(n[1]))
    head = len(label_words(n[1])) + 2 if n[0] in ("const", "unfolded") else len(n[1])
    return head + (sum(width(a) for a in n[2]) + 2 * len(n[2]) if n[2] else 0)


def binder_counts(n, out=None):
    out = {} if out is None else out
    if n[0] in ("forall", "exists", "lam", "let"):
        out[n[1]] = out.get(n[1], 0) + 1
    for c in children_of(n):
        binder_counts(c, out)
    return out


def nameable(a):
    """A label application worth naming when repeated: plain arguments, not shown by a construction
    of its own. An unfolded one (a definition the reading shows by its body) counts too."""
    if not is_node(a) or a[0] not in ("const", "unfolded") or a[1] in SPECIAL or not a[2]:
        return False
    return all(plain(x) for x in a[2])


def occurrences(n, out):
    """Count the label applications that occur as arguments. An unfolded definition counts in its body.
    Types of binders are skipped: a type is never named."""
    if not is_node(n):
        return
    if n[0] == "unfolded":
        return occurrences(n[3], out)
    if n[0] == "forall":
        return occurrences(n[6], out) if not n[3] else (occurrences(n[5], out), occurrences(n[6], out))[1]
    if n[0] == "exists":
        return occurrences(n[4], out) if not n[2] else (occurrences(n[3], out), occurrences(n[4], out))[1]
    if n[0] == "lam":
        return occurrences(n[3], out)
    if n[0] == "let":   # the type of a local definition is not shown either
        return (occurrences(n[3], out), occurrences(n[4], out))[1]
    if n[0] in ("const", "var"):
        for a in n[2]:
            if nameable(a):
                key = repr(a)
                out[key] = (out.get(key, (a, 0))[0], out.get(key, (a, 0))[1] + 1)
    for c in children_of(n):
        occurrences(c, out)


def extends(n, a):
    """Whether n applies the same constant as the label application a to a's arguments and more."""
    return (is_node(n) and n[0] in ("const", "unfolded") and is_node(a) and a[0] in ("const", "unfolded")
            and n[1] == a[1] and len(n[2]) > len(a[2]) and n[2][:len(a[2])] == a[2])


def substitute(n, target, new):
    """Replace target by new. When new is a variable K naming the label application target,
    an application of the same label to target's arguments and more becomes K(more)."""
    if n == target:
        return new
    if not isinstance(n, list):
        return n
    if new[0] == "var" and extends(n, target):
        return ["var", new[1], [substitute(x, target, new) for x in n[2][len(target[2]):]]]
    return [substitute(c, target, new) if isinstance(c, list) else c for c in n]


def extended(n, a, found):
    """Count the shown applications that extend a (see `extends`); like `occurrences`, skip types of binders
    and the arguments recorded on an unfolded node."""
    if not is_node(n):
        return
    if extends(n, a):
        found[0] += 1
    if n[0] == "unfolded":
        return extended(n[3], a, found)
    if n[0] == "forall" and not n[3]:
        return extended(n[6], a, found)
    if n[0] == "exists" and not n[2]:
        return extended(n[4], a, found)
    for c in children_of(n):
        extended(c, a, found)


def recorded(n, out):
    """Label applications recorded as arguments of unfolded nodes: not shown themselves, but a
    name for them can be shown where their extensions are."""
    if not is_node(n):
        return
    if n[0] == "unfolded":
        for a in n[2]:
            if nameable(a):
                out.setdefault(repr(a), (a, 0))
    for c in children_of(n):
        recorded(c, out)


def candidates(root, lifted):
    """Repeated label applications worth a name: used at least twice (counting applications to more
    arguments, which read K(i)), and saving about 20 characters or more. Larger ones first, so a named term absorbs the terms inside it. Each variable of the
    term must be bound once, so every use refers to the same objects."""
    counts = {}
    occurrences(root, counts)
    for d in lifted:
        occurrences(["const", "_", [d["value"]]], counts)
    recorded(root, counts)
    for key, (a, k) in list(counts.items()):  # K(i) for K = c(x) also uses the name K
        found = [0]
        for m in [root, *(d["value"] for d in lifted)]:
            extended(m, a, found)
        counts[key] = (a, k + found[0])
    bound = binder_counts(root)
    names = {d["name"] for d in lifted}
    out = [(a, k) for a, k in counts.values()
           if k >= 2 and (k - 1) * width(a) >= 20 and all(bound.get(v, 0) == 1 or v in names for v in free_vars(a))]
    return [a for a, _ in sorted(out, key=lambda x: -width(x[0]))]


# The constructions of the project's grammar extensions, by kind and constant (see the module's docstring).
TERMS, PROPS, TYPES, INSTANCES = {}, {}, {}, {}
TYPE_FORMERS = set()   # an extension's constants that make types (Selector.is_type)
BINDERS = {"Filter.Frequently", "Filter.Eventually"}   # constants whose claim introduces a variable (introduces)
LEXICONS = []          # an extension's functions that add names of its own categories to a reading's lexicon
CARD_SLOTS = {}        # category -> placeholders of an extension's category on the rule cards (cards.SLOTS)
CARD_LEAVES = {}       # tag prefix of an extension's names -> their category (cards.LEAVES)
EXTENSION_CLASSES = []   # the extensions' subclasses of Selector, in the order they were loaded


def construction(kind, *constants):
    """Register a construction of a grammar extension for the given constants."""
    table = {"term": TERMS, "prop": PROPS, "type": TYPES, "instance": INSTANCES}[kind]

    def add(f):
        for c in constants:
            table.setdefault(c, []).append(f)
        return f
    return add


def notation(*constants, types=False, cast=False, binds=False):
    """Declare constants that an extension's constructions show, so that they are not read as labels: no hidden
    proof argument, no shown implicit argument, never named as a repeated term. types=True: the constants make types.
    cast=True: the constants are coercions; Export.lean must record their target types (see TYPED).
    binds=True: a claim made with the constants introduces a variable of its own, like "for all sufficiently large
    n" (see `introduces`)."""
    SPECIAL.update(constants)
    NOTATION.update(constants)
    if types:
        TYPE_FORMERS.update(constants)
    if cast:
        CASTS.update(constants)
        TYPED.update(constants)
    if binds:
        BINDERS.update(constants)


def lexicon(f):
    """Register f(selectors, strings) -> (abstract, English, Lean) lines: the names of an extension's own categories
    that the readings of these selectors use, for their grammar's lexicon (reader.compile_grammar). strings.gf(text)
    writes a display string as GF tokens, strings.lean(name) a name as a Lean identifier."""
    LEXICONS.append(f)
    return f


def card_slots(category, slots, leaf=None):
    """Placeholders [(name, English record, Lean string)] for an extension's category on the rule cards; `leaf` is
    the tag prefix of its names in the readings' trees, if it has names (as "v_" for Var)."""
    CARD_SLOTS[category] = slots
    if leaf:
        CARD_LEAVES[leaf] = category


def selector_class(cls):
    """Register an extension's subclass of Selector. The selector of a reading is an instance of a class made from
    all of them, so that each one's overrides and super() calls chain."""
    EXTENSION_CLASSES.append(cls)
    return cls


def new_selector():
    """A selector with the overrides of every extension."""
    if not EXTENSION_CLASSES:
        return Selector()
    return type("ProjectSelector", tuple(reversed(EXTENSION_CLASSES)), {})()


class Selector:
    def __init__(self):
        self.vars, self.consts, self.numerals = {}, set(), set()
        self.frames = set()       # constants read as a sentence (FRAMES)
        self.frames_missed = {}   # constants with a frame read without it: constant -> why (see `frame_missed`)
        self.of_frames = set()    # constants read with "the {label} of {1}" (LblOf)
        self.ctor_fields = {}     # a structure's constructor read with its fields' labels: constructor -> projections
        self.pred_frames = set()  # those also read as a predicate of their first slot (Preds2 … Preds4)
        self.negated = set()      # constants whose negated frame is used
        self.definitions = []     # pending definitions, in the order they were found
        self.called = set()       # properties named by "Call … g if …" (CallIf): g(X) reads "X is g"
        self.meaning = {}         # set name -> the node it abbreviates
        self.defines = None       # (constant, kind) when reading a definition statement of the glossary
        self.types = {}           # binder name -> its type, or None when the name is bound with two types
        self.primes = set()       # the variables the statement assumes prime (prime_assumptions)
        self.nested_tuples = False  # keep tuples and products nested (nested_projection)
        self.typed_casts = False  # write each coercion with its target type (Tables/Fallbacks.tsv)
        self.modes = frozenset()  # the reading's fallback modes (Tables/Fallbacks.tsv): "numerals", "binders", …
        self.hints = {}           # what an extension asked a new attempt to do differently (see `retry`)

    def shared_subject(self, n, scope):
        """A conjunction P ∧ (Q ∧ …) of two to four conjuncts that all say something of one subject, each by a label
        ("M is *log space*") or by a frame that starts with its subject ("M *decides* A …"), read with the subject
        once: "M is *deterministic*, *log space* and *decides* A". Only a whole chain: Lean's ∧ groups to the right,
        and a part of it would be another term. None otherwise."""
        parts, rest = [], n
        while core(rest)[0] == "and" and len(parts) < 4:
            parts.append(core(rest)[1])
            rest = core(rest)[2]
        parts.append(rest)
        if len(parts) > 4 or core(rest)[0] == "and":
            return None
        subject, preds, closing = None, [], None
        for n_part, p in enumerate(parts):
            m = core(p)
            if m[0] != "const" or not m[2]:
                return None
            c, args = m[1], m[2]
            try:
                read = self.prop(p, scope)
            except Exception:   # the conjunction's own rules read it (or report it)
                return None
            frame = FRAMES.get(label_constant(c)[0], "")
            words = [t for t, _ in frame_tokens(frame)] if frame else []
            last_slot = max((i for i, w in enumerate(words) if w.startswith("{")), default=len(words) - 1)
            if "and" in label_words(label_constant(c)[0]).split() or "and" in words or "," in words:
                return None   # "A, *B and C* and D" would not say where a predicate ends
            closes = read.startswith(f"({tag('s_', c)} ") and last_slot < len(words) - 1
            if closes and n_part < len(parts) - 1:
                return None   # closing words in the middle would reach the predicates after them
            if n_part == len(parts) - 1 and closes:
                # A last frame with closing words ("… regardless of its coin tape") keeps its own subject, so that
                # those words cannot reach the predicates before it: "M is *A* and *B*, and M *decides* X …".
                closing = read
                about = args[int(words[0][1:-1]) - 1] if re.fullmatch(r"\{[1-9]\}", words[0]) else None
                if about is None or len(preds) < 2 or (subject is not None and core(about) != core(subject)):
                    return None
                break
            if read.startswith("(IsLbl ") and len(args) == 1:
                about, pred = args[0], node("PredLbl", self.lbl(c))
            elif read.startswith(f"({tag('s_', c)} ") and re.fullmatch(r"\{[1-9]\}", FRAMES[label_constant(c)[0]].split()[0]):
                k = int(FRAMES[label_constant(c)[0]].split()[0][1:-1])
                if k > len(args):
                    return None
                about = args[k - 1]
                self.pred_frames.add(c)
                vals = frame_val_slots(FRAMES[label_constant(c)[0]])
                pred = node(tag("sp_", c), *[node("FieldVal", a) if j + 1 in vals else a
                                             for j, a in enumerate(self.arg_terms(args, scope)) if j != k - 1])
            else:
                return None
            if subject is not None and core(about) != core(subject):
                return None
            subject = about
            preds.append(pred)
        if core(subject)[0] != "var" or core(subject)[2]:
            return None   # the subject's Lean text is repeated in each conjunct: only a variable is the same each time
        if closing is not None:
            return node(f"PredsThen{len(preds)}", self.term(subject, scope), *preds, closing)
        return node(f"Preds{len(preds)}", self.term(subject, scope), *preds)

    def library(self, n, c, args, scope):
        """Lean library functions in words (STYLE.md S10): f with a sent to b, f applied n times to x, the first and
        second components of a pair, [0, 1, …, n − 1], the list of b for the entries x of xs; and Option.getD and map
        as the case analysis they are defined by, "(v if o = *some*(v), and d if o = *none*)" (not Option.bind: it
        matches on both its arguments, so the kernel does not identify it with a case analysis of o). None otherwise."""
        def applied(g, x):
            """g applied to the variable x, as a tree: a λ's body with x for its variable."""
            g = core(g)
            if g[0] == "lam":
                return subst_var(g[3], g[1], ["var", x, []])
            if g[0] in ("var", "const"):
                return [g[0], g[1], g[2] + [["var", x, []]], *g[3:]]
            return None
        if c == "Function.update" and len(args) == 3:
            return node("FunUpdate", *(self.term(a, scope) for a in args))
        if c == "Nat.iterate" and len(args) == 3:
            return node("Iterate", *(self.term(a, scope) for a in args))
        if c in ("Prod.fst", "Prod.snd") and len(args) == 1:
            return node("PairFst" if c == "Prod.fst" else "PairSnd", self.term(args[0], scope))
        if c == "List.range" and len(args) == 1:
            upto = self.up_to(args[0], scope)   # [0, 1, …, 97] for List.range 98
            return node("ListRangeUpTo", upto) if upto else node("ListRange", self.term(args[0], scope))
        if c == "List.map" and len(args) == 2:
            g = core(args[0])
            x = g[1] if g[0] == "lam" else self.unused_name(scope, n)
            body = applied(g, x)
            if body is None:
                return None
            return node("ListMap", self.var(x), self.term(args[1], scope), self.term(body, scope + [(x, "var")]))
        if c in ("Option.getD", "Option.map") and len(args) == 2:
            o, other = (args[0], args[1]) if c == "Option.getD" else (args[1], args[0])
            v = self.unused_name(scope, n)
            some = {"Option.getD": ["var", v, []]}.get(c)
            if c == "Option.map":
                inner = applied(other, v)
                some = None if inner is None else ["const", "Option.some", [inner]]
            if some is None:
                return None
            none = other if c == "Option.getD" else ["const", "Option.none", []]
            alts = [["alt", [["pvar", v, ["const", "_", []], True]], [["const", "Option.some", [["var", v, []]]]], some],
                    ["alt", [], [["const", "Option.none", []]], none]]
            return self.cases(["match", [o], alts, n, []], scope)
        return None

    def conds(self, props, scope):
        """Conditions that are existentials over proofs (proof_conds), as Conds: "P and Q", "P, Q and R"."""
        out = None
        for k, p in reversed(list(enumerate(props))):
            tree = self.prop(p, scope + [("_", "hyp")] * k)
            out = node("OneCond", tree) if out is None else node("MoreConds", tree, out)
        return out

    def compares(self, p, scope, inline=False):
        """Whether p is a comparison (=, ≠, <, ≤, >, ≥, ∣) or a membership that reads as a plain relation, a ≤ b, not
        "in ℝ, a ≤ b" (inline: as an operand of "and", where "in ℝ" is rarer)."""
        m = core(p)
        if m[0] != "const" or len(m[2]) != 2 or not (m[1] in RELATIONS or m[1] == "Membership.mem"):
            return False
        self.inline = getattr(self, "inline", 0) + inline
        try:
            read = self.prop(p, scope)
        except Exception:   # the ordinary reading reports it
            return False
        finally:
            self.inline -= inline
        return read.split(" ", 1)[0][1:] in set(RELATIONS.values()) | {"Mem"}

    def guards(self, body, x, scope):
        """The hypotheses right after the binder of x that compare x itself with a term without x (x ≠ 0, a < x,
        x ∈ S), for "for every x ∈ T with …" (ForallWith): ([P, Q], the rest). None that the rest uses by name. Not
        an equation or a comparison of a term with x in it, f(x) = 0: "for every z ∈ ℂ with f(z) = 0, Im(z) = 0 and …"
        was judged worse than "for every z ∈ ℂ, if f(z) = 0, then …" in blind comparisons."""
        def of_x(p):
            return any(plain_var(s) == x and x not in free_vars(t) for s, _, t in comparison_forms(p))
        conds, b = [], core(body)
        while b[0] == "forall" and b[3] and not b[4] and of_x(b[5]) \
                and self.compares(b[5], scope + [("_", "hyp")] * len(conds)):
            conds.append(b[5])
            body = b[6]
            b = core(body)
        return conds, body

    def grouped(self, n, scope):
        """A conjunction that starts with comparisons of two or more variables with one bound, x > 0 ∧ y > 0 ∧ …:
        "x, y > 0" (AllEach), or "x, y > 0 and P" when more follows (EachAnd); one that starts with a chain, 1 ≤ a ∧
        a ≤ 9 ∧ …: "1 ≤ a ≤ 9" (Chain, ChainAnd). Only from the start: Lean's ∧ groups to the right, x > 0 ∧ y > 0 ∧
        P is x > 0 ∧ (y > 0 ∧ P), and a later group is read when its own conjunction is. Each comparison reads as a
        plain relation, not "in ℝ, …". None otherwise."""
        parts, tails = [], [n]
        while core(tails[-1])[0] == "and" and len(parts) < 8:
            parts.append(core(tails[-1])[1])
            tails.append(core(tails[-1])[2])
        parts.append(tails[-1])   # parts[i:] is the conjunction tails[i]
        plain = {}

        def reads(i):
            if i not in plain:
                plain[i] = self.compares(parts[i], scope, inline=True)
            return plain[i]

        self.inline = getattr(self, "inline", 0) + 1
        try:
            best = None
            for s0, rule, b0 in comparison_forms(parts[0]):
                if plain_var(s0) is None:
                    continue
                if rule == "CmpNe":
                    # Never "x, y ≠ 0": a reader may take it to say x ≠ y as well, and "b, c ≠ d" in a list of
                    # distinct elements, "z1 ≠ z2 and z2, z3 ≠ z4", read worse than the pairs one by one in blind
                    # comparisons. So x ≠ 0 and y ≠ 0.
                    continue
                subjects = [plain_var(s0)]
                for p in parts[1:]:
                    s = next((plain_var(s) for s, r, b in comparison_forms(p) if r == rule and repr(core(b)) == repr(core(b0))
                              and plain_var(s) is not None and plain_var(s) not in subjects), None)
                    if s is None:
                        break
                    subjects.append(s)
                k = next((i for i in range(len(subjects)) if not reads(i)), len(subjects))
                if k >= 2 and (best is None or k > len(best[0])):
                    best = (subjects[:k], rule, b0)
            if best is not None:
                subjects, rule, b0 = best
                refs = [node("RVar", self.var(s)) for s in subjects]
                each = node("EachTwo", refs[-2], refs[-1], node(rule, self.term(b0, scope)))
                for r in reversed(refs[:-2]):
                    each = node("EachMore", r, each)
                if len(subjects) == len(parts):
                    return node("AllEach", each)
                return node("EachAnd", each, self.prop(tails[len(subjects)], scope))
            # The middle term of a chain is not a number: "1 ≤ a ≤ 9" and "range(x) ≤ (0, 1) ≤ closure(range(x))", not
            # "p(0) < 0 < p(1)", which in a list of sign cases ("p(0) > 0 and p(1) > 0") read worse than "p(0) < 0 and
            # p(1) > 0" in blind comparisons.
            chains = [(a, r1, b, r2, c) for a, r1, b in comparison_forms(parts[0]) for b2, r2, c in comparison_forms(parts[1])
                      if repr(core(b)) == repr(core(b2)) and core(b)[0] != "nat"
                      and ({r1, r2} <= ASCENDING or {r1, r2} <= DESCENDING)] if len(parts) >= 2 else []
            chains.sort(key=lambda ch: ch[1] not in ASCENDING)   # 1 ≤ a ≤ 9 rather than 9 ≥ a ≥ 1
            if chains and reads(0) and reads(1):
                a, r1, b, r2, c = chains[0]
                cmps = (self.term(a, scope), node(r1, self.term(b, scope)), node(r2, self.term(c, scope)))
                if len(parts) == 2:
                    return node("Chain", *cmps)
                return node("ChainAnd", *cmps, self.prop(tails[2], scope))
            return None
        finally:
            self.inline -= 1

    def up_to(self, k, scope):
        """The largest element m of {0, 1, …, k − 1}, where it is plain: k a numeral ≥ 3 (m = k − 1), or k = m + 1.
        None otherwise."""
        c = core(k)
        if c[0] == "nat" and c[1] >= 3:
            return node("NumT", self.numeral(c[1] - 1))
        if is_const(c, "HAdd.hAdd") and len(c[2]) == 2 and core(c[2][1])[0] == "nat" and core(c[2][1])[1] == 1:
            return self.term(c[2][0], scope)
        return None

    def binds(self, chosen):
        """Objects chosen at once, [(name, type)] in Lean's order, as Binds. The first ones, when they have one type,
        form one group: "q, w, h ∈ ℕ and an element M of …" (ManyBind). Only the first: after another object a group
        reads "a *machine* M and C, a ∈ ℕ", and M and C look like one item. A type without a symbol is grouped only
        when nothing follows ("words x and y"), never "words x and y and b ∈ B"."""
        groups = [([x], dom) for x, dom in chosen]
        while len(groups) > 1 and groups[1][1] == groups[0][1]:
            groups[0][0].append(groups.pop(1)[0][0])
        if len(groups[0][0]) > 1 and len(groups) > 1 and not self.ty(groups[0][1]).startswith(SYMBOL_TYPES):
            groups = [([x], groups[0][1]) for x in groups[0][0]] + groups[1:]
        out = None
        for xs, dom in reversed(groups):
            # The objects are chosen by ∃ over data (∃ x : T with T not a proposition): their types are data.
            first, ty = self.var(xs[0]), self.ty_of(dom, True)
            if len(xs) == 1:
                out = node("OneBind", first, ty) if out is None else node("MoreBinds", first, ty, out)
            else:
                rest = name_list([node("RVar", self.var(x)) for x in xs[1:]])
                out = node("ManyBind", first, rest, ty) if out is None else node("ManyBinds", first, rest, ty, out)
        return out

    def cast(self, n, args, scope):
        """A type conversion is not written, as in exact arithmetic: it changes no value, and the two operations of ℕ
        that differ are written ⌊a / b⌋ and (a − b)₊. Lean places it again, and #check_statement also accepts a
        reading that push_cast or norm_cast shows equivalent. Where Lean cannot place it, mode "typed" writes (X : T),
        with the T that Export records, and the later mode "casts" ↑X; both modes together write (↑X : T), for where
        Lean elaborates X before it converts it (X ∈ S with S a subring of T). Where X's type is a subtype only after
        unfolding a definition (export: "opaque"), mode "typed" writes *val*(X). A conversion of a number to
        {0, …, n − 1} changes its value (the remainder mod n): such a statement has no reading yet."""
        if n[1] in ("Nat.cast", "Int.cast") and len(n) > 3 and isinstance(n[3], dict) and wraps(n[3]):
            raise ValueError("a conversion to a type that wraps around takes a remainder, which a reading does not "
                             "write yet")
        if self.typed_casts and "opaque" in n[3:]:
            return node("LblApp", self.lbl(n[1]), self.args(args, scope))
        if n[1] == "Int.cast" and "intcast" in self.modes and len(n) > 3 and isinstance(n[3], dict):
            # Mode "intcast": a conversion of an integer is written (↑X : T), and only it, for where Lean neither
            # places it nor elaborates X before converting it (X = *val*(u) for a unit u of ℤ). The arrow and T show
            # what it converts to, which v0.1's label *int cast*(X) did not; mode
            # "casts" writes an arrow at every conversion.
            return node("As", node("Cast", self.term(args[0], scope)),
                        self.ty(show_implicits(hide_proofs(n[3]["type"]), implicit_level(self.modes))))
        if id(n) in getattr(self, "relation_nodes", ()) and "casts" not in self.modes:
            # Inside "in T, a ≤ b" (InLe…): Lean converts to T by itself, from the type the relation's sides are given;
            # only the conversions in_nodes lists, not those in an exponent, under ⁻¹ or in another function's argument.
            return self.term(args[0], scope)
        if self.typed_casts and len(n) > 3 and isinstance(n[3], dict):
            x = self.term(args[0], scope)
            return node("As", node("Cast", x) if "casts" in self.modes else x,
                        self.ty(show_implicits(hide_proofs(n[3]["type"]), implicit_level(self.modes))))
        if "casts" in self.modes:
            return node("Cast", self.term(args[0], scope))
        return self.term(args[0], scope)

    def typed_ty(self, n):
        """The type (a Ty tree) that mode "typed" writes for a conversion, or mode "numerals" for a numeral."""
        t = n[2]["type"] if n[0] == "nat" else n[3]["type"]
        return self.ty(show_implicits(hide_proofs(stow_uses(t)), implicit_level(self.modes)))

    def sym_ty(self, n, data=False):
        """A type where a reading names it rather than describing its elements (a function's domain or codomain,
        "x ∈ T ↦ …", a type passed as an argument): a set or subspace S used as a type is S itself, not ↥S, when S is
        a variable or a label without arguments. Lean, which expects a type there, puts the ↥ back, and the kernel
        check confirms it. Where the reading describes the elements in words ("a member of S"), ↥ is not written
        either, and stays TMember."""
        if not data and n is getattr(self, "_data_for", None):
            data, self._data_for = True, None
        t = self.ty_of(n, data)
        m = re.fullmatch(r"\(TMember \(V (\S+)\)\)", t)
        if m:
            return node("TVar", m[1])
        m = re.fullmatch(r"\(TMember \(LblT (\S+)\)\)", t)
        if m:
            return node("TLbl", m[1])
        return t

    # ---------- lexicon ----------
    def var(self, name):
        # A Lean keyword used as a name (a field `variable`) is shown «variable»: a reading writes the word, and Lean's
        # side escapes it again (reader.lean_ident).
        if name.startswith("«") and name.endswith("»") and re.fullmatch(NAME, name[1:-1]):
            name = name[1:-1]
        if not re.fullmatch(NAME, name):
            raise ValueError(f"Display name {name!r} is not an identifier")
        self.vars[name] = tag("v_", name)
        return self.vars[name]

    def unused_name(self, scope, n):
        """A variable name for an η-expansion: not bound around it, not free in n, and not used elsewhere so far."""
        taken = {v for v, _ in scope} | free_vars(n) | set(self.vars) | RESERVED
        return next(c for c in ["x", "y", "z", "u", "v", "w", "x′", "y′"] if c not in taken)

    def lbl(self, const):
        self.consts.add(const)
        return tag("l_", const)

    def frame_missed(self, c, args, claim, type_=False):
        """Note that the constant c, applied to `args`, is read without its frame of Tables/Frames.tsv, and why: a
        frame of two or more slots reads only a claim with all its slots, and "the {label} of {1}" only a value with
        one argument. The build lists the frames that no checked text uses (RULE-CARDS.md), so that a frame that can
        never apply (a function's, v0.1) is seen."""
        frame = FRAMES.get(label_constant(c)[0])
        if not frame:
            return
        if type_:
            why = "a type: frames do not read types"
        elif frame == OF_FRAME:
            why = ("a claim: “the {label} of {1}” reads only a value" if claim else
                   None if len(args) == 1 else f"applied to {len(args)} arguments: “the {{label}} of {{1}}” takes one")
        else:
            n = frame_arity(frame)
            why = (None if claim and len(args) == n else
                   f"applied to {len(args)} argument{'s' * (len(args) != 1)}, the frame has {n}" if claim else
                   "a value, not a claim: a frame of two or more slots reads only a claim")
        if why:
            self.frames_missed.setdefault(c, why)

    def numeral(self, k):
        self.numerals.add(k)
        return tag("n_", str(k))

    # ---------- naming pass ----------
    def name_subterms(self, root):
        taken = binder_names(root) | free_vars(root) | RESERVED
        types = {}

        def fresh(letters):
            name = next((c for c in letters if c not in taken), None)
            if name is None:
                # An extension's letters too ("o" is reserved for little o, o( )).
                raise ValueError(f"no free name among {', '.join(letters)}: each is used or reserved (reserved: "
                                 f"{', '.join(sorted(set(letters) & RESERVED)) or 'none'})")
            taken.add(name)
            return name

        def type_of(arg):
            arg = core(arg)
            if arg[0] != "var":
                raise ValueError(f"Cannot type {arg}")
            ty = types[arg[1]]
            for _ in arg[2]:
                if ty[0] != "forall":
                    raise ValueError(f"Too many arguments in {arg}")
                ty = ty[6]
            return ty

        def children(n):
            if n[0] in ("forall", "exists", "lam"):
                types[n[1]] = n[5] if n[0] == "forall" else n[3] if n[0] == "exists" else n[2]
            return [n[0], *[[visit(a) for a in c] if isinstance(c, list) and not is_node(c)
                             else visit(c) for c in n[1:]]]

        def visit(n):
            if not is_node(n):
                return n
            named = self.name_before(n, naming)
            if named is not None:
                return named
            c = core(n)
            if c[0] == "const" and c[1] in COMPREHENSIONS and n[0] == "unfolded":
                # Name an unfolded comprehension; inner ones first. Remember what it unfolds.
                value = children(c)
                name = fresh(COMPREHENSIONS[c[1]])
                self.definitions.append({"name": name, "kind": "set", "value": value, "free": needs(value)})
                self.meaning[name] = n
                return ["var", name, []]
            n = children(n)
            named = self.name_after(n, naming)
            return n if named is None else named

        naming = SimpleNamespace(visit=visit, fresh=fresh, type_of=type_of, taken=taken)
        return visit(root), fresh

    def name_before(self, n, naming):
        """An extension's name for the node n of the naming pass, before its children are named, or None. `naming`
        has the pass's visit (to name a subtree), fresh(letters) (a new name), type_of(var) and the taken names."""
        return None

    def name_after(self, n, naming):
        """An extension's name for the node n of the naming pass, after its children were named, or None."""
        return None

    # ---------- outline ----------
    def emit_ready(self, scope, rest):
        """Introduce each pending definition as soon as everything it uses is in scope."""
        names = {s[0] for s in scope}
        ready = [d for d in self.definitions if d["free"] <= names]
        if not ready:
            return rest(scope)
        d = ready[0]
        self.definitions.remove(d)
        inner = scope + [(d["name"], self.bound_kind(d))]
        then = self.emit_ready(inner, rest)
        return self.define(d, scope, then)

    def bound_kind(self, d):
        """The kind in scope of the name a pending definition introduces."""
        return "let"

    def define(self, d, scope, then):
        """The sentence that introduces a pending definition, before the outline `then`."""
        v = self.var(d["name"])
        if d["kind"] == "set":
            return node("Define", v, self.term(tidy(d["value"], {s[0] for s in scope}), scope), then)
        return node("Define", v, self.term(d["value"], scope), then)

    def hypotheses_after(self, body, x):
        """Symbolic hypotheses directly after a binder that mention it join its sentence, and an equation x = v
        ("Let M be an element of T with M = v")."""
        out = []
        while body[0] == "forall" and body[3] and not body[4] and x in free_vars(body[5]) \
                and (is_const(body[5], *SYMBOLIC) or (is_const(body[5], "Eq") and len(core(body[5])[2]) == 2
                                                      and core(core(body[5])[2][0]) == ["var", x, []])) \
                and len(out) < 2:
            out.append(body[5])
            body = body[6]
        return out, body

    def fun_def(self, x, dom, hyp, scope):
        """An equation f = (x ↦ b) right after the binder of f, a function or sequence whose values are data, f not in
        b: "Let f be the function from A to B defined by f(x) = b." Returns the λ's variables (one for each argument
        it takes, up to f's number of arguments) and the tree of b, or None."""
        d = core(dom)
        if d[0] != "forall" or d[3] or d[4] or d[2] == "inst":
            return None
        arity, cod = 1, core(d[6])
        while cod[0] == "forall" and not cod[3] and not cod[4] and cod[2] != "inst":
            arity, cod = arity + 1, core(cod[6])
        h = core(hyp)
        if cod[0] == "sort" or not is_const(h, "Eq") or len(h[2]) != 2 or core(h[2][0]) != ["var", x, []] \
                or core(h[2][1])[0] != "lam" or x in free_vars(h[2][1]):
            return None
        names, b, inner = [], h[2][1], scope + [(x, "var")]
        while core(b)[0] == "lam" and len(names) < arity:
            lam = core(b)
            # A λ of a property, an unnamed variable, or a pair pattern ((a, b) ↦ X) keeps "with f = …".
            if lam[4] or not re.fullmatch(NAME, lam[1]) or lam[1] == x or lam[1] in names \
                    or self.pair_pattern(lam[1], lam[2], lam[3], inner) is not None:
                return None
            names.append(lam[1])
            inner = inner + [(lam[1], "var")]
            b = lam[3]
        return name_list([node("RVar", self.var(v)) for v in names]), self.term(b, inner)

    def call_if(self, g, dom, body, scope):
        """A property of one argument defined by an equivalence right after its binder, g not in Q:
        ∀ (g : T → Prop), (∀ (x : T), g x ↔ Q) → … reads "Call an element x of T g if Q.", and g of one argument
        reads "X is g" from then on (self.called). Returns the tree, or None. A name of one letter (P, Q₁) keeps
        "Let P be a function from T to Prop" and P(X): "Call a list l P if …" and "l is P" read badly, and a blind
        comparison preferred the old reading there."""
        if not (len(g) > 1 and g[0].isalpha() and g[1].isalpha()):
            return None
        d, h = core(dom), core(body)
        if d[0] != "forall" or d[3] or d[4] or d[2] == "inst" or core(d[6])[0] != "sort" or core(d[6])[1] != "Prop" \
                or h[0] != "forall" or not h[3] or h[4]:
            return None
        q = core(h[5])
        if q[0] != "forall" or q[3] or q[2] == "inst" or core(q[5]) != core(d[5]) or core(q[5])[0] == "sort" \
                or not re.fullmatch(NAME, q[1]) or q[1] == g:
            return None
        iff = core(q[6])
        if iff[0] != "iff":
            return None
        lhs = core(iff[1])
        if lhs[0] != "var" or lhs[1] != g or len(lhs[2]) != 1 or core(lhs[2][0]) != ["var", q[1], []] \
                or g in free_vars(iff[2]):
            return None
        tree = self.prop(iff[2], scope + [(g, "var"), (q[1], "var")])
        self.called.add(g)
        return node("CallIf", self.var(g), self.var(q[1]), self.ty_of(q[5], True), tree,
                    self.outline(h[6], scope + [(g, "var"), ("_", "hyp")], True))

    def outline(self, n, scope, started=False):
        return self.emit_ready(scope, lambda sc: self.step(n, sc, started or len(sc) > len(scope)))

    def deps(self, scope):
        refs = [r for r in (self.ref(name, kind) for name, kind in scope) if r is not None]
        return name_list(refs) if refs else None

    def ref(self, name, kind):
        """How a name in scope is listed in a dependency list ("depending only on …"), or None if it is not."""
        return node("RVar", self.var(name)) if kind in ("var", "type") else None

    def uses_proof(self, h, body):
        """Whether the hypothesis h is shown later, so that it needs a name. A hidden proof argument
        uses h without showing it."""
        def shown(d):
            part = d.get("value", d.get("body"))
            return free_vars(part, hidden=False) if part is not None else d["free"]
        return h in free_vars(body, hidden=False) or any(h in shown(d) for d in self.definitions if self.shows_proofs(d))

    def shows_proofs(self, d):
        """Whether a pending definition shows the hypotheses it uses (see uses_proof)."""
        return True

    def prepare(self):
        """Called before the naming pass, with the named terms in self.definitions and self.hints set."""

    def retry(self):
        """After a selection: hints for another attempt (a dict, see attempt), or None to keep this one."""
        return None

    def pair_pattern(self, x, ty, body, scope):
        """A λ over a pair whose variable occurs only under projections, by a pattern: `fun p => ((p.1.1, p.2), p.1.2)`
        reads "((p₁, p₂), p₃) ↦ ((p₁, p₃), p₂)", in Lean Function.uncurry (Function.uncurry fun p₁ p₂ p₃ => …), the same
        function once uncurry is unfolded. The pair is split as deep as a projection goes; a projection to an inner
        pair is that pair rebuilt, (p₁, p₂) for p.1 (the same, by η for pairs). Returns the two halves of the pattern, the body and the
        new names; None when x also occurs otherwise, is bound again inside, or in mode "binders"."""
        if "binders" in self.modes or not is_const(ty, "Prod") or x in binder_names(body):
            return None
        paths = set()
        probe = map_chains(body, x, lambda p: paths.add(p) or ["var", "\0", []])
        if not paths or x in free_vars(probe):
            return None
        leaves = sorted(p for p in paths if not any(q != p and q.startswith(p) for q in paths))
        tree = []   # the components named, left to right

        def split(prefix):
            if prefix in leaves or not any(l.startswith(prefix) for l in leaves):
                tree.append(prefix)
            else:
                split(prefix + "1")
                split(prefix + "2")
        split("")
        base = x if re.fullmatch(r"[A-Za-z]+", x) else "z"
        taken = {v for v, _ in scope} | free_vars(body) | binder_names(body) | set(self.vars) | RESERVED
        subscripts = "₁₂₃₄₅₆₇₈₉"
        names = {}
        for k, prefix in enumerate(tree):
            if k >= len(subscripts) or base + subscripts[k] in taken:
                return None
            names[prefix] = base + subscripts[k]

        def build(prefix):
            if prefix in names:
                return ["var", names[prefix], []]
            return ["const", "Prod.mk", [build(prefix + "1"), build(prefix + "2")]]

        def pat(prefix):
            if prefix in names:
                return node("PVar", self.var(names[prefix]))
            return node("PPair", pat(prefix + "1"), pat(prefix + "2"))
        return (pat("1"), pat("2")), map_chains(body, x, build), [names[p] for p in tree]

    def tuple_case(self, n, scope):
        """A match with one case whose pattern is a tuple of new variables, `match t with | (a, b, c) => v` (Lean's
        `{(a, b) : α × β | P}` and `fun (a, b) => P` make one): t, the pattern's two halves (Pats: a, and (b, c)), v
        and the variables. Every value of t matches such a pattern. A case whose pattern is one variable u, `match t
        with | u => v`, is v with t for u: then the pattern is None. None when the match is another, or a variable of
        the pattern is already in scope or occurs in t (v0.2)."""
        n = core(n)
        if n[0] != "match" or len(n) < 4 or len(n[1]) != 1 or len(n[2]) != 1:
            return None
        alt = n[2][0]
        if len(alt) < 4 or len(alt[2]) != 1:
            return None
        t, pattern, value = n[1][0], core(alt[2][0]), alt[3]
        names = [p[1] for p in alt[1] if is_node(p) and p[0] == "pvar"]
        if len(names) != len(alt[1]) or len(set(names)) != len(names) or set(names) & free_vars(t) \
                or set(names) & {v for v, _ in scope}:
            return None
        if len(names) == 1 and pattern == ["var", names[0], []]:
            if free_vars(t) & binder_names(value):
                return None   # t's variables would be captured inside v
            # subst_var, not substitute: u applied, u a, is replaced too, and a binder of u hides it.
            try:
                value = subst_var(value, names[0], t)
            except NotInline:
                return None
            return (None if names[0] in free_vars(value) else (t, None, value, []))
        used = []

        def pat(p):
            p = core(p)
            if p[0] == "var" and not p[2] and p[1] in names and p[1] not in used:
                used.append(p[1])
                return node("PVar", self.var(p[1]))
            parts = [a for a in p[2] if is_node(a)] if p[0] == "const" else []
            if p[0] == "const" and p[1] == "Prod.mk" and len(parts) == 2:
                first, second = pat(parts[0]), pat(parts[1])
                return None if first is None or second is None else node("PPair", first, second)
            return None
        parts = [a for a in pattern[2] if is_node(a)] if is_const(pattern, "Prod.mk") else []
        halves = [pat(a) for a in parts] if len(parts) == 2 else [None]
        if None in halves or len(used) != len(names):
            return None
        return t, halves, value, names

    def class_adj(self, k):
        """A class as said of a type: "infinite", "*inhabited*" (an adjective) or "a *field*" (a noun)."""
        if k == "Infinite":
            return node("ClassInfinite")
        return node("ClassNoun" if noun_class(k) else "ClassLbl", self.lbl(k))

    def step(self, n, scope, started):
        if n[0] == "unfolded":
            return self.step(n[3], scope, started)
        if n[0] == "let":
            _, x, ty, value, body = n
            if "typedlet" in self.modes:
                # A structure's entry: "Let M = *machine mk*(…), an element of *machine*(q, w, h)."
                return node("DefineTy", self.var(x), self.ty(ty), self.term(value, scope),
                            self.outline(body, scope + [(x, "let")], True))
            return node("Define", self.var(x), self.term(value, scope), self.outline(body, scope + [(x, "let")], True))
        if n[0] == "forall":
            _, x, info, prop, dependent, dom, body = n
            if info == "inst":
                d = core(dom)

                def rest(last, names):
                    return self.outline(last[6], scope + [(g, "inst") for g in names], True)

                def unary(b):
                    """(class, argument) of an instance binder of a class with one argument, or None."""
                    if b[0] != "forall" or b[2] != "inst":
                        return None
                    e = core(b[5])
                    if e[0] != "const" or len(e[2]) != 1 or e[1] == "DecidableEq":
                        return None
                    return e[1], e[2][0]

                def verbal(k):  # the label begins with a verb, so it cannot follow "is" or "are"
                    return k != "Infinite" and label_words(k).split()[0] in VERBS

                # Each branch reads the rest of the outline first, as before: that order fixes which
                # pending definitions come where.
                if is_const(d, "DecidableEq"):
                    inner = rest(n, [x])
                    return node("AssumeDecEq", self.term(d[2][0], scope), inner)
                if d[0] == "forall" and not d[3] and core(d[6])[0] == "const" and len(core(d[6])[2]) > 1:
                    # [∀ w : T, C X Y]: a family of instances of a class with several arguments.
                    inner = rest(n, [x])
                    cls = core(d[6])
                    return node("AssumeClassEveryOver", self.var(d[1]), self.ty(d[5]), self.lbl(cls[1]),
                                self.args(cls[2], scope + [(d[1], "var")]), inner)
                if d[0] == "forall" and not d[3] and core(d[6])[0] == "const" and len(core(d[6])[2]) == 1:
                    # [∀ w : T, C X]: a family of instances.
                    inner = rest(n, [x])
                    cls = core(d[6])
                    return node("AssumeClassEvery", self.var(d[1]), self.ty(d[5]),
                                self.term(cls[2][0], scope + [(d[1], "var")]), self.lbl(cls[1]), inner)
                if is_const(d, "Fact") and len(d[2]) == 1:
                    inner = rest(n, [x])
                    return node("AssumeFact", self.prop(d[2][0], scope), inner)
                if d[0] == "const":
                    for construction in INSTANCES.get(d[1], ()):
                        tree = construction(self, d, scope, lambda: rest(n, [x]))
                        if tree is not None:
                            return tree
                if unary(n):
                    c, a = unary(n)
                    # Adjacent instance arguments of the same class, one argument each, share a sentence:
                    # "Assume that A and B are *label*." Their order stays Lean's.
                    group, last = [(x, a)], n
                    # Not a label that begins with an article ("*a probability measure*"), which has no plural to put
                    # after "are": each such assumption keeps its own sentence.
                    while c != "Infinite" and not verbal(c) and not starts_with_article(c) and len(group) < 3:
                        nxt = unary(core(last[6]))
                        if not nxt or nxt[0] != c:
                            break
                        last = core(last[6])
                        group.append((last[1], nxt[1]))
                    if len(group) > 1:
                        inner = rest(last, [g for g, _ in group])
                        args = [self.var(var_name(arg)) for _, arg in group]
                        rule = ("AssumeClassTwo" if len(group) == 2 else "AssumeClassThree") + ("Noun" if noun_class(c) else "")
                        return node(rule, *args, self.lbl(c), inner)
                    # Adjacent instance arguments of different classes on the same argument share a sentence:
                    # "Assume that A is X and Y." A binder that starts a pair of the kind above stays out, so
                    # "A is X. A and B are Y." keeps that pair.
                    group, last = [(x, c)], n
                    while not verbal(c) and len(group) < 3:
                        b = core(last[6])
                        nxt = unary(b)
                        if not nxt or nxt[1] != a or nxt[0] in [k for _, k in group] or verbal(nxt[0]):
                            break
                        after = unary(core(b[6]))
                        if after and after[0] == nxt[0] and nxt[0] != "Infinite":
                            break
                        group.append((b[1], nxt[0]))
                        last = b
                    if len(group) > 1:
                        inner = rest(last, [g for g, _ in group])
                        adjs = [self.class_adj(k) for _, k in group]
                        rule = "AssumeIsTwo" if len(group) == 2 else "AssumeIsThree"
                        return node(rule, self.var(var_name(a)), *adjs, inner)
                    inner = rest(n, [x])
                    if c == "Infinite":
                        return node("AssumeInfinite", self.var(var_name(a)), inner)
                    return node("AssumeClassNoun" if noun_class(c) else "AssumeClass", self.term(a, scope),
                                self.lbl(c), inner)
                if d[0] == "const" and len(d[2]) > 1:
                    inner = rest(n, [x])
                    return node("AssumeClassOver", self.lbl(d[1]), chain("OneTy", "MoreTy", [self.ty(a) for a in d[2]]),
                                inner)
                raise ValueError(f"Unsupported instance {dom}")
            if prop:
                if dependent and self.uses_proof(x, body):
                    return node("SupposeNamed", self.var(x), self.prop(dom, scope),
                                self.outline(body, scope + [(x, "hyp")], True))
                return node("Suppose", self.prop(dom, scope), self.outline(body, scope + [(x, "hyp")], True))
            if dom[0] == "sort" and dom[1] != "Prop":
                # A type with a Fintype instance right after it: "Let I be a finite type"; two types followed by their
                # instances in the same order: "Let I and J be finite types".
                def instance_on(m, v):
                    """The class of an instance binder m of a class whose one argument is the variable v, or None."""
                    if m[0] != "forall" or m[2] != "inst":
                        return None
                    e = core(m[5])
                    return e[1] if e[0] == "const" and len(e[2]) == 1 and core(e[2][0]) == ["var", v, []] else None

                def finite(m, v):
                    return instance_on(m, v) == "Fintype"
                if self.ty(dom) == "TType":
                    b = core(body)
                    k = instance_on(b, x)

                    def real_class(m, c):
                        """Whether m is an instance binder of the class c over ℝ and x (InnerProductSpace ℝ x)."""
                        if m[0] != "forall" or m[2] != "inst":
                            return False
                        e = core(m[5])
                        return (e[0] == "const" and e[1] == c and len(e[2]) == 2 and is_const(e[2][0], "Real")
                                and not core(e[2][0])[2] and core(e[2][1]) == ["var", x, []])
                    if k == "NormedAddCommGroup" and real_class(core(b[6]), "InnerProductSpace"):
                        # "Let E be a (finite-dimensional) real inner product space": the three instances in one.
                        ips = core(b[6])
                        known = scope + [(x, "type"), (b[1], "inst"), (ips[1], "inst")]
                        fd = core(ips[6])
                        if real_class(fd, "FiniteDimensional"):
                            return node("LetFinInnerSpace", self.var(x),
                                        self.outline(fd[6], known + [(fd[1], "inst")], True))
                        return node("LetInnerSpace", self.var(x), self.outline(ips[6], known, True))
                    if k == "Fintype":
                        after = core(b[6])
                        if instance_on(after, x) == "DecidableEq":
                            # "Let K be a finite type with decidable equality."
                            return node("LetFinTypeDecEq", self.var(x), self.outline(
                                after[6], scope + [(x, "type"), (b[1], "inst"), (after[1], "inst")], True))
                        return node("LetFinType", self.var(x),
                                    self.outline(b[6], scope + [(x, "type"), (b[1], "inst")], True))
                    if k and k != "DecidableEq" and k not in INSTANCES \
                            and (k == "Infinite" or label_words(k).split()[0] not in VERBS):
                        # "Let F be a type that is a *field*"; with its Fintype instance next, "Let Γ be a finite type
                        # that is *inhabited*".
                        after = core(b[6])
                        if instance_on(after, x) == "Fintype":
                            return node("LetFinTypeThat", self.var(x), self.class_adj(k), self.outline(
                                after[6], scope + [(x, "type"), (b[1], "inst"), (after[1], "inst")], True))
                        return node("LetTypeThat", self.var(x), self.class_adj(k),
                                    self.outline(b[6], scope + [(x, "type"), (b[1], "inst")], True))
                    if b[0] == "forall" and not b[3] and b[2] != "inst" and core(b[5])[0] == "sort" \
                            and self.ty(core(b[5])) == "TType" and finite(core(b[6]), x) \
                            and finite(core(core(b[6])[6]), b[1]):
                        i1 = core(b[6]); i2 = core(i1[6])
                        return node("LetFinTypeTwo", self.var(x), self.var(b[1]),
                                    self.outline(i2[6], scope + [(x, "type"), (b[1], "type"), (i1[1], "inst"),
                                                                 (i2[1], "inst")], True))
                # "Let F, Input and Register be types in universes u_1, u_2 and u_3, respectively": a run of types in
                # named universes, not all the same (the same universe: LetMany below).
                if self.ty(dom).startswith("(TTypeU "):
                    run, last = [(x, self.ty(dom))], n
                    while core(last[6])[0] == "forall" and not core(last[6])[3] and core(last[6])[2] != "inst" \
                            and core(core(last[6])[5])[0] == "sort" and self.ty(core(core(last[6])[5])).startswith("(TTypeU "):
                        last = core(last[6])
                        run.append((last[1], self.ty(last[5])))
                    if len(run) > 1 and len({u for _, u in run}) > 1:
                        (v1, u1), (v2, u2) = run[-2:]
                        tys = node("TwoTyU", self.var(v1), u1[len("(TTypeU "):-1], self.var(v2), u2[len("(TTypeU "):-1])
                        for v, u in reversed(run[:-2]):
                            tys = node("MoreTyU", self.var(v), u[len("(TTypeU "):-1], tys)
                        return node("LetTypesIn", tys, self.outline(last[6], scope + [(v, "type") for v, _ in run], True))
                # "Let A and B be types." Lean gives each binder of `(A B : Type _)` its own universe.
                group, last = [x], n
                while core(last[6])[0] == "forall" and not core(last[6])[3] and core(last[6])[2] != "inst" \
                        and core(core(last[6])[5])[0] == "sort" and self.ty(core(last[6])[5]) == self.ty(dom):
                    last = core(last[6])
                    group.append(last[1])
                if len(group) > 1:
                    return node("LetMany", name_list([node("RVar", self.var(g)) for g in group]), self.ty(dom),
                                self.outline(last[6], scope + [(g, "type") for g in group], True))
                return node("LetTy", self.var(x), self.ty(dom), self.outline(body, scope + [(x, "type")], True))
            group, last = [x], n
            while True:
                b = core(last[6])
                if self.hypotheses_after(last[6], last[1])[0] or b[0] != "forall" or b[3] or b[2] == "inst" \
                        or b[5] != dom or self.hypotheses_after(b[6], b[1])[0]:
                    break
                group.append(b[1])
                last = b
            if len(group) > 1:
                kind = "type" if dom[0] == "sort" else "var"
                return node("LetMany", name_list([node("RVar", self.var(g)) for g in group]), self.ty_of(dom, True),
                            self.outline(last[6], scope + [(g, kind) for g in group], True))
            hyps, rest = self.hypotheses_after(body, x)
            inner = scope + [(x, "var")] + [("_", "hyp")] * len(hyps)
            v = self.var(x)
            first = core(hyps[0]) if hyps else None
            called = None if hyps else self.call_if(x, dom, body, scope)
            if called is not None:
                return called
            defined = self.fun_def(x, dom, hyps[0], scope) if hyps else None
            if defined is not None:
                # "Let f be the function from ℝ to ℝ defined by f(x) = b."; a second hypothesis is a sentence of its own.
                return node("LetFunDef", v, self.ty_of(dom, True), defined[0], defined[1],
                            self.outline(body[6], scope + [(x, "var"), ("_", "hyp")], True))
            if first and is_const(first, "Eq") and len(first[2]) == 2 and core(first[2][0]) == ["var", x, []] \
                    and x not in free_vars(first[2][1]) and core(dom)[0] != "sort" \
                    and not is_const(first[2][1], "HMod.hMod"):
                # "Let x ∈ ℕ be 16."; a second hypothesis is a sentence of its own, as after LetFunDef. Not a remainder:
                # "Let r ∈ ℕ be 1342 mod 13" also reads as a congruence, so it keeps "with r = 1342 mod 13".
                return node("LetTyBe", v, self.ty_of(dom, True), self.term(first[2][1], scope),
                            self.outline(body[6], scope + [(x, "var"), ("_", "hyp")], True))
            if first and dom == NAT and is_const(first, "LE.le") and first[2][1] == ["var", x, []]:
                if len(hyps) > 2:
                    raise ValueError("A lower bound and two more hypotheses after one binder")
                lo = self.term(first[2][0], scope)
                if len(hyps) == 2:
                    return node("LetGeWith", v, lo, self.prop(hyps[1], scope + [(x, "var")]),
                                self.outline(rest, inner, True))
                if core(rest)[0] in ("and", "not", "const", "var") and not self.definitions \
                        and not (core(rest)[0] == "and" and not all(simple_claim(p) for p in conjuncts(rest))):
                    # A final claim under "for every t ≥ T" fits in one sentence; a conjunction with a part that is
                    # not one clause is "Let t ≥ T." and its parts as bullets.
                    try:
                        return node("Claim", node("ForallAtLeast", v, lo, self.prop(rest, inner)))
                    except NotInline:
                        pass
                return node("LetGe", v, lo, self.outline(rest, inner, True))
            if first and is_const(first, "Membership.mem") and first[2][1] == ["var", x, []]:
                where = self.term(first[2][0], scope)
                if len(hyps) == 2:
                    return node("LetInWith", v, where, self.prop(hyps[1], scope + [(x, "var")]),
                                self.outline(rest, inner, True))
                return node("LetIn", v, where, self.outline(rest, inner, True))
            if len(hyps) == 1:
                return node("LetTyWith", v, self.ty_of(dom, True), self.prop(hyps[0], scope + [(x, "var")]),
                            self.outline(rest, inner, True))
            return node("LetTy", v, self.ty_of(dom, True), self.outline(body, scope + [(x, "var")], True))
        if n[0] == "exists" and not n[2]:
            chosen, body = [], n
            while core(body)[0] == "exists" and not core(body)[2]:
                b = core(body)
                chosen.append((b[1], b[3]))
                body = b[4]
            later = introduces(body)
            if len(chosen) == 1 and not later and not self.definitions \
                    and all(simple_claim(c) for c in conjuncts(body)):
                # "Then there is x ∈ A such that P." A choice that ends the text needs no property paragraph.
                try:
                    return self.final(n, scope, started)
                except NotInline:
                    pass
            deps = self.deps(scope) if opens_with_universal(body) else None
            inner = self.outline(body, scope + [(c, "var") for c, _ in chosen])
            if len(chosen) > 1:
                binds = self.binds(chosen)
                if deps is None:
                    return node("ThereAreFree", binds, inner)
                return node("ThereAre", binds, deps, inner)
            (x, dom), = chosen
            if deps is None:
                return node("ThereIsFree", self.var(x), self.ty_of(dom, True), inner)
            return node("ThereIs", self.var(x), self.ty_of(dom, True), deps, inner)
        if n[0] == "exists":
            _, h, _, dom, body = n
            # Any other existential over a proof: state the fact and name it for later use.
            return node("FactNamed", self.var(h), self.prop(dom, scope), self.outline(body, scope + [(h, "hyp")], True))
        return self.final(n, scope, started)

    def final(self, n, scope, started):
        """The claim that ends an outline: one sentence when simple, a list when compound."""
        c = core(n)
        if "typedlet" in self.modes and started and is_const(c, "IRStatement.Glossary.IsElement") and len(c[2]) == 2:
            # A structure's entry: "Together, these make *machine mk*(*initial state*: x, …), an element of
            # *machine*(q, w, h)."
            self.making = True
            made = self.term(c[2][1], scope)
            self.making = False
            if not made.startswith("(MadeTerm "):
                # Make takes only the constructor with its fields' labels (the grammar's category Made).
                raise ValueError("a structure's entry needs its fields by name")
            return node("Make", made[len("(MadeTerm "):-1], self.ty(c[2][0]))
        defining = bool(self.defines)   # a definition's own claim opens with "By definition,"
        if self.defines:
            d = self.definition(c, scope)
            if d is not None:
                return d
        hoisted = hoist_let(c)
        if hoisted is not None:
            return self.step(hoisted, scope, started)
        if c[0] == "and" and (not all(simple_claim(x) for x in conjuncts(c)) or len(conjuncts(c)) > 5):
            # A bullet that is one universal claim reads "P for every x ∈ T", not "Let x ∈ T. Then P."; more than five
            # simple claims are bullets too, not one long sentence.
            items = [node("Claim", self.prop(x, scope)) if quantified_claim(x) or simple_claim(x)
                     else self.outline(x, scope) for x in conjuncts(c)]
            return node("AllHold", chain("OneItem", "MoreItems", items))
        if c[0] == "iff" and not (simple_claim(c[1]) and simple_claim(c[2])):
            return node("Equivalent", self.outline(c[1], scope), self.outline(c[2], scope))
        if c[0] == "or":
            p, q = core(c[1]), core(c[2])
            if p[0] == q[0] == "and" and core(p[2])[0] == "not" and core(q[1])[0] == "not" \
                    and core(p[2])[1] == q[2] and core(q[1])[1] == p[1]:
                return node("ExactlyOne", self.prop(p[1], scope), self.prop(q[2], scope))
            if not (simple_claim(p) and simple_claim(q)):
                return node("EitherOr", self.outline(p, scope), self.outline(q, scope))
        if defining:   # "By definition, P.", after the definition's parameters or on its own
            return node("ByDefinitionConcl", self.conclusions(n, scope))
        if started:
            return node("Then", self.conclusions(n, scope))
        return node("Claim", self.prop(n, scope))

    def definition(self, c, scope):
        """The end of a definition statement: "By definition, P if and only if the following holds." and a text for a proposition
        whose right side is one, "By definition, *Ts* are *Us*." for a type, and None for a definition P ↔ Q or X = Y
        with a short right side, which reads like any statement opened by "By definition," (`final`: "By definition,
        P if and only if Q.", "By definition, X = Y.")."""
        const, kind = self.defines
        self.defines = None  # only the outermost claim is the definition
        # The defined constant may show implicit arguments: its key is then "c%D" (see `show_implicits`).
        def defined(n):
            return core(n)[0] == "const" and label_constant(core(n)[1])[0] == const
        if kind == "prop" and c[0] == "iff" and defined(c[1]):
            p, rhs = self.prop(c[1], scope), c[2]
            if simple_claim(rhs) and not self.definitions:
                try:
                    self.prop(rhs, scope)
                    return None
                except NotInline:
                    pass
            return node("ByDefinitionThen", p, self.outline(rhs, scope))
        if kind == "constructor":
            # A constructor's type: what it takes to make an element of the type it ends in.
            return node("Obtain", self.ty(c))
        if kind in ("data", "type") and is_const(c, "Eq") and len(c[2]) == 2 and defined(c[2][0]):
            if kind == "type":
                # "By definition, *words* are lists of Booleans.", "By definition, elements of *stream*(n, k) are …".
                return node("DefinedType", self.ty(c[2][0]), self.ty_of(c[2][1], True))
            found = sup_where(c[2][1])
            if found is not None and len(conjuncts(found[1])) >= 2:
                # "By definition, X is the maximum of v over all x with the following properties, or 0 if there are
                # none:" and one bullet per condition, as AllHold's bullets.
                xs, cond, body = found
                inner = scope + [(x, "var") for x in xs]
                items = [node("Claim", self.prop(x, inner)) if quantified_claim(x) or simple_claim(x)
                         else self.outline(x, inner) for x in conjuncts(cond)]
                v = self.term(body, inner)
                vs = [self.var(x) for x in xs]
                return node("ByDefinitionMax" + ("" if len(xs) == 1 else str(len(xs))), self.term(c[2][0], scope),
                            *vs, chain("OneItem", "MoreItems", items), v)
            return None
        raise ValueError(f"Not a definition statement of {const}")

    def conclusions(self, n, scope):
        """A right-nested conjunction becomes separate sentences: Then P. Also, Q."""
        items = conjuncts(n)
        props, k = [], 0
        while k < len(items):
            pair = items[k:k + 2]
            if len(pair) == 2 and self.member_pair(*pair):
                props.append(self.prop(["and", *pair], scope))
                k += 2
            else:
                props.append(self.prop(items[k], scope))
                k += 1
        if 2 <= len(props) <= 5 and len(props) == len(items) and all(core(i)[0] in ("const", "not", "var")
                                                                      for i in items):
            # Two to five simple claims in one sentence: "P and Q", "P, Q and R".
            return node("Finally", node({2: "And", 3: "AndThree", 4: "AndFour", 5: "AndFive"}[len(props)], *props))
        return chain("Finally", "Also", props)

    @staticmethod
    def member_pair(p, q):
        p, q = core(p), core(q)
        sets = {"Set", "Finset"}
        return (is_const(p, "Membership.mem") and q[0] == "not" and is_const(q[1], "Membership.mem")
                and core(q[1])[2][1] == p[2][1] and p[3:4] and p[3] in sets
                and core(q[1])[3:4] and core(q[1])[3] in sets)

    # ---------- types and predicates ----------
    def ty_of(self, n, data=False):
        """self.ty(n, data), also for a project's grammar extension whose ty(self, n) was written before `data` (v0.1):
        it is called without the argument, and the core's ty, when the extension calls super().ty(n) with the same
        tree, takes `data` from a note left here, so the check below holds in such projects too."""
        if not data:
            return self.ty(n)
        if "data" in inspect.signature(self.ty).parameters:
            return self.ty(n, data=True)
        self._data_for = n
        try:
            return self.ty(n)
        finally:
            self._data_for = None

    def sym_ty_of(self, n, data=False):
        """self.sym_ty(n, data), for an extension's sym_ty(self, n) written before `data`, as ty_of."""
        if data and "data" not in inspect.signature(self.sym_ty).parameters:
            self._data_for = n
            try:
                return self.sym_ty(n)
            finally:
                self._data_for = None
        return self.sym_ty(n, data) if data else self.sym_ty(n)

    def ty(self, n, data=False):
        """The tree of a type. data: the type is known to be data, not a proposition (a variable's type in "Let x be
        a …", or of a variable that ∃ chooses or ∀ binds when Lean's export marks its type as not a proposition, a
        defined type's body), and so is every function codomain inside it: a function type there whose
        arguments include a proof or an instance cannot read "a proof that …" (its values are data, not proofs).
        Call it as ty_of(n, data), which an extension's older ty(self, n) accepts too."""
        if not data and n is getattr(self, "_data_for", None):
            data, self._data_for = True, None
        n = zeta(core(n))
        if n == NAT:
            return "TNat"
        if n[0] == "sort":
            mixed = not getattr(self, "one_universe", True)
            if ("universes" in self.modes or mixed) and len(n) > 2 and re.fullmatch(NAME, n[2]):
                # Mode "universes": the declaration's universe parameter by name, as Lean cannot always find it.
                return node("TTypeU", self.var(n[2]))
            # Type (the lowest universe) also reads "a type" when every type of the statement is in that universe
            # (one_universe): the checker takes the universe from the declaration. Otherwise, and in mode "universes",
            # it reads "a type in universe 0".
            low = "TType0" if "universes" in self.modes or mixed else "TType"
            return {"Prop": "TProp", "Type _": "TType", "Type": low}.get(n[1], "TSort")
        if n[0] == "var" and not n[2]:
            return node("TVar", self.var(n[1]))
        if n[0] == "var":
            return node("TVarApp", self.var(n[1]), self.args(n[2], []))
        if n[0] == "const" and n[1] == "Subtype" and len(n[2]) == 1 and core(n[2][0])[0] == "lam":
            lam = core(n[2][0])
            body = core(lam[3])
            if is_const(body, "Membership.mem") and body[2][1] == ["var", lam[1], []] \
                    and lam[1] not in free_vars(body[2][0]):
                return node("TMember", self.term(body[2][0], []))
            if lam[1] in free_vars(body):  # {h // P h}: the members of {h ∈ T : P h}
                return node("TMember", node("SetOfTy", self.var(lam[1]), self.ty(lam[2]),
                                            self.prop(body, [(lam[1], "var")])))
        if n[0] == "const" and n[1] == "Fin" and len(n[2]) == 1:
            k = core(n[2][0])
            if k[0] == "nat" and k[1] >= 1:  # Fin 3 reads {0, …, 2}
                return node("TFinUpTo", node("NumT", self.numeral(k[1] - 1)))
            if is_const(k, "HAdd.hAdd") and core(k[2][1])[0] == "nat" and core(k[2][1])[1] == 1:  # Fin (m + 1): {0, …, m}
                return node("TFinUpTo", self.term(k[2][0], []))
            if is_const(k, "HAdd.hAdd") and core(k[2][1])[0] == "nat" and core(k[2][1])[1] >= 2:
                # Fin (m + 2): {0, …, m + 1}; Lean's Fin (m + 1 + 1) is definitionally Fin (m + 2).
                return node("TFinUpTo", node("Add", self.term(k[2][0], []), node("NumT", self.numeral(core(k[2][1])[1] - 1))))
            return node("TFin", self.term(k, []))
        if n[0] == "forall" and not n[3] and n[4] and n[2] != "inst":
            b = core(n[6])
            if b[0] == "forall" and b[2] == "inst" and not b[4] and is_const(b[5]) and core(b[5])[2] == [["var", n[1], []]]:
                # (m : T) → [C m] → U, as in `∀ (m : Type) [Fintype m], AutChar E`.
                return node("TPiClass", self.var(n[1]), self.ty(n[5]), self.lbl(core(b[5])[1]), self.ty_of(b[6], data))
            return node("TPi", self.var(n[1]), self.ty(n[5]), self.ty_of(n[6], data))
        if n[0] == "forall" and not n[3] and not n[4]:
            if n[5] == NAT:
                return node("TSeq", self.ty_of(n[6], data))
            doms, cod = [n[5]], core(n[6])
            while cod[0] == "forall" and not cod[3] and not cod[4] and cod[2] != "inst":
                doms.append(cod[5])
                cod = core(cod[6])
            if len(doms) > 1:
                # A curried function: "a function from A, B and C to D" (A → B → C → D).
                ds = node("TwoDoms", self.sym_ty(doms[-2]), self.sym_ty(doms[-1]))
                for d in reversed(doms[:-2]):
                    ds = node("MoreDoms", self.sym_ty(d), ds)
                return node("TFunMany", ds, self.sym_ty_of(cod, data))
            return node("TFun", self.sym_ty(n[5]), self.sym_ty_of(n[6], data))
        if n[0] == "const":
            for construction in TYPES.get(n[1], ()):
                tree = construction(self, n)
                if tree is not None:
                    return tree
            simple = {"Real": "TReal", "Int": "TInt", "Complex": "TComplex", "Bool": "TBool", "ENNReal": "TZeroToInfinity",
                      "Rat": "TRat", "NNReal": "TNonnegReal", "PNat": "TPosNat"}
            if n[1] in simple and not n[2]:
                return simple[n[1]]
            if n[1] == "EuclideanSpace" and len(n[2]) == 2 and is_const(n[2][0], "Real") and not core(n[2][0])[2] \
                    and is_const(n[2][1], "Fin") and len(core(n[2][1])[2]) == 1:
                # EuclideanSpace ℝ (Fin k): ℝ^k
                return node("TEuclid", self.term(core(n[2][1])[2][0], []))
            one = {"Finset": "TFinset", "Set": "TSet", "Option": "TOption", "List": "TList"}
            if n[1] in one and len(n[2]) == 1:
                return node(one[n[1]], self.ty(n[2][0]))
            if n[1] == "Set.Elem" and len(n[2]) == 1:
                return node("TMember", self.term(n[2][0], []))
            two = {"Equiv": "TEquiv", "Prod": "TProd", "Sum": "TSum", "Function.Embedding": "TEmbed"}
            if n[1] == "Prod" and len(n[2]) == 2 and is_const(n[2][1], "Prod") and len(core(n[2][1])[2]) == 2 \
                    and not self.nested_tuples:
                # A × (B × C) is A × B × C, its elements tuples, as in Lean (see nested_projection).
                inner = core(n[2][1])[2]
                return node("TTuple", self.sym_ty(n[2][0]), self.sym_ty(inner[0]), self.sym_ty(inner[1]))
            if n[1] in two and len(n[2]) == 2:
                return node(two[n[1]], self.sym_ty(n[2][0]), self.sym_ty(n[2][1]))
            if not n[2]:
                self.frame_missed(n[1], [], claim=False, type_=True)
                return node("TLbl", self.lbl(n[1]))
            self.frame_missed(n[1], n[2], claim=False, type_=True)
            if n[1] in OVER_TYPES and len(n[2]) <= 2 and all(self.is_type(a) for a in n[2]):
                return node("TLblOver" if len(n[2]) == 1 else "TLblOver2", self.lbl(n[1]), *(self.ty(a) for a in n[2]))
            return node("TLblArgs", self.lbl(n[1]), self.args(n[2], []))
        if n[0] in ("not", "and", "or", "iff", "forall", "exists"):
            if data:
                # Lean's ∀ and → make data types as well as propositions: (z : X) → P z → X, or a function of a type
                # and its instances with values in ℝ, is a function whose values are data. "a proof that (if P,
                # then X holds)" would say something else.
                raise ValueError("a function whose arguments include a proof or an instance and whose values are "
                                 "data, which a reading does not write yet")
            # A proposition as the type of a variable (a λ over a proof): "a proof that P".
            return node("TProof", self.prop(n, []))
        raise ValueError(f"Unsupported binder type {n}")

    # ---------- propositions ----------
    def inline_pair(self, label, n, scope):
        """A and B, A or B, A if and only if B within one sentence: the comparisons inside read "in T, …" only where
        that saves two or more type annotations (the relations' branch)."""
        self.inline = getattr(self, "inline", 0) + 1
        try:
            return node(label, self.prop(n[1], scope), self.prop(n[2], scope))
        finally:
            self.inline -= 1

    def in_nodes(self, t, casts, real):
        """The conversions and numerals that "in T, …" leaves out: those arith_casts found, and in ℝ also those that
        real_casts found in the arguments of a real function, where Lean converts to ℝ by itself."""
        nodes = {id(x) for x in casts}
        if t == "TReal":
            nodes |= {id(x) for x in real if self.typed_ty(x) == "TReal"}
        return nodes

    def prop(self, n, scope):
        n = zeta(core(n))
        if n[0] == "match":
            case = self.tuple_case(n, scope)
            if case is not None:
                t, pattern, value, names = case
                if pattern is None:
                    return self.prop(value, scope)   # match t with | u => P: P with t for u
                return node("WithPat", *pattern, self.term(t, scope),
                            self.prop(value, scope + [(v, "var") for v in names]))
            return self.prop(n[3], scope)   # another match of propositions is read as the matcher's application
        if n[0] == "using":
            p = self.prop(n[2], scope)
            for i in n[1]:
                p = node("UsingInstP", p, self.term(i, scope))
            return p
        t = n[0]
        if t == "forall" and n[3] and (not n[4] or n[1] not in free_vars(n[6], hidden=False)):
            # A hypothesis that the body uses only as a hidden proof argument, `(h := by assumption)`, needs no
            # name: `assumption` finds the anonymous hypothesis of `P → Q`.
            return node("Imp", self.prop(n[5], scope), self.prop(n[6], scope + [(n[1], "hyp")]))
        if t == "forall" and n[3] and re.fullmatch(NAME, n[1]):
            # A hypothesis that the rest shows by its name, as in ∀ (hY : Q Y) (P : … (hQ Y hY) …), …
            return node("ImpNamed", self.var(n[1]), self.prop(n[5], scope), self.prop(n[6], scope + [(n[1], "hyp")]))
        if t == "forall" and not n[3]:
            _, x, _, _, _, dom, body = n
            inner = scope + [(x, "var")]
            b = core(body)
            if b[0] == "forall" and b[3] and not b[4]:
                h = core(b[5])
                if is_const(h, "LE.le") and h[2][1] == ["var", x, []] and dom == NAT:
                    return node("ForallAtLeast", self.var(x), self.term(h[2][0], scope), self.prop(b[6], inner))
                if is_const(h, "GE.ge") and h[2][0] == ["var", x, []] and dom == NAT:
                    # x ≥ lo is lo ≤ x by definition (GE.ge), which ForallAtLeast's Lean side writes.
                    return node("ForallAtLeast", self.var(x), self.term(h[2][1], scope), self.prop(b[6], inner))
                if is_const(h, "Membership.mem") and h[2][1] == ["var", x, []]:
                    return node("ForallIn", self.var(x), self.term(h[2][0], scope), self.prop(b[6], inner))
                if below(h, x) and dom == NAT:
                    return node("ForallBelow", self.var(x), self.term(core(h)[2][1], scope), self.prop(b[6], inner))
                conds, rest = self.guards(body, x, inner)
                if conds:
                    # "for every x ∈ ℝ with x ≠ 0, P": ∀ x : ℝ, x ≠ 0 → P.
                    return node("ForallWith", self.var(x), self.ty_of(dom, True), self.conds(conds, inner),
                                self.prop(rest, inner + [("_", "hyp")] * len(conds)))
            group, inner_body = [x], body
            while core(inner_body)[0] == "forall" and not core(inner_body)[3] and core(inner_body)[5] == dom:
                group.append(core(inner_body)[1])
                inner_body = core(inner_body)[6]
            if len(group) > 1:
                return node("ForallMany", name_list([node("RVar", self.var(g)) for g in group]), self.ty_of(dom, True),
                            self.prop(inner_body, scope + [(g, "var") for g in group]))
            return node("ForallOne", self.var(x), self.ty_of(dom, True), self.prop(body, inner))
        if t == "exists" and not n[2] and core(n[4])[0] == "exists" and not core(n[4])[2]:
            # ∃ q, ∃ w, …, P: "there are q, w ∈ ℕ and … such that P", one "such that" for all of them.
            chosen, body = [], n
            while core(body)[0] == "exists" and not core(body)[2]:
                b = core(body)
                chosen.append((b[1], b[3]))
                body = b[4]
            inner = scope + [(c, "var") for c, _ in chosen]
            conds, rest = proof_conds(body)
            if conds:
                # "there are m, n ∈ ℕ with P and Q such that R": ∃ m n, ∃ (_ : P), ∃ (_ : Q), R.
                return node("ExistsManyWith", self.binds(chosen), self.conds(conds, inner),
                            self.prop(rest, inner + [("_", "hyp")] * len(conds)))
            return node("ExistsMany", self.binds(chosen), self.prop(body, inner))
        if t == "exists" and not n[2]:
            _, x, _, dom, body = n
            inner = scope + [(x, "var")]
            conds, rest = proof_conds(body)
            if conds:
                return node("ExistsWith", self.var(x), self.ty_of(dom, True), self.conds(conds, inner),
                            self.prop(rest, inner + [("_", "hyp")] * len(conds)))
            b = core(body)
            if b[0] == "and" and is_const(b[1], "Membership.mem") and core(b[1])[2][1] == ["var", x, []]:
                return node("ExistsIn", self.var(x), self.term(core(b[1])[2][0], scope), self.prop(b[2], inner))
            if b[0] == "and" and is_const(b[1], "GE.ge") and core(b[1])[2][0] == ["var", x, []] and dom == NAT:
                return node("ExistsGe", self.var(x), self.term(core(b[1])[2][1], scope), self.prop(b[2], inner))
            if b[0] == "and" and below(b[1], x) and dom == NAT:
                return node("ExistsBelow", self.var(x), self.term(core(b[1])[2][1], scope), self.prop(b[2], inner))
            return node("ExistsSuch", self.var(x), self.ty_of(dom, True), self.prop(body, inner))
        if t == "and":
            shared = self.shared_subject(n, scope)
            if shared is not None:
                return shared
            if self.member_pair(n[1], n[2]):
                p, q = core(n[1]), core(core(n[2])[1])
                return node("Mem", self.term(p[2][1], scope),
                            node("Diff", self.term(p[2][0], scope), self.term(q[2][0], scope)))
            grouped = self.grouped(n, scope)
            if grouped is not None:
                return grouped
            return self.inline_pair("And", n, scope)
        if t == "or":
            return self.inline_pair("Or", n, scope)
        if t == "iff":
            return self.inline_pair("Iff", n, scope)
        if t == "not":
            m = core(n[1])
            if is_const(m, "Membership.mem"):
                return node("NotMem", self.term(m[2][1], scope), self.term(m[2][0], scope))
            if m[0] == "exists" and not m[2]:
                return node("NoneSuch", self.var(m[1]), self.ty(m[3]), self.prop(m[4], scope + [(m[1], "var")]))
            if m[0] == "const" and len(m[2]) == 1 and m[1] not in RELATIONS and not self.special(m):
                return node("IsNotLbl", self.term(m[2][0], scope), self.lbl(m[1]))
            inner = self.prop(m, scope)
            # "X is not *label* for Y" when the label has a frame with a copula.
            framed = {tag("s_", c): c for c in self.frames}
            head = inner[1:].split(" ", 1)[0]
            if head in framed and frame_negation(FRAMES[label_constant(framed[head])[0]]):
                self.negated.add(framed[head])
                return "(sn_" + inner[len("(s_"):]
            # "*label*(X, Y) does not hold", "P(X) does not hold" and "A ⊈ B" for the commonest negations.
            for holds, fails in (("LblHolds", "LblFails"), ("VarHolds", "VarFails"), ("IsCalled", "IsNotCalled"),
                                 ("Sub", "NotSub")):
                if inner.startswith(f"({holds} "):
                    return f"({fails} " + inner[len(holds) + 2:]
            return node("Not", inner)
        if t == "var":
            if not n[2]:
                return node("VarProp", self.var(n[1]))
            if n[1] in self.called and len(n[2]) == 1:
                return node("IsCalled", self.var(n[1]), self.term(n[2][0], scope))   # "S is good" (CallIf)
            return node("VarHolds", self.var(n[1]), self.args(n[2], scope))
        if t == "const":
            c, args = n[1], n[2]
            for construction in PROPS.get(c, ()):
                tree = construction(self, n, scope)
                if tree is not None:
                    return tree
            if c in ("IsLeast", "IsGreatest"):
                shown = [a for a in args if is_node(a) and a[0] != "named"]
                s = core(shown[0]) if len(shown) == 2 else None
                lam = core(s[2][0]) if s and s[0] == "const" and s[1] in ("setOf", "Set.ofPred") and s[2] else None
                if lam and lam[0] == "lam" and lam[1] not in free_vars(shown[1]) \
                        and self.tuple_case(lam[3], scope) is None and lam[1] not in {v for v, _ in scope}:
                    # "a is the least x ∈ T such that P" (v0.2), not "a is the *least element* of {x ∈ T : P}".
                    return node("IsLeastSuch" if c == "IsLeast" else "IsGreatestSuch", self.term(shown[1], scope),
                                self.var(lam[1]), self.ty(lam[2]), self.prop(lam[3], scope + [(lam[1], "var")]))
            if c == "Membership.mem":
                return node("Mem", self.term(args[1], scope), self.term(args[0], scope))
            if c == "HasSubset.Subset" and is_const(args[0], "Set.range") and self.is_var(core(args[0])[2][0]):
                return node("ValuesIn", self.var(var_name(core(args[0])[2][0])), self.term(args[1], scope))
            if c == "HasSubset.Subset":
                return node("Sub", self.term(args[0], scope), self.term(args[1], scope))
            if c == "Function.Injective" and self.is_var(args[0]):
                return node("Injective", self.var(var_name(args[0])))
            if c == "Infinite" and len(args) == 1:
                return node("InfiniteType", self.term(args[0], scope))
            if c == "IRStatement.Glossary.IsElement" and len(args) == 2:
                # The glossary's statement of a constructor (Glossary.lean): what it makes from its arguments.
                return node("IsElement", self.term(args[1], scope), self.ty(args[0]))
            if c == "LE.le" and is_const(args[1], "List.length"):
                return node("LengthAtLeast", self.term(core(args[1])[2][0], scope), self.term(args[0], scope))
            if c == "Eq" and is_const(args[0], "List.length"):
                return node("HasLength", self.term(core(args[0])[2][0], scope), self.term(args[1], scope))
            if c == "List.IsPrefix":
                return node("IsPrefix", self.term(args[0], scope), self.term(args[1], scope))
            if c == "Eq" and is_const(args[0], "Set.range") and self.is_var(core(args[0])[2][0]):
                return node("ValuesExactly", self.var(var_name(core(args[0])[2][0])), self.term(args[1], scope))
            if c == "Eq" and len(args) == 2:
                # t = (if P then true else false), or t = decide P: "t = *true* exactly when P".
                b = core(args[1])
                if is_const(b, "Decidable.decide") and len(b[2]) == 1:
                    return node("EqTrueWhen", self.term(args[0], scope), self.prop(b[2][0], scope))
                if is_const(b, "ite") and len(b[2]) == 3 and is_const(b[2][1], "Bool.true") and not core(b[2][1])[2] \
                        and is_const(b[2][2], "Bool.false") and not core(b[2][2])[2]:
                    return node("EqTrueWhen", self.term(args[0], scope), self.prop(b[2][0], scope))
            if c in RELATIONS and len(args) == 2:
                info = next((x for x in n[3:] if isinstance(x, dict) and "arith" in x), None)
                why = inexact(c, n, info["arith"], info.get("by"), info.get("ambiguous")) if info is not None else None
                if why:   # d ∣ q in a ring that wraps around ({0, …, 4}: 2 ∣ 1)
                    raise ValueError(f"{why}, which a reading does not write yet")
                casts, real = [], []
                for a in args:
                    arith_casts(a, casts, "numerals" in self.modes)
                    real_casts(a, real, "numerals" in self.modes)
                types = {self.typed_ty(x) for x in casts}
                # Only into ℤ, ℝ and ℂ, where a conversion keeps every value and the arithmetic is exact (a rule
                # audit: in {0, …, n − 1} it would wrap around).
                if self.typed_casts and c != "Dvd.dvd" and len(types) == 1 and next(iter(types)) in IN_TYPES \
                        and getattr(self, "relation_type", None) is None and "casts" not in self.modes \
                        and (not getattr(self, "inline", 0) or len(casts) >= 2):
                    # Mode "typed", where Lean alone would compute in ℕ: "in ℝ, a ≤ b" once, not (X : ℝ) at each
                    # conversion or numeral; the Lean side gives both sides the type T, and Lean puts the conversions
                    # back. Inside "and", "or" or "if and only if" in one sentence, only where it saves two or more
                    # (blind comparison: "(in ℤ, −η ≤ u) and in ℤ, u ≤ η" reads worse than −(η : ℤ) ≤ u and …).
                    t = types.pop()
                    self.relation_type, self.relation_nodes = t, self.in_nodes(t, casts, real)
                    try:
                        a, b = self.term(args[0], scope), self.term(args[1], scope)
                    finally:
                        self.relation_type, self.relation_nodes = None, set()
                    return node("In" + RELATIONS[c], t, a, b)
                # Mode "few": both sides are one arithmetic expression (binrel%), not those of ∣.
                expr = self.arith_tree(args) if "few" in self.modes and c != "Dvd.dvd" else None
                self.pending_tree = expr
                a = self.term(args[0], scope)
                self.pending_tree = expr
                return node(RELATIONS[c], a, self.term(args[1], scope))
            if c in ("Filter.Frequently", "Filter.Eventually") and len(args) == 2 \
                    and is_const(args[1], "Filter.atTop") and core(args[0])[0] == "lam" \
                    and (c == "Filter.Eventually" or is_const(core(args[0])[2], "Nat")):
                # "for infinitely many n ∈ ℕ" only on ℕ, where ∃ᶠ n in atTop says exactly that: on ℤ, ℚ or ℝ it says
                # "for arbitrarily large x" (z < 0 holds for infinitely many z ∈ ℤ, but not for arbitrarily large z).
                lam = core(args[0])
                return node("Frequently" if c == "Filter.Frequently" else "Eventually", self.var(lam[1]),
                            self.ty(lam[2]), self.prop(lam[3], scope + [(lam[1], "var")]))
            if c == "Filter.Eventually" and len(args) == 2 and is_const(args[1], "MeasureTheory.ae") \
                    and core(args[0])[0] == "lam":
                # "for almost every x ∈ T under μ, P": the almost-everywhere filter of μ (its explicit argument, the
                # last one; the others are implicit and Lean infers them)
                measure = [a for a in core(args[1])[2] if not (is_node(a) and a[0] in ("named", "instance"))]
                if len(measure) == 1:
                    lam = core(args[0])
                    return node("AlmostEvery", self.var(lam[1]), self.ty(lam[2]), self.term(measure[0], scope),
                                self.prop(lam[3], scope + [(lam[1], "var")]))
            if c == "Asymptotics.IsLittleO" and len(args) == 3 and is_const(args[0], "Filter.atTop") \
                    and core(args[1])[0] == "lam" and core(args[2])[0] == "lam" \
                    and core(args[1])[1] == core(args[2])[1] and core(args[1])[2] == core(args[2])[2] \
                    and is_const(core(args[1])[2], "Nat", "Int", "Rat", "Real"):
                # "a = o(b) as x → ∞ in T", for x in ℕ, ℤ, ℚ or ℝ (as TendstoTop: there x → ∞ means what it says),
                # when both functions bind the same variable of the same type
                f, g = core(args[1]), core(args[2])
                inner = scope + [(f[1], "var")]
                return node("LittleOTop", self.var(f[1]), self.ty(f[2]), self.term(f[3], inner), self.term(g[3], inner))
            if c == "Filter.Tendsto" and len(args) == 3 and is_const(args[1], "Filter.atTop") \
                    and is_const(args[2], "Filter.atTop") and core(args[0])[0] == "lam" \
                    and is_const(core(args[0])[2], "Nat", "Int", "Rat", "Real"):
                # "b → ∞ as x → ∞ in T", for x in ℕ, ℤ, ℚ or ℝ, where x → ∞ means what it says (an LLM audit: on an
                # empty type, or one with a largest element, atTop is not "x grows")
                lam = core(args[0])
                inner = scope + [(lam[1], "var")]
                casts, real = [], []
                arith_casts(lam[3], casts, "numerals" in self.modes)
                real_casts(lam[3], real, "numerals" in self.modes)
                types = {self.typed_ty(x) for x in casts}
                if self.typed_casts and len(types) == 1 and next(iter(types)) in IN_TYPES \
                        and getattr(self, "relation_type", None) is None and "casts" not in self.modes:
                    # Mode "typed": "in ℝ, b → ∞ as x → ∞ in ℕ", not (b : ℝ) at each conversion, as InLe; Lean puts
                    # the conversions back.
                    t = types.pop()
                    self.relation_type, self.relation_nodes = t, self.in_nodes(t, casts, real)
                    try:
                        b = self.term(lam[3], inner)
                    finally:
                        self.relation_type, self.relation_nodes = None, set()
                    return node("InTendstoTop", t, self.var(lam[1]), self.ty(lam[2]), b)
                return node("TendstoTop", self.var(lam[1]), self.ty(lam[2]), self.term(lam[3], inner))
            if c == "Filter.Tendsto" and len(args) == 3 and is_const(args[1], "Filter.atTop") \
                    and is_const(args[2], "nhds") and core(args[0])[0] == "lam" \
                    and is_const(core(args[0])[2], "Nat", "Int", "Rat", "Real"):
                # "b → a as x → ∞ in T", for x in ℕ, ℤ, ℚ or ℝ as TendstoTop: the limit a of b in the topology of b's
                # type, nhds's explicit argument (the others are implicit, and Lean infers them from b)
                point = [a for a in core(args[2])[2] if not (is_node(a) and a[0] in ("named", "instance"))]
                if len(point) == 1:
                    lam = core(args[0])
                    return node("TendstoNhdsTop", self.var(lam[1]), self.ty(lam[2]),
                                self.term(lam[3], scope + [(lam[1], "var")]), self.term(point[0], scope))
            if c == "Nat.ModEq" and len(args) == 3:
                return node("ModEq", *(self.term(a, scope) for a in args))
            self.frame_missed(c, args, claim=True)
            if not args:
                return node("LblProp", self.lbl(c))
            if len(args) == 1:
                return node("IsLbl", self.term(args[0], scope), self.lbl(c))
            frame = FRAMES.get(label_constant(c)[0])
            if frame and frame != OF_FRAME and frame_arity(frame) == len(args):
                self.lbl(c)
                self.frames.add(c)
                vals = frame_val_slots(frame)
                return node(tag("s_", c), *(node("FieldVal", a) if j + 1 in vals else a
                                            for j, a in enumerate(self.arg_terms(args, scope))))
            return node("LblHolds", self.lbl(c), self.args(args, scope))
        raise NotInline(f"No inline construction for {n}")

    def is_type(self, n):
        """Whether a term is a type, as far as the export shows: a sort, ℕ, ℤ, ℝ, ℂ, a function type,
        a collection type, or a variable bound with a sort as its type."""
        n = core(n)
        if n[0] == "sort" or (n[0] == "forall" and not n[3]):
            return True
        if n[0] == "const":
            return (n[1] in TYPE_CONSTS and not n[2]) or n[1] in ("Set", "Finset", "List", "Option", "Prod", "Sum",
                                                                "Fin", "Subtype", "Set.Elem") or n[1] in TYPE_FORMERS
        if n[0] == "var" and not n[2]:
            t = self.types.get(n[1])
            return bool(t) and core(t)[0] == "sort"
        return False

    @staticmethod
    def is_var(n):
        n = core(n)
        return n[0] == "var" and not n[2]

    @staticmethod
    def special(m):
        return m[1] in ("Function.Injective", "Set.range")

    def args(self, xs, scope):
        """Arguments of an application. A constant type (ℂ, ↥S, …) is written by its symbol; a type
        variable is an ordinary variable."""
        items = [(True, self.sym_ty(a)) if self.is_type(a) and core(a)[0] != "var" else (False, self.arg_terms([a], scope)[0])
                 for a in xs]
        out = None
        for is_ty, t in reversed(items):
            if out is None:
                out = node("OneTyArg" if is_ty else "OneArg", t)
            else:
                out = node("MoreTyArgs" if is_ty else "MoreArgs", t, out)
        if out is None:
            raise ValueError("An application without arguments")
        return out

    def arg_terms(self, xs, scope):
        # A finite set passed where a set is expected keeps its coercion: Lean may not infer it there.
        return [node("FinsetSet", self.term(core(a)[2][0], scope)) if is_const(a, "Finset.toSet") and len(core(a)[2]) == 1
                else self.term(a, scope) for a in xs]

    # ---------- terms ----------
    def cases(self, n, scope):
        """A match on one value t whose alternatives no value matches twice (Export.lean, `disjoint`), as
        "(v₁ if t = p₁, …, and vₖ if t = pₖ)", or "(v, where t = p)" for one alternative; the variables of a
        pattern are new. A last alternative `| _ => v` that only it overlaps reads "and v in all other cases". None for
        another match, which is read as the matcher's application."""
        discrs, alts, _, overlaps = n[1:5]
        if len(discrs) != 1 or not 1 <= len(alts) <= MATCH_MAX:
            return None
        entry = self.entry_cases(discrs[0], alts, overlaps, scope)
        if entry is not None:
            return entry
        last = len(alts) - 1
        rest = None   # the value of a catch-all last alternative
        if overlaps:
            _, pvars, pats, value = alts[last]
            p = core(pats[0])
            if not (last and all(j == last for _, j in overlaps) and p[0] == "var" and not p[2]
                    and [v[1] for v in pvars] == [p[1]] and p[1] not in free_vars(value)):
                return None
            rest = value
        out = []
        try:
            for _, pvars, pats, value in alts[:last] if rest is not None else alts:
                names = []
                shown = free_vars(pattern(pats[0]))
                for _, x, ty, used in pvars:
                    if used and x not in shown and x in free_vars(value):
                        # A field the pattern hides (an implicit one, as n in mk {n} (v : Fin n)) that the value uses:
                        # the English would use a variable it never introduced.
                        return None
                    if used:
                        names.append(x)
                    elif not is_const(ty, "Unit") or x in free_vars(value):   # Lean's Unit argument of a case
                        return None
                inner = scope + [(x, "var") for x in names]
                out.append(node("CaseOf", self.term(pattern(pats[0]), inner), self.term(value, inner)))
            if rest is not None:
                return node(f"MatchElse{len(alts)}", self.term(discrs[0], scope), *out, self.term(rest, scope))
            return node(f"Match{len(alts)}", self.term(discrs[0], scope), *out)
        except NotInline:
            return None

    def entry_cases(self, discr, alts, overlaps, scope):
        """A match on xs[k]? with the cases `some b` and `none`, in either order: "(v if b is the entry of xs at
        position k, and w if xs has no entry at position k)". None for another match."""
        d = core(discr)
        if overlaps or len(alts) != 2 or not is_const(d, "GetElem?.getElem?") or len(d[2]) != 2:
            return None
        some = none = None
        for _, pvars, pats, value in alts:
            p = core(pattern(pats[0]))
            if (is_const(p, "Option.none") and all(is_node(a) and a[0] == "named" for a in p[2])
                    and all(not used and is_const(ty, "Unit") and x not in free_vars(value) for _, x, ty, used in pvars)):
                none = value   # Lean gives the case `none` an unused argument of type Unit
            elif (is_const(p, "Option.some") and len(p[2]) == 1 and core(p[2][0])[0] == "var" and not core(p[2][0])[2]
                    and [v[1] for v in pvars] == [core(p[2][0])[1]] and pvars[0][3]):
                some = (core(p[2][0])[1], value)
        if some is None or none is None:
            return None
        b, v = some
        try:
            return node("EntryCases", self.term(d[2][0], scope), self.term(d[2][1], scope), self.var(b),
                        self.term(v, scope + [(b, "var")]), self.term(none, scope))
        except NotInline:
            return None

    def arith_tree(self, sides):
        """A new arithmetic expression (mode "few"): Lean elaborates the operands of +, −, ·, /, negation and the base
        of a power together, and both sides of =, ≠, <, ≤, >, ≥ (binop%, binrel%), giving them one type, so that one
        numeral written with its type types them all. "typed" is True when a conversion written with its type (mode
        "typed") already does, or, with mode "fewer", when a variable is one of its operands: a variable there has
        the expression's type (Export shows a conversion as its own node), which the reading states where it
        introduces the variable (2 · x, x ∈ ℝ)."""
        def variable(n):
            n = core(n)
            if n[0] == "var":
                return True
            if n[0] == "const" and n[1] in ARITHMETIC:
                return any(variable(a) for a in n[2])
            return n[0] == "const" and n[1] == "HPow.hPow" and bool(n[2]) and variable(n[2][0])
        casts = []
        for s in sides:
            arith_casts(s, casts)
        written = self.typed_casts and any(id(c) not in getattr(self, "relation_nodes", ()) for c in casts)
        return {"typed": written or ("fewer" in self.modes and any(variable(s) for s in sides))}

    def term(self, n, scope):
        n = zeta(core(n))
        # The arithmetic expression this term is an operand of (mode "few"), handed down by its parent.
        expr, self.pending_tree = getattr(self, "pending_tree", None), None
        # A structure's entry reads its constructor (final, mode "typedlet"): only this call, not the values inside.
        making, self.making = getattr(self, "making", False), False
        if n[0] == "match":
            tree = self.cases(n, scope)
            return tree if tree is not None else self.term(n[3], scope)
        if n[0] == "using":
            t = self.term(n[2], scope)
            for i in n[1]:
                t = node("UsingInst", t, self.term(i, scope))
            return t
        if n[0] == "nat":
            if len(n) > 2 and isinstance(n[2], dict) and not exact_numeral(n[1], n[2]["type"], n[2].get("head", "")):
                raise ValueError(f"the numeral {n[1]} of a type that wraps around may be another number, which a "
                                 "reading does not write yet")
            if "numerals" in self.modes and id(n) in getattr(self, "relation_nodes", ()):
                # Inside "in T, a = b" (InEq…): the numeral takes the type T from the relation (one arith_casts found).
                return node("NumT", self.numeral(n[1]))
            if "numerals" in self.modes and len(n) > 2 and isinstance(n[2], dict):
                # Mode "numerals": a numeral of another type than ℕ is written with its type (the export records it);
                # with mode "few", only the first one of each arithmetic expression, which types the others.
                if "few" in self.modes and expr is not None:
                    if expr["typed"]:
                        return node("NumT", self.numeral(n[1]))
                    expr["typed"] = True
                return node("As", node("NumT", self.numeral(n[1])),
                            self.ty(show_implicits(hide_proofs(stow_uses(n[2]["type"])), implicit_level(self.modes))))
            return node("NumT", self.numeral(n[1]))
        if n[0] == "var":
            if not n[2]:
                return node("V", self.var(n[1]))
            return node("Call", self.var(n[1]), self.args(n[2], scope))
        if n[0] == "forall" and not n[3]:
            return node("TyT", self.ty(n))
        if n[0] == "lam":
            _, x, _, body, is_prop = n[:5]
            inner = scope + [(x, "var")]
            # A λ that the export made by η-expansion, and in mode "binders" every λ, states its variable's type.
            typed = (len(n) > 5 and n[5] is True) or "binders" in self.modes
            if is_prop:
                case = self.tuple_case(body, scope)
                if not typed and case is not None and case[1] is not None and core(case[0]) == ["var", x, []] \
                        and x not in free_vars(case[2]):
                    # fun (a, b) => P: a property of tuples by their components.
                    return node("LamPPat", *case[1], self.prop(case[2], scope + [(v, "var") for v in case[3]]))
                if typed or (x in free_vars(body) and only_coerced(x, body)):
                    # A variable that occurs only under coercions: Lean cannot infer its type from the body.
                    return node("LamPTy", self.var(x), self.sym_ty(n[2]), self.prop(body, inner))
                return node("LamP", self.var(x), self.prop(body, inner))
            if not typed and x not in free_vars(body):
                # fun _ => c: "the constant function c"; Lean infers the domain (mode "binders" states it).
                return node("ConstFun", self.term(body, inner))
            if typed or x not in free_vars(body) or only_coerced(x, body):
                return node("LamTy", self.var(x), self.sym_ty(n[2]), self.term(body, inner))
            pattern = self.pair_pattern(x, n[2], body, scope)
            if pattern is not None:
                (first, second), body, names = pattern
                return node("LamPair", first, second, self.term(body, scope + [(v, "var") for v in names]))
            return node("Lam", self.var(x), self.term(body, inner))
        if n[0] == "const":
            c, args = n[1], n[2]
            info = next((x for x in n[3:] if isinstance(x, dict) and "arith" in x), None)
            why = inexact(c, n, info["arith"], info.get("by"), info.get("ambiguous")) if info is not None else None
            if why and c == "Inv.inv" and zmod_inverse(n, info["arith"], self.types, self.primes):
                why = None   # x⁻¹ in ℤ/mℤ where it is x's inverse (ZMOD_INV)
            if why:
                # Arithmetic not known to be exact (an allow-list, `inexact`): the conventions say that a reading's
                # arithmetic is exact, so the statement has no reading yet.
                raise ValueError(f"{why}, which a reading does not write yet")
            for construction in TERMS.get(c, ()):
                tree = construction(self, n, scope)
                if tree is not None:
                    return tree
            tree = self.library(n, c, [a for a in args if not (is_node(a) and a[0] == "named")], scope)
            if tree is not None:
                return tree
            info = next((x for x in n[3:] if isinstance(x, dict) and "fields" in x), {})
            fields, params = info.get("fields"), info.get("params", 0)
            values = args[params:]
            if fields and len(fields) == len(values) and (params == 0 or making) \
                    and not any(is_node(a) and a[0] == "named" for a in values) and label_constant(c)[0] not in NOTATION:
                # A structure's constructor applied to its fields: "the *configuration* whose *state* is X and whose
                # *input pos* is Y", each value with its field's label (Export.lean gives the projections in the
                # constructor's order), the structure by its own label (Lean names a constructor S.k). Parameters that
                # Lean cannot infer from the fields are left out only in a structure's entry, whose type states them
                # ("the element of *gap reduction*(A, L) whose …"); elsewhere the constructor is positional.
                self.lbl(label_constant(c)[0].rsplit(".", 1)[0])
                for f in fields:
                    self.lbl(f)
                self.ctor_fields[c] = fields
                return node("MadeTerm", node(tag("sf_", c), *(node("FieldVal", a) for a in self.arg_terms(values, scope))))
            if c in ("HDiv.hDiv", "HSub.hSub") and len(args) == 2 and len(n) > 3 and n[3] == "Nat":
                # On ℕ a division rounds down and a subtraction stops at 0 (Export records the type's head).
                return node("NatDiv" if c == "HDiv.hDiv" else "NatSub", self.term(args[0], scope),
                            self.term(args[1], scope))
            if c in OPERATORS and len(args) == 2:
                # Mode "few": the operands of +, −, ·, / and a power's base are in this expression; an exponent is
                # an expression of its own.
                arith = "few" in self.modes and (c in ARITHMETIC or c == "HPow.hPow")
                if arith and expr is None:
                    expr = self.arith_tree([n])
                self.pending_tree = expr if arith else None
                # A finite set on the left of ∪, ∩ or ∖ keeps its coercion: Lean elaborates that side first.
                left = (node("FinsetSet", self.term(core(args[0])[2][0], scope))
                        if is_const(args[0], "Finset.toSet") and len(core(args[0])[2]) == 1 else self.term(args[0], scope))
                self.pending_tree = expr if arith and c != "HPow.hPow" else None
                return node(OPERATORS[c], left, self.term(args[1], scope))
            if c == "Neg.neg" and len(args) == 1:
                if "few" in self.modes:
                    self.pending_tree = expr if expr is not None else self.arith_tree([n])
                return node("Neg", self.term(args[0], scope))
            if c in ("Nat.cast", "Int.cast") and len(args) == 1:
                return self.cast(n, args, scope)
            if c == "Nat.succ" and len(args) == 1:
                # Nat.succ n is n + 1 (definitionally).
                return node("Add", self.term(args[0], scope), node("NumT", self.numeral(1)))
            if c == "dite" and len(args) == 3 and all(
                    core(a)[0] == "lam" and core(a)[1] not in free_vars(without_elem_proofs(core(a)[3], self.modes),
                                                                        hidden=False)
                    for a in args[1:]):
                # if h : P then a else b where h is used at most as the proof in ⟨X⟩ or as a hidden proof argument
                # (`c (h := by assumption)`, `hide_proofs`), both of which Lean finds by assumption, reads "(a if P, and
                # b otherwise)"; the rule's Lean side `if ir_h : P then …` has the hypothesis. As in a test
                # project's *cost*: `if hS : S.Nonempty then ∑ p ∈ I.clients, S.inf' hS (I.distance p) else 0`.
                args = [args[0], core(args[1])[3], core(args[2])[3]]
                c = "ite"
            if c == "ite" and len(args) == 3:
                b = self.term(args[2], scope)
                # When b is itself a case split, "otherwise" comes first: the reader knows the case before reading it.
                head = b[1:].split()[0] if b.startswith("(") else b
                rule = "IfElseCases" if head in CASE_SPLITS or head.startswith("Match") else "IfThenElse"
                return node(rule, self.prop(args[0], scope), self.term(args[1], scope), b)
            if c == "Decidable.decide" and len(args) == 1:
                # `decide p` is `if p then true else false` (both unfold to the same case split on the instance).
                return node("IfThenElse", self.prop(args[0], scope), self.term(["const", "Bool.true", []], scope),
                            self.term(["const", "Bool.false", []], scope))
            if c == "Complex.re" and len(args) == 1:
                return node("RePart", self.term(args[0], scope))
            if c in LIBRARY_NOTATION and len(args) == LIBRARY_NOTATION[c][1]:
                # ⌊x⌋, ⌈x⌉, n!, (n choose k), log_b(x), Im(z), the intervals, the preimage, a polynomial's value (v0.2).
                return node(LIBRARY_NOTATION[c][0], *(self.term(a, scope) for a in args))
            if c == "Insert.insert" and len(args) == 2:
                # {a, b, c}: insert a (insert b {c}), the elements in order.
                items, rest = [args[0]], args[1]
                while is_const(rest, "Insert.insert") and len(core(rest)[2]) == 2:
                    items.append(core(rest)[2][0])
                    rest = core(rest)[2][1]
                if is_const(rest, "Singleton.singleton") and len(core(rest)[2]) == 1:
                    items.append(core(rest)[2][0])
                    return node("SetLit", self.term(items[0], scope), self.args(items[1:], scope))
            if c in ("Bool.or", "Bool.and") and len(args) == 2:
                # Booleans: a ∨ b, a ∧ b (Lean's ||, &&), as the conventions write them.
                return node("BoolOr" if c == "Bool.or" else "BoolAnd", self.term(args[0], scope),
                            self.term(args[1], scope))
            if c == "Bool.not" and len(args) == 1:
                return node("BoolNot", self.term(args[0], scope))
            if c in ("Complex.ofReal", "Fin.val") and len(args) == 1:
                return self.cast(n, args, scope)
            if c in ("Set", "Finset", "List", "Option", "Prod", "Sum", "Fin", "Set.Elem") and self.is_type(n):
                return node("TyT", self.ty(n))
            if c in ("Finset.sum", "Finset.prod") and len(args) == 2 and core(args[1])[0] == "lam":
                _, x, dom, body = core(args[1])[:4]
                inner = self.term(body, scope + [(x, "var")])
                if is_const(args[0], "Finset.univ") and not core(args[0])[2]:
                    return node("FinSumAll" if c == "Finset.sum" else "FinProdAll", self.var(x), self.ty(dom), inner)
                if is_const(args[0], "Finset.Icc") and len(core(args[0])[2]) == 2:
                    # "over all k ∈ ℕ with 1 ≤ k ≤ 35": the Lean side gives the bounds the type of k, which Lean
                    # would otherwise take from the body (Finset.Icc 1 35 in ℝ, which is not finite).
                    lo, hi = core(args[0])[2]
                    return node("FinSumIcc" if c == "Finset.sum" else "FinProdIcc", self.var(x), self.ty(dom),
                                self.term(lo, scope), self.term(hi, scope), inner)
                return node("FinSum" if c == "Finset.sum" else "FinProd", self.var(x), self.term(args[0], scope), inner)
            if c == "MeasureTheory.lintegral" and len(args) == 2 and core(args[1])[0] == "lam" \
                    and not is_const(core(args[1])[2], "Prod"):
                # "∫⁻ x ∈ T, b ∂μ": the lower Lebesgue integral of a function given by its body. Not over pairs: ∫⁻ has
                # no pattern binder, and the function on pairs reads better as "((z₁, z₂) ↦ …)" (LamPair) than with
                # "the first component of z" (found in a test project's rounds).
                _, x, dom, body = core(args[1])[:4]
                return node("LowerIntegral", self.var(x), self.ty(dom), self.term(args[0], scope),
                            self.term(body, scope + [(x, "var")]))
            if c == "Fintype.card" and len(args) == 1:
                return node("FintypeCard", self.ty(args[0]))
            if c == "Singleton.singleton" and len(args) == 1:
                return node("SingletonT", self.term(args[0], scope))
            if c == "Bot.bot" and not args:
                return "BotT"
            if c == "Function.comp" and len(args) == 2:
                return node("Comp", self.term(args[0], scope), self.term(args[1], scope))
            if c == "Compl.compl" and len(args) == 1:
                return node("ComplT", self.term(args[0], scope))
            if c in TYPE_CONSTS and not args:
                return node("TyT", self.ty(n))
            if c == "Subtype" and len(args) == 1:
                return node("TyT", self.ty(n))
            if c == "DFunLike.coe" and len(args) == 1:
                # ⇑f, a function-like object used as a function: Lean inserts the coercion again.
                return self.term(args[0], scope)
            if c == "DFunLike.coe" and len(args) == 2:
                f = core(args[0])
                shown = [a for a in f[2] if is_node(a) and a[0] != "named"] if f[0] == "const" else []
                if f[0] == "const" and f[1] == "Polynomial.coeff" and len(shown) == 1:
                    # "the coefficient of degree k in P" (v0.2): Polynomial.coeff P k, a bundled map applied.
                    return node("PolyCoeff", self.term(shown[0], scope), self.term(args[1], scope))
                if f[0] == "const" and f[1] == "Polynomial.derivative" and not shown:
                    return node("PolyDeriv", self.term(args[1], scope))   # "the derivative of P" (v0.2)
                if f[0] == "var" and not f[2]:
                    return node("Call", self.var(f[1]), self.args(args[1:], scope))
                return node("Apply", self.term(args[0], scope), self.args(args[1:], scope))
            if c == "Finset.sup" and sup_where(n) is not None:
                # "the maximum of v over all q, q′ and x such that P, or 0 if there are none" (sup_where).
                xs, cond, body = sup_where(n)
                inner = scope + [(x, "var") for x in xs]
                v = self.term(body, inner)
                p = self.prop(cond, inner)
                vs = [self.var(x) for x in xs]
                return node("FinSupAllWhere" + ("" if len(xs) == 1 else str(len(xs))), *vs, p, v)
            if c in ("Finset.sup", "Finset.inf") and len(args) == 2:
                # "the supremum of g(x) over all x (∈ s)"; a partial application g is applied to a new variable (η).
                f = core(args[1])
                if f[0] == "lam":
                    x, body = f[1], f[3]
                elif f[0] in ("const", "var"):
                    x = self.unused_name(scope, f)
                    body = [f[0], f[1], list(f[2]) + [["var", x, []]]]
                else:
                    x = None
                if x is not None:
                    inner = self.term(body, scope + [(x, "var")])
                    rule = "FinSup" if c == "Finset.sup" else "FinInf"
                    if is_const(args[0], "Finset.univ") and not core(args[0])[2]:
                        return node(rule + "All", self.var(x), inner)
                    return node(rule, self.var(x), self.term(args[0], scope), inner)
            if c == "Finset.card" and len(args) == 1:
                a = core(args[0])
                if is_const(a, "Finset.filter") and len(a[2]) == 2 and core(a[2][0])[0] == "lam" \
                        and is_const(a[2][1], "Finset.univ") and not core(a[2][1])[2]:
                    # #{i ∈ univ : P}: "the number of i ∈ T such that P".
                    _, i, dom, body = core(a[2][0])[:4]
                    case = self.tuple_case(body, scope)
                    if case is not None and case[1] is not None and core(case[0]) == ["var", i, []] \
                            and i not in free_vars(case[2]):
                        # "the number of (a, b) ∈ T such that P" (v0.2): fun (a, b) => P.
                        return node("CardWherePat", *case[1], self.ty(dom),
                                    self.prop(case[2], scope + [(v, "var") for v in case[3]]))
                    return node("CardWhere", self.var(i), self.ty(dom), self.prop(body, scope + [(i, "var")]))
                if is_const(a, "Finset.filter") and len(a[2]) == 2 and core(a[2][0])[0] in ("const", "var") \
                        and is_const(a[2][1], "Finset.univ") and not core(a[2][1])[2]:
                    # #(filter p univ), p a partial application (T.Adj i): p applied to a new variable of univ's type
                    # (η, as for Finset.sup), "the number of j ∈ T such that T has an edge from i to j".
                    dom = next((x["elem"] for x in core(a[2][1])[3:] if isinstance(x, dict) and "elem" in x), None)
                    if dom is not None:
                        f = core(a[2][0])
                        i = self.unused_name(scope, f)
                        body = [f[0], f[1], list(f[2]) + [["var", i, []]]]
                        return node("CardWhere", self.var(i), self.ty(dom), self.prop(body, scope + [(i, "var")]))
            unary = {"Finset.card": "Card", "Norm.norm": "Norm", "abs": "Abs", "Inv.inv": "Inv", "Real.sqrt": "Sqrt"}
            if c in unary and len(args) == 1:
                return node(unary[c], self.term(args[0], scope))
            if c in ("Max.max", "Min.min") and len(args) == 2:
                return node(c[:3], self.term(args[0], scope), self.term(args[1], scope))
            if c == "Top.top" and not args:
                return "TopT"
            if c == "Set.image" and len(args) == 2:
                return node("Image", self.term(args[0], scope), self.term(args[1], scope))
            if c == "iSup" and len(args) == 1 and core(args[0])[0] == "lam":
                _, x, dom, body = core(args[0])[:4]
                b = core(body)
                if is_const(b, "iSup") and len(b[2]) == 1 and core(b[2][0])[0] == "lam":
                    _, h, hdom, inner = core(b[2][0])[:4]
                    m = core(hdom)
                    if is_const(m, "Membership.mem") and m[2][1] == ["var", x, []] and h not in free_vars(inner):
                        return node("SupIn", self.var(x), self.term(m[2][0], scope),
                                    self.term(inner, scope + [(x, "var")]))
                return node("Sup", self.var(x), self.ty(dom), self.term(body, scope + [(x, "var")]))
            if c == "Finset.toSet":
                return self.term(args[0], scope)
            if c == "Prod.mk" and len(args) == 2:
                # A pair whose second part is a pair is one tuple, (a, b, c) for (a, (b, c)), as in Lean and as the
                # tuple patterns (PPair) write it; not in a reading that takes components of components.
                parts, rest = [args[0]], args[1]
                while not self.nested_tuples and rest[0] == "const" and rest[1] == "Prod.mk" and len(rest[2]) == 2:
                    parts.append(rest[2][0])
                    rest = rest[2][1]
                parts = [self.term(p, scope) for p in parts + [rest]]
                if len(parts) == 2:
                    pair = node("Pair", *parts)
                else:
                    tail = node("OneArg", parts[-1])
                    for p in reversed(parts[2:-1]):
                        tail = node("MoreArgs", p, tail)
                    pair = node("Tuple", parts[0], parts[1], tail)
                # Mode "typed" writes a pair's type too, ((A, B) : T); with "bare" (tried first) only the conversions'.
                if self.typed_casts and "bare" not in self.modes and len(n) > 3 and isinstance(n[3], dict):
                    return node("As", pair, self.ty(show_implicits(hide_proofs(n[3]["type"]), implicit_level(self.modes))))
                return pair
            if c in ("Unit.unit", "PUnit.unit") and not args:
                return "UnitT"
            if c == "List.nil" and not args:
                return "ListNil"
            if c == "Set.univ" and not args:
                return "Univ"
            if c == "List.cons" and len(args) == 2:
                items, rest = [], n
                while is_const(rest, "List.cons") and len(core(rest)[2]) == 2:
                    items.append(core(rest)[2][0])
                    rest = core(rest)[2][1]
                if is_const(rest, "List.nil") and not core(rest)[2]:
                    return node("ListOf", self.args(items, scope))
            if c == "Fin.mk" and len(args) == 2 and "proofs" not in self.modes:
                # ⟨X⟩ ∈ {0, …, n − 1}: Lean proves X < n (mode "proofs" shows the proof: *fin mk*(X, h)).
                return node("Elem", self.term(args[0], scope))
            if c == "Subtype.mk" and len(args) == 2 and "proofs" not in self.modes:
                # ⟨X⟩: Lean proves the membership (mode "proofs" shows the proof: *mk*(X, h)).
                return node("Elem", self.term(args[0], scope))
            if c == "Subtype.val" and len(args) == 1:
                return self.cast(n, args, scope)
            if c in ("setOf", "Set.ofPred") and args[0][0] == "lam":
                _, x, dom, body = args[0][:4]
                inner = scope + [(x, "var")]
                case = self.tuple_case(body, scope)
                if case is not None and case[1] is not None and core(case[0]) == ["var", x, []] \
                        and x not in free_vars(case[2]):
                    # {(a, b, c) ∈ T : P}: the set of tuples by their components (Lean's {(a, b, c) : T | P}).
                    return node("SetOfPat", *case[1], self.ty(dom), self.prop(case[2], scope + [(v, "var")
                                                                                               for v in case[3]]))
                b = core(body)
                if b[0] == "and" and is_const(b[1], "Membership.mem") and core(b[1])[2][1] == ["var", x, []] \
                        and x not in free_vars(core(b[1])[2][0]):
                    return node("SetOfIn", self.var(x), self.term(core(b[1])[2][0], scope), self.prop(b[2], inner))
                if b[0] == "and" and core(b[1])[0] == "not" and is_const(core(b[1])[1], "Membership.mem") \
                        and core(core(b[1])[1])[2][1] == ["var", x, []]:
                    outside = core(core(b[1])[1])[2][0]
                    return node("SetOfOutside", self.var(x), self.ty(dom), self.term(outside, scope),
                                self.prop(b[2], inner))
                return node("SetOfTy", self.var(x), self.ty(dom), self.prop(body, inner))
            if c == "Finset.filter" and args[0][0] == "lam":
                _, i, _, body = args[0][:4]
                case = self.tuple_case(body, scope)
                if case is not None and case[1] is not None and core(case[0]) == ["var", i, []] \
                        and i not in free_vars(case[2]):
                    # {(a, b) ∈ X : P}: Finset.filter (fun (a, b) => P) X.
                    return node("FilterSetPat", *case[1], self.term(args[1], scope),
                                self.prop(case[2], scope + [(v, "var") for v in case[3]]))
                return node("FilterSet", self.var(i), self.term(args[1], scope), self.prop(body, scope + [(i, "var")]))
            if c == "Finset.filter" and len(args) == 2 and core(args[0])[0] in ("const", "var"):
                # {i ∈ s : p(i)} for a partial application p (η, as for Finset.sup).
                f = core(args[0])
                i = self.unused_name(scope, f)
                body = [f[0], f[1], list(f[2]) + [["var", i, []]]]
                return node("FilterSet", self.var(i), self.term(args[1], scope), self.prop(body, scope + [(i, "var")]))
            if c == "Finset.range" and len(args) == 1:
                upto = self.up_to(args[0], scope)   # {0, 1, …, 97} for Finset.range 98
                return node("FinsetRangeUpTo", upto) if upto else node("FinsetRange", self.term(args[0], scope))
            if label_constant(c)[0] == "OfNat.ofNat" and label_pattern(c) == ["α"] and len(args) >= 2 \
                    and core(args[1])[0] == "nat":
                # A numeral the export could not read as one, because it is applied, as in (1 : Matrix κ κ A) i k:
                # the numeral with its type (the implicit argument the export shows), applied to the rest.
                k = node("As", node("NumT", self.numeral(core(args[1])[1])), self.ty(args[0]))
                return node("Apply", k, self.args(args[2:], scope)) if len(args) > 2 else k
            self.frame_missed(c, args, claim=False)
            if not args:
                return node("LblT", self.lbl(c))
            if len(args) == 1 and FRAMES.get(label_constant(c)[0]) == OF_FRAME:
                self.of_frames.add(c)
                return node("LblOf", self.lbl(c), self.arg_terms(args, scope)[0])
            return node("LblApp", self.lbl(c), self.args(args, scope))
        raise NotInline(f"No term construction for {n}")


PARAMETER = re.compile(r"[A-Za-z][A-Za-z0-9_']*")


def hide_proofs(n, keep=frozenset()):
    """Proof arguments, marked ["proof", parameter, tree] by the exporter. A label application leaves
    its proof arguments to Lean: they are not shown. A proof that is a hypothesis in scope stands for
    `c (h := by assumption)`, written "c#h"; another proof, when the exporter found that the tactic
    proves it, for `c (h := by TACTIC)`, written "c#h!" (see `label_constant`); the rest are shown. Proofs do not change a statement's meaning (proof irrelevance), and the
    kernel checks the result. A label with no other explicit argument shows its proofs as before."""
    if not isinstance(n, list):
        return n
    if is_node(n) and n[0] == "const" and any(is_node(a) and a[0] == "proof" for a in n[2]):
        hidden, args = [], []
        for a in n[2]:
            if is_node(a) and a[0] == "proof":
                param, proof, provable = a[1], a[2], len(a) > 3 and a[3]
                simple = proof[0] == "var" and not proof[2]
                if n[1] not in SPECIAL and n[1] not in keep and PARAMETER.fullmatch(param) and (simple or provable):
                    hidden.append((param if simple else param + "!",
                                   (proof[1],) if simple else tuple(sorted(free_vars(strip_proofs(proof))))))
                    continue
                a = proof
            args.append(hide_proofs(a, keep))
        if not args:   # keep the label applied, so that its Lean form stays in one application
            return ["const", n[1], [hide_proofs(a[2] if is_node(a) and a[0] == "proof" else a, keep) for a in n[2]],
                    *n[3:]]
        # The fourth element (a tuple, which no traversal enters) lists the variables the proofs use,
        # so that the term is placed after them; also those the export recorded (see `stow_uses`).
        # The export's objects (a constructor's fields, an operation's instance) stay.
        uses = tuple(v for extra in n[3:] if isinstance(extra, tuple) for v in extra)
        return ["const", "#".join([n[1], *(p for p, _ in hidden)]), args,
                tuple(h for _, hs in hidden for h in hs) + uses, *(x for x in n[3:] if isinstance(x, dict))]
    if is_node(n) and n[0] == "proof":
        return hide_proofs(n[2], keep)
    return [hide_proofs(c, keep) if isinstance(c, list) else c for c in n]


def label_keys(n, out=None):
    """The label keys of the applications of constants in a tree, by constant."""
    out = {} if out is None else out
    if is_node(n) and n[0] == "const":
        out.setdefault(label_constant(n[1])[0], set()).add(n[1])
    if isinstance(n, list):
        for c in n:
            if isinstance(c, list):
                label_keys(c, out)
    return out


class Everything:
    """A set that contains every constant: mode "proofs" hides no proof argument."""
    def __contains__(self, _):
        return True


def hide_proofs_uniformly(n, show_all=False):
    """Hide proof arguments (`hide_proofs`), except for a constant whose occurrences would hide different ones: its
    keys c#h and c#h#h' would give one label two lexicon entries, and the English two parses. Such a constant shows
    its proof arguments everywhere."""
    if show_all:
        return hide_proofs(n, Everything())
    out = hide_proofs(n)
    clash = frozenset(c for c, keys in label_keys(out).items() if len(keys) > 1 and any("#" in k for k in keys))
    return hide_proofs(n, clash) if clash else out


def strip_proofs(n):
    """A tree without the ["proof", parameter, tree] marks of the exporter."""
    if is_node(n) and n[0] == "proof":
        return strip_proofs(n[2])
    return [strip_proofs(c) if isinstance(c, list) else c for c in n] if isinstance(n, list) else n


def label_constant(key):
    """(constant, hidden proof parameters) of a label key "c" or "c#h1#h2"; a parameter "h!" is proved by a tactic.
    A key may end with "%p1,_,p3", the names of the implicit parameters it shows (see `show_implicits`)."""
    c, *hidden = key.split("%")[0].split("#")
    return c, hidden


def label_pattern(key):
    """For each shown argument of a label key, in order, the name of the implicit parameter it is passed to, or "_"
    for an explicit one; [] when the key shows no implicit argument."""
    return key.split("%")[1].split(",") if "%" in key else []


def paper_names(exports, paper=None):
    """Names bound anywhere in a paper's readings, after renaming. A new name avoids them, so one
    letter does not mean two things on one page."""
    out = set()
    for e in exports:
        out |= visible_names(e) | free_vars(e)
    renaming = {**RENAMING, **PAPER_RENAMING.get(paper, {})}
    return out | {new for old, new in renaming.items() if old in out} | set(PREFERRED.get(paper, {}).values())


CASTS = {"Nat.cast", "Int.cast", "Complex.ofReal", "Fin.val", "Subtype.val"}
TYPED = CASTS | {"Prod.mk"}   # Export records the type of these applications (an extension's casts: see `notation`)
CORE_TYPED = frozenset(TYPED)  # the constants Export.lean records the type of by itself; an extension's: ir.typed


def stow_cast_types(n):
    """Export records the target type of each coercion as a fourth element. Keep it in a dict, which the
    traversals (children_of, free_vars, …) do not enter, so that it changes nothing unless a reading writes
    typed casts."""
    if isinstance(n, list):
        out = [stow_cast_types(c) for c in n]
        if out and out[0] == "const" and len(out) >= 4 and out[1] in TYPED and isinstance(out[3], list):
            head = next((y["head"] for y in n[4:] if isinstance(y, dict) and "head" in y), "")
            out[3] = {"type": n[3], "head": head}
        elif out and out[0] == "const" and len(out) >= 4 and out[1] == "Norm.norm" and isinstance(out[3], list) \
                and out[3][:1] == ["insts"]:
            out[3] = {"insts": n[3][1:]}
        return out
    return n


def name_used_instances(n):
    """An instance binder whose name the statement uses, as in `[Γ : GroupOverGp p] {k : KummerChart Γ}`, is read
    as an ordinary binder ("Let Γ be an element of …"). Lean makes any local of a class type a local instance,
    and the kernel's comparison ignores binder kinds, so the statement stays the same."""
    if not isinstance(n, list):
        return n
    out = [name_used_instances(c) for c in n]
    # Only shown uses count: an instance that a term uses in arguments the reading leaves to Lean (`stow_uses`) stays
    # an instance.
    if is_node(out) and out[0] == "forall" and out[2] == "inst" and out[4] and out[1] in free_vars(out[6], hidden=False):
        out[2] = "default"
    return out


# The constants that the selector reads with a construction of its own (above), not as labels. An implicit argument
# that the export shows (["named", parameter, tree]) is dropped from them: the construction reads the explicit
# arguments, and its Lean side lets Lean infer the rest, as before. (Int.cast is a conversion like Nat.cast since v0.2;
# before, it was a label.)
NOTATION = (set(OPERATORS) | set(RELATIONS) | set(COMPREHENSIONS) | SYMBOLIC | TYPE_CONSTS | CASTS
            | set(LIBRARY_NOTATION) | {"Insert.insert"} | {
    "Bool.false", "Bool.true", "Bot.bot", "Compl.compl", "Complex.re", "DFunLike.coe", "Filter.atTop", "Filter.Eventually",
    "Filter.Frequently", "Finset.card", "Finset.prod", "Finset.range", "Finset.sum", "Finset.toSet", "Finset.sup", "Finset.inf",
    "Filter.Tendsto", "Nat.succ", "dite", "Function.update", "Nat.iterate", "Prod.fst", "Prod.snd", "List.range",
    "List.map", "Option.getD", "Option.map",
    "Fintype.card", "Function.comp", "Function.Embedding", "Function.Injective", "HSMul.hSMul", "HMod.hMod",
    "Inter.inter", "Inv.inv", "List.cons", "List.IsPrefix", "List.length", "List.nil", "Set.univ",
    "Nat.ModEq", "Neg.neg", "Norm.norm", "Option.none", "Option.some", "Prod.mk",
    "PUnit.unit", "SDiff.sdiff", "Set.Elem", "Set.image", "Set.Infinite", "Set.range", "Singleton.singleton",
    "Subtype.mk", "Fin.mk", "Top.top", "Union.union", "Unit.unit", "abs", "DecidableEq", "Real.sqrt", "Max.max", "Min.min",
    "IRStatement.Glossary.IsElement", "Decidable.decide", "Eq", "Ne", "Not", "Equiv", "Fact", "Fin", "Finset", "Infinite", "iSup",
    "ite", "List", "Multiset", "Option", "Prod", "Set", "Subtype", "Sum", "Exists", "And",
    "Or", "Iff"})


def project_module(module):
    """Whether a module is the project's own (`[lean] own_modules`). A label shows the implicit arguments of the
    project's constants; those of other libraries (Mathlib, …), whose implicit arguments are usually clear from the
    context, only in mode "implicit"."""
    return module.split(".")[0] in OWN_MODULES


def use_eta(n, on):
    """Export adds {"eta": λ} to a partial application that leaves an implicit argument to the arguments it does not
    give. In mode "implicit" the reading shows that η-expansion, whose variables state their types; otherwise the
    application as it is."""
    if not isinstance(n, list):
        return n
    if is_node(n) and n[0] == "const" and n and isinstance(n[-1], dict) and "eta" in n[-1]:
        return use_eta(n[-1]["eta"], on) if on else use_eta(n[:-1], on)
    return [use_eta(c, on) for c in n]


# The fallback modes, in the order fallbacks.py and glossary.py try them: the first that Lean accepts is kept.
# "few" (v0.2) writes the type of only the first numeral of each arithmetic expression, and "fewer" none when a
# variable is an operand of the expression; each mode with them comes right before the same mode with fewer of them,
# which writes more types (mode "numerals" alone writes them all).
# "bare", tried before "typed", writes the conversions' types but not the pairs'; "intcast", tried after the typed
# numerals, writes a conversion of an integer as (↑X : T): before them, the tool wrote the conversions where a
# numeral's type, written once, was enough, which read worse in blind comparisons.
NUMERALS = ("numerals", "few", "fewer")
MODES = [("typed", "bare"), ("typed",), ("casts",), ("unshared",), ("typed", "unshared"),
         ("implicit",), ("implicit", "typed"),
         ("typed", "binders"),
         *[("typed",) + NUMERALS[:k] for k in (3, 2, 1)], ("typed", "intcast"),
         *[("implicit", "typed", "binders") + NUMERALS[:k] for k in (3, 2, 1)],
         *[("implicit", "typed", "unshared", "binders") + NUMERALS[:k] for k in (3, 2, 1)],
         ("noclassical",), ("typed", "noclassical"),
         ("implicit", "typed", "noclassical"), ("universes",), ("typed", "universes"),
         ("implicit", "typed", "binders", "universes"), ("proofs",), ("typed", "proofs"),
         ("implicit", "typed", "proofs"), ("typed", "casts"), ("typed", "casts", "unshared"),
         ("typed", "casts", "binders")]


def implicit_level(modes):
    """Which implicit arguments a reading shows: those of the project's own constants, or in fallback mode "implicit"
    also those of other libraries' constants."""
    return "all" if "implicit" in modes else "own"


def show_implicits(n, level="own"):
    """A label of the project's own constants (level "own"; in fallback mode "implicit", level "all": every label)
    shows, besides its explicit arguments, each implicit argument that Lean cannot recover from them (Export.lean,
    `shownImplicits`), in the order of the constant's parameters: *grid level forms*(D, 0) for
    `New.Data.gridLevelForms (D := D) 0`. The label key records the parameters' names, "c%D,_", and the Lean side
    passes those arguments by name (`ir_named%` in Vocabulary.lean). A construction of its own (NOTATION) drops them.
    They are shown even where Lean could find them from the rest of the statement: the English must say on its own
    which object it means ("an element of *ambient*(S)", not "an *ambient*")."""
    all_implicits = level == "all"
    if not isinstance(n, list):
        return n
    # #(filter p univ) with a predicate p not given by its body (T.Adj i) reads "the number of j ∈ T such that p(j)"
    # (CardWhere, by η): univ keeps its element type for that, as {"elem": T}.
    elem = None
    if is_node(n) and n[0] == "const" and n[1] == "Finset.filter" and len(n[2]) >= 2 and is_node(n[2][-1]) \
            and n[2][-1][0] == "const" and n[2][-1][1] == "Finset.univ":
        elem = next((a[2] for a in n[2][-1][2] if is_node(a) and a[0] == "named" and a[1] == "α"), None)
    out = [show_implicits(c, level) if isinstance(c, list) else c for c in n]
    if elem is not None and is_node(out[2][-1]) and out[2][-1][0] == "const" and out[2][-1][1] == "Finset.univ" \
            and not out[2][-1][2]:
        out[2][-1] = [*out[2][-1], {"elem": show_implicits(elem, level)}]
    # A sum or product over Finset.univ reads "over all elements x of T", which states the type: univ shows no
    # implicit argument there (elsewhere it shows its type in mode "implicit").
    if is_node(out) and out[0] == "const" and out[1] in ("Finset.sum", "Finset.prod") and out[2] \
            and is_node(out[2][0]) and out[2][0][0] == "const" and label_constant(out[2][0][1])[0] == "Finset.univ":
        out[2] = [["const", "Finset.univ", [], *out[2][0][3:]], *out[2][1:]]
    # An instance argument that instance resolution does not find (export: ["instance", tree]) becomes a local
    # instance around the application: ["using", [trees], application], read "X (using Y)".
    insts = []
    if is_node(out) and out[0] in ("const", "unfolded"):
        # A construction of its own states its instances otherwise (a matrix norm opens its scope); another library's
        # constant shows its instances only in mode "implicit", as its implicit arguments.
        insts = [a[1] for a in out[2] if is_node(a) and a[0] == "instance"
                 and label_constant(out[1])[0] not in NOTATION and (all_implicits or project_module(a[2]))]
        out[2] = [a for a in out[2] if not (is_node(a) and a[0] == "instance")]
    if insts:
        return ["using", insts, show_implicits(out, level)]
    if is_node(out) and out[0] in ("const", "unfolded") and any(is_node(a) and a[0] == "named" for a in out[2]):
        shown = [a for a in out[2] if not (is_node(a) and a[0] == "named")]
        module = next((a[3] for a in out[2] if is_node(a) and a[0] == "named" and len(a) > 3), "")
        # A coercion with nothing to coerce (Int.cast as a function) is a label, with its target type.
        if label_constant(out[1])[0] in NOTATION and (shown or out[1] not in CASTS):
            out[2] = shown
        elif level == "own" and not project_module(module):
            out[2] = shown
        else:
            pattern = [a[1] if is_node(a) and a[0] == "named" else "_" for a in out[2]]
            if not all(p == "_" or re.fullmatch(NAME, p) for p in pattern):
                raise NotInline(f"An implicit argument of {out[1]} has no name a reading can pass it by")
            while pattern[-1] == "_":
                pattern.pop()
            out[1] = out[1] + "%" + ",".join(pattern)
            out[2] = [a[2] if is_node(a) and a[0] == "named" else a for a in out[2]]
    return out


def stow_uses(n):
    """Export ends an application with ["uses", names] when it uses local variables (instances included) only in
    arguments that a reading does not show. Keep them in a tuple, which `free_vars` counts and no traversal enters,
    so that a named term ("Let K = …") comes after everything it uses."""
    if not isinstance(n, list):
        return n
    out = [stow_uses(c) for c in n]
    if is_node(out) and out[0] == "const" and len(out) > 3 and isinstance(out[-1], list) and out[-1][:1] == ["uses"]:
        out[-1] = tuple(out[-1][1])
    return out


def needs(value):
    """What a named term needs in scope before "Let K = …": every variable it uses, shown or not."""
    return free_vars(value)


def select(exported, avoid=frozenset(), defines=None, paper=None, typed_casts=False, share_terms=True,
           modes=frozenset()):
    if isinstance(exported, list) and exported[:1] == ["export-error"]:
        raise ValueError(f"Lean could not export it: {exported[1]}")
    implicit = "implicit" in modes
    exported = show_implicits(hide_proofs_uniformly(name_used_instances(stow_cast_types(stow_uses(use_eta(exported,
                                                                                                      implicit)))),
                                                    "proofs" in modes),
                              implicit_level(modes))
    if paper is not None:
        use_page(paper)
    prefer = PREFERRED.get(paper, {})
    names = visible_names(exported) | free_vars(exported)
    # Renaming x → y also renames the fresh copies x_1, x_2, … that Lean made of x, to y_1, y_2, ….
    pairs = [(o, n) for old, new in {**RENAMING, **PAPER_RENAMING.get(paper, {})}.items() for o, n in [(old, new)] +
             [(m, new + m[len(old):]) for m in sorted(names) if re.fullmatch(re.escape(old) + r"_[0-9]+", m)]]
    for old, new in pairs:
        if old in names:
            if new in names or new in RESERVED:
                continue   # the display name is taken in this statement: keep the Lean name
            exported = rename(exported, old, new)
            names = (names - {old}) | {new}
    # Name repeated terms one at a time, keeping a name only if the reading can still be selected.
    # A reading in Tables/Fallbacks.tsv with mode "unshared" names none: Lean could not elaborate its "Let K = …"
    # (a name placed before an instance it needs, or two terms that differ only in implicit arguments).
    named = []
    while share_terms:
        root, lifted = name_terms(exported, named, avoid, prefer)
        for a in candidates(root, lifted):
            try:
                attempt(exported, named + [a], avoid, defines, prefer, typed_casts, modes)
            except Exception:
                continue
            named.append(a)
            break
        else:
            return attempt(exported, named, avoid, defines, prefer, typed_casts, modes)
    return attempt(exported, [], avoid, defines, prefer, typed_casts, modes)


def attempt(exported, named, avoid, defines=None, prefer={}, typed_casts=False, modes=frozenset()):
    """Select a tree with the named terms. An extension may ask for another attempt with hints (Selector.retry)."""
    hints = {}
    while True:
        tree, s = attempt_once(exported, named, avoid, defines, prefer, typed_casts, modes, hints)
        hints = s.retry()
        if hints is None:
            return tree, s


def short_name(term, taken, avoid, prefer={}):
    preferred = prefer.get(label_constant(term[1])[0])
    if preferred and preferred not in taken:
        return preferred
    first = label_words(term[1]).split()[0][:1].upper()
    options = [c for c in [first, *"KMNQRUVWYZ"] if c and c not in taken and c not in RESERVED]
    return next((c for c in options if c not in avoid), options[0])


def name_terms(exported, named, avoid, prefer={}):
    """Replace each term in `named` (in order) by a new variable. Each term is written with the
    variables of the terms named before it; a later, smaller term is also replaced inside them."""
    taken = binder_names(exported) | free_vars(exported)
    root, lifted = exported, []
    for a in named:
        name = short_name(a, taken, avoid, prefer)
        taken.add(name)
        var = ["var", name, []]
        root = substitute(root, a, var)
        for d in lifted:
            d["value"] = substitute(d["value"], a, var)
            d["free"] = needs(d["value"])
        lifted.append({"name": name, "kind": "term", "value": a, "free": needs(a)})
    return root, lifted


def one_universe(n):
    """Whether all the types the statement mentions are in one universe (its sorts other than Prop are all Type, or all
    Type u for one u): then "a type" names no universe, and the conventions say that unnamed types share one. A
    statement with two different universes names each, "a type in universe 0" or "a type in universe u" (LLM audits'
    counterexamples: ∃ (α : Type 1), ∀ (β : Type), Nonempty (β ↪ α); ∃ (α : Type (u+1)), ∀ (β : Type u),
    Nonempty (β ↪ α); and, against reading two parameters alike, ∀ β : Type u, ∃ γ : Type u, IsEmpty (γ ↪ β) read
    as if γ and β could be in independent universes)."""
    found = set()

    def walk(m):
        if isinstance(m, list):
            if m and m[0] == "sort":
                if len(m) > 1 and m[1] != "Prop":
                    found.add((m[1], m[2] if len(m) > 2 else None))
                return
            for x in m:
                walk(x)
        elif isinstance(m, dict):
            for x in m.values():
                walk(x)
    walk(n)
    return len(found) <= 1


def attempt_once(exported, named, avoid, defines, prefer={}, typed_casts=False, modes=frozenset(), hints={}):
    """Select a tree, introducing each named term by "Let K = …" as soon as its variables are in scope. Tuples and
    products are written flat; when the tree then writes "the first component of (the second component of x)" for an x
    of type A × (B × C) (nested_projection; not when a tuple pattern took the components), they are written nested."""
    def run(nested):
        s = new_selector()
        s.defines = defines
        s.typed_casts = typed_casts
        s.modes = frozenset(modes)
        s.hints = hints
        root, s.definitions = name_terms(exported, named, avoid, prefer)
        s.types = binder_types(root)
        s.primes = prime_assumptions(root)
        s.nested_tuples = nested
        s.one_universe = one_universe(root)
        s.prepare()
        may_nest = nested_projection(root, s.types)
        root, s.fresh = s.name_subterms(root)
        tree = node("Reading", s.outline(root, []))
        if s.definitions:
            raise ValueError(f"Definitions never introduced: {[d['name'] for d in s.definitions]}")
        return tree[1:-1], s, may_nest

    tree, s, may_nest = run(False)
    if may_nest and ("(PairFst (PairSnd " in tree or "(PairSnd (PairSnd " in tree):
        try:
            tree, s, _ = run(True)
        except ValueError:
            pass
    return tree, s


def load_extensions():
    """Run X.py of each grammar extension X that has one; it registers its constructions (see the docstring)."""
    for folder, name in GRAMMARS[1:]:
        path = folder / f"{name}.py"
        if path.is_file():
            spec = importlib.util.spec_from_file_location(f"ir_extension_{name}", path)
            spec.loader.exec_module(importlib.util.module_from_spec(spec))


load_extensions()
