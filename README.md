# math-conjecture-blitz

[中文](README.zh-CN.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24593180.svg)](https://doi.org/10.5281/zenodo.24593180)

Proofs and counterexamples for open conjectures from recent mathematics papers. Each result comes with checks that run on an ordinary computer. The checks are a Lean 4 formalization where we have one, and independent scripts otherwise.

**Author:** Zexin Lin. The language models GPT-6.2 Astra (OpenAI), Claude Opus 5.5 and Claude Opus 5.6 (Anthropic) did the mathematical work. Each paper ends with a statement of how they were used, and each commit lists the models whose work is in it as co-authors.

## Results

| Problem | Result | Proof | Lean theorem | Check |
|---|---|---|---|---|
| [Zhan–Bie Conjecture 1](zhan-bie-conjecture-1/): permutations sorted by a cyclic-pattern-avoiding stack followed by West's stack ([Integers 26 (2026) A15](https://math.colgate.edu/~integers/aa15/aa15.pdf)) | Proved: the count is the large Schröder number $R_{n-1}$ | [paper](zhan-bie-conjecture-1/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03105) | `CyclicStack.ConjectureOne.zhan_bie_conjecture_one` | `python zhan-bie-conjecture-1/scripts/verify_lean.py --cache` |
| [Zhan–Bie Conjecture 2](zhan-bie-conjecture-2/): the output of the consecutive cyclic stack closest to the identity ([Integers 26 (2026) A15](https://math.colgate.edu/~integers/aa15/aa15.pdf)) | Proved: the longest prefix is $\lfloor n/2\rfloor$, reached only by $1,\ldots,m,n,\ldots,m+1$ | [paper](zhan-bie-conjecture-2/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03167) | — | `cd zhan-bie-conjecture-2 && python scripts/check_prefix.py` |
| [Hill–Luo–Trinh–Vindas-Meléndez Conjecture 8.1](parking-polytope-magic-positivity/): magic positivity of generalized parking-function polytopes ([arXiv:2607.15503](https://arxiv.org/abs/2607.15503)) | [Chan](https://aixiv.online/abs/2611.03093) gave the first counterexample on Nov 26 at 11:19 UTC. [Schubr](https://doi.org/10.5281/zenodo.24575627) proved positivity in dimensions 3–13 and the sharp dimension-14 thresholds on Nov 27 at 02:50 UTC. This note gives an independent $\mu_2$ computation, the $k\ge2$ cases in dimension 20 and results for $\mathbf b\in\{1,2\}^n$. | [paper](parking-polytope-magic-positivity/docs/counterexample.pdf) · [aiXiv](https://aixiv.online/abs/2611.03108) | — | `cd parking-polytope-magic-positivity && python scripts/verify.py` |
| [Alspach's conjecture](alspach-strong-sequenceability/): every finite abelian group is strongly sequenceable ([Electron. J. Combin. 32(1) (2025) #DS10v3, Conjecture 38](https://doi.org/10.37236/30)) | Partial: all abelian groups of order at most 43 and F₂⁶ are strongly sequenceable. Sets of at most 12 elements and large sets (modulo one cited lemma) are sequenceable. | [paper](alspach-strong-sequenceability/docs/strong-sequencings.pdf) · [aiXiv](https://aixiv.online/abs/2611.03107) | `GroupSequencing.smallSequenceable`, `GroupSequencing.cosetSequencing`, `GroupSequencing.deleteAtCut`, `BinaryFive.binaryFiveGroup` and eight more theorems that its README lists | `cd alspach-strong-sequenceability && python scripts/replay.py`, and the C++ search in [step 2 of its README](alspach-strong-sequenceability/README.md#how-to-check-the-results) |
| [Fuglede's conjecture in $\mathbb F_2^9$](fuglede-f2-9/): spectral sets are exactly the tiles ([arXiv:2610.30712](https://arxiv.org/abs/2610.30712), whose Theorem 1.2 leaves the 64-point case open) | Proved: every 64-point spectral set tiles, which completes the conjecture in $\mathbb F_2^9$ | [paper](fuglede-f2-9/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03171) | Three auxiliary lemmas: `FugledeNine.fourBitPacking`, `FugledeNine.walshRectangle`, `FugledeNine.centeredMoment` | `python fuglede-f2-9/scripts/general.py`, and the other commands in [its README](fuglede-f2-9/README.md#check) |
| [Direct sums in learning theory](direct-sum-dimensions/): how the DS and graph dimensions of a direct sum $\mathcal F\otimes\mathcal G$ grow with those of $\mathcal F$ and $\mathcal G$ ([Hanneke, Moran and Waknine, COLT 2024, Open Question 6](https://proceedings.mlr.press/v247/hanneke24c.html)) | Partial: for $a\le b$ the largest DS dimension lies between $2a+b-6\sqrt a$ and $2a+b-1$, so the constant is 3 for equal dimensions. The largest graph dimension equals Dudley's $S(a,b)$, and $4.770<\lim_k S(k,k)/k\le8.3826$. Shmalo and Wang settled the Natarajan dimension, and Wang the Littlestone dimension. | [paper](direct-sum-dimensions/docs/paper.pdf) · [aiXiv](https://aixiv.online/abs/2612.08523) | `DirectSumDims.dsLowerTheorem` | `python direct-sum-dimensions/scripts/graph_bounds.py`, and the other commands in [its README](direct-sum-dimensions/README.md#check) |

## Layout

Each conjecture has its own folder, named after the conjecture. A folder holds a `README.md`, the proof in `docs/` and checking scripts in `scripts/`. The proof is in English, with a Chinese copy, and `lean/` holds the Lean sources when there is a formal proof.

All Lean proofs share one Lake project at the repository root. The project pins Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4`, and each conjecture adds one library to `lakefile.toml`.

## Requirements

- Python 3.10 or later. The scripts use only the standard library.
- A C++20 compiler (`g++` or `clang++`) for the folders that compile C++ programs, for example the Fuglede checks and the search for Alspach's conjecture.
- For the Lean proofs, [elan](https://github.com/leanprover/elan). Each folder README says how to get the compiled Mathlib files, with `verify_lean.py --cache` or `lake exe cache get`.

## Citation

See [`CITATION.cff`](CITATION.cff). GitHub also shows it under "Cite this repository".

## License

[MIT](LICENSE).
