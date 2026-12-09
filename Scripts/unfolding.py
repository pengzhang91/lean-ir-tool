"""Per-page decisions to show a definition by its body (unfold) or by its label (keep).

Tables/Unfolding.tsv has one row per (page, constant): `decision` is `unfold` or `keep`, and
`reason` says why. Unfolding needs no review: the kernel checks the unfolded reading against the
declaration. Tables/Unfold.tsv lists the definitions unfolded on every page.
"""
import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import table  # noqa: E402


def rows():
    out = table("Unfolding.tsv", csv.QUOTE_NONE)
    seen = set()
    for r in out:
        if r["decision"] not in ("unfold", "keep") or (r["page"], r["constant"]) in seen:
            raise ValueError(f"Unfolding.tsv: bad or repeated row for {r['page']} {r['constant']}")
        seen.add((r["page"], r["constant"]))
    return out


def unfolded(key):
    """The constants the readings of page `key` show by their bodies."""
    return [r["constant"] for r in rows() if r["page"] == key and r["decision"] == "unfold"]
