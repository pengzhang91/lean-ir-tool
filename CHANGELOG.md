# Changes

## v0.2

This version changes the wording of many statements. In the item-by-item comparisons of How it was tested, below,
the new build read every statement and definition that the build before it read, but for one statement of miniF2F
(Known issues), one definition that was read wrongly, and three proofs that v0.1 read as definitions. The Lean kernel
checks every reading as before. A project upgrades from v0.1 directly: see Upgrading a project, below.

### Readings

- **Negative numbers.** A negation is bracketed after an operator and as the base of a power: (−1)ⁿ, where v0.1
  wrote −1ⁿ, which reads as −(1ⁿ); also a − (−b), y · (−2) and (−x)⁻¹. At the start of a sum or a product, and after
  words ("the constant function −N"), it stays as it was: −2 · x − 3 · y, −b / (2 · a).
- **One type for a comparison.** "In ℝ, 2ᵈ / (4 · (d + 2)²) ≤ b / s²." replaces a type annotation (x : ℝ) at each
  conversion of a natural number or an integer. This applies only to ℤ, ℝ and ℂ, and only where Lean puts each
  conversion back by itself, which includes the argument of √, log, logb and exp in ℝ ("in ℝ, √M ≤ 2 · M"); any other
  conversion in an exponent or under ⁻¹ keeps its annotation. Inside "and", "or" or "if and only
  if" within one sentence it is used only where it saves two annotations or more. A limit to infinity reads the same
  way: "In ℝ, b → ∞ as m → ∞ in ℕ."
- **Limits.** "b → a as x → ∞ in ℕ" for `Filter.Tendsto (fun x => b) Filter.atTop (nhds a)`, with x in ℕ, ℤ, ℚ or ℝ.
- **Functions given by a formula.** "Let f be the function from ℝ to ℝ defined by f(x) = 2 / (x + 1)." replaces "Let
  f be a function from ℝ to ℝ with f = (x ↦ 2 / (x + 1))." The same works for two arguments, and for a sequence.
- **Properties named in the statement.** "Call an element x of T good if Q." replaces "Let good be a function from T
  to Prop. Suppose that for every x ∈ T, good(x) if and only if Q."; as in a definition, "if" means "exactly when".
  After that, "X is good" and "X is not good" are used. This is chosen for a property of one argument whose name
  begins with two letters, when the equivalence that defines it follows it at once.
- **Maxima over the elements with a property.** For the largest value v, a natural number, over the x of a finite
  type with P (one, two or three variables): "the maximum of v over all x such that P, or 0 if there is none". In a
  definition with several conditions it reads "By definition, X is the maximum of v over all x with the following
  properties, or 0 if they hold for no x:", followed by the conditions as bullets; "for no pair (x, y)" and "for no
  triple (x, y, z)" for two and three variables.
- **Booleans.** "t = *true* exactly when P" replaces "t = (*true* if P, and *false* otherwise)", also for
  `t = decide P`.
- **Filters by a predicate.** {y ∈ S : P(y)} and "the number of y ∈ T such that P(y)" now also cover a predicate
  given as a partial application (`Finset.filter (G.Adj i) S`).
- **A lower bound with several conclusions.** For a natural number t, "for every t ≥ T, P and Q and …", where a part
  needs several clauses of its own, reads "Let t ≥ T." followed by the parts as bullets.
- **Hidden proofs.** The tactic that proves a hidden proof argument also tries `omega`. A list index's bound
  (`xs[i]` with `i : Fin (xs.length − 1)`) is then proved, and no longer printed.
- **Labels.** Two library constants whose names differ only in a final `!` or `?` no longer stop a page with "No
  distinct labels". The label says the mark in words, as in *get elem or default* and *head or none*.
- **Existentials over proofs.** "there are m, n ∈ ℕ with gcd(m, n) = 6 and lcm(m, n) = 126 such that m + n = x" for
  `∃ m n, ∃ (_ : P), ∃ (_ : Q), R`, which a set-builder `{m + n | (m : ℕ) (n : ℕ) (h₀ : P) (h₁ : Q)}` elaborates to;
  "there is x ∈ T with P such that R" for one object, where R does not use the proofs. Inside a clause, such as a
  set-builder's condition, such statements had no reading before (a statement that begins with such a proof was
  already read, with the proof as a named fact).
- **ℚ, [0, ∞) and ℕ<sup>+</sup>.** The rationals, the nonnegative reals (`NNReal`) and the positive natural numbers
  (`PNat`) are written by their symbols, like ℝ, where v0.1 wrote the labels *rat*, *NN real* and *P nat*.
