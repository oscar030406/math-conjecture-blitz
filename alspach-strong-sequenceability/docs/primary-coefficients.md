# Strong orderings in finite abelian $p$-groups

[中文版](primary-coefficients.zh-CN.md)

Every set of **10** distinct nonzero elements in a finite abelian $p$-group has a strong ordering, for every prime $p$. At sizes **11 and 12**, the same conclusion holds for every odd prime, including $p=3$. A strong ordering has no nonempty proper consecutive block of sum zero. Its full sum may be zero. The proof uses integer coefficients and works for arbitrary rank and exponent.

## A coefficient criterion

For $k\ge2$, put $M=\binom{k}{2}$ and define
$$
\Delta(X)=\prod_{i<j}(X_j-X_i),\qquad
I_k(X)=\prod_{\substack{1\le a<b\le k\\(a,b)\ne(1,k)}}
                 (X_a+\cdots+X_b),\qquad P_k=\Delta I_k .
$$
The degree of $P_k$ is $D=2M-1=k(k-1)-1$. For each $j$, let $c_{k,j}$ denote the coefficient with exponent $k-2$ at position $j$ and exponent $k-1$ elsewhere. These are exactly the degree-$D$ monomials with every exponent at most $k-1$. Write $g_k=\gcd(c_{k,1},\ldots,c_{k,k})\ge0$.

**Theorem.** If $p\nmid g_k$, every set of $k$ distinct nonzero elements in a finite abelian $p$-group has a strong ordering.

