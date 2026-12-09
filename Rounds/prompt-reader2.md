You review the readability of "IR statements": controlled-English readings of Lean theorems and definitions. A grammar
generated each one from the Lean term, and the Lean kernel checked that the English, parsed back, is the declaration's
statement. So assume every item is correct. Your job is only how easy it is to read for a mathematician or theoretical
computer scientist who does not know Lean.

Read only these files (do not open any other file, and do not look for the Lean sources):
- CONVENTIONS: {conventions} (the reading conventions published with the pages; the reader knows them)
- STYLE: {style} (the style standard S1–S13 the readings aim at)
- ANCHORS: {anchors} (items with their agreed overall score: calibrate your scale on them)
- ITEMS: {items} (pages; each has definitions, then statements; every item has an id in bold)
{paper}

Score every item on each dimension:
- leak 0–2: Lean names, Lean-only notions or notation (0 none, 1 one, 2 several or one that blocks understanding)
- notation 0–2: symbols, brackets and nesting to decode (0 light, 1 some, 2 heavy)
- structure 0–2: order of hypotheses, clauses or cases, repetition, sentence length (0 fine, 1 some friction, 2 hard)
- naming 0–2: labels that do not say what they mean or do not read as English (0 none, 1 one, 2 several)
- first: true if understood at the first reading
- overall 1–5: 5 reads like a good paper; 4 clear, minor friction; 3 understandable with effort; 2 hard, needs Lean
  knowledge or long decoding; 1 cannot tell what it says. Use the anchors' scale.

For every item with overall 3 or less, list its issues: "fragment" (verbatim), "style" (the STYLE rule it breaks, S1–S13,
or "other"), "why", and "rewrite" (the fragment saying exactly the same, never dropping a condition, a case or a piece
of information). Italic words are labels; mark a label down only if its name misleads or does not read as English.
Where the paper states an item (PAPER), the web page shows the paper's statement beside the reading, and the paper's
names, notation and terms are what this reader knows: a reading that calls a notion or a variable otherwise than the
paper does, where the paper's word or symbol would say the same, is a naming issue with style "paper", and its rewrite
uses the paper's word. Lean's statement may say more than the paper (more general, more conditions, a different
indexing): never mark an item down for that, and never propose dropping it.

Then list the recurring patterns across items (ids), most helpful first; a pattern is worth more than one bad item,
since the fixes are rules (the project's words for labels, its frames and notation), never edits of
single items.

Write JSON to {out}:
{{"items": {{"<id>": {{"leak": n, "notation": n, "structure": n, "naming": n, "first": true, "overall": n,
  "issues": [{{"fragment": "", "style": "", "why": "", "rewrite": ""}}]}}}},
 "patterns": [{{"pattern": "", "style": "", "items": ["<id>", ...], "suggestion": ""}}],
 "summary": ""}}
Reply with at most 150 words: the mean overall score, the mean of each dimension, the three most helpful patterns, and
the file path.