- **A variable with a value.** "Let a ∈ ℕ be 16." replaces "Let a ∈ ℕ with a = 16." when the hypothesis right after
  the variable gives its value (a not in it), unless the value is a remainder: "Let r ∈ ℕ be 1342 mod 13" would also
  read as a congruence. Like the old form, it introduces a variable and assumes its value ("Let a = 16", without a
  type, names a value instead); for a type without a symbol it reads "Let b be a Boolean equal to v."
- **Library notation.** ⌊x⌋ and ⌈x⌉ (`Int.floor`, `Int.ceil`), n! (`Nat.factorial`), (n choose k) (`Nat.choose`),
  log_b(x) (`Real.logb`), Im(z) (`Complex.im`), "the closed interval [a, b]", "the interval [a, b)", "the interval
  (a, b]" and "the open interval (a, b)" (`Set.Icc`, `Set.Ico`, `Set.Ioc`, `Set.Ioo`), {a, b, c} (`insert a (insert b
  {c})`) and "the preimage of S under f" (`Set.preimage`), where v0.1 wrote labels such as *int floor*(x) and
  *choose*(n, 2).
- **Conversions of integers.** A conversion of an integer (`Int.cast`) is not written, like that of a natural
  number: "⌊x⌋ ≤ x" where v0.1 wrote "*cast*(*int floor*(x)) ≤ x". Lean puts the conversion back, and the kernel
  checks it. Where Lean cannot, two new fallback modes keep the reading short: "typed bare", tried before "typed",
  writes the types of the conversions but not those of the pairs; "typed intcast", tried later, writes the
  conversion of an integer as (↑X : T), where Lean converts X only after it has elaborated it (X the value of a unit
  of ℤ), where v0.1 wrote *int cast*(X), which does not say what X becomes. The other types that mode "typed" writes
  may still appear. Readings already in Tables/Fallbacks.tsv keep their mode while Lean accepts it (Upgrading a
  project, step 4).
- **Guarded quantifiers.** "for every x ∈ ℝ with x ≠ −2, f(x) = 1 / (x + 2)" for `∀ x : ℝ, x ≠ -2 → …`, where v0.1
  wrote "for every x ∈ ℝ, if x ≠ −2, then …", when the hypotheses after the binder compare x itself with a term
  without x (by <, ≤, > or ≥, or as x ≠ a) or say that x is in a set (an equation keeps "if … then"); "for every n ≥
  3" also for `∀ n : ℕ, n ≥ 3 → …`, as it was for `3 ≤ n`. Several conditions are joined by "and" alone ("with x ≠ 0
  and x ≠ 1 and x ∈ S, …"), so that the first comma ends them. In this form the binder always comes first, also
  before a claim of one clause; a statement whose first hypothesis is x ∈ S may still read "P(x) for every x ∈ S".
- **Several variables, one comparison.** Within one clause, "x, y, z > 0" for `0 < x ∧ 0 < y ∧ 0 < z` (or with >),
  "x, y > 0 and b ≤ a" when more follows, and the same with <, ≤, ≥ and ∈ S. Not with ≠: "x ≠ 0 and y ≠ 0" stays as it
  is, since "x, y ≠ 0" may be read as saying that x ≠ y as well.
- **Chains.** Within one clause, "1 ≤ a ≤ 9" for `1 ≤ a ∧ a ≤ 9`, and "0 < a < 10 and 0 < b < 10" for a conjunction
  of such pairs, when the middle term is not a number ("p(0) < 0 and 0 < p(1)" stays as it is).
- **Ranges up to a number.** {0, 1, …, 97} for `Finset.range 98` (a numeral of at least 3) and {0, 1, …, n} for
  `Finset.range (n + 1)`, where v0.1 wrote {0, 1, …, 98 − 1} and {0, 1, …, (n + 1) − 1}; lists likewise, in square
  brackets.
- **Sums and products over an interval of integers.** "the sum of f over all k ∈ ℕ with 1 ≤ k ≤ 35" for
  `∑ k ∈ Finset.Icc 1 35, f`, and likewise for ∏. In a displayed formula on the web pages, the sign has k = 1 below
  it and 35 above it, when the bounds are simple; in a line of text they stand beside it. The Lean side gives the
  bounds the type of k, so that Lean does not read `Finset.Icc 1 35` in the type of the terms: some sums of real
  numbers had no reading before for that reason.
- **Fewer brackets.** A quotient after + or − is not bracketed, "a / b + b / a" (v0.1: "a / b + (b / a)"), unless it
  begins with a negation, "a + (−b / c)"; inside (a − b)₊ the operands are bracketed as those of −, "(2 · x − 3)₊"
  (v0.1: "((2 · x) − 3)₊"), and inside ⌊a / b⌋, the division of natural numbers, as those of /, "⌊n · (n + 1) / 2⌋"
  (v0.1: "⌊(n · (n + 1)) / 2⌋"). ⌊(a / b)⌋, the floor of a quotient, keeps its brackets.
- **Fewer type annotations on numbers.** Mode "numerals", which writes the type of each number of a type other than
  ℕ, now has two shorter forms, tried before it. With "few" it writes the type of only the first number of each
  arithmetic expression (the operands of +, −, ·, /, a power's base, and both sides of a comparison, which Lean
  elaborates together), "x<sup>(1 : ℝ) / 3</sup>" where v0.1 wrote "x<sup>(1 : ℝ) / (3 : ℝ)</sup>"; with "fewer" it
  also writes none in an expression that has a variable as an operand, "100<sup>2 · x</sup>" where v0.1 wrote
  "100<sup>(2 : ℝ) · x</sup>". An exponent is an expression of its own. A type written on a conversion can stand
  for the first number's. Readings already in Tables/Fallbacks.tsv keep their mode while Lean accepts it (Upgrading
  a project, step 4).
- **log_(f(y))(x).** The base of log is bracketed unless it is a simple term (a name, a numeral, ⌊x⌋, …), since
  log_f(y)(x) would also read as log_f(y) applied to x.
- **Tuples by their components.** "the set of tuples (a, b, c) in ℤ × ℤ × ℤ such that P" for Lean's
  `{(a, b, c) : ℤ × ℤ × ℤ | P}`, {(a, b) ∈ X : P} for `X.filter (fun (a, b) => P)`, "the number of pairs (a, b) in
  A × B such that P" for the card of such a filter of the whole type, "the property (a, b) ↦ P" for
  `fun (a, b) => P` and "with (a, b) = t, P" for `match t with | (a, b) => P`: a match with one case whose pattern is a
  tuple of variables. Such statements had no reading before (the match's own type, Prop, had none). A match whose
  pattern is one variable, `match t with | u => P`, reads as P with t for u, where that is safe. A tuple, in a
  pattern or as a value, is written as Lean writes it, "((a, b, c) ↦ X)" and (a, b, c) where v0.1 wrote
  "((a, (b, c)) ↦ X)" and (a, (b, c)); likewise a product, "tuples in ℤ × ℤ × ℤ" where v0.1 wrote "pairs in
  ℤ × (ℤ × ℤ)". A statement that takes "the first component of (the second component of x)" keeps its values and
  products nested, which show what that component is.
- **Least and greatest.** "6 is the least n ∈ ℕ such that 7 + 30 · n is not *prime*" for `IsLeast {n : ℕ | …} 6`,
  where v0.1 wrote "6 is the *least element* of {n ∈ ℕ : …}"; likewise "the greatest". Before "there is … such that",
  "for which" may stand for "such that". A set that is not written by a set-builder is read as before, by its label
  or the project's own words.
- **Polynomials.** "the value of P at x" (`Polynomial.eval x P`), "the coefficient of degree k in P"
  (`Polynomial.coeff P k`) and "the derivative of P" (`Polynomial.derivative P`), where v0.1 wrote labels such as
  *eval*(x, P), *coeff*(P)(k) and (*derivative*)(P). Not P(x): a polynomial is not a function in Lean, and P(x)
  would also read as a function P applied to x. The value is bracketed beside a relation (=, <, ∣, …, and → or
  = o( ) in a limit), "(the value of P at x) = 0", so that "at x = 0" is not read together; not yet as the middle
  of a chain, "0 < the value of P at x ≤ 3". Elsewhere the usual brackets apply: |the value of P at x|. A review of
  the held-out set prompted this (How it was tested), so that set no longer tests this rule unseen.
- **Inverses in ℤ/nℤ.** x⁻¹ is written in ℤ/pℤ for a prime number p, or a p that the statement assumes prime, where it
  is the inverse of x (0⁻¹ = 0, as in a field), and for x a number prime to n; such statements had no reading before.
  Elsewhere in ℤ/nℤ, Mathlib's x⁻¹ is a value no reader would guess (2⁻¹ = 1 in ℤ/4ℤ), and the statement still has
  none. A modulus that the tool can compute counts as prime when trial division finds no factor (for a modulus up to
  10<sup>12</sup>), and a variable modulus when the statement begins by assuming it prime (`Nat.Prime p` or
  `Fact (Nat.Prime p)`). The modulus is read from x itself (a number's type, a conversion's target, a variable's
  type, through +, −, ·, / and powers), never from the argument of another function, which may lie in another ℤ/mℤ.
  A modulus is computed as a natural number: one with a − that would go below 0 is not taken as known.
- **Data is not a proof.** A function whose arguments include a proof and whose values are data, as the type of a
  variable chosen by ∃ or bound by ∀ (`∃ arc : ∀ u v, G.Adj u v → C(I, ℝ × ℝ), …`), has no reading yet. v0.1 wrote
  it "a proof that (if u and v are adjacent in G, then *continuous map*(…))", which says something else; the kernel
  accepted it, since the Lean side was the same type. Such a type already had no reading in "Let x be …".

### Pages

- **Settings in the glossary.** Definitions on one page that begin with the same sentences ("Let V be a type. Let G be
  an element of *simple graph*(V).") state them once under "Throughout", as statements did in v0.1, and begin with
  the mark *Setting C.*; a glossary's settings are lettered after its page's statements' settings, and one
  "Throughout" section on the web page shows both. The checker puts the text in place of the mark and checks the full
  definition, as for a statement. A setting is two sentences or more beginning with "Let", "Assume" or "Suppose",
  shared by at least two definitions, and is made where it saves about 200 characters of a statements' page, or 50
  of a glossary page (definitions repeat short openings), by an estimate of the repeated text; at most 4 for a page's
  statements, and 4 for its glossary. Write the glossary again after the statement pages change, since its letters
  follow theirs: the web build stops if a statement's setting and a definition's setting have the same letter.
- **Constructors by name.** The entry of an inductive property with several constructors, which lists one item per
  constructor, begins each item with the constructor's name in Lean, in code ("- `insert`: …", "- `delete`: …"); the
  web page adds the project's description of the constructor (the `meaning` of its row in Tables/Labels.tsv), marked
  as not checked. The checker takes the names out before it parses the entry, and only when they are exactly the
  constructors' names, in Lean's order, one per item where the tool puts them; anything else there is checked as
  part of the text, and fails. Names are shown only where they say something: not on a type of data (its items
  already name the constructors by their labels), not when a name is one of Lean's structural names (`nil`, `cons`,
  `refl`, `succ`, …) or has fewer than three characters (`w`, `c`, `p`, `a`), and not when the names only repeat the
  constructors of a type of data on the same page. These limits come from a blind comparison of 47 entries with names
  on every inductive property: names were judged worse 39 times, the same once and better 7; the entries were not
  compared again under the final rule. A list whose items the reading split or merged keeps no names. An entry
  written without names is still checked.
- Both are layout only: they change no grammar rule, and every definition is checked as before, with its setting put
  back and the names taken out. The glossary export (`#ir_glossary`, Lean/IRTool/Glossary.lean) gives each definition
  a ninth field, the names of its constructors (an empty list when there are none); the tool still reads the older
  records.
