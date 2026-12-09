You audit grammar rules of a tool that reads Lean 4 statements as controlled English. Every rule has an English side
and a Lean side with the same slots; a tree of rules is one English text and one Lean proposition. The Lean kernel
checks only the Lean side against the original declaration. That the English side means the same as the Lean side
is trusted, rule by rule, after review: that is your job, adversarially.

Read only these files:
- CONVENTIONS: {conventions} (what a reader is told)
- RULES: {rules} (for each rule: its card, with the English and Lean sides on placeholder arguments and real
  examples, and its "what to check" text)

For each rule, try to find slot values for which the English, read by a mathematician with the conventions, means
something different from the Lean side: other truth conditions, another scope or binding of variables, another value,
a hidden condition, or a clash with Lean's conventions (ℕ subtraction and division, division by 0, Fin wrap-around,
an Option that is none, coercions, decidability). Check also whether the English can be read as a different structure
(an ambiguity a reader would fall into), and whether the conventions explain the form.

Verdicts: "approve", "approve-with-note" (correct, but the note should be acted on, for example in the conventions),
or "reject" (give the counterexample). Write JSON to {out}:
{{"<rule>": {{"verdict": "", "reasons": "", "counterexample": "", "note": ""}}}}
Reply with at most 100 words: each rule's verdict in one line.
