#!/bin/zsh
# One round on one project (METHOD.md, step 2.1–2.3a): build, check, extract, measure. Several pages at once (as
# many as the machine holds, or -j N).
#
#   round.sh [-j N] PROJECT ROUND [PAGE...]
#
# PROJECT: the project's folder (with ir.toml); ROUND: this round's folder (round-N); PAGE...: the sample pages
# (default: every page of Tables/Pages.tsv). Set PREV=round-(N-1) to pair the changed items with the previous round.
# -j N: write N pages at once, each in its own copy of the project (Scripts/parallel.sh, Scripts/page-job.sh), then
# merge them into the project (Scripts/merge.py) and delete the copies; the readings are the same as one at a time.
# Each job needs about 6 GB of memory (Lean is capped at IR_LEAN_MEMORY_MB), and every copy needs disk space until the
# merge: parallel.sh stops before it starts if they do not fit. Without -j, N is what this machine holds
# (Scripts/jobs.py: the fewest of the pages, the processors and the jobs the memory holds; 1 if the copies would not
# fit on the disk); -j 1 writes one page at a time.
# Writes ROUND/NAME/ (english.md, labels.md, key.json, metrics.json), ROUND/NAME-pairs/ (with PREV), ROUND/logs/,
# and ROUND/run.txt, where NAME is the project folder's name.
HERE=${0:A:h}
TOOL=${HERE:h}/Scripts
JOBS=auto
if [[ $1 == -j ]]; then JOBS=$2; shift 2; fi
PROJECT=${1:A}; ROUND=${2:A}; shift 2
# PREV, like PROJECT and ROUND, relative to where round.sh was started (it changes folder before using it).
[[ -n ${PREV:-} ]] && PREV=${PREV:A}
NAME=${PROJECT:t}; [[ $NAME == IRStatement ]] && NAME=${PROJECT:h:t}
LOG=$ROUND/logs; mkdir -p $LOG
step() { echo "$(date +%H:%M) $*" | tee -a $ROUND/run.txt; }
count() { grep -E "$2" $1 | awk -F'[: /]+' '{c+=$2; t+=$3} END {print c "/" t}'; }
cd $PROJECT
pages=(${@:-$(tail -n +2 Tables/Pages.tsv | cut -f1)})
if [[ $JOBS == auto ]]; then
  read -r JOBS why <<< "$(python3 $TOOL/jobs.py $PROJECT ${#pages} $ROUND)"; JOBS=${JOBS:-1}
  step "$NAME jobs: $JOBS ($why)"