- **Ranges in words.** Pointing at a ∑ or ∏ on a web page shows its range in words, now with exponents after ^: "1 ≤
  k ≤ 2^(n + 1)", where v0.1 showed "2n + 1" for 2<sup>n + 1</sup>.
- Each page's summary of the conventions also lists the project's own conventions (`[web] conventions` in
  `ir.toml`), so readers, reviews and audits see them.
- `Web/conventions.html` says what the new forms mean.
- `web.py` finds the declaration of a name that ends in a prime (`exists_pos_sum_of_countable'`). v0.1 stopped
  building the pages there with "does not declare".
- **The whole Lean statement.** A page shows a declaration's Lean statement up to the := that ends it, past a := of
  the statement itself (`let p := …`, `(x : ℕ := 3)`, `(A := A)`). v0.1 stopped at the first := and showed the
  statement cut off.
- **One anchor per constant.** Two constants whose names differ only in characters other than letters and digits
  (`GetElem.getElem` and `GetElem?.getElem?`, `Turing.FinTM2` and its field `Γ`) shared one anchor in v0.1, and a
  label could lead to the other constant's entry. A name with such a character now has an anchor of its own.
- **What a page says of itself.** The notes of a page claim only what holds. A label's meaning is "the project's own
  description, which Lean does not check" (v0.1 called it reviewed, whether or not anyone had signed it). The
  definitions are those of the labels that have a checked definition, in the order of the Lean files and their lines,
  so that a definition may use a label of a file that comes later (v0.1 said each label came before its uses). A label
  is named in the project's words or, where it gives none, by a fixed rule. A statement is shown as the project
  describes it where it does. The labels section of a page in `Readings/` says the same, and which proof arguments a
  label leaves out: an assumption of the statement, or one that a fixed tactic proves.

