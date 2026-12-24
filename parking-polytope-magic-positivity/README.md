# Magic positivity of generalized parking-function polytopes

Write the Ehrhart polynomial of the generalized parking-function polytope $\mathfrak X_n(\mathbf b)$ as $\sum_j\mu_jt^j(1+t)^{n-j}$. The polytope is *magic positive* if every $\mu_j$ is nonnegative. Hill, Luo, Trinh and Vindas-Meléndez conjectured that this holds for all $n\ge3$ and all positive integer vectors $\mathbf b$ ([arXiv:2607.15503v1, Conjecture 8.1](https://arxiv.org/abs/2607.15503v1)).

The conjecture is false, and two papers came before mine. [Chan](https://aixiv.online/abs/2611.03093) gave the first counterexamples, in dimension 14 (26 November 2026). [Schubr](https://doi.org/10.5281/zenodo.24575627) proved the conjecture in dimensions 3 to 13 and found the smallest possible largest entry of a counterexample in dimension 14 (27 November 2026).

**Result.** My note is about $\mu_2$ and the $t^2$ Ehrhart coefficient $e_2$.

1. A second, independent exact computation shows that $\mu_2>0$ for every $\mathbf b$ in dimensions 3 to 13.
2. For $n=20$, $b_8=b_{14}=1+k$ and all other $b_i=1$, both $\mu_2$ and $e_2$ are negative for every integer $k\ge1$. The case $k=1$ is already in Chan's paper.
3. For $\mathbf b\in\lbrace1,2\rbrace^n$, $\mu_2$ is positive in dimensions 3 to 18. In dimension 19 it can be negative, which needs at least four entries equal to 2. In dimension 20 two such entries suffice.

**Paper.** [English](docs/counterexample.pdf), [Chinese](docs/counterexample-zh.pdf), [aiXiv:2611.03108](https://aixiv.online/abs/2611.03108).

There is no Lean proof.

## Program

```sh
python scripts/verify.py
python scripts/verify.py --differences   # Table 2 of the paper
```

The first command recomputes the numbers of the paper in exact arithmetic in about 40 seconds. Its last lines are the two examples at Schubr's thresholds:

```text
Schubr, Route 1: (b_6, b_10) = (188, 228), mu_2 = -15899536567/50450400
Schubr, Route 1: (b_6, b_10) = (209, 253), e_2 = -516371122/525525
```

Route 1 uses the closed formulas from Theorem 5.9 of Hill et al. Route 2 counts lattice points from the inequalities of their Theorem 2.2 and interpolates. Both routes give the values for $n=20$, the exceptional block of coefficients for $n=13$ and the example for $n=14$ in Theorem 2. The other coefficients and the search over $\lbrace1,2\rbrace^n$ come from Route 1 alone.
