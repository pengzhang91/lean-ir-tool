# A superquadratic separation of sensitivity and block sensitivity, in IR

The theorems and lemmas of the Lean proof of result 132 of [openai/math](https://github.com/openai/math)
([its Lean page](https://github.com/openai/math/blob/main/lean/docs/132.md)), `lean/OAI/Combinatorics/Sensitivity` at
commit 3344da5: 268 theorems on 49 pages, one page per file of the proof, in IR. The Lean kernel checks each reading.
The project's words were chosen in rounds (the tool's `Rounds/README.md`). To build it again, put a Lean project
with Mathlib d13f23b and openai/math's `lean/OAI` at commit 3344da5 in `examples/lean/`, build it, and run the
commands of the tool's README from this folder; `python3 adapter.py --check` should find the 49 pages and 268
declarations of `Tables/`.

**Tool version.** The readings were made with ir-tool v0.2. The version of this example in the v0.1 release, kept
under the tag v0.1, was made with v0.1 and 14 grammar rules that were not yet in a release: for filters, maxima with a
condition, Boolean definitions by cases, lists of conditions, and comparisons and limits "in ℝ". They are part of
v0.2.

**Signatures.** The core rules of ir-tool v0.2, the 14 above among them, are all reviewed by the author. Not signed
yet: the project's words (87 labels and 12 frames).
