# The tool's example

Two theorems of `lean/Example/Outputs.lean` whose quantifiers come in different orders:

```lean
def Outputs (g : Nat → Nat) (n : Nat) : Prop := ∃ k, g k = n

theorem one_for_all : ∃ g : Nat → Nat, ∀ n, Outputs g n     -- one function outputs every number
theorem one_for_each : ∀ n, ∃ g : Nat → Nat, Outputs g n    -- each number is output by some function
```

Both are true, and they are different statements: the function in `one_for_each` may depend on n. A formalization
of "there is a generator that works for every input" that says the second is wrong in a way that no proof reveals.
The example uses Lean alone, without Mathlib, so it builds in seconds.

## Run it

```sh
examples/first/run.sh
```

It builds the Lean file, writes each theorem's IR statement and checks it with the Lean kernel, reads the definition
of the label the statements use, runs two controls, and builds the web pages (open `examples/first/Web/index.html`); about three minutes. The
first run also downloads Lean v4.34.1 (`lean/lean-toolchain`) through elan.

## What you should see

The IR statements (`Readings/Outputs.md`), each checked by the kernel against the theorem's whole type:

> **one_for_all.** There is a sequence g of natural numbers with the following property. Let n ∈ ℕ. Then g
> *outputs* n.
>
> **one_for_each.** Let n ∈ ℕ. Then there is a sequence g of natural numbers such that g *outputs* n.

The definition of the label *outputs* (`Readings/Glossary/Outputs.md`), checked the same way:

> Let g be a sequence of natural numbers. Let n ∈ ℕ. By definition, g *outputs* n if and only if the following
> holds. There is k ∈ ℕ such that g(k) = n.

And the two controls (`Tables/Controls.tsv`), which edit the saved English of `one_for_all` to swap its quantifiers:

```
Control quantifiers swapped: kernel: statement mismatch
Control quantifiers swapped, against one_for_each: accepted by the kernel
Outputs: 2/2 readings checked; 1/1 negative controls rejected by the kernel; 1/1 variants accepted by the kernel; …
```

The swapped English still parses, but it is no longer `one_for_all`: the kernel rejects it. Checked against
`one_for_each`, the same English is accepted, because that is what it says.

## The project's files

- `lean/`: the Lean project (`lakefile.toml`, `lean-toolchain`, `Example/Outputs.lean`). Lean alone has no ℕ, which
  the Lean side of the IR statements writes, so the file defines it as Mathlib does.
- `ir.toml`: where the Lean project is, which modules are the project's own, the first page and the titles.
- `Tables/Pages.tsv` and `Tables/Inventory.tsv`: the page and the declarations it reads.
- `Tables/Labels.tsv` and `Tables/Frames.tsv`: the label words of `Outputs` and its frame "{1} {label} {2}", so that it
  reads "g *outputs* n". They are the project's layer, which a person reviews and signs (column `reviewed by`, with
  the row's digest from `RULE-CARDS.md`); here they are unsigned.
- `Tables/Controls.tsv`: the two controls.

For your own project, start from a copy of this folder: point `ir.toml` at your Lean project and list its pages and
declarations (METHOD.md, part 1).
