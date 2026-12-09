# The literal regular tournament on an odd cyclic set (TournamentCyclic.lean)

Declarations: OAI/Combinatorics/Sensitivity/TournamentCyclic.lean. IR statements, generated directly from the full Lean types. The checker parses each body below as displayed, renders the parse as a Lean proposition and asks the kernel to compare it with the declaration's entire type. [How it is checked](../README.md) · [Reading index](README.md) · [Check log](RUN-LOG.md)

## `cyclicTournament_outdegree`

Let a ∈ ℕ. Let i ∈ {0, …, (2 · a)}.

Then (the number of x ∈ {0, …, (2 · a)} such that the *underlying digraph* of *cyclic tournament*(a) has an *edge* from i to x) = a.

[Lean declaration](../../tcs/lean/OAI/Combinatorics/Sensitivity/TournamentCyclic.lean#L29) · `OAI.Paper320.cyclicTournament_outdegree`

## Labels

Each label in italics stands for one Lean constant. It is made from the constant's name by a fixed rule; a label with one argument reads “X is *label*”, otherwise “*label*(X, Y, …)” with the arguments in Lean's order. Some labels read as a short sentence instead: “X has an *edge* from Y to Z” stands for *edge*(X, Y, Z). Frames.tsv lists these sentences, and the glossary states each definition in the same form. Some functions read as a noun phrase: “the *underlying digraph* of X” stands for *underlying digraph*(X). A proof argument is not shown; Lean proves it from the assumptions.

| Label | Lean constant |
|---|---|
| *cyclic tournament* | `OAI.Paper320.cyclicTournament` |
| *edge* | `Digraph.Adj` |
| *underlying digraph* | `OAI.Paper320.Tournament.toDigraph` |
