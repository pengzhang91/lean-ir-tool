#!/usr/bin/env bash
# Run several ir-tool jobs at once, each in its own copy of its project folder, so that no two runs write the same
# tables, caches or pages (Fallbacks.tsv, GlossaryFallbacks.tsv, RUN-LOG.md, RULE-CARDS.md, the cache).
#
#     parallel.sh JOBS.tsv N [WORK]
#
# JOBS.tsv: one job per line, tab-separated: name, project folder (the one with ir.toml), command. The command runs
# in the copy; $TOOL is the ir-tool folder. Lines starting with # are skipped. Example:
#   two-pages	projects/my-project	python3 $TOOL/Scripts/reader.py --write --pages Basic Main
#   all	projects/other-project	python3 $TOOL/Scripts/reader.py --write && python3 $TOOL/Scripts/glossary.py --write
# N: how many jobs at once (each needs up to IR_LEAN_MEMORY_MB of memory for Lean, about 6 GB with Python and GF).
# WORK: where the copies go (default: ./parallel-runs). Each job leaves WORK/NAME/ (the project copy, with its new
# Readings/) and WORK/NAME.log; WORK/summary.txt has one line per job. Nothing is copied back: Scripts/merge.py merges
# page jobs into the project (Rounds/round.sh -j N does it, and deletes the copies). The copies leave out the project's
# Lean builds, Rounds/ and Web/; before the first job starts, the space they need (the copy's size times the number of
# jobs, since every copy stays until it is merged) is compared with the free space under WORK, and the run stops if it
# does not fit.
set -euo pipefail
JOBS=${1:?usage: parallel.sh JOBS.tsv N [WORK]}; N=${2:?usage: parallel.sh JOBS.tsv N [WORK]}
mkdir -p "${3:-parallel-runs}"
WORK=$(cd "${3:-parallel-runs}" && pwd)
TOOL=$(cd "$(dirname "$0")/.." && pwd)
export TOOL WORK
grep -v '^#' "$JOBS" | grep -v '^[[:space:]]*$' > "$WORK/jobs.tsv"
: > "$WORK/summary.txt"

# Room for every copy (they stay until merged): the largest project root of the jobs, times the number of jobs, and 20%.
need=0
while IFS=$'\t' read -r _ project _; do
  size=$(python3 "$TOOL/Scripts/jobs.py" --size "$project")
  (( size > need )) && need=$size
done < "$WORK/jobs.tsv"
jobs=$(wc -l < "$WORK/jobs.tsv")
need=$(( need * jobs * 12 / 10 ))
free=$(df -Pk "$WORK" | awk 'NR == 2 {print $4}')
if (( need > free )); then
  echo "parallel.sh: the $jobs job copies need about $(( need / 1048576 )) GB, and $WORK has $(( free / 1048576 )) GB free; stopped." >&2
  exit 2
fi

one() {   # line number in WORK/jobs.tsv
  local name project cmd
  IFS=$'\t' read -r name project cmd < <(sed -n "${1}p" "$WORK/jobs.tsv")
  # Physical paths: with a linked folder (~/ir-tool → the volume), the copy's relative path must not climb out of
  # the copy back into the original.
  project=$(cd "$project" && pwd -P)
  # The copy is of the project's root (ir.toml's `root`, such as the folder above IRStatement/), where the tool keeps
  # local/ir-build and local/ir-cache, so that no two jobs share them.
  local root rel copy="$WORK/$name"
  root=$(python3 -c 'import sys, tomllib, pathlib; p = pathlib.Path(sys.argv[1]); print((p / tomllib.loads((p / "ir.toml").read_text()).get("root", ".")).resolve())' "$project")
  rel=$(python3 -c 'import os, sys; print(os.path.relpath(sys.argv[1], sys.argv[2]))' "$project" "$root")
  case $rel in ..*|/*) echo "$name: the project is not inside its root ($rel)"; return 1;; esac
  rm -rf "$copy"
  # Without Lean builds; a Lean project inside the project folder (lean/) is shared through a link.
  local at=""; [[ $rel != . ]] && at="/$rel"   # the project inside its root, for rsync's anchored patterns
  rsync -a --exclude '.lake' --exclude "$at/lean/" --exclude '/lean/' --exclude "$at/Rounds/" --exclude "$at/Web/" "$root/" "$copy/"
  [[ -d $project/lean && ! -e $copy/$rel/lean ]] && ln -s "$project/lean" "$copy/$rel/lean"
  # [lean] project: a path relative to the original folder that the copy cannot follow becomes absolute. Its links
  # are not followed (v0.2): a Lean project reached through a link (../shared → elsewhere) is linked to as the original
  # names it, so that the pages' links stay inside the project's folders and not where the link happens to point.
  python3 - "$project" "$copy/$rel/ir.toml" <<'PY'
import os, re, sys, tomllib
from pathlib import Path
origin, toml = Path(sys.argv[1]), Path(sys.argv[2])
lean = tomllib.loads(toml.read_text())["lean"]["project"]
if (toml.parent / lean).exists():
    sys.exit()   # found from the copy too (a linked Lean project): keep the path, so pages link as in the original
absolute = os.path.normpath(origin / lean)
toml.write_text(re.sub(r'(?m)^(project\s*=\s*)"[^"]*"', lambda m: f'{m[1]}"{absolute}"', toml.read_text(), count=1))
PY
  local start status=0 summary
  start=$(date +%s)
  (cd "$copy/$rel" && bash -c "$cmd") > "$WORK/$name.log" 2>&1 || status=$?
  summary=$(grep -hE "readings checked|checked definition|random trees recovered" "$WORK/$name.log" | tail -3 | tr '\n' ' ')
  printf '%s\texit %s\t%s min\t%s\n' "$name" "$status" "$(( ($(date +%s) - start) / 60 ))" "$summary" | tee -a "$WORK/summary.txt"
}
export -f one
seq 1 "$(wc -l < "$WORK/jobs.tsv")" | xargs -P "$N" -I{} bash -c 'one "$1"' _ {}
echo "All jobs done: $WORK/summary.txt"
