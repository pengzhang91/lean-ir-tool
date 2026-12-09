You build a glossary of a field's natural-language terms for a project that reads Lean 4 statements as controlled
English. The project's readings name Lean constants by labels (italic words made from the Lean names, or words the
project chose); its rounds replace labels and variable names by the words and notation a reader of the field knows.
Your glossary is what they draw on.

Read only these files:
- REFERENCES: {references} (the project's natural-language sources: the papers it formalizes, related papers, lecture
  notes, books; each with the text files it has and what it covers)
- SOURCES: {sources} (the source files to read for this part)
- LABELS: {labels} (each label and its Lean constant)
- DEFINITIONS: {items} (the readings of the definitions of the labels: what each constant means)

Write Markdown to {out}:
1. A table of notions, one row per notion that the sources name and that a label stands for:
   | term in the sources | notation | meaning, quoted from the source (file, and page or section) | label (Lean constant) | match |
   "match" is "same" when the quote and the definition's reading say the same, "close: …" or "differs: …" with what
   differs (an index from 0 or from 1, an equality where the source has an inclusion, a condition one of them adds).
   When two sources name one notion differently, give both rows and say which source uses which.
2. The notation of the sources for objects that are variables in the readings (𝒞 for a collection, K for the target
   language, t⋆ for a threshold, …), each with a quote.
3. Terms of the sources that no label stands for but that a reading could use (in prose, not as a label).
Never claim a match you cannot support with a quote; leave a label out rather than guess.

Reply with at most 80 words: the number of rows of each part, and the notions where the sources disagree with the
Lean definitions.