### Tool

- **A time limit for Lean.** A Lean run that prints nothing for 600 seconds (`[lean] seconds` in ir.toml, or
  IR_LEAN_SECONDS, which comes first) is stopped like one that passes the memory limit. The checks it finished are
  kept; the reader checks the rest again, from the one it was on, and when that was the first, marks it stopped.
  The glossary splits its checks and runs them again; a stopped export of a page's definitions leaves that page
  without a glossary, and the run fails. A kernel check that computes (a sum over the divisors of 30⁴, unfolded)
  ran for 21 minutes before and kept a whole round waiting. Lean's output now goes through a pseudo-terminal, so
  that a stopped run still shows the checks it finished.
- **A page job whose reader stops fails.** In a parallel build (`round.sh -j N`), a reader that stopped with an error
  left its job "ended well" (v0.1), and only the check after the merge found the page wrong. The job now fails, and
  `round.sh` stops before merging; so does a job whose last reader run exits with an error (a random tree or a
  control that failed). A job whose page lacks readings tries the fallback modes and writes the page again before
  that last run. The reader no longer writes a page whose random trees or controls failed (v0.1 wrote it when its
  readings passed).
- **No page for a failed test.** `web.py` builds no web page for a page whose check log records a negative control
  or a variant that failed, or random trees not all recovered (its own or its glossary's), and it ends with an
  error that names the page. v0.1 built the page as long as its readings passed, with a footer that said every
  control was rejected. This happens when a later check of a page already written fails, and also when the page
  failed as it was written: the reader then does not save it, and an older page there is not built either.
- **The glossary's check counts every definition without a reading.** `glossary.py` without `--write` left out of
  its count "N without" the definitions that the page lists as rejected by Lean, as v0.1 did: its log now gives the
  same count as the run that wrote the page.
- **A round with a failed step ends with an error.** When the glossary, the web pages, the extraction, the metrics
  or the pairing fails in `round.sh`, or random trees are not all recovered, the round goes on to its end, to show
  what it can, and then exits with an error ("round done, with failures: glossary"). v0.1 ended it as done.
- **A control that Lean did not finish.** A negative control whose check was stopped (the time or memory limit) is
  reported as stopped, and fails. v0.1 could count it as the expected result of a control that expects a rejection
  or an elaboration error.
- **Negative controls and new wordings.** A row of Tables/Controls.tsv edits a reading's text (`replace:OLD|NEW`); when
  a new version words the reading differently ("Let a ∈ ℕ be 4." for "Let a ∈ ℕ with a = 4."), OLD is no longer in
  it, and the reader stops. Its message now names the control and its declaration, and says to write the new words in
  the row.
- **Two clearer messages.** A negative control on a declaration that has no reading stops the reader with a message
  that names it, where v0.1 stopped with a Python error. A grammar extension whose letters for a new name are all
  used or reserved ("o" is reserved for little o, o( )) leaves that item under "no reading yet", with the letters it
  could not use: give the extension another letter.
- **Back-translations checked as Lean.** `Rounds/backcheck.py` compares a back-translation with the declaration and
  no longer judges it by the rules a reading must keep: a translation that wrote a - b on ℕ, as the prompt asks for
  (a − b)₊, was refused for its inexact −. In two of the tests, 5 of 50 back-translations, with − or / on ℕ, were
  refused so; those 5 pass now. A definition whose back-translation passed was also counted as a Lean error; it now
  counts as passed.
- **Back-translators get the whole conventions page.** `extract.py` also writes `conventions-full.txt`, the headings
  and items of the project's `Web/conventions.html` (build the web pages first), and the back-translation prompt uses
  it, or the summary when that file is missing. The summary at the top of each page, which it used before, leaves out
  forms such as the three kinds of "Let", "Call … if" and "there is x with A such that B"; in the same tests, 9 of 50
  translations wrote such a statement in another Lean form than the original and failed their check.
- **Links to a Lean project reached through a link.** In a parallel build, a page's "Lean declaration" link to a Lean
  project that the project names through a link of the file system (`[lean] project = "../shared/lean"`, with
  `shared` a link) pointed to where that link leads on the machine that built it. It now names the path as the
  project does, as a build of one page at a time always did.
- The tool compiles its Lean files (into the project's `local/ir-build/`) again when its version changes, not only
  when they are newer than the compiled ones: a release unpacked from an archive keeps its files' times, which may be
  older.
- `Rounds/metrics.py` measures without S11 (labels with words outside a word list) when there is no word list at
  /usr/share/dict/words or at the file `IR_WORDS` names, and says so; v0.1 stopped with an error.
- `web.py` no longer removes the conventions page before building it again, which printed "Removed conventions.html"
  on every run.
- `split.py merge` names the parts of a review "part 10", not "art-10", in its calibration line.
- `Rounds/checkrows.py` refuses a proposed row of `Tables/Renaming.tsv` whose display name an opened Mathlib
  namespace may turn into notation (π, φ, θ, ψ, μ, σ, ζ, ω, Ω, Λ), in every project. Lean would read the name back as
  that constant: π is `Real.pi` under `open Real`. The rows already in a project's table are not checked.
- `Rounds/backcheck.py` gives every item a result. A definition without a target (no glossary export of it when
  `extract.py` ran) is `missing-target`, and the script then exits with an error; v0.1 left such a definition out
  of its results and its summary.

### Upgrading a project

From v0.1, in the folder of the project's `ir.toml` (or with `IR_PROJECT` naming it), with `TOOL` set to the folder
of v0.2 (`TOOL=/path/to/lean-ir-tool`) and `PAGE` standing for a page's key in `Tables/Pages.tsv`:

1. Keep a copy of the project's `ir.toml`, its grammar extension (GF and Python), `Tables/`, `Readings/`, `Web/` and
   `RULE-CARDS.md`, to compare.
2. If the project has a grammar extension:
   - A name it declares that the core now declares too (a category or a rule) stops the build: rename it, with its
     uses and its row of `Tables/RuleTiers.tsv`.
   - A rule of the extension that is now a core rule with the same English and Lean makes the random-tree check find
     two parses of one sentence (so far: "X is P" for a property P, now IsCalled, and "b → l as x → ∞ in T", now
     TendstoNhdsTop). Remove the extension's rule (its abstract and concrete lines and its row of
     `Tables/RuleTiers.tsv`); where its Python still recognizes the Lean, let it build the core rule instead. Check
     that the core rule covers the same Lean: TendstoNhdsTop, for instance, covers `Filter.Tendsto (fun x => b)
     Filter.atTop (nhds l)`, not every `Filter.Tendsto`.
   - Rules written in GF by hand: a pattern (`Pat`) is now a record `{s, tail : Str}` in English, and has `s` and
     `tail` beside `opening` and `closing` in Lean; a `case` over the precedences of a term must also cover `Negated`,
     `NegProd`, `NegQuot` and `Valued`, and one over the kinds of a type, `KProd`. A rule with five `Term`
     arguments now has more than 10⁶ combinations of their parameters, and the build refuses it: give an argument
     that needs only the words of a term the category `Val` (`FieldVal t`). Frames of `Tables/Frames.tsv` need no
     change.
3. `python3 "$TOOL/Scripts/reader.py" --write --all` writes every page again. The tool's version changed, so the
   first run compiles the tool's Lean files again and rebuilds the cached Lean results, which takes longer. A row of
   `Tables/Controls.tsv` whose words a reading no longer has (its OLD must be found exactly once in the reading, with
   the settings put in and the row's earlier edits made) stops the reader, which names it: write the new words in the
   row, so that the control still tests what it did, and run the command again.
4. Readings that Lean could not elaborate as plain text keep the fallback mode of `Tables/Fallbacks.tsv`.
   `python3 "$TOOL/Scripts/fallbacks.py" PAGE` searches the modes for a page's readings that Lean rejects, those
   whose saved mode no longer works among them, and `python3 "$TOOL/Scripts/fallbacks.py" --retry PAGE` also for
   those whose saved mode still works (the new modes are shorter). The first mode that Lean accepts is kept; a
   reading that no mode makes pass is printed as "still rejected". These change only the table: after them, run step
   3's command again.
5. `python3 "$TOOL/Scripts/glossary.py" --write` writes the glossary again. The tool's version changed, so the
   definitions that an earlier version gave up on (`Tables/GlossaryFallbacks.tsv`) are tried again.
6. `IR_FRESH=1 python3 "$TOOL/Scripts/reader.py" --all` and `IR_FRESH=1 python3 "$TOOL/Scripts/glossary.py"` check
   what was written, without the cached results; each must end without an error. A passing check does not say that
   nothing was lost: compare `Readings/RUN-LOG.md` and `Readings/Glossary/RUN-LOG.md` with step 1's copy, page by
   page and name by name (a page that cannot be read is left out of the log), and resolve every statement or
   definition that the copy read and the new run does not.
7. `python3 "$TOOL/Scripts/web.py"` builds the pages. It removes the pages of the web folder that it does not build
   now: step 1's copy keeps the old ones.
8. 68 rules are new since v0.1, PPair's description changed, and the English that all rules share changed, so every
   rule card's digest changes: the signatures in `Tables/RuleTiers.tsv` lapse. `RULE-CARDS.md` lists every rule the
   project uses, the new core rules among them, with its card's digest. For each rule you review, write your name
   and that digest ("Ada 3f2a9c1d") in the `reviewed by` column of its row in `Tables/RuleTiers.tsv`; for a core rule
   that has no row there, copy its row from the tool's `Grammar/RuleTiers.tsv` first. A project without that table
   makes one, with the four tab-separated columns `rule`, `tier`, `what to check` and `reviewed by` (the core's
   table has the first three). Then run `python3 "$TOOL/Scripts/cards.py"` and check that `RULE-CARDS.md` counts
   the rule as signed. If the project has a row of PPair, its own description replaces the core's: compare it with
   the core's new one. The project's label words, frames and conventions stay as they are, and so do their
   signatures while their rows are unchanged; read the pages that changed (step 1's copy) against the conventions
   page before signing again.
9. If the random-tree check now finds two parses of one sentence, a clash that v0.1 already had may have been sampled
   (Known issues, below): resolve it there, and write the page again.

### How it was tested

The changes were made in two steps, and each step was tested against the version before it: every project was built
with both, and the two were matched item by item. No statement or definition that the earlier version read may be
lost, and every random tree must be recovered. Where a reading changed, a fresh LLM reviewer compared the two
readings blind (`Rounds/pairs.py`), without knowing which is new; where many readings had the same change, one
reading of each group was compared and its verdict counted for the whole group, so the totals below count readings,
weighted by group. The tables were the same for both versions, but for three differences in the first step: one
example's v0.1 output came from a build with 14 more rules; one project's extension rule that the core now has was
removed (Upgrading, step 2); the Mathlib files' v0.1 pages had the fix for names ending in a prime.

- **The first step, against v0.1.** Twelve builds of Lean developments in research mathematics and theoretical
  computer science, on which the changes were made: 1,675 of 1,725 statements and 6,472 of 6,770 definitions read.
  Every statement and definition that v0.1 read is still read, and one statement more. All random trees were
  recovered. Of the 427 changed readings that were compared, 413 were judged better, 13 the same, and 1 worse. That
  one is a comparison "in ℤ" inside "and". Two sets were held out, not looked at while the step was made:
  - 308 problems of PutnamBench: half of those not used during the work, chosen at random (312), less four. One does
    not compile with the Mathlib used. Two stop v0.1's page (a list's `xs[i]` beside `xs[i]!`), and the new version
    reads them. One stops both versions (Known issues, below). Both versions read 259. Of the 86 changed readings, 85
    were judged better and 1 the same.
  - 230 theorems from six Mathlib files (specific limits, real powers, the logarithm, binomial sums, the degree-sum
    formula, harmonic numbers). Both versions read 209. All 31 changed readings were judged better.
- **The second step, against the first.** Its changes were made on the same projects, on these two sets (no longer
  held out), and on sets of competition problems (miniF2F, FormalMath500, GSM8K in Lean, and 48 more of PutnamBench).
  The other half of PutnamBench (312 problems) was held out: 309 compile with the Mathlib used; the first step reads
  252 and v0.2 reads 274, 22 more and none lost. Of the 181 changed readings, compared in 145 groups, 168 were judged
  better, 12 the same, and 1 worse ("a, A ≠ 0" for "a ≠ 0 and A ≠ 0"). That one, and a reviewer's remark that "the
  value of P at x = 0" may be read as a value at x = 0, led to two changes after the test (≠ is not shared; the
  value is bracketed beside a relation), so for these two the test no longer counts as unseen.
- **The release builds.** Eighteen projects (the twelve and the sets above, excluding the held-out half of
  PutnamBench) were built once more after the changes above and those of the readings' wording, and three of them
  again after the wording of maxima changed. Against the build before, none lost an item, all random trees were
  recovered, and the changed readings were compared as before: 29 changed readings were judged better. The 39 maxima
  with several conditions, "or 0 if they hold for no x", were compared in six pairs, and all six judged "or 0 if
  there are none" better, which reads more plainly but may be taken as "if no property is listed".
- **After the release builds.** Reviews then led to two changes in how a reading is chosen (Data is not a proof;
  a modulus is computed as a natural number) and to fixes of the pages, of the checks' error exits and of their
  texts. The eighteen projects were not built again: their readings were searched, and neither change applies to
  any of them. The sensitivity example (554 statements and definitions) was built with v0.2 as released, and no
  reading changed. One more project of 95 pages (2,439 statements and definitions) was built before and after them:
  the one item lost is the definition that was read as a proof (Data is not a proof), which now has no reading, and
  the 15 readings that changed came from the changes that the eighteen projects were built with.
- **After the release: v0.1 against v0.2.** Three projects were built with the released v0.1 and the released v0.2,
  each with the same pages and project files on both sides, but for the two changes named below. Where a reading
  changed, a fresh LLM reviewer compared the two readings blind, for the competition problems with the problem in
  words beside them. No person has judged them.

  | Project | Statements read, v0.1 → v0.2 | Changed readings: v0.2 better / same / v0.1 better |
  |---|---|---|
  | miniF2F, 499 problems | 467 → 493 | 235 / 13 / 2 |
  | PutnamBench, 617 problems | 511 → 553 | 375 / 21 / 1 |
  | OpenAI's TCS challenges, 132 statements | 130 → 130 | 239 / 13 / 0 |

  - **miniF2F**, 499 of its 500 problems, with its project's label words, frames and display names. One statement that
    v0.1 read has no reading in v0.2 (Known issues). The two judged worse bracket a negation after +, as in
    (−r + (−e))², where the problem writes (−r + −e)².
  - **PutnamBench**, the 308 and the 309 problems of the two halves above, with no project tables: 259 → 279 and
    252 → 274 statements, none lost, and 188 / 14 / 1 and 187 / 7 / 0 changed readings. The second half was held out
    during the work, but for the two changes made after its test. The one judged worse has the longer label
    *mv polynomial X*, where v0.1's *X* named two constants. Three proofs that Lean generates for list indices, which
    v0.1 read as definitions, have no reading in v0.2. The PutnamBench pages of lean-ir-examples come from another
    build, of 666 problems, made with a later development version.
  - **OpenAI's TCS challenges**, the project of 95 pages above, with its tables and grammar extension. Two changes
    were made for v0.2, which needs them: the extension's rule that the core now has was removed (Upgrading a project,
    step 2), and *coboundary* was given other label words (Known issues). The changed readings include definitions:
    v0.1 read 3,060 and v0.2 reads 3,063; the one lost is the definition that v0.1 read as a proof (Data is not a
    proof). For 230 of the 252 changed readings, the same two readings had been compared in groups before the release,
    and those verdicts were kept; the other 22 were compared one by one.

