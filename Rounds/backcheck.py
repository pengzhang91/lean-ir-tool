"""Check LLM back-translations of English readings with the kernel.

Run from the project's folder (the one with ir.toml):
    python3 path/to/ir-tool/Rounds/backcheck.py DIR
reads DIR/key.json (extract.py) and DIR/back.json ({id: Lean proposition}), checks each proposition with
#check_statement against the declaration (a statement) or against the definition statement (a definition), and
writes DIR/backcheck.json ({id: {"result": recovered | mismatch | lean-error | skipped | missing, "error": …}}) and a summary.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Scripts"))
import reader                                       # noqa: E402
import glossary                                     # noqa: E402
from runner import build_reader, inventory          # noqa: E402


def classify(errors):
    if not errors:
        return "recovered"
    text = " ".join(errors)
    return "mismatch" if "statement mismatch" in text else "lean-error"


def main():
    folder = Path(sys.argv[1])
    key = json.loads((folder / "key.json").read_text())
    back = json.loads((folder / "back.json").read_text())
    # The English names no universe ("a type"): a universe the translation introduces (Type*, Sort*) becomes a
    # placeholder that the checker fills from the declaration, as it does for the reading itself (Type _).
    back = {i: re.sub(r"\b(Type|Sort)\*", r"\1 _", p) for i, p in back.items()}
    # So does a bare Type in a binder, (V : Type): "a type" leaves the universe to the declaration (round 2 on).
    back = {i: re.sub(r"(:\s*)Type(\s*[)\]])", r"\1Type _\2", p) for i, p in back.items()}
    build_reader()
    # An item without an id in back.json is missing; an empty proposition is a definition the prompt skips.
    results = {i: {"result": "skipped" if i in back else "missing", "error": ""}
               for i in key if not back.get(i, "").strip()}
    pages = sorted({v["page"] for v in key.values()})
    with tempfile.TemporaryDirectory(prefix="ir-back-") as temp:
        work = Path(temp)
        for page in pages:
            ids = [i for i, v in key.items() if v["page"] == page and i not in results]
            stmts = [i for i in ids if key[i]["kind"] == "statement"]
            defs = [i for i in ids if key[i]["kind"] == "definition" and key[i].get("target")]
            if stmts:
                found = reader.kernel(work, f"Back{page}.lean", [(key[i]["const"], back[i]) for i in stmts])
                for i, errors in zip(stmts, found):
                    results[i] = {"result": classify(errors), "error": "\n".join(errors)[:600]}
            if defs:
                modules = sorted({e.module for e in inventory(page)})
                targets = {key[i]["const"]: key[i]["target"] for i in defs}
                found = glossary.check_bodies(work, f"BackG{page}", [(key[i]["const"], back[i]) for i in defs],
                                              modules, targets=targets)
                for i, errors in zip(defs, found):
                    results[i] = {"result": classify(errors), "error": "\n".join(errors)[:600]}
            print(page, {r: sum(1 for i in ids if results.get(i, {}).get("result") == r)
                         for r in ("recovered", "mismatch", "lean-error")}, flush=True)
    (folder / "backcheck.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    counts = {}
    for i, r in results.items():
        counts.setdefault(key[i]["kind"], {}).setdefault(r["result"], 0)
        counts[key[i]["kind"]][r["result"]] += 1
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
