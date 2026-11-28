# A sufficient rank for a strong ordering

[中文版](high-rank-block-review.zh-CN.md)

Let $A$ be a set of $n$ distinct nonzero elements of a finite abelian group, and let $d$ be the minimum number of generators of $\langle A\rangle$. Write $h=\lfloor\log_2 n\rfloor+1$ and $l=\lceil\log_2 n\rceil$. The construction below gives a strong ordering whenever
$$
 d\ \ge\ hL+2,\qquad
 L=\max\{36,\,2l+\lceil\log_2(l+1)\rceil+3\}.
$$
A strong ordering has distinct vertices from the initial zero through the final sum, with the possible equality of the first and last vertices. Using every integer rather than powers of two in the density argument gives the further sufficient bound $d>(\ln 2)(\log_2 n)^2+O(\log n\log\log n)$. Section 5 gives a family showing the limitations of this particular probability estimate.

Kuang and Wang prove a stronger asymptotic result for individual sets. Their result numbered 1.8 requires dissociated dimension at least $C(\log n)^2/\log\log n$ for an unspecified absolute $C$ and gives a strong path or cycle. Lifting a basis of a prime-field quotient gives a dissociated subset, so their parameter is at least $d$. The purpose here is an explicit finite threshold and a sufficient condition for a quotient with repeated labels. Their AI declaration also records an asymptotically sharp refinement whose proof is outside that version. [Kuang and Wang, §1.2 and the AI declaration](https://arxiv.org/html/2610.34424v1)

## 1. Balanced independent blocks in a quotient

Choose a prime $p$ such that $V=\langle A\rangle/p\langle A\rangle$ has dimension $d$ over $\mathbb F_p$. Such a prime exists by the invariant factor decomposition. All subsets below consist of labelled elements of $A$ and their rank is the span dimension of their images. Thus equal projected labels remain distinct occurrences, and their dependence is recorded by rank.

For an integer $k\ge3$, choose $F\subseteq A$ maximizing $|F|-k\operatorname{rank}(F)$. It contains every occurrence in its span. In the quotient by this span write $B=A\setminus F$, $b=|B|$, and $\rho=d-\operatorname{rank}(F)$. Comparing $F$ to $F\cup X$ gives $|X|\le k\operatorname{rank}_{V/\langle F\rangle}(X)$ for all $X\subseteq B$. The matroid partition theorem therefore splits $B$ into $k$ linearly independent sets. If two sizes differ by at least two, move a vector of the larger set outside the span of the smaller set into the latter. The sum of the squares of the sizes decreases, so the final sizes are $m$ or $m+1$, where $m=\lfloor b/k\rfloor$. [Edmonds, Theorem 1](https://doi.org/10.6028/jres.069b.004)

## 2. Short intervals depend on two random permutations

Assume $m\ge36$. Permute each block independently and cut it into two parts of sizes $\lfloor m_i/2\rfloor,\lceil m_i/2\rceil$, where $m_i$ is its size. Read the first halves in the order $1,\ldots,k$, followed by the second halves in the same order. Let $T$ be the sum of all projected steps. We seek to avoid every nonempty proper linear zero-sum interval, which gives a strong ordering, including when $T=0$.

Consider the suffix of one half and the prefix of its neighbour, both nonempty and both proper parts of their blocks. For fixed sum $s$, the possible pairs of subsets $(U,W)$ satisfying $\sigma U+\sigma W=s$ form a matching. On each side independent vectors give different subset sums, including across different cardinalities. A prescribed subset of size $a$ occupies the specified end positions with probability $1/\binom{m_i}{a}$. Write $S_v=\sum_{a=1}^{v-1}1/\binom{v}{a}$. A crossing that contains no whole half uses at most $\lceil v/2\rceil-1$ steps from each participating block of size $v$. Summing the squared probabilities over these subset sizes costs at most $S_v/2$ by binomial symmetry. Independence and Cauchy–Schwarz bound the probability of any such match by $\sqrt{S_{m_i}S_{m_j}}/2\le3/(2m)$. Indeed $S_8=13/35<3/8$. Pascal's identity gives $S_{v+1}=((v+2)S_v+2)/(2v+2)$, which preserves $S_v\le3/v$ for $v\ge8$. A single prescribed nonempty proper prefix or suffix sum of a block is achieved by at most one subset and costs at most $1/m$, even allowing all lengths.

Make one bad event for each adjacent label pair on the cycle of $k$ labels. Include direct zero-sum intervals crossing either of its two occurrences which contain no full half. For the pair $k,1$ only the middle occurrence is a linear boundary. At the outer cut include complements containing no full half whose sum is $T$. Such a complement is either a suffix and a prefix meeting at the cut, or a single prefix or suffix there. Intervals within one half are independent and cannot sum to zero. These events cover every linear zero interval for which the interval or its complement contains no full half. Ordinary events cost at most $3/m$ and the event at $k,1$ costs at most $5/m$. Every event depends on two label permutations and has at most two neighbours in its dependency graph, including at $k=3$.

For $x=1/4$ we have $5/36< x(1-x)^2=9/64$. The symmetric local lemma gives positive probability that all local events are avoided. We also use its conditional form: for any local event $E_i$ and any subfamily of other events conditioned to be absent, its conditional probability is at most $x$. For completeness, prove this by induction on the size of the subfamily. Condition first on absence of the nonneighbours. Its independence from their joint event leaves $\Pr(E_i)$ unchanged. Divide by the conditional probability that its conditioned neighbours are absent. By the induction hypothesis each of these factors is at least $1-x$, and there are at most two. This proves the claimed bound and positivity by the chain rule.

## 3. The other intervals and the kernel

Take a proper interval for which it and its circular complement each contain at least one complete half. Count the complete halves on each side and take the smaller count $r$. If $r\le k-1$, this side meets at most $r+2\le k+1$ consecutive halves. A consecutive run of length at most $k$ has no repeated label. In a run of $k+1$ halves only its end labels repeat, and both ends must be partial when $r=k-1$. Thus any one full half on this side has its companion half wholly on the other side. If $r=k$, no half is cut and both sides comprise one full run of the $k$ labels. This also gives a separated pair of complete halves.

Fix a separated label $i$. Conditional on all other permutations, a zero sum requires that the sum on one of its halves take a single specified value. That half is a uniform subset of its prescribed size, and its block is independent. The conditional probability is at most $1/\binom{m}{\lfloor m/2\rfloor}$. Let $D$ be the event that all local events except the two touching $i$ are absent. It depends only on the other permutations. The preceding pointwise bound controls the probability conditional on $D$. The conditional form of the local lemma gives $\Pr(\text{all local events absent}\mid D)\ge(1-x)^2$. Hence conditioning on all local events being absent costs at most the factor $16/9$ in the bound for this interval. No independence between separated-interval failure events is used.

There are at most $b(b+1)/2-1\le b^2$ proper nonempty linear intervals. The projected ordering exists if
$$
 m\ge36,\qquad \binom m{\lfloor m/2\rfloor}>\tfrac{16}9 b^2 .
$$
We can replace $b$ by $n$ here. In particular $m\ge L$ suffices. To see this put $m'=2l+\lceil\log_2(l+1)\rceil+3$. Then $m'+1\le4(l+1)$ for $l\ge1$, so $\binom{m'}{\lfloor m'/2\rfloor}\ge2^{m'}/(m'+1)\ge 2n^2$. Central binomial coefficients increase with size. The case $n=1$ is immediate.

In the original group, start a simple path in $F$ and extend it as long as the new vertex is distinct from every previous vertex. A maximal path of $a$ steps leaves at most $a$ unused steps, since each unused value sends the end to a different earlier vertex. In particular the path is open, and at least half the remaining elements have been used. Repetition partitions $F$ into at most $h$ open simple paths. Provided $b-1\ge h$, insert these paths at distinct internal vertices of the projected ordering and lift all steps back to the original group. The projection is constant on an inserted path and its actual vertices are distinct there. Different internal vertices have different projections. Only the two overall endpoints can have the same projection, which permits the required endpoint equality. If $m\ge L$ and $b\ge km$ then there are enough internal vertices.

## 4. A finite rank test and its asymptotics

For any maximizing choices at $k,k'$, optimality at $k$ gives
$$
 k(\rho(k')-\rho(k))\le b(k')-b(k).
$$
Indeed the quantity being maximized equals $n-kd+k\rho-b$. When $k>n$ the maximizing flat consists of rank-zero elements, so $\rho(k)=d$ even if some original elements project to zero. For all $k$, the projected complement spans the quotient, giving $\rho(k)\le b(k)$.

Suppose none of the dyadic $k=4,8,\ldots,2^h$ succeeds by $b(k)\ge kL$. Then $b(k)<kL$ at every such $k$. For $h\ge3$, summing the optimality inequality over adjacent dyadic values gives
$$
 d\le \rho(4)-\frac{b(4)}4+\frac{b(2^h)}{2^{h-1}}
          +\sum_{j=3}^{h-1}\frac{b(2^j)}{2^j}
       < 3L+2+(h-3)L=hL+2.
$$
When $h<3$ the sufficient rank condition is vacuous. This proves the first assertion.

For the asymptotic bound test every integer $3\le k\le n+1$. If the construction fails, then either $b(k)\le h$, $m<36$, or the binomial inequality in Section 3 fails. In the latter case
$$
 2^m\le (16/9)b(k)^2(m+1)<(16/9)k^2(m+1)^3 .
$$
For $m\ge36$ one has $3\log_2(m+1)+1\le m/2$. The last inequality gives $m\le4\log_2 k$, and substitution gives $m\le2\log_2 k+3\log_2(4\log_2 k+1)+1$. Thus for every $k\ge3$
$$
 b(k)\le h+k\max\{36,\,2\log_2 k+3\log_2(4\log_2 k+1)+2\}.
$$
Summation over successive integers now yields
$$
 d\le \rho(3)-b(3)/3+b(n+1)/n+
                \sum_{k=4}^{n}\frac{b(k)}{k(k-1)}.
$$
The initial term is $O(h)$ by $\rho(3)\le b(3)$ and the bound at $k=3$. The main sum is $2\sum_{k=4}^n\log_2 k/(k-1)=(\ln 2)(\log_2 n)^2+O(\log n)$. The remaining terms total $O(h+\log n\log\log n)$.

## 5. Why the same estimates do not yield linear logarithmic rank

Here is a connected binary represented matroid on which the preceding sufficient test fails for every $k\ge3$. Choose $J\ge2$. At each level $1\le j\le J$ take $j$ coordinate directions, each of multiplicity $2^j$ modulo two. Add the direction $g$ that sums all distinct coordinate directions. Take a power of two $N>2^{2J}+1$. For a coordinate of multiplicity $M=2^j$, take the vectors $(2i-1)e$ for $1\le i\le M$ in $(\mathbb Z/N\mathbb Z)^d$, and use the all-ones vector for $g$. The original elements are distinct and generate the group. The circuit containing $g$ and one representative from every coordinate class meets every parallel class, so the projected matroid is connected. Here
$$
 d=J(J+1)/2,\qquad n=(J-1)2^{J+1}+3 .
$$

In fact consider any homomorphism to a prime field vector space. A nonzero image has characteristic two, and all odd multiples from any one class have the same image. For the nonzero projections to fit into $k$ independent blocks, every class of size greater than $k$ must map to zero. For $2^j\le k<2^{j+1}$, therefore $b(k)\le1+\sum_{i\le\min(j,J)}i2^i<2jk$. If $b(k)\ge k$, then $m<2\log_2 k$, and consequently $\binom m{\lfloor m/2\rfloor}\le2^m<k^2\le b(k)^2$. If $b(k)<k$, its balanced blocks include an empty block. No choice of such a quotient passes the stated test. Nevertheless $d/(\log_2 n)^2\to1/2$. The original set is zero-sum-free. Each coordinate has integer total $M^2+1<N$, and any nonempty subset has positive sum in some coordinate. In particular every ordering of this set is strong.

Even the coefficient $\ln 2$ in the estimate can be approached by obstructions to this test. Fix a ratio $\alpha>1$ and let $M_j=\lceil\alpha^j\rceil$ for sufficiently large consecutive $j$ so these integers strictly increase. Put $c_j=\lfloor (2-\eta)(1-1/\alpha)\log_2 M_j\rfloor$ coordinate classes at size $M_j$, with any fixed $0<\eta<2$. Again take the first $M_j$ positive odd multiples in each selected coordinate, add the all-ones vector, and choose the cyclic $2$-power order greater than $M_J^2+1$. For $M_j\le k<M_{j+1}$ one has
$$
 b(k)\le 1+\sum_{i\le j}c_iM_i
       \le (2-\eta)(1+o(1)) M_j\log_2 M_j
       < 2k\log_2 k .
$$
The middle estimate follows by summing the geometric series, since $\sum_{i\le j}M_i/M_j\to1/(1-1/\alpha)$. Start the construction late enough that the strict last inequality holds for every retained level. Below the first level there is at most one outside element. Above the last level the same bound only becomes easier. The previous argument excludes every successful $k$. Meanwhile $\log_2 n\sim J\log_2\alpha$ and
$$
 \frac{d}{(\log_2 n)^2}\ \longrightarrow\
 (1-\eta/2)\frac{1-\alpha^{-1}}{\log_2\alpha}.
$$
This tends to $\ln2$ as $\alpha\downarrow1$ and $\eta\downarrow0$. A rank bound $O(\log n)$ would therefore need additional information about the joint sums or about how to order the dependent part.

Run `python -B scripts/check_high_rank_blocks.py` to enumerate all proper intervals for sample layouts with $3\le k\le10$. The same command verifies the short-interval estimates and the obstruction at $J=10$.

**AI use.** I set the task. GPT-6.2 Astra derived the independent-block construction. A second agent using the same model sharpened the bound, constructed the example and checked the interval counts.