### Known issues

- A variable named like a library function that a reading writes as notation (a variable `max`, beside `max(a, b)`)
  can make a sentence ambiguous, in v0.1 as in v0.2 (where Im(z) and log_2(x) are such notation). A
  reading that is ambiguous is never published: the unique-parse check refuses it. The random-tree check, which
  samples sentences, may find the clash first and stop the build; it may also miss it. Give the variable another
  display name in `Tables/Renaming.tsv`.
- Likewise a label whose plural is another label's words: *coboundary*, the default label of one constant, has the
  plural *coboundaries*, the label of another. Give one of them other words in `Tables/Labels.tsv` (here *coboundary
  map*).
- A difference of two sums, each converted from ℕ to ℤ, may have no reading, though v0.1 read it. An example is
  miniF2F's `amc12a_2020_p7`,
  `(↑(∑ k ∈ Finset.range 7, 6 * a k ^ 2 :) - ↑(2 * ∑ k ∈ Finset.range 6, a k ^ 2 :)) = (658 : ℤ)`. v0.2 writes
  "in ℤ, A − B = 658" and gives Lean `((A - B) : ℤ) = 658`; Lean then expects the terms of the sums in ℤ, where
  they are products in ℕ, and rejects the text. v0.1 wrote each conversion. The page lists such a statement as having
  no checked reading.
