# Strong orderings in $P\times C_2$ for odd-order $p$-groups $P$

[中文版](index-two-orders.zh-CN.md)

**Theorem.** Let $p$ be an odd prime and $P$ a finite abelian $p$-group. Every set of 10, 11 or 12 distinct nonzero elements of $P\times C_2$ has an ordering in which every nonempty proper consecutive block has nonzero sum. The sum of the whole set may be zero.

Costa, Della Fiore, Ollis and Rovner-Frydman used a polynomial for a prescribed word in the quotient to prove this result for $P=C_p$. We use the same polynomial with formal coordinates for $P$. Two integer coefficients suffice for each of 27 distributions of the elements between the two cosets. [Costa et al., §§2–3](https://arxiv.org/html/2203.16658v2#S2) · [Formal coordinates and the grid lemma](primary-coefficients.md)

## Up to two elements outside $P$

Let $A$ be the input set, $k=|A|$, and identify $P$ with $P\times\{0\}$. Write $w=|A\setminus P|$ and $B=A\cap P$. For $w=0$, the theorem for $p$-groups applies directly. The three coefficient gcds, in order of increasing $k$, are $1,4,8$. For $w=1,2$ we use Alspach and Liversidge's theorem that every set of at most nine distinct nonzero elements of an abelian group has a strong ordering. If such a set has nonzero sum, **every** nonempty block in that ordering has nonzero sum, including the full block. [Primary-group coefficients](primary-coefficients.md) · [Alspach and Liversidge, §5, result 5.2](https://doi.org/10.26493/2590-9770.1291.c54)

If $w=1$, let $u$ be the outside element and put $r=\lfloor|B|/2\rfloor$. Choose $r-1$ elements of $B$, then add one more to form $L$. At least three choices remain, and they give distinct sums. Choose one for which $\sum L$ avoids both $0$ and $\sum B$. The sets $L$ and $B\setminus L$ have nonzero sums and at most six elements each. Order them strongly and put $u$ between them. Every block through $u$ has nonzero image in $C_2$. Every other nonempty block lies in one of the two ordered sets.

If $w=2$, call the outside elements $u,v$. Choose $a\in B$ different from $\sum B$ and $\sum A$. Then $B\setminus\{a\}$ has nonzero sum and $k-3\le9$ elements. Use the order $u$, a strong ordering of $B\setminus\{a\}$, then $v,a$. Blocks containing one outside element have nonzero image in $C_2$. The only proper block containing both is the prefix ending at $v$, of sum $\sum A-a\ne0$. The other nonempty blocks lie within $B\setminus\{a\}$ or consist of $a$.

## The two coefficients for each remaining distribution

Choose a binary word $h_0,\ldots,h_{k-1}$ with $w$ ones. Fix distinct elements from the appropriate cosets at the positions specified in a certificate. Let $D$ be the set of free positions, with a variable $X_i$ for each $i\in D$. Let $b_h$ be the number of free positions of label $h$. Use the polynomials
$$
V=\prod_{\substack{i,j\in D,\ i<j\\ h_i=h_j}}(X_j-X_i),
\qquad
S=\prod_J\left(\sum_{i\in J\cap D}X_i\right).
$$
The product for $S$ ranges over intervals of lengths 2 through $k-1$ whose labels have even sum. Each such interval contains a free position in every certificate. Put $U=\prod_{i\in D}X_i^{b_{h_i}-1}$. Specify a monomial $M$ such that $\deg(VSM)=\deg U$, and let $c$ be the coefficient of $U$ in $VSM$.

If $p\nmid c$, a strong ordering realizes the word. To see this, take the scalar formal coordinates of the elements of $P$ in the maximal ideal of a local ring of residue characteristic $p$. Replace each interval sum by its formal sum, including the fixed kernel coordinates. Modulo the maximal ideal, those constants vanish and the linear part is the displayed sum of free variables. The degree-$\deg U$ part of the resulting product modulo the ideal is therefore $VSM$ modulo $p$. Apply the grid lemma with the $b_h$ remaining kernel coordinates from coset $h$ at each of its free positions. It gives a nonzero evaluation. The factor $V$ makes every free element occur exactly once. The interval factors exclude zero blocks with even label sum. All other proper blocks either have nonzero image in $C_2$ or consist of a single nonzero element. [Grid lemma and transfer to a prescribed quotient word](primary-coefficients.md)

The table gives the gcd of the two certificate coefficients for each $w\ge3$, read from left to right. Each gcd is a power of two, so at least one coefficient in every pair is nonzero modulo the given odd prime. This proves the theorem. [Words, fixed positions, multipliers and coefficients](../scripts/index_two_coefficients.py)

| $k$ | Gcd for $w=3,\ldots,k$ |
|---|---|
| 10 | $1,1,1,1,1,1,1,1$ |
| 11 | $1,1,2,4,2,4,2,1,1$ |
| 12 | $1,2,2,2,2,8,1,1,2,2$ |

## Recomputing the coefficients

For each free coset of size $b$, use the integer grid $E_b=\{j-\lfloor b/2\rfloor:0\le j<b\}$ in increasing order. Apply the Lagrange coefficient formula at every free position to extract $U$. The Vandermonde vanishes on assignments with a repeated entry in one coset. For a permutation $\sigma$ of $E_b$ its contribution from the Vandermonde and the interpolation denominators is
$$
\frac{\operatorname{sgn}(\sigma)}{(-1)^{\binom b2}\prod_{j=1}^{b-1}j!}.
$$
Indeed the grid Vandermonde is $\prod_{j=1}^{b-1}j!$, and the product of all interpolation denominators is $(-1)^{\binom b2}$ times its square. Sum the integer values of $SM$ over the permutations of both grids with these factors.

For example, take the word $0110010001$, number positions from zero, fix position 1 and take $M=1$. The free cosets have sizes six and three. The target $U$ has exponent five at the six positions labelled zero and exponent two at the three free positions labelled one. The grid sum gives $-263$. Direct multiplication, discarding monomials that exceed any exponent of $U$, gives the same value. The second coefficient for this distribution is $-144$, coprime to $-263$.

Run the following command from the conjecture folder with Python 3.10 or later. It checks all 54 coefficients and the direct multiplication example in about three seconds on one CPU. The last line reports **PASS: 54 coefficients in 27 profiles**. [Verification program](../scripts/index_two_coefficients.py)

~~~text
python -B scripts/index_two_coefficients.py
~~~

**AI use.** I set the task. GPT-6.2 Astra developed the block constructions, found the integer coefficients and checked them by grid summation.
