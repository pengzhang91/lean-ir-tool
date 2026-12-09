"""Try proposed frames and the project's grammar for ambiguity before a round is built (no Lean, no LLM).

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/probe.py [DIR...]

The rows of each DIR (labels-rows.tsv, frames-rows.tsv; see apply.py) are used as if applied. One grammar is compiled
with the core, the project's grammar extensions, and every label that has a frame (the project's and the proposed):
- each frame, and its negation, is linearized with variables in its slots and parsed back: it must be the only parse.
  A frame whose sentence another rule also writes ("{1} is a {label} for {2}" beside a rule "a *label* for C", or
  "the {label} of {1} is at most {2}" beside "the *label* of X") has two parses, and every reading that uses it would
  fail its check;
- random trees of the whole grammar (fixed seed) must each come back as the only parse of their own English, so a rule
  of the project's extension that writes what a frame or another rule writes shows too.
Prints each problem; exit status 1 if there is one. The readings' own checks stay the proof; this finds the clash before
the round's run instead of after it.
"""
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "Scripts"))
sys.path.insert(0, str(HERE))
from apply import HEADERS, TABLES, read  # noqa: E402
import selector  # noqa: E402
from selector import FRAMES, LABEL_WORDS, OF_FRAME, frame_arity, frame_negation, tag  # noqa: E402
import reader  # noqa: E402

VARS = ["x", "y", "z", "w", "u", "v", "t", "s", "r"]


def proposed(dirs):
    """The proposed rows applied in memory: (frames {constant: frame}, the constants they concern)."""
    new = {}
    for d in dirs:
        for stem in ("labels", "frames"):
            f = Path(d) / f"{stem}-rows.tsv"
            if not f.exists():
                continue
            for r in read(f, HEADERS[TABLES[stem][0]])[1]:
                value = r["words"] if stem == "labels" else r["frame"]
                target = LABEL_WORDS if stem == "labels" else FRAMES
                if value == "-":
                    target.pop(r["constant"], None)
                elif stem == "labels" and r.get("page"):
                    continue   # a page's own words: the probe uses the words for every page
                else:
                    target[r["constant"]] = value
                    if stem == "frames":
                        new[r["constant"]] = value
    return new


def main():
    new = proposed(sys.argv[1:])
    framed = {c: f for c, f in FRAMES.items() if f != OF_FRAME}
    problems = []
    for c, f in framed.items():
        try:
            frame_arity(f)
        except ValueError as e:
            problems.append(f"{c}: {e}")
    framed = {c: f for c, f in framed.items() if not any(p.startswith(c + ":") for p in problems)}
    consts = sorted(framed)
    if not consts:
        print("no frames to probe")
        return
    sel = SimpleNamespace(frames=set(consts), pred_frames=set(), ctor_fields={}, numerals=set(), consts=set(consts),
                          negated={c for c in consts if frame_negation(framed[c])},
                          vars={v: tag("v_", v) for v in VARS})
    names = reader.labels(consts)
    with tempfile.TemporaryDirectory(prefix="ir-probe-") as temp:
        work = Path(temp)
        g = reader.compile_grammar(work, "Probe", [sel], names)
        trees = []
        for c in consts:
            args = " ".join(f"(V {tag('v_', v)})" for v in VARS[:frame_arity(framed[c])])
            trees.append((c, f"Reading (Claim ({tag('s_', c)} {args}))"))
            if c in sel.negated:
                trees.append((c, f"Reading (Claim ({'sn_' + tag('s_', c)[2:]} {args}))"))
        texts = g.batch([f"l -lang=ProbeEng {t}" for _, t in trees], "Probe")
        parses = g.batch([f"p -lang=ProbeEng -cat=Doc {json.dumps(x[0], ensure_ascii=False)}" for x in texts], "Probe")
        for (c, t), x, p in zip(trees, texts, parses):
            if p != [t]:
                which = "proposed" if c in new else "the project's"
                problems.append(f"{c} ({which} frame {framed[c]!r}): “{reader.display(x[0])}” has {len(p)} parses"
                                + (f", also {[q for q in p if q != t][:2]}" if len(p) > 1 else ""))
        count, failures = reader.roundtrip(g, work, "Probe", sizes=(("Prop", 3, 300), ("Doc", 4, 300)))
        for tree, p in failures[:10]:
            problems.append(f"random tree {tree[:300]} parsed as {[q[:300] for q in p][:2]}")
    for p in problems:
        print(p)
    print(f"{len(consts)} frames ({len(new)} proposed), {len(trees)} frame sentences, "
          f"{count - len(failures)}/{count} random trees recovered; {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
