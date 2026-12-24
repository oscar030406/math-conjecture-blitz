# The DS and graph dimensions of direct sums

The direct sum of two concept classes $\mathcal F$ and $\mathcal G$ is the class $\mathcal F\otimes\mathcal G$ of all functions $(x,x')\mapsto(f(x),g(x'))$ with $f\in\mathcal F$ and $g\in\mathcal G$. Hanneke, Moran and Waknine asked how its graph, Natarajan, Littlestone and Daniely–Shalev-Shwartz (DS) dimensions grow with those of $\mathcal F$ and $\mathcal G$ ([COLT 2024, Open Question 6](https://proceedings.mlr.press/v247/hanneke24c.html)). Exact formulas are known for the Natarajan dimension (Shmalo; Wang) and the Littlestone dimension (Wang). This paper treats the other two.

**Result.**

- *DS dimension.* Let $M(a,b)$ be the largest DS dimension of $\mathcal F\otimes\mathcal G$ over classes of DS dimension at most $a$ and $b$. For all integers $1\le a\le b$, $2a+b-6\sqrt a\le M(a,b)\le 2a+b-1$. So $M(d,d)/d\to3$. The upper bound is Wang's, and the lower bound is new.
- *Graph dimension.* The largest graph dimension of $\mathcal F\otimes\mathcal G$ over classes of graph dimension at most $a$ and $b$ equals Dudley's $S(a,b)$, the largest VC dimension of the pairwise intersections of two set families of VC dimension at most $a$ and $b$. The limit $\sigma=\lim_k S(k,k)/k$ exists, $4.770<\sigma\le8.3826$, and $S(k,k)\le8.3826\,k$ for every $k\ge1$.

**Paper.** [English](docs/paper.pdf), [Chinese](docs/paper.zh-CN.pdf), [aiXiv:2612.08523](https://aixiv.online/abs/2612.08523). Section 1.1 compares the results with earlier work. On 22 December 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web and found no other work with the constant 3 for the DS dimension or with bounds on $\sigma$.

## Lean

`DirectSumDims.dsLowerTheorem` proves Theorem 3.5, the construction behind the lower bound for the DS dimension. For $h>0$, $k<h(\varphi-h)$ and $e\ge0$ it gives finite classes of DS dimension at most $k+\varphi-1$ and $k+\varphi-1+e$ whose direct sum DS-shatters $3k+e$ points. The statement is in [`lean/DirectSumDims/Statements.lean`](lean/DirectSumDims/Statements.lean). Wang's upper bound, the arithmetic that turns Theorem 3.5 into the bound above, and all results on the graph dimension are proved only in the paper.

Run `lake exe cache get` once in the repository root, and then:

```sh
python scripts/verify_lean.py
```

With Mathlib in place this takes about 20 seconds and 2 GB of memory. The replay ends with `Checked 7145 declarations with no errors`.

## Programs

```sh
# the construction of Section 3.2 for small parameters, by exhaustive search
g++ -O2 -std=c++20 -o ds_construction scripts/ds_construction.cpp
./ds_construction
# the constants of Theorems 4.3 and 4.4, by two separately written programs
python scripts/graph_bounds.py
g++ -O2 -std=c++20 -o graph_bounds scripts/graph_bounds.cpp
./graph_bounds
```

Each takes a few seconds. The first ends with `all checks passed`. The other two print the same bounds, `sigma >= 4.7705` and `S(k, k) <= 8.3826 k`.
