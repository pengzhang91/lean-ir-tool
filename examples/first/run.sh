#!/usr/bin/env bash
# The tool's example from scratch: build the Lean file, write the IR statements and check each with Lean, read the
# definition of the label they use, build the web pages, and run the two controls. About two minutes after Lean is
# installed. Needs elan, GF 3.12 and Python 3.11 or newer (../../README.md, "Install").
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tool=$(cd "$here/../.." && pwd)
cd "$here"
(cd lean && lake build)
python3 "$tool/Scripts/reader.py" --write --all   # the IR statements of every page, each checked by the Lean kernel,
                                                  # and the first page's controls (Tables/Controls.tsv)
python3 "$tool/Scripts/glossary.py" --write       # the definition of each label they use, checked the same way
python3 "$tool/Scripts/web.py"                    # Web/index.html: Lean and IR side by side
