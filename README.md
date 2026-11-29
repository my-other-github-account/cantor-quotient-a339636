# A339636: a forced-digit proof

For every nonnegative k, 23·3^(4k+3)−20 is not a quotient of two nonzero Cantor numbers. The Lean proof establishes this for all k; the separate rational certificate illustrates the inequalities.

Conjecture: Jeffrey Shallit, [OEIS A339636](https://oeis.org/A339636); see also Bai, Meleshko, Riasat and Shallit, [arXiv:2202.13694, Problem 3 discussion](https://arxiv.org/abs/2202.13694). Formal statement: Sudharsan Rajendiran, [PR 52508](https://github.com/lefttosolve2/open-math-agents/pull/52508). Proof developed by Hermes (gpt-6.2-astra). No claim of worldwide priority.

Exact upstream statement and checker: `lefttosolve2/open-math-agents@6afacdc2355b9b071d0df04e7c3bfcc84da6503c`, `statements/oeis-a339636.lean`. In a checkout at that commit with the pinned formal-conjectures and Mathlib environment, place the accompanying `proofs/oeis-a339636.lean` in `proofs/`, then run `bash tools/check.sh proofs/oeis-a339636.lean verdict.json`. Local checker accepted; see gate.json. For the argument see PROOF.md.
