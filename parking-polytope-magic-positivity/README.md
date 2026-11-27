# Magic positivity of generalized parking-function polytopes

[中文说明](README.zh-CN.md)

Authors: GPT-6.2 Astra, Claude Opus 5.5, Zexin Lin

Hill, Luo, Trinh and Vindas-Meléndez conjectured that every generalized parking-function polytope $\mathfrak X_n(\mathbf b)$ with $n\ge3$ is magic positive. [Original conjecture, p. 27](https://arxiv.org/abs/2607.15503v1)

Edwin Chan disproved the conjecture first, with examples in dimension 14: [aiXiv:2611.03093](https://aixiv.online/abs/2611.03093), v1 on 2026-11-26 at 11:19 UTC and v2 at 13:37 UTC. We found our examples independently and later. Our first public commit is from 15:12 UTC on the same day.

Write the Ehrhart polynomial as $\sum_j\mu_jt^j(1+t)^{n-j}$. The note proves two results about the second magic coefficient $\mu_2$.

1. If $3\le n\le13$, then $\mu_2>0$ for every $\mathbf b$. For $n=14$, $\mu_2$ can be negative, for example with $b_6=182$, $b_{10}=230$ and $b_i=1$ otherwise. Chan's paper does not contain the positivity statement.
2. Take $n=20$, $b_8=b_{14}=1+k$ and $b_i=1$ otherwise. For every integer $k\ge1$, both $\mu_2$ and $[t^2]\operatorname{ehr}(t)$ are negative, so none of these polytopes is magic positive or Ehrhart positive. For $k=1$,

$$
\mu_2=-\frac{260316261282989}{15437822400},\qquad [t^2]\operatorname{ehr}(t)=-\frac{10007742397957}{908107200}.
$$

   Chan's Table 1 lists the case $k=1$ with the same two values.

The negative sign comes from $I_{13,20}+I_{7,20}$, the Minkowski sum of two uniform-matroid independence polytopes, whose $t^2$ coefficient is already negative.

| File | Content |
|---|---|
| [docs/counterexample.pdf](docs/counterexample.pdf) | Proof (English, 9 pages) |
| [docs/counterexample-zh.pdf](docs/counterexample-zh.pdf) | Chinese copy of the proof |
| [scripts/verify.py](scripts/verify.py) | Recomputes every number in the proof |

## Reproduce

Python 3.10 or newer, standard library only. From this folder:

```sh
python scripts/verify.py
```

It finishes in about 40 seconds with exit code 0 and prints:

```text
controls: Theorem 2.2 by brute force, Theorem 7.2, Example 5.12, Section 8
n=20, b_8=b_14=2: mu_2 = -260316261282989/15437822400, [t^2] ehr = -10007742397957/908107200, by both routes
e_2(I_13,20 + I_7,20) = -921733126997069/15437822400; for b_8 = b_14 = 1 + k, mu_2 and [t^2] ehr are negative for every k >= 1 (k = 0: mu_2 = 137655/4, [t^2] ehr = 158555/4)
n, c, min g_i, min Q_ij (n=13: without Q_6,10)
  3, 3/2, 7/3, 1
  4, 51/4, 37/4, 35/24
  5, 195/4, 313/15, 15/8
  6, 525/4, 301/8, 203/90
  7, 1155/4, 16763/280, 469/180
  8, 1113/2, 703/8, 29531/10080
  9, 1953/2, 38393/315, 6515/2016
  10, 3195/2, 90773/560, 177133/50400
  11, 2475, 2313967/11088, 190553/50400
  12, 14685/4, 329909/1260, 1676701/415800
  13, 21021/4, 1103951/3432, 186173/92400
n=13 block: Q_6,6 = 9383387/138600, Q_6,10 = -842231/138600, Q_10,10 = 1243723/34650; determinant 45971983861843/19209960000; by both routes
n=14 plane x_6, x_10: c = 29211/4, g = (4675327/3080, 13052033/11088), Q_6,6 = 1364174419/16816800, Q_10,10 = 100519943/2018016, Q_6,10 = -109013957/1552320; at (181, 229) mu_2 = -15146619883/50450400, by both routes
b in {1,2}^n, minimum of mu_2 for n = 14..18: 29211/4, 39585/4, 13125, 17085, 7361917/3880800
n=19: minimum over at most three 2s is 319085526954463/146659312800; b_7=b_9=b_13=b_15=2 gives -390308796837593/16295479200
aiXiv:2611.03093, Table 1: all six rows of e_2 and mu_2 agree with Route 1
```

On small cases, the script first tests every subset inequality of Theorem 2.2 point by point. It also reproduces Theorem 7.2 and the example in Section 8 of the original paper. It then computes $\mu_2$ by two routes. Route 1 reads $e_1$ and $e_2$ off Theorem 5.9. Route 2 counts the lattice points of $t\mathfrak X_n(\mathbf b)$ for $t=0,\dots,n$ and interpolates. Both routes give the same fractions digit for digit. `python scripts/verify.py --differences` prints the forward differences of the $n=20$ example, which Table 2 of the proof lists.

## Scope

Route 1 uses Theorem 5.9 of the original paper. Route 2 uses Theorem 2.2 and Ehrhart's theorem. The two routes share only the change of basis $\mu_2=e_2-(n-1)e_1+\binom n2$. Both routes give the values for $n=20$, the $n=13$ block and the $n=14$ plane. The remaining coefficients in the table and the search over $\{1,2\}^n$ use Route 1 only. The note does not test $\mu_j$ for $j\ge3$ when $n\le13$, so the smallest dimension of a counterexample to the conjecture lies between 3 and 14.

On 2026-11-27, Semantic Scholar and OpenAlex list four papers citing the original paper. None of them discusses Conjecture 8.1. [Liu and Zhang](https://arxiv.org/abs/2609.03327) · [Braun et al.](https://arxiv.org/abs/2607.15886) · [Konoike](https://arxiv.org/abs/2609.28417) · [Liu](https://arxiv.org/abs/2610.06338). These indexes do not cover aiXiv, where [Chan](https://aixiv.online/abs/2611.03093) posted the first disproof. The script recomputes all six rows of Chan's Table 1 with Route 1.

## Rebuild the PDFs

From this folder:

```sh
mkdir -p build
pdflatex -output-directory=build docs/counterexample.tex
xelatex -output-directory=build docs/counterexample-zh.tex
```

Run each command twice to resolve cross-references. The Chinese copy needs XeLaTeX with the SimSun and Microsoft YaHei fonts.
