# IR Tool: checked English readings of Lean theorems

IR (Intermediate Representation) Tool reads a Lean statement and writes it in short controlled English, called the IR statement. 
The Lean kernel checks every IR statement: the tool parses the
English back, turns it into a Lean proposition, and the kernel compares that proposition with the original Lean theorem.

![IR Tool demo showing a Lean theorem translated into English, parsed back into Lean, and checked by the Lean kernel](figures/ir-tool-demo.gif)

![Lean statement and IR statement, linked by the Lean kernel](figures/layers.svg)

This project was developed by [Guanyang Wang](https://guanyangwang.github.io/) and [Peng Zhang](https://sites.google.com/site/pengzhang27182/).

## A first example

The folder `examples/first/` holds two theorems. Their quantifiers come in different orders. Both theorems are true, but they say different things.

```lean
def Outputs (g : Nat → Nat) (n : Nat) : Prop := ∃ k, g k = n

theorem one_for_all : ∃ g : Nat → Nat, ∀ n, Outputs g n     -- one function outputs every number
theorem one_for_each : ∀ n, ∃ g : Nat → Nat, Outputs g n    -- each number is output by some function
```

The tool writes the definition and the two theorems in IR:

> **Definition of *outputs*.** Let g be a sequence of natural numbers. Let n ∈ ℕ. By definition, g *outputs* n if
> and only if the following holds. There is k ∈ ℕ such that g(k) = n.
>
> **one_for_all.** There is a sequence g of natural numbers with the following property. Let n ∈ ℕ. Then g
> *outputs* n.
>
> **one_for_each.** Let n ∈ ℕ. Then there is a sequence g of natural numbers such that g *outputs* n.

The word *outputs* is in italics. It names the Lean constant `Outputs`. The kernel checks all three texts: each
theorem's IR statement against the theorem's type, and the definition's IR against Lean's definition.

The example also edits the first IR statement so that it swaps the two quantifiers. The kernel rejects the edited
text as `one_for_all`. It accepts the same text as `one_for_each`, because that is what the text says.

Run `examples/first/run.sh` to see all of this. It takes about three minutes, once the tools of [Install](#install) are there.

## More examples

- [Sensitivity by OpenAI](https://pengzhang91.github.io/lean-ir-tool/examples/sensitivity/Web/index.html)
- [Feige's 1/e conjecture](https://pengzhang91.github.io/lean-ir-tool/examples/feige/Web/index.html)
- [GenLimitLib](https://pengzhang91.github.io/generation-in-the-limit-lib/IRStatement/)
- [miniF2F](https://pengzhang91.github.io/lean-ir-examples/minif2f/Web/index.html)
- [PutnamBench](https://pengzhang91.github.io/lean-ir-examples/putnambench/Web/index.html), read with a development version after v0.2
- [OpenAI's TCS challenges](https://pengzhang91.github.io/lean-ir-examples/openai-math-tcs/Web/index.html)

## Where IR is useful

- **Checking a formalization against the paper.** A person compares the IR statement with the paper's statement: two
  English texts, no Lean code. If they say the same thing, so does the Lean theorem. Examples:
  [GenLimitLib](https://pengzhang91.github.io/generation-in-the-limit-lib/IRStatement/) and
  [Feige's conjecture](https://pengzhang91.github.io/lean-ir-tool/examples/feige/Web/index.html).
- **Reading formal mathematics in English.** New results, many found with AI, now often come first as Lean: the 2026
  [Lean proof of the Riemann Hypothesis](https://github.com/leanprover-community/riemann-hypothesis), or OpenAI's [openai/math](https://github.com/openai/math) collection. IR lets a
  reader see in English what was proved: the theorems, the definitions and the lemmas. The IR tool currently only reads statements, not proofs.
  Example: [an openai/math result on sensitivity](https://pengzhang91.github.io/lean-ir-tool/examples/sensitivity/Web/index.html).

## How it works

![Steps 1–3 generate the IR statement from the Lean statement; steps 4–6 parse the saved IR statement, write it back as Lean and ask the kernel to compare it with the Lean statement.](figures/pipeline.svg)

1. **Export.** `#ir_export` (`Lean/IRTool/Export.lean`) prints the theorem's elaborated type as JSON.
2. **Select.** `Scripts/selector.py` chooses a tree of the grammar (`Grammar/`) by the shape of that type.
3. **Write English.** [GF (Grammatical Framework)](https://www.grammaticalframework.org/) writes the tree's English side. The text is saved.
4. **Parse.** The check starts again from the saved text. The text must have exactly one parse.
5. **Write Lean.** GF writes the parse's Lean side, a proposition P′.
6. **Kernel.** `#check_statement` (`Lean/IRTool/Check.lean`) asks the kernel whether P′ is definitionally equal to
   the theorem's type.[^casts]

## What is checked, and what is trusted

- **Lean checks** that the English, parsed by the tool's grammar, gives back the theorem's full type.
- **The trusted base** is the tokenizer, GF, `Lean/IRTool/Check.lean` (150 lines) and the Lean kernel.
- **A person reviews the pieces once:** the grammar's rules, the conventions page, and a project's words for its
  constants. Each piece must mean in English what it means in Lean, which Lean cannot check. Every reading is built
  from these pieces, so no reading needs its own review. For example, in [the openai/math sensitivity example](https://pengzhang91.github.io/lean-ir-tool/examples/sensitivity/Web/index.html) above, the IR of its 268
  theorems runs to about 22,000 words; the project's own words, which a person reviews, come to 256.

## Run it

### Install

- **Linux or macOS**, with bash.
- **Python 3.11 or newer.** The scripts use only the standard library.
- **elan**, Lean's toolchain manager, and a built Lean project (`lake build`). The tool reads the compiled files and
  does not change the project. It compiles its own Lean files with the project's Lean, into the project's
  `local/ir-build/`. Its Lean files import only Lean, so a project needs no Mathlib.
- **GF 3.12** ([Grammatical Framework](https://www.grammaticalframework.org/)): `gf` on the path, or its path in
  `GF_BIN`. Where there is no binary for your system, build it from
  [gf-core](https://github.com/GrammaticalFramework/gf-core) with GHC 9.6 and cabal.
- **pandoc**, for the web pages. A project that quotes its papers needs pandoc 3.1.4 or newer.

Optional:

- **zsh**, for `Rounds/round.sh`, which writes many pages at once and runs rounds.
- **git**, when `ir.toml` pins the Lean project to a commit. The tool then checks that the project is at that commit
  and unchanged.
- **Claude Code**, for rounds: the skill `ir-round` in `.claude/skills/` ([Rounds/README.md](Rounds/README.md)).

### Your own project

Start from a copy of `examples/first/`: `ir.toml` says where the Lean project is, and `Tables/` which declarations each page
reads. Then, from the project folder:

```sh
python3 path/to/ir-tool/Scripts/reader.py --write --all   # write and check the readings of every page
python3 path/to/ir-tool/Scripts/glossary.py --write       # the definitions of the labels they use
python3 path/to/ir-tool/Scripts/web.py                    # the web pages, Lean and IR side by side
```

Open `Web/index.html`. `web.py` owns the project's `Web/` folder: it removes any HTML file there that it does not
build, so keep pages of your own elsewhere. If `IR_PROJECT` is set, the scripts use the project it names instead of the
current folder. [METHOD.md](METHOD.md) part 1 says more: the project folder, the cache, and writing many pages at once.

What is particular to your project (its words, notation, arithmetic and conventions) lives in its folder, not in the
tool: the project's layer ([METHOD.md 1.5](METHOD.md#15-the-projects-own-layer); [Rounds/LAYER.md](Rounds/LAYER.md)
says how to choose). Rounds improve this layer with LLM reviewers and proposers, and you decide and sign
([Rounds/README.md](Rounds/README.md)).

You may change your copy of the tool; keep it in git. First try the project's layer. For what it cannot do,
[METHOD.md 6](METHOD.md#6-changing-the-tool) says where a change is risky, and what to run and sign after it.

## Related work

- Aarne Ranta. *Grammatical Framework: Programming with Multilingual Grammars.* CSLI Publications, 2011. The reference
  for GF.
- Aarne Ranta. Symbolic informalization: fluent, productive, multilingual. [arXiv:2606.16893](https://arxiv.org/abs/2606.16893),
  2026. Informath renders Agda, Lean and Rocq in several languages, through Dedukti and GF. IR Tool also uses GF. Its
  aim is a check for every reading: the Lean kernel confirms that each IR statement says the same as its Lean
  statement.
- [Mean](https://github.com/edemaine/mean), by Erik Demaine, 2026, shares IR Tool's aim: to let a person check a
  formalization without reading Lean. It checks its English the same way: parsed back into Lean and confirmed by
  the kernel. Mean is a controlled language inside Lean, for writing mathematics as well as reading it. IR Tool reads
  a built Lean project from outside, through a GF grammar; the grammar also lets it check that each English text has
  only one parse.
- [Naproche](https://naproche.github.io/) uses a controlled language for writing mathematics: people write statements
  and proofs in ForTheL, and Naproche checks the proof obligations.

[Apache License 2.0](LICENSE)

[^casts]: Sometimes the English places a type conversion elsewhere than Lean does: "n + 1" in ℝ is (n : ℝ) + 1,
    where Lean may have ((n + 1 : ℕ) : ℝ). Then the check also accepts a proof that the two are equivalent by
    `push_cast` or `norm_cast`, tactics that only move conversions; the kernel checks that proof too.
