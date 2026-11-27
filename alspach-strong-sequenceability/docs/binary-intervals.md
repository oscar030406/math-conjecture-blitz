# Strong orderings of 21 binary vectors

[中文版](binary-intervals.zh-CN.md)

Let $A=\{a_1,\ldots,a_{21}\}$ consist of distinct nonzero vectors over $\mathbb F_2$. An ordering is **strong** if no nonempty proper consecutive block sums to zero. Define the **relation code** $C$ as the kernel of the linear map $e_i\mapsto a_i$ from $\mathbb F_2^{21}$ to the span of $A$. Write $d=\dim C$.

**Theorem.** Suppose the columns of a generator matrix of $C$ are nonzero and pairwise distinct. If $d\le11$, then $A$ has a strong ordering. A uniform random ordering fails with probability at most $522591089/525000000$.

The pair-insertion proof gives existence at this size for every rank. The bound here measures uniform random orderings. [Existence proof](binary-lift.md)

## Counting proper intervals

A codeword of weight $j$ specifies a zero-sum subset with $j$ elements. In a uniform ordering, the positions of this subset are uniform among the $\binom{21}{j}$ choices. Exactly $22-j$ choices are consecutive. Thus for $1\le j\le20$ its probability of forming an interval is $q_j=22/\binom{22}{j}$. Put $q_0=q_{21}=0$ because the empty and full blocks are allowed. If $A_j$ denotes the number of weight-$j$ words, the expected number of proper zero-sum intervals is $\sum_j A_jq_j$. This also bounds the failure probability.

We have $A_0=1$ and $A_1=A_2=0$ by the hypotheses on the vectors. Two different weight-20 words would sum to a word of weight 2, so $A_{20}\in\{0,1\}$. The complements of the weight-19 supports are disjoint pairs for the same reason. Thus $A_{19}\le10$. The number $O$ of odd-weight words is either 0 or $2^{d-1}$, since parity is a linear functional on $C$.

## The character sum

Define the length-21 binary Krawtchouk polynomial by
$$
K_\ell(j)=\sum_{t=0}^{\ell}(-1)^t\binom jt\binom{21-j}{\ell-t},
$$
with binomial coefficients outside their range equal to zero. For $c$ of weight $j$, this is the sum of $(-1)^{c\cdot u}$ over all $u$ of weight $\ell$. Summing over $c\in C$ gives $|C|$ for each $u\in C^\perp$. For every other $u$, adding a fixed word $c_0$ with $c_0\cdot u=1$ pairs opposite signs. Hence $\sum_j A_jK_\ell(j)\ge0$. At $\ell=1,2$ this sum vanishes, since a dual word of either weight would give a zero column or two equal columns. This is the binary weight identity of MacWilliams. [MacWilliams (1963)](https://doi.org/10.1002/j.1538-7305.1963.tb04003.x)

Use functions $f$ of the form
$$
F(j)=Sf(j)=a+bK_1(j)+cK_2(j)+p(j\bmod 2)-R(j),
$$
where $R$ is a nonnegative combination of the $K_\ell$ for $\ell\ge3$. The character sum gives $\sum_j A_j f(j)\le(a2^d+pO)/S$.

## The four polynomials

Table 1 gives the integer coefficients. In the last column, write $P_i=K_i+K_{i+1}$. Both even-code cases use the same polynomial.

| Polynomial | $S$ | $a$ | $b$ | $c$ | $p$ | $R$ |
|---|---:|---:|---:|---:|---:|---|
| I | 260000 | 226 | 28 | 20 | 0 | $K_{17}$ |
| II | $10^7$ | 2030 | 193 | 193 | $-852$ | $13P_5+3P_7+6P_{13}+30P_{15}+60P_{17}$ |
| III | $10^7$ | 1087 | 87 | 87 | 773283 | $10P_5+5P_7$ |
| IV | $10^8$ | 24054 | 1843 | 2160 | $-11768$ | $R_4$ |

Here
$$
R_4=300K_5+55K_6+149K_7+32K_9+100K_{14}
   +138K_{15}+361K_{16}+486K_{17}+511K_{18}.
$$

Table 2 checks the interval probabilities at ordinary weights and gives the four remaining values. Its minimum runs over $3\le j\le18$ for the integer $F(j)\binom{22}{j}-22S$. Every minimum is positive, so $f(j)\ge q_j$ on this range. The binomial formula above computes all entries. For a shorter hand calculation use $K_0=1$, $K_1=21-2j$ and
$$
\ell K_\ell=(21-2j)K_{\ell-1}-(23-\ell)K_{\ell-2}\quad(\ell\ge2).
$$
The recurrence follows by differentiating $(1-x)^j(1+x)^{21-j}$, whose $x^\ell$ coefficient is $K_\ell(j)$.

| Polynomial | Minimum | Minimizing $j$ | $F(0)$ | $F(19)$ | $F(20)$ | $F(21)$ |
|---|---:|---:|---:|---:|---:|---:|
| I | 38060 | 3 | $-971$ | 4539 | $-611$ | 9823 |
| II | 1760 | 8 | $-6478576$ | 143516 | $-763008$ | 1155140 |
| III | 5940 | 4 | $-2323796$ | 784549 | $-160196$ | 15613 |
| IV | 880 | 4 | $-65355104$ | 1424246 | 12593168 | 21022366 |

Put $\Delta_j=q_j-f(j)$ and $x_+=\max(x,0)$. Subtract $f(0)$ for the unique empty word. Weight 19 contributes at most $10(\Delta_{19})_+$. Weight 20 contributes exactly $A_{20}\Delta_{20}$ to the correction. When $A_{20}$ is unknown, use $(\Delta_{20})_+$. Weight 21 needs no correction because $F(21)>0$. Adding these terms to $(a2^d+pO)/S$ gives Table 3.

| $d$ | $A_{20}$ | $O$ | Polynomial | Upper bound |
|---|---:|---:|---|---:|
| $\le10$ | either | either | I | $2706563/2730000$ |
| 11 | 0 | 1024 | II | $610223/625000$ |
| 11 | 0 | 0 | III | $1137493/2500000$ |
| 11 | 1 | 1024 | IV | $522591089/525000000$ |
| 11 | 1 | 0 | III | $14864191/26250000$ |

For example, the fourth row uses $q_{19}=1/70$ and $q_{20}=2/21$. Its bound is
$$
\frac{2048(24054)-1024(11768)+65355104}{10^8}
+10\left(\frac1{70}-\frac{1424246}{10^8}\right)
+\frac2{21}-\frac{12593168}{10^8}
=\frac{522591089}{525000000}.
$$
Every entry in Table 3 is less than 1, so a strong ordering exists in every case.

Run the standard-library check from the conjecture folder with `python -B scripts/check_binary_intervals.py`. It checks all five bounds and prints `PASS: all five binary interval bounds`. The Lean theorem verifies the arithmetic for polynomial I. [Python verifier](../scripts/check_binary_intervals.py) · [Lean statement](../lean/GroupSequencing/BinaryIntervalBoundStatement.lean)

**AI use.** I set the task. GPT-6.2 Astra derived the certificates, wrote the proofs and implemented the exact checks.
