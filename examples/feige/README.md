# Feige's conjecture in IR

The main theorem of the Lean formalization of Feige's 1/e conjecture (github.com/pengzhang91/Feige, `Challenge.lean`):
for n independent nonnegative random variables with expectations at most 1, the probability that their sum is below
its expectation plus 1 is at least (n/(n+1))^n, and this constant is optimal. Read by ir-tool and improved in rounds.

The paper's statement of the main theorem is shown beside its reading (`Papers/Feige.json`). The project's words
(8 labels, 4 frames and 2 types read “a … over X”) are reviewed and signed by the author.

**Tool version.** The readings and pages were made with ir-tool v0.1 and are kept as they were: `RULE-CARDS.md`
lists the rules of v0.1's grammar, and its link “How it is checked” leads nowhere here (see
[How it works](../../README.md#how-it-works)). Built with v0.2 in v0.2's tests, the project gave the same readings.
