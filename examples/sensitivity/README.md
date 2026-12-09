# A superquadratic separation of sensitivity and block sensitivity, in IR

The theorems and lemmas of the Lean proof of result 132 of [openai/math](https://github.com/openai/math)
([its Lean page](https://github.com/openai/math/blob/main/lean/docs/132.md)), `lean/OAI/Combinatorics/Sensitivity` at
commit 3344da5: 268 theorems on 49 pages, one page per file of the proof, in IR. The Lean kernel checks each reading.
The project's words were chosen in rounds (the tool's `Rounds/README.md`).

**Tool version.** The readings were made with ir-tool v0.1 and tool changes that are not yet in a release, made in
rounds 4–6 of this project's rounds test: 14 new grammar rules, for filters, maxima with a condition, Boolean
definitions by cases, lists of conditions, and comparisons and limits "in ℝ".

**Signatures.** The core rules of ir-tool v0.1 are all reviewed by the author. What is particular to this project is
not signed yet: the 14 new rules (approved by an LLM audit) and the project's words (87 labels and 12 frames).
