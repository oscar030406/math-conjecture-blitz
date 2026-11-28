[简体中文](logarithmic-obstruction.zh-CN.md)

# A logarithmic test for a minimal obstruction

Let $A$ be a set of $n$ distinct nonzero elements of a finite abelian group $G$. A strong ordering has no nonempty proper interval of sum zero. A weak ordering has distinct nonempty prefix sums. Write $s=\sum A$. A set $D$ is dissociated if its subsets have distinct sums. All logarithms here are natural.

**Theorem.** Suppose $D\subseteq A$ is dissociated and $r=|D|\ge10^8\log(n+1)$. Put $R=A\setminus D$. If $R$ is empty, then $A$ has a strong ordering. The same holds if some $x\in R$ differs from $s$ and $R\setminus\{x\}$ has a weak ordering. In particular, every inclusion-minimal counterexample has dissociated dimension less than $10^8\log(n+1)$.

The last assertion follows because distinct elements of $R$ cannot all equal $s$. If $R=\{s\}$, then $\sum D=0$, contradicting dissociation. The required weak ordering of the proper subset follows from minimality. The theorem reduces the conjecture to sets of logarithmic dissociated dimension with an explicit constant. It also applies when the weak ordering used in the hypothesis is known by another argument.

Kuang and Wang prove the strong conclusion for every set with dissociated dimension at least $C(\log n)^2/\log\log n$ in their Thm. 1.8. Their AI declaration, after Section 8, mentions an asymptotically sharp refinement of Thm. 1.8 that the paper does not present. We use their idea of inserting paths into a random permutation of $D$, together with the Fourier argument in their Lem. 3.4. The extra input here is a weak ordering of a specified smaller set. It lets us use a bounded number of inserted paths. [Kuang and Wang, Sections 3 and 4 and the AI declaration](https://arxiv.org/html/2610.34424v1)

## Few vertices admit a short random return

We bound the number of displacements that make a given path meet the first few steps of the random part. This will let us modify both ends of a bounded number of paths.

Put $t=\lceil6\log(n+1)\rceil$. For a finite vertex set $P$ and $z\in G$ define
$$
 L(z,P)=\sum_{j=1}^{t-1}\Pr(z-U_j\in P),
$$
where $U_j$ is the sum of a uniform $j$-subset of $D$. A singleton contributes at most $1/r$. Indeed, for a specified sum there is at most one subset at all sizes combined and each allowed size has at least $r$ subsets. Put $\eta=1/200$. We claim that for $|P|\le n+1$,
$$
             |\{z:L(z,P)>\eta\}|< |P|/20                       \quad (1)
$$
whenever $P\ne\varnothing$.

Here are details of the Fourier estimate. Use counting measure in $G$ and the uniform measure on its character group. For a character $\chi$, the multiplier of the average for size $j$ is the elementary symmetric polynomial of degree $j$ on the $r$ numbers $\overline{\chi(d)}$, divided by $\binom rj$. Set $a=10^{-3}$. Suppose $|\sum_{d\in D}\chi(d)|\le ar$. On the circle of radius $\rho=j/(ar)$, the arithmetic-geometric mean inequality bounds the absolute value of the generating product by
$$
 (1+2a\rho+\rho^2)^{r/2}\le \exp(ar\rho+r\rho^2/2).
$$
Cauchy's coefficient bound and $\binom rj\ge(r/j)^j$ now give a multiplier at most
$$
 \left[a\exp\!\left(1+\frac{j}{2a^2r}\right)\right]^j
 \le (0.0029)^j .
$$
Here $t/r\le7\cdot10^{-8}$, so $j/(2a^2r)\le0.035$. For $j=1$ the multiplier is bounded directly by $a$. Adding the geometric bound from $j=2$ onwards gives less than $0.001009$.

The fraction of exceptional characters is at most $4\exp(-a^2r/8)$. For each of $\omega=1,-1,i,-i$, the product $\prod_{d\in D}(1+\theta\operatorname{Re}(\omega\chi(d)))$ has mean one over the characters. Upon expansion every nonconstant term has a nonzero signed sum of distinct elements of $D$. Take $\theta=a/(2\sqrt2)$. For an exceptional character one of the four real parts of the whole sum exceeds $ar/\sqrt2$. Since $\log(1+u)\ge u-u^2$ for $|u|\le1/2$, the corresponding product exceeds $\exp(a^2r/8)$. Markov's inequality proves the fraction bound.

On the exceptional characters the full multiplier is at most $t$. Parseval's identity and the bound $|\widehat{\mathbf1_P}|\le |P|$ yield
$$
 \sum_{z\in G}L(z,P)^2
 \le |P|\bigl[0.001009^2+4t^2|P|e^{-a^2r/8}\bigr]
 < |P|\eta^2/20 .
$$
Indeed $a^2r/8\ge12.5\log(n+1)$, $t\le n$, and the assumptions imply $n\ge100$. This proves (1).

## Cutting and extending the supplied path

We prepare paths whose two ends satisfy the estimate needed at the adjacent random steps. Reserve $x\ne s$ as the first one-term block. In a weak ordering of $R\setminus\{x\}$, reserve its first color as another one-term block if it exists. The vertices after this first color are distinct. Thus all remaining colors of $R$ occur in one simple open path. Let its length be $H$. If $H<1024$, put each of its colors in a separate block. We then have at most $1025$ blocks and both end potentials of every block are at most $1/r$.

Suppose $H\ge1024$. Divide the path into eight consecutive paths of lengths differing by at most one. Write $P_i$ for the vertex set of part $i$, translated to start at zero, and $v_i$ for its endpoint. A vertex $z\in P_i$ is good when $L(z,P_i)\le\eta$ and $L(-z,-P_i)\le\eta$. By (1) fewer than $2|P_i|/20$ vertices fail. Each such vertex meets at most two edges. Call an edge available if both ends are good and it is neither the first nor the last edge of the part. Each part, of length $\ell_i$, has at least $\ell_i-2-4(\ell_i+1)/20$ such edges. There are more than $0.77H$ available edges altogether.

First remove one available edge of each part and reserve its color as a one-term block. Next choose a color to prepend at the original start of each part and one to append at its original end. For each choice remove a new available edge from a different part and use its color. For prepending $c$ require $0\notin c+P_i$ and $L(0,c+P_i)\le\eta$. For appending $c$ impose these requirements on $c+(v_i-P_i)$. This reflection is the vertex set of the reversed part. At most $1.05(\ell_i+1)$ colors violate the two requirements by (1) and translation. Excluding the whole recipient part and the at most 23 edges selected earlier still leaves a choice since $\ell_i\le H/8+1$. All selected colors are distinct.

After these cuts omit empty pieces. Attach the chosen colors at their prescribed original ends. The preliminary cut ensures that no piece has two original ends. Each new piece is an open simple path. For example, on prepending $c$, the old vertices become a subset of $c+P_i$ and they avoid the new starting vertex zero. At this new start the potential towards its other vertices is at most $\eta$. At the opposite cut the reversed path acquires only one extra vertex. The good-vertex bound there increases by at most $1/r$. The reversed argument treats an appended color. On an unextended piece a cut at $z$ bounds the forward potential by $L(z,P_i)$ and the reverse potential by $L(-z,-P_i)$, at the corresponding ends. In these statements the potential of a path at its start means $L(0,V)$ where $V$ is its set of nonempty prefix vertices relative to that start. Removing a vertex can only decrease $L$.

The 24 cuts leave at most 32 pieces. The eight preliminary singletons and the first two reserved colors give at most 42 blocks in all. Every block and its reversal have start potential at most $\eta+1/r$. In both the small and the large case the first block is $(x)$.

## Inserting the blocks into a random ordering

Here we exclude every possible length of a zero-sum interval to finish the theorem. Denote the blocks in any order starting with $(x)$ by $B_1,\ldots,B_q$. Choose a uniform permutation $\pi$ of $D$. Put $B_i$ immediately before position $1+(i-1)(t+1)$ of $\pi$. The assumptions give $q(t+1)<r/2$, so the last $t$ positions have no inserted block. For an interval of the resulting word let $h$ denote the number of its steps from $D$.

For $h=0$ the interval lies in a simple path. For $h=r$ a proper interval containing all the random positions starts after $x$ and has sum $s-x\ne0$. For $1\le h<t$ an interval meets at most one inserted block. An interval using one side of this block and $h$ random steps can vanish only if a sum of a specified $h$-set of positions equals the negative of a vertex of the block or of its reversal. Summing over $h$ and both sides costs at most $2q(\eta+1/r)$ in the large case and $2q/r$ in the small case. A walk using random steps on both sides of a block must use the whole block, and there are at most $q(h-1)$ choices of its random positions. Dissociation gives failure probability at most $1/\binom rh$ for each. An interval consisting solely of steps of $D$ is already safe.

For $t\le h\le r-t$, the endpoints may lie anywhere in the word. There are at most $n(n+1)/2$ intervals in total. For each, the sum of the steps outside $D$ is fixed and the $h$ random positions form a uniform subset of $D$. Their total failure probability is at most $n(n+1)/(2\binom rt)$.

Finally let $h=r-j$ with $1\le j<t$. The omitted $j$ random positions are an initial segment and a terminal segment. The interval includes all inserted blocks after $B_1$, because the second block follows $t+1$ random steps and the last $t$ random positions have no inserted block. If the interval excludes $x$, the omitted random steps must sum to $s-x$. If it includes $x$, it starts at the first position, and they must sum to $s$. There are at most $j+2$ fixed choices of a position set and its target. This costs at most $(j+2)/\binom rj$.

For $1\le j<t$ the successive binomial coefficients grow by a factor at least four as $r\ge5t$. Thus the two sums with numerators $q(h-1)$ and $j+2$ are at most $2q/\binom r2$ and $6/r$, respectively. Also $\binom rt\ge(r/t)^t\ge(n+1)^6$. Adding these estimates to the local failure probability gives a number less than one. In the large case $2q\eta\le84/200$, and in both cases $q\le1025$ and $r>10^8$. A strong ordering exists.

## Bounding the group generated by a minimal counterexample

The dimension bound also reduces the group orders required in a finite search. Write $d=\dim_{\mathrm{diss}}(A)$ and choose a dissociated $d$-element set $D$. Every element of $A$ is a signed sum of distinct elements of $D$. Indeed, adjoining an element outside a maximal dissociated set creates a signed relation whose coefficient on the new element is $1$ or $-1$. Write these coefficient vectors as the rows of an $n$ by $d$ matrix $C$, using the standard unit vectors for the elements of $D$. Then $C$ has rank $d$.

Let $M$ have as its rows the indicators of proper zero-sum subsets. For a minimal counterexample these rows span the full rational space of dimension $n$, by the integer-height argument. Hence $MC$ has rank $d$. Each of its entries has absolute value at most $n$, and each row is an integer relation among the elements of $D$. The $d$ independent rows selected from $MC$ generate a sublattice of index at most $(n\sqrt d)^d$, by Hadamard's inequality. The subgroup generated by $A$ is a quotient of this lattice's ambient group modulo those rows. Its order is therefore at most $(n\sqrt d)^d$ with $d<10^8\log(n+1)$. [Integer-height argument, Theorem 2](minimal-obstructions.md)

The command <code>python -B scripts/check_logarithmic_obstruction.py</code> checks the numerical inequalities with rational arithmetic. Its worked example starts with a weak ordering of 51 colors whose third prefix has sum zero. Eight preliminary cuts and 16 donor colors produce 26 blocks. The script inserts these blocks into a permutation of the dissociated set and checks the sums of all 22,577 proper intervals of the resulting 212-step word.

## A bound in terms of individual element orders

We can apply the subgroup bound to every subset of a prescribed set of $n$ colors. Define $L_n=\exp(1.5\cdot10^8\log^2(n+1))$. If every subset of the colors of order below $L_n$ has a strong ordering, then every subset of the original set has one. Indeed, an inclusion-minimal bad subset of size $k\le n$ would generate a group of order at most $(k\sqrt d)^d$, where $d\le k$ and $d<10^8\log(k+1)$. Its logarithm is strictly less than $1.5\cdot10^8\log^2(n+1)$. Each of its elements therefore lies in the part already covered.

In particular, if $p$ is the least prime divisor of the group order, every $n$-element set has a strong ordering whenever
$$
 n+1\le \exp\sqrt{\frac{\log p}{1.5\cdot10^8}} .
$$
Every nonzero element then has order at least $p\ge L_n$. This explicit condition applies to noncyclic groups as well. Costa and Della Fiore give the cyclic condition $n\le\exp(c(\log p)^{1/3})$ for an absolute $c>0$ and the same strong convention. [Costa and Della Fiore, Thm. 1.3](https://arxiv.org/html/2602.19989v1)

At small sizes the original determinant bound can give a smaller order cutoff. For example, fix a subgroup $K$ of order 29 in a finite abelian group and take any 40 colors, each either in $K$ or of order at least $2^{128}$. A minimal bad subset would generate a group of order at most $40^{20}<2^{128}$ by Hadamard's inequality on its zero-subset rows. It would then lie entirely in $K$, whose subsets have been verified. This also proves strong orderability for all subsets of these 40 colors. [Determinant proof](minimal-obstructions.md) · [Small-group verification](large-set-notes.md)

**AI use.** I set the task. GPT-6.2 Astra derived the estimate for translations, the modification using edges of the supplied path and the group-order bound. A second GPT-6.2 Astra agent checked the proof and improved the constant to $10^8$, and wrote the numerical check and the 51-color example.
