#!/usr/bin/env bash
# One parallel.sh job on one page (run in the job's copy of the project folder; merge.py combines the copies; $TOOL is
# the ir-tool folder, which parallel.sh sets):
#     page-job.sh PAGE               its readings (with a search for fallback modes if one is lost), then its glossary
#     page-job.sh PAGE readings      its readings only (job name PREFIX-PAGE-r)
#     page-job.sh PAGE glossary I/N  shard I of N of its glossary's fallback search (job name PREFIX-PAGE-gI)
set -uo pipefail
P=${1:?usage: page-job.sh PAGE [readings | glossary I/N]}
S=$TOOL/Scripts
if [[ ${2:-} != glossary ]]; then
  python3 "$S/reader.py" --write --pages "$P" 2>&1 | tee write.txt
  if grep -E "^$P: [0-9]+/[0-9]+ readings checked" write.txt | awk -F'[: /]+' '$2 != $3 {bad = 1} END {exit !bad}'; then
    python3 "$S/fallbacks.py" --retry "$P"
    python3 "$S/reader.py" --write --pages "$P"
  fi
fi
case ${2:-} in
  readings) ;;
  glossary) python3 "$S/glossary.py" --write --pages "$P" --shard "${3:?glossary needs I/N}" ;;
  *) python3 "$S/glossary.py" --write --pages "$P" ;;
esac