**Scalar coordinates.** Let the group have $r$ cyclic factors and exponent $p^e$. It embeds in $(\mathbb Z/p^e\mathbb Z)^r$. Take the unramified extension $K/\mathbb Q_p$ of degree $r$, with ring of integers $\mathcal O_K$. Its uniformizer is $p$ and $\mathcal O_K$ is free of rank $r$ over $\mathbb Z_p$. Choose the Lubin–Tate formal group $F$ associated to $f(T)=pT+T^{p^r}$. The hypotheses are $f(T)\equiv pT\bmod T^2$ and $f(T)\equiv T^{p^r}\bmod p$. Its $p^e$-torsion, with addition $F$, is isomorphic as an $\mathcal O_K$-module to $\mathcal O_K/p^e\mathcal O_K$. Thus its additive group contains the given group. The finitely many torsion coordinates lie in the maximal ideal $\mathfrak m$ of the ring of integers of some finite extension $L/K$. Write $z(a)$ for the coordinate of $a$. Then $z(0)=0$ and $z(a+b)=F(z(a),z(b))$. [Lubin and Tate, *Formal Complex Multiplication in Local Fields*, Theorems 1 and 2(b)](https://math.bu.edu/people/jsweinst/AWS/Files/LubinTateFormalCMinLocalFields.pdf)

**Grid lemma.** Let $R$ be a complete discrete valuation ring with maximal ideal $\mathfrak m$. For a multi-index $\alpha$, choose $\alpha_i+1$ distinct points $E_i\subset\mathfrak m$ in each coordinate. A series $H\in R[[X_1,\ldots,X_k]]$ whose coefficient of $X^\alpha$ is a unit is nonzero somewhere on $\prod_i E_i$.

To prove the lemma, for a set $E$ of size $m+1$ use the divided difference
$$
L_E(h)=\sum_{z\in E}\frac{h(z)}{\prod_{y\in E,\ y\ne z}(z-y)}
$$
in the fraction field of $R$. The partial fractions of $1/\prod_{y\in E}(T-y)$, expanded at infinity, give $L_E(T^a)=0$ for $a<m$ and $L_E(T^m)=1$. For $a>m$, the value is the coefficient of $u^{a-m}$ in $\prod_{y\in E}(1-yu)^{-1}$, so it lies in $\mathfrak m^{a-m}$.

Apply the product of these functionals to successive total-degree truncations of $H$. Only monomials $X^\beta$ with $\beta_i\ge\alpha_i$ for every $i$ contribute. The contribution in degree $|\alpha|$ is the coefficient of $X^\alpha$. Contributions in degree $N>|\alpha|$ lie in $\mathfrak m^{N-|\alpha|}$. The limit has nonzero residue. The evaluations of the truncations also converge on this finite grid, and all denominators are fixed and nonzero. The limit therefore equals the functional applied to $H$. This proves the lemma.

**Proof of the theorem.** Replace each linear interval factor in $P_k$ by the corresponding iterated formal sum under $F$. Its linear part is the original interval sum. The resulting series has no terms below degree $D$ and its degree-$D$ part is $P_k$. Choose $j$ with $p\nmid c_{k,j}$ and let $\alpha$ be its exponent vector. On a given set $A$, use $E_i=z(A)$ for $i\ne j$ and omit any one point at $j$. The grid lemma gives a nonzero value. The Vandermonde forces distinct entries, so this tuple uses $A$ exactly once. Each formal interval factor then excludes a zero block of length 2 through $k-1$. The elements of $A$ exclude zero singleton blocks. This proves the theorem.

For an 11-element zero-sum set in a 2-group, removing any $a$ gives a strong ten-step path of sum $-a\ne0$, and appending $a$ closes it at zero for the first time.

## Computing all $k$ coefficients together

Take an ordered grid $T=(t_1,\ldots,t_k)$ of distinct integers and write $V=\prod_{a<b}(t_b-t_a)$. Use $T$ at every coordinate except $j$, where the grid omits $t_k$. Apply the same divided differences over $\mathbb Q$ to the homogeneous polynomial $P_k$. Since its degree equals the sum of the grid degrees, the functional gives exactly $c_{k,j}$. Repeated entries give zero. Writing $t_\sigma=(t_{\sigma(1)},\ldots,t_{\sigma(k)})$, one obtains
$$
c_{k,j}=\frac{(-1)^M}{V}\sum_{\sigma\in S_k}
          \operatorname{sgn}(\sigma)\,(t_{\sigma(j)}-t_k)\,I_k(t_\sigma).
$$
Indeed the product of all full-grid denominators is $(-1)^M V^2$. Removing $t_k$ from slot $j$ multiplies the reciprocal denominator by $t_{\sigma(j)}-t_k$. This factor is zero for the excluded tuples. The Vandermonde numerator equals $\operatorname{sgn}(\sigma)V$, which cancels one copy of $V$.

For example, at $k=3$ take $T=(-1,0,1)$. Only $(-1,0,1)$ and its reversal give nonzero interval products, both equal to $-1$. With $M=3$ and $V=2$ the formula gives $(-1,0,1)$ for the three coefficients.

The computation below takes $t_i=i-1-\lfloor k/2\rfloor$. Reversing the variables preserves $I_k$ and changes $\Delta$ by $(-1)^M$, so $c_{k,k+1-j}=(-1)^M c_{k,j}$. The table lists one half, including the central zero at $k=11$.

| $j$ | $k=10$ | $k=11$ | $k=12$ |
|---:|---:|---:|---:|
| 1 | 595372941856 | −18128730243333160 | 18030683474081274074352 |
| 2 | 1404671795722 | −46383022877233608 | 9941447271978196514328 |
| 3 | 1785841044600 | −62877022087095400 | 3429592461398589473288 |
| 4 | 1435120776421 | −57459841633650484 | −4517853022693520031664 |
| 5 | 546395688803 | −34044143637986360 | −11442335968771249975176 |
| 6 | — | 0 | −15441534215993290055128 |
| $g_k$ | 1 | 4 | 8 |

The ten-term column agrees with Hicks, Ollis and Schmitt's Table 1. For 11 and 12 terms Costa, Della Fiore, Ollis and Rovner-Frydman published the first two coefficients in their proof for groups of prime order. At $k=12$ those two coefficients have gcd 24. The third is $2\bmod 3$, so the transfer theorem also applies to 12 elements in arbitrary finite abelian 3-groups. Run `python -B scripts/primary_coefficients.py` from the conjecture folder to reproduce the table. [Hicks, Ollis and Schmitt, Table 1](https://community.middlebury.edu/~jschmitt/papers/HicksOllisSchmitt2018.pdf) · [Costa et al., §3, result 3.1](https://arxiv.org/html/2203.16658#S3) · [Computation](../scripts/primary_coefficients.py)

## Prescribing quotient coordinates

Let $P$ be a $p$-subgroup of a finite abelian group $G$ and put $B=G/P$. Prescribe a word $b_1,\ldots,b_k$ containing the images of the input elements in $B$ with their multiplicities $m_b$. In $P_k$ retain a Vandermonde factor only between positions with the same label $b_i=b_j$. Retain an interval factor only when its labels sum to zero in $B$. Call the resulting polynomial $P_b$. Costa and coauthors use this polynomial for the direct product of a prime cyclic group and a cyclic quotient. [Costa et al., §2, formula for the quotient word](https://arxiv.org/html/2203.16658#S2)

If $P_b$ has a monomial of total degree $\deg P_b$ with coefficient prime to $p$ and exponents $\alpha_i\le m_{b_i}-1$, a strong ordering realizes the word. Choose a representative $r_b\in G$ of each label. At slot $i$ take $\alpha_i+1$ distinct coordinates $z(a-r_{b_i})$ from that fiber. For a retained interval $J$, the offset $c_J=\sum_{i\in J}r_{b_i}$ belongs to $P$. Its formal interval factor is $F(z(c_J),F_J(X))$, where $F_J$ is the iterated formal sum. The constant $z(c_J)$ lies in $\mathfrak m$. After reduction modulo $\mathfrak m$ this factor equals the reduction of $F_J(X)$ because $F(0,Y)=Y$. Thus the degree-$\deg P_b$ part of the reduced product is $P_b$ modulo $p$. The chosen coefficient is a unit, so the grid lemma applies even if offsets produce lower-degree terms. Distinctness within each fiber gives a permutation of that fiber. Every omitted interval of length 2 through $k-1$ has nonzero sum in $B$.

For example, take $G=\mathbb Z/8$, $P=2G$, and $A=\{1,2,3,4,6\}$. The quotient word $(0,1,0,0,1)$ has a coefficient $-1$ in the allowed range by Example 2.2 of Costa et al. With representatives 0 and 1, positions 2 through 5 have offset 2 in $P$. The ordering $(2,1,4,6,3)$ realizes this word and has partial sums $(2,3,7,5,0)$. [Costa et al., Example 2.2](https://arxiv.org/html/2203.16658#S2)

**AI use.** I set the task. GPT-6.2 Astra developed the formal-group transfer and the permutation sum, checked the sources and prepared the computation.
