[中文说明](README.zh-CN.md)

# Magic positivity of generalized parking-function polytopes

Author: Zexin Lin

Hill, Luo, Trinh and Vindas-Meléndez conjectured that every generalized parking-function polytope $\mathfrak X_n(\mathbf b)$ with $n\ge3$ is magic positive. [Original conjecture, p. 27](https://arxiv.org/abs/2607.15503v1)

Write the Ehrhart polynomial as $L_{\mathbf b}(t)=\sum_j\mu_jt^j(1+t)^{n-j}$ and let $e_2=[t^2]L_{\mathbf b}(t)$. Edwin Chan first disproved the conjecture with examples in dimension 14. His v1 appeared on 26 November 2026 at 11:19 UTC and v2 at 13:37 UTC. [Chan, aiXiv:2611.03093](https://aixiv.online/abs/2611.03093)

Scott Schubr proved magic positivity for every positive integer vector in dimensions 3 through 13. All magic coefficients are strictly positive except $\mu_3(1,1,1)=0$ in dimension 3. In dimension 14, over all positive integer vectors, the least possible $\max_i b_i$ is 228 for $\mu_2<0$ and 253 for $e_2<0$. His Theorem 1.3 shows that only the second coefficient in either basis can be negative in that dimension. Edition 1 appeared in the Luminary Research Archive on 27 November 2026 at 02:50 UTC. [Schubr, Theorems 1.1–1.3](https://doi.org/10.5281/zenodo.24575627)

This note contributes three results. [Lin, aiXiv:2611.03108v4](https://aixiv.online/abs/2611.03108v4)

1. A second, independent exact computation gives $\mu_2>0$ for $3\le n\le13$. Two methods agree on the exceptional quadratic form in dimension 13 and on a two-parameter family in dimension 14. Route 1 also gives Schubr's two witness values below.
2. For $n=20$, take $b_8=b_{14}=1+k$ and $b_i=1$ otherwise. Theorem 1 extends Chan's case $k=1$ to every integer $k\ge2$. Both $\mu_2$ and $e_2$ are negative throughout this family for $k\ge1$.
3. For $\mathbf b\in\{1,2\}^n$, the second magic coefficient is positive in dimensions 3 through 18. In dimension 19 it can be negative. Four entries equal to 2 are necessary and suffice for an example. In dimension 20 two entries equal to 2 suffice.

The negative sign comes from $I_{13,20}+I_{7,20}$, the Minkowski sum of two uniform-matroid independence polytopes, whose $t^2$ coefficient is already negative.

| File | Content |
|---|---|
| [docs/counterexample.pdf](docs/counterexample.pdf) | Proof in English |
| [docs/counterexample-zh.pdf](docs/counterexample-zh.pdf) | Chinese copy of the proof |
| [scripts/verify.py](scripts/verify.py) | Implements the two exact computations |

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
Schubr, Route 1: (b_6, b_10) = (188, 228), mu_2 = -15899536567/50450400
Schubr, Route 1: (b_6, b_10) = (209, 253), e_2 = -516371122/525525
```

Route 1 extracts the first two nonconstant coefficients, $e_1$ and $e_2$, from Theorem 5.9 of the original paper. Route 2 counts the lattice points allowed by Theorem 2.2 for $t=0,\ldots,n$ and interpolates. Both routes give the dimension-20 values, the exceptional block in dimension 13 and the dimension-14 plane. Route 1 alone supplies the other entries of the $\mu_2$ table, the search over $\{1,2\}^n$ and the two printed comparisons with Schubr. In both witnesses every unlisted entry is 1. Schubr proves that the thresholds hold over the entire parameter space.

The small controls test the original subset inequalities by enumeration. They also recover Theorem 7.2, Example 5.12 and the example in Section 8. For the forward differences in Table 2 of this note, run `python scripts/verify.py --differences`.

## Rebuild the PDFs

From this folder:

```sh
mkdir -p build
pdflatex -output-directory=build docs/counterexample.tex
xelatex -output-directory=build docs/counterexample-zh.tex
```

Run each command twice to resolve cross-references. The Chinese copy needs XeLaTeX with the SimSun and Microsoft YaHei fonts.
