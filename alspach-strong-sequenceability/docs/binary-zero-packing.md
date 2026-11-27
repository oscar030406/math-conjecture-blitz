# Strong orderings and disjoint zero-sum subsets

[中文版](binary-zero-packing.zh-CN.md)

A strong ordering of a finite set of distinct nonzero vectors has no nonempty proper consecutive block with sum zero. Write $\nu(A)$ for the maximum number of pairwise disjoint nonempty zero-sum subsets of $A$, and $r(T)$ for the dimension of the span of $T$.

**Theorem 1.** Over any field, a set of at least $42$ vectors has a strong ordering if $|T|\le3r(T)$ for every $T\subseteq A$.

**Theorem 2.** In a vector space over $\mathbb F_2$, every finite set $A$ with $\nu(A)\le4$ has a strong ordering.

For example, in each of four disjoint parts of a basis take $m\ge2$ basis vectors and their sum. Within each part only the full set of $m+1$ vectors sums to zero. Thus the union has packing number four for every $m$. Theorem 2 also applies when different minimal zero-sum subsets overlap.

## Three independent blocks

We prove Theorem 1 by controlling all possible intersections between the paths of two blocks in one sum. The matroid partition theorem gives three independent blocks. If one has at least two more elements than another, move an element of the larger block outside the span of the smaller into the smaller block. The sum of the squares of the sizes decreases. The three final sizes differ by at most one, so each is at least 14. [Edmonds, Theorem 1](https://doi.org/10.6028/jres.069b.004)

Each block has nonzero sum. We need both adjacent pairs of block sums to have nonzero sum. A choice of middle block achieves this unless the sums are $a,-a,a$ up to permutation. In this case, exchange elements between the two blocks with sum $a$, preserving independence. To obtain such an exchange, cap the matroid rank at the size of the larger block and extend the smaller block to a basis with elements of the larger one. Symmetric basis exchange now replaces a chosen original element of the smaller block by an element of the larger outside the extension. Distinct vector values give a nonzero difference $\delta$. The order of block sums $a+\delta,-a,a-\delta$ has the required property. Thus the four boundary vertices are distinct except for a possible global endpoint coincidence. [Brualdi, Theorem 2](https://doi.org/10.1017/S000497270004140X)

Order the elements of each block independently and uniformly. A nonempty proper subset $J$ of a block of size $p$ appears as a prefix with probability $p_J=1/\binom p{|J|}$. Independence makes the subset sums within a block distinct. Hence each of the two boundary vertices outside a block contributes at most $1/p$ to the probability of a collision with its interior.

For two blocks of sizes $p,q$ starting at vertices $u,v$, an interior collision requires $u+\sum J=v+\sum K$. Each subset has at most one partner. Cauchy–Schwarz on these pairs bounds the sum of their collision probabilities by
$$
 \sum_{(J,K)} p_J p_K
 \le\sqrt{S_p S_q},\qquad S_m=\sum_{j=1}^{m-1}\binom mj^{-1}.
$$
Indeed, the sum of $p_J^2$ over all size-$j$ subsets is $1/\binom pj$. The recurrence $S_{m+1}=((m+2)S_m+2)/(2m+2)$ follows from binomial symmetry. Since $S_m>2/m$ for $m\ge4$, the sequence decreases on this range. The total risk from the three block pairs and six boundary comparisons is at most
$$
              3S_{14}+6/14=3(4187/24024)+6/14=7619/8008<1 .
$$
Some order has no forbidden collision. This proves Theorem 1.

## A short binary relation in a counterexample

The proof of Theorem 2 starts by deleting a zero-sum set of at most four vectors. We establish its existence here. Represent each subset of $A$ by its binary indicator. The indicators of zero-sum subsets form a linear code. If it has no word of weight one through four, the radius-two Hamming balls around its words are disjoint.

Take $N=|A|\ge5$. A given subset of size $j$ is a consecutive block in a uniform order with probability $w_j=(N-j+1)/\binom Nj$. Give each vertex of size $j$ in the Boolean cube mass $(\alpha-\beta j)/\binom Nj$, where
$$
 U=(N^2+5N+10)/2,\quad V=U+2(N+4),\quad
 \beta=1/V,\quad \alpha=(N+1-\beta N(N+4))/U.
$$
All masses are positive since $UV(\alpha-N\beta)=U+(N+2)(N+4)$. For a center of size $2\le j\le N-2$, its ball has mass $w_j$. To check this, divide the masses with $\alpha=1,\beta=0$ by $1/\binom Nj$. For changes of size $0,+1,-1,+2,-2$ the five weights are
$$
 1+j(N-j),\quad j+1,\quad N-j+1,\quad
 \binom{j+2}{2},\quad\binom{N-j+2}{2}.
$$
Their sum is $U$, and multiplying each by the corresponding size change gives sum $(2j-N)(N+4)$. Substitution gives the claimed ball mass.

The entire cube has mass $M=(N+1)(N+2)/(2U)$. At size $N-1$ only the addition of two points is missing from the ball formula. This subtracts $\Delta=(N+1)(\alpha-(N+1)\beta)/2$ from $w_{N-1}$. There is at most one such zero-sum subset, whose missing vector must equal the total of $A$. The empty and full sets are not forbidden intervals. Thus disjointness bounds the expected number of forbidden intervals by $M+\Delta<1$, where
$$
       \frac{\Delta}{1-M}=\frac{(N+1)(N+2)}{N^2+9N+26}<1 .
$$
This gives a strong order whenever the code has no nonzero word of weight at most four. In particular every counterexample of size at least five contains the short zero-sum set required above.

## Removing three disjoint relations

Suppose Theorem 2 fails and take a counterexample minimal under inclusion. Its size $n$ is at least 54 by the binary theorem through size 53. Every proper subset still has packing number at most four and therefore has a strong order by minimality. For this reason the rank bound for minimal counterexamples applies to every $T\subseteq A$:
$$
                       n-2r(A)\ge |T|-2r(T).
$$
[Binary small-size theorem, Theorem 6](binary-lift.md) · [Rank bound, Proposition 3](independent-blocks.md)

By Theorem 1 some $T$ must violate $|T|\le3r(T)$. Choose a smallest such $T$, put $r=r(T)$ and write $|T|=3r+1$: if the excess were larger than one, deleting any element would preserve the violation. Since $2^r-1<3r+1$ for $r\le3$, we have $r\ge4$. The rank bound gives $r(A)\le R=\lfloor(n-r-1)/2\rfloor$.

Delete the short zero-sum set and enough other vectors for a total of four deletions. Keep $3r-3$ of the surviving vectors of $T$ for the next two deletions. On these local vectors, delete a shortest nonempty zero-sum subset, and repeat on the remaining local vectors. If the two shortest lengths have upper bounds $d_1,d_2$, discard extra local vectors at each stage to reach these two bounds. The three zero-sum sets are disjoint. The remaining $m=n-4-d_1-d_2$ vectors have packing number at most one. Their relation code has dimension at least $L=m-R$. Any nonzero codeword meets every other nonzero codeword, so restriction to its support is injective on the code. Its weight is therefore at least $L$.

For a binary code of length $b$, dimension $\ell\ge1$ and minimum distance $d$, we use
$$
 G(\ell,d)=\sum_{i=0}^{\ell-1}\lceil d/2^i\rceil\le b,\qquad
 \sum_{j=0}^{\lfloor(d-1)/2\rfloor}\binom bj\le2^{b-\ell}.
$$
The second inequality counts disjoint balls. For the first, delete the support of a minimum word. The restriction map onto the remaining coordinates has kernel of dimension one, since every nonzero word supported inside the deleted coordinates has weight at least $d$ and hence uses that entire support. In each nonzero coset of the kernel, one of the two representatives uses at most $\lfloor d/2\rfloor$ of the deleted coordinates. The new minimum distance is at least $\lceil d/2\rceil$. Iteration gives the first inequality. In particular the global remainder must satisfy $G(L,L)\le m$ if $L>0$.

## Ruling out the density violation

For $r\ge24$, we can use $d_1=d_2=\lfloor8(r+4)/15\rfloor$. The local code dimension is at least the local length minus $r$. It is at least $2r-3$ before the first deletion and $2r-3-d_1>4$ before the second. With at least four dimensions, the first four Griesmer summands are at least $15d/8$ in total and each later term is at least one. This proves both distance bounds.

Now $m\ge n-4-16(r+4)/15$. From $n\ge3r+1$ and the bound on $R$ we obtain $L\ge(14r-109)/15>4$. Taking the first four terms of $G(L,L)$ gives $m\ge23L/8-4$, hence $15m\le23R+32$. Substituting the bounds on $m,R$ gives $7n\le9r+289$. As $n\ge3r+1$, this forces $r\le23$.

For $4\le r\le23$ take the largest distance allowed by the two code inequalities, first at length $3r-3$ with dimension $3r-3-r$, then at length $3r-3-d_1$ with dimension $3r-3-d_1-r$. Both dimensions are positive in the table. For each $r$ put $n_0=\max(54,3r+1)$. The last two columns give $G(L,L)-m$ at $n_0$ and $n_0+1$. For example, when $r=8$ the local lengths are 21 and 15. Both distances are at most six. At $n=54$ this leaves $m=38$, $R=22$, $L=16$ and $G(16,16)=42$, a contradiction by four.

| $r$ | $d_1$ | $d_2$ | $n_0$ | $n_0+1$ |
|---:|---:|---:|---:|---:|
| 4 | 4 | 5 | 7 | 6 |
| 5 | 4 | 4 | 8 | 10 |
| 6 | 4 | 4 | 11 | 10 |
| 7 | 4 | 5 | 9 | 11 |
| 8 | 6 | 6 | 4 | 3 |
| 9 | 6 | 6 | 4 | 9 |
| 10 | 6 | 6 | 10 | 9 |
| 11 | 6 | 6 | 10 | 11 |
| 12 | 6 | 8 | 6 | 5 |
| 13 | 8 | 8 | 3 | 5 |
| 14 | 8 | 8 | 6 | 5 |
| 15 | 8 | 8 | 6 | 7 |
| 16 | 8 | 8 | 8 | 7 |
| 17 | 8 | 10 | 5 | 7 |
| 18 | 8 | 10 | 7 | 8 |
| 19 | 10 | 10 | 6 | 7 |
| 20 | 10 | 10 | 11 | 12 |
| 21 | 10 | 10 | 13 | 14 |
| 22 | 10 | 12 | 12 | 13 |
| 23 | 10 | 12 | 15 | 16 |

Increasing $n$ by two increases $m$ by two and $L$ by one. Also $G(L+1,L+1)\ge G(L,L)+2$, by the increase of the first term and the addition of the last term. All positive margins therefore persist. This excludes every possible $T$ and proves Theorem 2.

Check 20 recomputes the exact three-block probability and all 40 margins. [Command and output](verification-structures.md)

**AI use.** I set the task. GPT-6.2 Astra derived the block and code bounds. Its height-and-torsion agent checked the inequalities independently.
