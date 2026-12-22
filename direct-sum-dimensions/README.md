# The DS and graph dimensions of direct sums

[中文](README.zh-CN.md)

The direct sum of two concept classes $\mathcal F$ and $\mathcal G$ is the class $\mathcal F\otimes\mathcal G$ of all functions $(x,x')\mapsto(f(x),g(x'))$ with $f\in\mathcal F$ and $g\in\mathcal G$. A learner for it predicts the labels of two tasks at once. Hanneke, Moran and Waknine ([COLT 2024, PMLR 247, Open Question 6](https://proceedings.mlr.press/v247/hanneke24c.html); Open Question 7 of [arXiv:2403.10889v3](https://arxiv.org/abs/2403.10889v3)) asked how the graph, Natarajan, Littlestone and Daniely–Shalev-Shwartz (DS) dimensions of $\mathcal F\otimes\mathcal G$ scale in terms of those of $\mathcal F$ and $\mathcal G$. Exact formulas for the Natarajan and Littlestone dimensions appeared in December 2026 (Shmalo; Wang). This folder settles the leading term for the DS dimension and identifies the graph dimension with a classical function of Dudley.

**Result.**

- *DS dimension.* Let $M(a,b)$ be the largest DS dimension of $\mathcal F\otimes\mathcal G$ over classes with $\mathrm{DS}(\mathcal F)\le a$ and $\mathrm{DS}(\mathcal G)\le b$. For all integers $1\le a\le b$, $2a+b-6\sqrt a\le M(a,b)\le 2a+b-1$. The upper bound is Wang's. The lower bound is new: an explicit construction, Theorem 3.5 of the paper, which Lean 4 checks. So $M(d,d)/d\to3$, where earlier constructions reached $2.5d$.
- *Graph dimension.* The largest graph dimension of $\mathcal F\otimes\mathcal G$ over classes of graph dimension at most $a$ and $b$ equals Dudley's $S(a,b)$, the largest VC dimension of the pairwise intersections of two set families of VC dimension at most $a$ and $b$. The limit $\sigma=\lim_k S(k,k)/k$ exists and $4.770<\sigma\le8.3826$. Moreover, $S(k,k)\le8.3826\,k$ for every $k\ge1$. Dudley's bounds give $3.5\le\sigma\le9.089$.

Status check on 22 December 2026: we searched aiXiv, arXiv and Zenodo with eight phrases, several literature databases with the phrases "DS dimension direct sum", "graph dimension product classes" and "VC dimension of intersections of two classes", GitHub repositories and code with three phrases, and the web with three phrases. As of that date we know of no other work that gives the constant 3 for the DS dimension or bounds on the constant $\sigma$.

## Files

| Path | Content |
|---|---|
| [`docs/paper.pdf`](docs/paper.pdf) ([source](docs/paper.md)) | The paper, written for mathematicians (18 pages) |
| [`docs/paper.zh-CN.pdf`](docs/paper.zh-CN.pdf) ([source](docs/paper.zh-CN.md)) | Chinese copy of the paper |
| [aiXiv:2612.08523](https://aixiv.online/abs/2612.08523) | The paper on aiXiv, with its timestamp and hash |
| [`scripts/ds_construction.cpp`](scripts/ds_construction.cpp) | §3.2: exhaustive check of the construction for small parameters |
| [`scripts/graph_bounds.py`](scripts/graph_bounds.py) | §4: the constants of Theorems 4.3 and 4.4 |
| [`scripts/graph_bounds.cpp`](scripts/graph_bounds.cpp) | §4: the same constants, computed by a second, separately written program |
| [`lean/`](lean/) | Lean 4 proof of Theorem 3.5. [`lean/DirectSumDims/Statements.lean`](lean/DirectSumDims/Statements.lean) holds the formal statement of Theorem 3.5 |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | Builds the Lean proof and replays it in an independent kernel |
| [`docs/render.py`](docs/render.py) | Rebuilds both PDFs |

## Check

Run each command from the repository root. The scripts need Python 3.10 or later with the standard library only, and a C++20 compiler. We used Python 3.13.12 and GCC 16.2.0 on Windows 11. Each program uses less than 100 MB of memory.

The construction of §3.2 for small parameters, about 2 seconds. Part 1 computes the DS dimension of one factor by exhaustive search and compares it with Lemma 3.3. Part 2 computes the largest set of colouring pairs that is closed under the moves of Theorem 3.5, without using certificates, and checks every move of the resulting pseudo-cube on the $3k$ product points. The program stops with an error at the first value that differs from the paper.

```sh
g++ -O2 -std=c++20 -o ds_construction direct-sum-dimensions/scripts/ds_construction.cpp
./ds_construction
```

```text
Part 1: DS dimension of the class F (Lemma 3.3)
  k = 3, phi = 2, ell = 4: DS(F) = 4, bound k + phi - 1 = 4
  k = 3, phi = 3, ell = 3: DS(F) = 5, bound k + phi - 1 = 5
  k = 4, phi = 2, ell = 7: DS(F) = 5, bound k + phi - 1 = 5
  k = 4, phi = 3, ell = 5: DS(F) = 6, bound k + phi - 1 = 6
  k = 5, phi = 5, ell = 2: DS(F) = 9, bound k + phi - 1 = 9
Part 2: pseudo-cube on the 3k product points (Theorem 3.5)
  k = 5, phi = 5, ell = 2 (h = 2): |R| = 956, so F (x) F DS-shatters 15 points; DS(F) = 9
  k = 5, phi = 5, ell = 3 (h = 2): |R| = 58544, so F (x) F DS-shatters 15 points; DS(F) = 9
  k = 6, phi = 6, ell = 2 (h = 3): |R| = 3963, so F (x) F DS-shatters 18 points; DS(F) = 11
all checks passed
```

The constants of §4, about 1 second in Python:

```sh
python direct-sum-dimensions/scripts/graph_bounds.py
```

```text
lower bound: alpha = 0.212, delta = 0.136, eta = 0.0001, 6520 grid densities, largest cost c = 0.0712469 at u = 0.6094 (I = 0.064581, s = 0.53350), alpha + delta + c = 0.4192469, so sigma >= 4.7705
upper bound: least theta = 0.1192953, so S(k, k) <= 8.3826 k; at theta = 1/8.3826 the inequality fails at u = 0.5220 by 2.89e-06
```

The same constants by the second program, under a second:

```sh
g++ -O2 -o graph_bounds direct-sum-dimensions/scripts/graph_bounds.cpp
./graph_bounds
```

```text
lower: 6520 grid densities, largest cost 0.0712469 at u = 0.6094 (I = 0.064581, s = 0.53350), total 0.4192469 -> sigma >= 4.7705
upper: least theta = 0.1192953 -> S(k,k) <= 8.3826 k; at theta = 1/8.3826, u = 0.522 the gap is 2.89e-06
```

## Lean

Lean 4 checks the construction behind the lower bound for the DS dimension.

| Lean theorem | Statement | Use in the paper |
|---|---|---|
| `DirectSumDims.dsLowerTheorem` | For integers $h>0$ and $k<h(\varphi-h)$ and every $e\ge0$ there are finite classes $\mathcal F$ and $\mathcal G$ that DS-shatter no set of more than $k+\varphi-1$ and $k+\varphi-1+e$ points, whose direct sum DS-shatters $3k+e$ points | Theorem 3.5 |

The rest of the paper has no Lean version: Lemma 3.1 and Proposition 3.2 (Wang's upper bound), the arithmetic of Theorem 1.1, and Section 4 exist only as proofs in the paper, and the programs above compute the constants of Section 4.

The project pins Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4`. Install [elan](https://github.com/leanprover/elan), run `lake exe cache get` once in the repository root, and then run

```sh
python direct-sum-dimensions/scripts/verify_lean.py
```

The script first compares the statement file with a stored hash, so any change to the statement makes it stop. It then builds the proof and checks in the kernel export that `dsLowerTheorem` has the type `DSLowerStatement` defined in `Statements.lean`. Finally the Nanoda kernel replays the theorem with all its dependencies, and it accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`. The replay ends with `Checked 7145 declarations with no errors`. With Mathlib already built, the script takes about 20 seconds and 2 GB of memory on an idle machine.

## Prior work

- Shmalo ([Zenodo 10.5281/zenodo.24712737](https://doi.org/10.5281/zenodo.24712737), 1 December 2026) gave an exact formula for the Natarajan dimension of a direct sum. A second record ([Zenodo 10.5281/zenodo.24720212](https://doi.org/10.5281/zenodo.24720212), 1 December 2026) proves the sharp lower bound $\max(a,b,a+b-2)$ for the DS dimension, refutes the lower bound $a+b-1$ stated by Hanneke, Moran and Waknine, and gives an upper bound of about $2(a+b)$.
- Omar ([GitHub, folder `hanneke-moran-waknine-colt2024-direct-sums`](https://github.com/omar7550/ml-optimization-frontiers), 7 December 2026) reduced the graph dimension of a direct sum to intersections of binary classes, bounded it by $2D\log_2(3r)$ for $r$ classes with graph dimensions summing to $D$, showed that the largest value is 3 for $a=b=1$, and proved that the minimal list size is multiplicative.
- Wang ([GitHub, `papers/01_direct_sums_learning_theory.pdf`](https://github.com/Lixiaoyiao/learning-theory-lean), 10 December 2026) gave exact formulas for the Natarajan and Littlestone dimensions, the upper bound $\min(2a+b-1,a+2b-1)$ for the DS dimension with constructions reaching $a+b+\lfloor\min(a,b)/2\rfloor$, the values $M(1,b)=b+1$ and $M(2,b)=b+3$, and a bound of a constant times $a+b$ for the graph dimension.
- Dewasurendra ([Zenodo 10.5281/zenodo.21881509](https://doi.org/10.5281/zenodo.21881509), 11 August 2026) refuted the additivity of the Littlestone dimension stated by Hanneke, Moran and Waknine.
- Dudley (Saint-Flour lecture notes, 1984; MaPhySto lecture notes, 1999) defined $S(a,b)$, gave its counting bound and proved $S(1,k)\le2k+1$ with equality for $k\le3$.

## Rebuilding the PDFs

Install Pandoc, XeLaTeX and a Chinese font, then run `python direct-sum-dimensions/docs/render.py`. The option `--font` selects the Chinese font, by default Microsoft YaHei.