fi
if (( JOBS > 1 )); then
  # One job per page, in copies of the project: its readings (with the search for fallback modes) and its glossary.
  WORK=$ROUND/jobs
  for p in $pages; do printf 'j-%s\t%s\tbash $TOOL/Scripts/page-job.sh %s\n' $p $PROJECT $p; done > $ROUND/jobs.tsv
  bash $TOOL/parallel.sh $ROUND/jobs.tsv $JOBS $WORK > $LOG/$NAME-jobs.txt 2>&1
  ran=$?; well=$(grep -c $'\texit 0\t' $WORK/summary.txt 2>/dev/null)
  step "$NAME pages written in $JOBS jobs (exit $ran): ${well:-0}/${#pages} jobs ended well"
  if (( ${well:-0} < ${#pages} )); then   # a job that crashed: merge nothing, keep the copies to look at
    step "$NAME stopped: not every job ended well; see $LOG/$NAME-jobs.txt and the jobs' logs in $WORK"
    exit 1
  fi
  if python3 $TOOL/merge.py $WORK $PROJECT > $LOG/$NAME-merge.txt 2>&1; then
    rm -rf $WORK; step "$NAME merged into the project; copies deleted"
  else
    step "$NAME stopped: the merge failed; see $LOG/$NAME-merge.txt (the copies stay in $WORK)"
    exit 1
  fi
else
  python3 $TOOL/reader.py --write --pages $pages > $LOG/$NAME-write.txt 2>&1
  step "$NAME readings written (exit $?): $(count $LOG/$NAME-write.txt 'readings checked')"
  # A page that lost a reading: look for a fallback mode, then write it again.
  failing=($(grep -E "^\w+: [0-9]+/[0-9]+ readings checked" $LOG/$NAME-write.txt | awk -F'[: /]+' '$2 != $3 {print $1}'))
  for p in $failing; do python3 $TOOL/fallbacks.py $p >> $LOG/$NAME-fallbacks.txt 2>&1; done
  if (( ${#failing} )); then
    python3 $TOOL/reader.py --write --pages $failing > $LOG/$NAME-rewrite.txt 2>&1
    step "$NAME fallbacks for ${failing[*]}; rewritten (exit $?)"
  fi
fi
python3 $TOOL/reader.py --all > $LOG/$NAME-all.txt 2>&1
checked=$?
step "$NAME checked (exit $checked): $(count $LOG/$NAME-all.txt 'readings checked') readings"
if (( checked )); then   # the pages after this step need checked readings: stop, and say why
  step "$NAME stopped: the check failed ($(grep -E 'Error' $LOG/$NAME-all.txt | tail -1)); see $LOG/$NAME-all.txt"
  exit 1
fi
# From here a failed step does not stop the round, so that it shows what it can; the round then ends with an error.
failed=()
if (( JOBS > 1 )); then python3 $TOOL/glossary.py > $LOG/$NAME-glossary.txt 2>&1   # written in the jobs: check
elif (( $# )); then   # the pages named, then every page checked, which writes the glossary's log, as after the jobs
  python3 $TOOL/glossary.py --write --pages $pages > $LOG/$NAME-glossary-write.txt 2>&1
  code=$?; (( code )) && failed+=("glossary of the pages named")
  python3 $TOOL/glossary.py > $LOG/$NAME-glossary.txt 2>&1
else python3 $TOOL/glossary.py --write > $LOG/$NAME-glossary.txt 2>&1; fi
code=$?; (( code )) && failed+=(glossary)
step "$NAME glossary (exit $code): $(grep -E 'labels of' $LOG/$NAME-glossary.txt | awk '{split($2,a,"/"); c+=a[1]; t+=a[2]} END {print c "/" t}') definitions"
bad=$(cat $LOG/$NAME-all.txt $LOG/$NAME-glossary.txt | grep -oE "[0-9]+/[0-9]+ random trees" | awk -F'[/ ]' '$1 != $2' | wc -l)
(( ${bad// /} )) && failed+=("random trees")
step "$NAME pages with random trees not recovered: ${bad// /}"
python3 $TOOL/web.py > $LOG/$NAME-web.txt 2>&1
code=$?; (( code )) && failed+=(web); step "$NAME web (exit $code)"
python3 $HERE/extract.py $ROUND/$NAME $pages > $LOG/$NAME-extract.txt 2>&1
code=$?; (( code )) && failed+=(extract); step "$NAME extracted: $(tail -1 $LOG/$NAME-extract.txt)"
cd $HERE
python3 metrics.py $ROUND/$NAME > $ROUND/$NAME-metrics.md
code=$?; (( code )) && failed+=(metrics); step "$NAME metrics: $ROUND/$NAME-metrics.md"
if [[ -n $PREV ]]; then
  python3 pairs.py make ${PREV:A}/$NAME $ROUND/$NAME $ROUND/$NAME-pairs $PROJECT > $LOG/$NAME-pairs.txt 2>&1
  code=$?; (( code )) && failed+=(pairs)
  step "$NAME pairs: $(cat $LOG/$NAME-pairs.txt)"
fi
if (( ${#failed} )); then
  step "$NAME round done, with failures: ${(j:, :)failed}"
  exit 1
fi
step "$NAME round done"
