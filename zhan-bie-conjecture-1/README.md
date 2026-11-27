# Zhan–Bie Conjecture 1

[中文](README.zh-CN.md)

Zhan and Bie studied the machine $SC_{[123]}$. It sends a permutation through a stack that avoids the patterns $123$, $231$, $312$, and then through West's stack. They conjectured that the large Schröder number $R_{n-1}$ counts the permutations of length $n$ that this machine sorts ([Integers 26 (2026) A15, Conjecture 1](https://math.colgate.edu/~integers/aa15/aa15.pdf)).

**Result.** The conjecture holds for every $n\ge1$. We give a bijection from the sortable permutations of length $n$ to the ordered trees with $n-1$ internal nodes, each unary or binary. The bijection also refines the count by the first letter $a$, and the refined counts are symmetric under $a\mapsto n+1-a$.

## Files

| Path | Content |
|---|---|
| [`docs/proof.pdf`](docs/proof.pdf) ([source](docs/proof.md)) | The proof, written for mathematicians |
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf) ([source](docs/proof.zh-CN.md)) | Chinese copy of the proof |
| [aiXiv:2611.03105](https://aixiv.online/abs/2611.03105) | The proof on aiXiv, with its timestamp and hash |
| [`lean/StackStatement.lean`](lean/StackStatement.lean) | The formal statement: both stacks, the count and `conjectureOne`, nothing else |
| [`lean/StackConjectureOne.lean`](lean/StackConjectureOne.lean) | The main theorem `zhan_bie_conjecture_one` and the chain of bijections |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | Builds the Lean proof and replays it in an independent kernel |
| [`scripts/check_stacks.py`](scripts/check_stacks.py) | Runs both stacks literally and compares the refined counts with the generating function |
| [`scripts/stack_bijection.py`](scripts/stack_bijection.py), [`scripts/stack_slots.py`](scripts/stack_slots.py) | The bijection, forwards and backwards, and the involution of Proposition 7.1, in Python |

## Checking the result

From the repository root, run

```sh
python zhan-bie-conjecture-1/scripts/verify_lean.py --cache
```

The script first checks the SHA-256 of `StackStatement.lean`, so any change to the statement fails. It then builds the proof and checks in the kernel export that the main theorem has the type `conjectureOne`. Finally the Nanoda kernel replays the theorem and all its dependencies, and it accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`. A successful run ends with `Checked N declarations with no errors`. Without `--cache` the script reuses the Mathlib files already on disk.

The Python checks use only the standard library:

```sh
python zhan-bie-conjecture-1/scripts/check_stacks.py --max-n 12 --literal-through 8
python zhan-bie-conjecture-1/scripts/stack_bijection.py --max-n 8
python zhan-bie-conjecture-1/scripts/stack_bijection.py --symmetry --max-n 10
```

The first command compares the refined counts with the generating function up to $n=12$, where the total is 5,293,446. It also runs both stacks on every permutation of length at most 8. The second command converts every sortable permutation of length at most 8 into a tree. It also rebuilds the permutations from independently generated trees, which gives 8,558 pairs for length 8. The third command checks the involution of Proposition 7.1, which sends first letter $a$ to $n+1-a$, on every sortable permutation of length at most 10. Its last line is `n=10  206,098 sortable permutations and coloured trees, by first letter [4862, 12870, 21879, 29535, 33903, 33903, 29535, 21879, 12870, 4862]`, and it takes about one minute with Python 3.13.

## Rebuilding the PDFs

Install Pandoc, XeLaTeX and a Chinese font, then run `python zhan-bie-conjecture-1/docs/render.py`.
