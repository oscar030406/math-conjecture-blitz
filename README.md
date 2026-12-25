# math-conjecture-blitz

[中文](README.zh-CN.md) · [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24593180.svg)](https://doi.org/10.5281/zenodo.24593180)

Papers, Lean 4 proofs and checking programs for eight open problems in combinatorics and discrete mathematics. Five of the problems are settled here. Two have partial results, and one is a study of a conjecture that others disproved first.

| Problem | What the paper proves | Paper | What a machine checks |
|---|---|---|---|
| [Zhan–Bie Conjecture 1](zhan-bie-conjecture-1/): which permutations a cyclic-pattern-avoiding stack followed by West's stack sorts ([source](https://math.colgate.edu/~integers/aa15/aa15.pdf)) | **Proved.** For every $n\ge1$ the number of sortable permutations of length $n$ is the large Schröder number $R_{n-1}$. | [PDF](zhan-bie-conjecture-1/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03105) | Lean: the whole conjecture. |
| [Zhan–Bie Conjecture 2](zhan-bie-conjecture-2/): the output of the consecutive cyclic stack closest to the identity ([source](https://math.colgate.edu/~integers/aa15/aa15.pdf)) | **Proved.** For $n\ge3$ no output shares more than its first $m=\lfloor n/2\rfloor$ letters with the identity, and only $1,\ldots,m,n,\ldots,m+1$ shares $m$. | [PDF](zhan-bie-conjecture-2/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03167) | No Lean proof. A program checks all permutations for $3\le n\le10$. |
| [Fuglede's conjecture in $\mathbb F_2^9$](fuglede-f2-9/): spectral sets are exactly the tiles ([source](https://arxiv.org/abs/2610.30712)) | **Proved.** Every 64-point spectral set tiles. Ferguson and Iosevich settled all other cases, so the conjecture holds in $\mathbb F_2^9$. | [PDF](fuglede-f2-9/docs/proof.pdf) · [aiXiv](https://aixiv.online/abs/2611.03171) | Programs: the finite enumerations in the proof. Lean: three auxiliary lemmas. |
| [Chu's conjecture on sum-dominant sets](largest-sum-dominant-subset/): the largest subsets $A$ of $\lbrace0,\ldots,n-1\rbrace$ with $\lvert A+A\rvert>\lvert A-A\rvert$ have $n-7$ elements ([source](https://math.colgate.edu/~integers/u87/u87.pdf), Conjecture 1.3) | **Proved.** For $n\ge16$ no subset that misses at most six elements is sum-dominant, and for $n\ge19$ exactly four subsets with $n-7$ elements are. Among the subsets with $\lvert A+A\rvert-\lvert A-A\rvert\ge c$, the largest have $n-r_c$ elements once $n\ge4r_c$, and $c\le r_c\le3c+4$. | [PDF](largest-sum-dominant-subset/docs/paper.pdf) | No Lean proof. Programs: the 848 cases behind six missing elements, all sets for $16\le n\le23$, and the values $r_1,\ldots,r_{10}$. |
| [Salas–Sokal Conjectures 5.5 and 5.6](gkp-continued-fractions/): continued fractions for two families of the Graham–Knuth–Patashnik recurrence ([source](https://arxiv.org/abs/2008.03070)) | **Proved.** For the families 9a and 9b the generating function of the row polynomials has the conjectured T-fraction and J-fraction, so the row polynomials are coefficientwise Hankel-totally positive. In the plane of family 9a, the generating function has a J-fraction with polynomial coefficients exactly on three lines. | [PDF](gkp-continued-fractions/docs/continued-fractions.pdf) | No Lean proof. A program checks the identities exactly for $n\le30$. |
| [Strongly sequenceable groups](alspach-strong-sequenceability/): every finite abelian group is strongly sequenceable ([source](https://doi.org/10.37236/30), Conjecture 38) | **Partial.** All abelian groups of order at most 43 and $\mathbb F_2^6$ are strongly sequenceable. Every set of at most 13 nonzero elements is sequenceable. So is every large enough set, given one cited lemma that I did not check. | [PDF](alspach-strong-sequenceability/docs/strong-sequencings.pdf) · [aiXiv](https://aixiv.online/abs/2611.03107) | Programs: the searches in the groups and the trees for sets of at most 13 elements. Lean: the group $\mathbb F_2^5$, sets of at most 7 elements, Theorems B and C, and single steps of Theorems D, E and H. |
| [Direct sums in learning theory](direct-sum-dimensions/): how the DS and graph dimensions of $\mathcal F\otimes\mathcal G$ grow ([source](https://proceedings.mlr.press/v247/hanneke24c.html), Open Question 6) | **Partial.** For $1\le a\le b$ the largest DS dimension lies between $2a+b-6\sqrt a$ and $2a+b-1$. The largest graph dimension equals Dudley's $S(a,b)$, and $4.770<\lim_k S(k,k)/k\le8.3826$. | [PDF](direct-sum-dimensions/docs/paper.pdf) · [aiXiv](https://aixiv.online/abs/2612.08523) | Lean: the construction behind the lower bound for the DS dimension. Programs: the constants for the graph dimension. |
| [Hill–Luo–Trinh–Vindas-Meléndez Conjecture 8.1](parking-polytope-magic-positivity/): generalized parking-function polytopes are magic positive ([source](https://arxiv.org/abs/2607.15503)) | **Disproved first by [Chan](https://aixiv.online/abs/2611.03093).** I recompute the second magic coefficient $\mu_2$ independently, give an infinite family of counterexamples in dimension 20, and find where $\mu_2$ first becomes negative for $\mathbf b\in\lbrace1,2\rbrace^n$. | [PDF](parking-polytope-magic-positivity/docs/counterexample.pdf) · [aiXiv](https://aixiv.online/abs/2611.03108) | No Lean proof. A program recomputes the numbers in the note. |

Each folder has the paper in `docs/` (English, with a Chinese copy), Lean sources in `lean/` if there are any, programs in `scripts/`, and a `README.md` with the commands that check the result.

## Requirements

- Python 3.10 or later. The checks use only the standard library.
- For the C++ programs, a compiler with C++20 support (`g++` or `clang++`).
- For the Lean proofs, [elan](https://github.com/leanprover/elan). All proofs share the Lake project in this directory, which pins Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4`. Run `lake exe cache get` here once to download the compiled Mathlib, and then the script `verify_lean.py` of a folder.

Each `verify_lean.py` compares the formal statements with recorded hashes, builds the proofs and replays them in the independent checker Nanoda. It accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`.

To rebuild a PDF, run `python render.py` for the papers written in Markdown (it needs Pandoc, XeLaTeX and a Chinese font). For the papers written in LaTeX, run `pdflatex` in `docs/`, or `xelatex` for the Chinese copy.

## Author and AI use

I am Zexin Lin. The language models GPT-6.2 Astra, GPT-6.3 Astra and GPT-6.2 Sol (OpenAI) and Claude Opus 5.5 and Claude Opus 5.6 (Anthropic) did the mathematical work. I set the tasks, coordinated the models and checked the results, and I am responsible for the papers. Each paper ends with a statement of which model did what.

To cite this repository, use [`CITATION.cff`](CITATION.cff). The license is [MIT](LICENSE).
