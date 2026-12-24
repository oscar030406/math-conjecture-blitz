# Zhan–Bie Conjecture 1

The machine $SC_{[123]}$ of Zhan and Bie sends a permutation through a stack that avoids the patterns $123$, $231$ and $312$, and then through West's stack. They conjectured that the permutations of length $n$ that it sorts are counted by the large Schröder number $R_{n-1}$ ([Integers 26 (2026) A15, Conjecture 1](https://math.colgate.edu/~integers/aa15/aa15.pdf)).

**Result.** The conjecture holds for every $n\ge1$. The proof is a bijection from the sortable permutations of length $n$ to the ordered trees with $n-1$ internal nodes, each unary or binary. It also gives the counts by first letter $a$, and these are symmetric under $a\mapsto n+1-a$.

**Paper.** [English](docs/proof.pdf), [Chinese](docs/proof.zh-CN.pdf), [aiXiv:2611.03105](https://aixiv.online/abs/2611.03105).

## Lean

`CyclicStack.ConjectureOne.zhan_bie_conjecture_one` proves the conjecture for every $n\ge1$. The statement is in [`lean/StackStatement.lean`](lean/StackStatement.lean), which defines both stacks and the count. The counts by first letter and their symmetry (Theorem 2, Corollary 6.3 and Proposition 7.1) are not formalized.

```sh
python scripts/verify_lean.py --cache
```

The option `--cache` first downloads the compiled Mathlib files. A successful run ends with `Checked N declarations with no errors`.

## Programs

```sh
# both stacks run literally for n <= 8, and the counts by first letter compared with the generating function for n <= 12
python scripts/check_stacks.py --max-n 12 --literal-through 8
# the bijection in both directions for n <= 8
python scripts/stack_bijection.py --max-n 8
# the symmetry of Proposition 7.1 for n <= 10, about one minute
python scripts/stack_bijection.py --symmetry --max-n 10
```

The last lines report 5,293,446 sortable permutations for $n=12$, 8,558 for $n=8$ and 206,098 for $n=10$.
