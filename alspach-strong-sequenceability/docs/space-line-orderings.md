# Ordering a union of lines in a finite vector space

[中文版](space-line-orderings.zh-CN.md)

Let $L_1,\ldots,L_t$ be distinct one-dimensional subspaces of a vector space over $\mathbb F_q$. Write $A=\bigcup_i(L_i\setminus\{0\})$. An ordering is strong if the vertices formed by its successive partial sums, including the initial zero, are all distinct, with a possible equality between the initial and final vertices.

**Theorem.** If $t\le q+1$, then $A$ has a strong ordering in every dimension. For $q>2$ the ordering is a cycle when $t>0$. More generally, the inequality in Section 2 gives a cycle for larger $t$ and takes the actual distribution of lines among planes into account. Over $\mathbb F_{101}$ the construction covers every choice of at most 139 lines. For total rank at least four or at least five the bounds rise to 996 or 1392, respectively.

## 1. A cycle from one representative per line

Put $n=q-1$ and assume $q>2$. Fix a primitive element $\lambda$ of the field and order the lines around a circle. Choose independent uniform nonzero representatives $d_j\in L_j$. Define
$$
 z_0=\frac{\sum_{j=1}^t d_j}{\lambda-1},\qquad
 z_i=z_0+\sum_{j=1}^i d_j\quad(1\le i\le t).
$$
Since $z_t=\lambda z_0$, the walks with step lists $\lambda^h(d_1,\ldots,d_t)$ for $0\le h<n$ join up and close. They use every step of $A$ once. If $z_0,\ldots,z_{t-1}$ are nonzero and belong to distinct lines, these walks have $nt$ distinct vertices before they close. Translating their initial vertex to zero gives a strong ordering.

For example, over $\mathbb F_5$ take $\lambda=2$ and choose in order the six representatives
$$
 (1,0,0),\ (0,1,0),\ (1,1,0),\ (1,2,0),\ (0,0,1),\ (1,0,1).
$$
Their sum is $(4,4,2)$. The six starting vertices of the steps are $(4,4,2),(0,4,2),(0,0,2),(1,1,2),(2,3,2),(2,3,3)$. They have distinct directions. The four successive blocks therefore give a simple cycle of length 24.

## 2. The probability bound

Let $R=\dim(\sum_i L_i)\ge3$. A sum of the $d_j$ with prescribed nonzero scalar coefficients hits any specified vector with probability at most $n^{-r}$ if the participating directions have rank $r$. Fix all representatives except those on $r$ independent lines. A specified sum determines their $r$ coefficients uniquely. A nonempty sum on independent directions cannot vanish.

Each $z_i$ uses all $t$ directions with nonzero coefficients. Thus the probability that some $z_i=0$ is at most $t/n^R$. For $0\le i<j<t$ and $\mu\in\mathbb F_q^\times$, in $(\lambda-1)(z_j-\mu z_i)$ the coefficients on the three blocks ending at $i,j,t$ are respectively
$$
 \lambda(1-\mu),\qquad\lambda-\mu,\qquad1-\mu.
$$
For $\mu\notin\{1,\lambda\}$ all coefficients are nonzero. The combined cost of these tests is at most $(n-2)\binom t2/n^R$. The remaining two tests use the arc $(i,j]$ and the complementary arc, respectively. On the complementary arc the coefficients may differ on opposite sides of the fixed cut, but all are nonzero. The two tests over all pairs account for each nonempty proper directed arc exactly once. The $2t$ arcs of lengths one and two cannot vanish. Of the remaining $t(t-3)$ arcs, let $H$ denote the number that have rank two. The union bound for failure is at most
$$
 B_R(t,H)=
 \frac{t+(n-2)\binom t2}{n^R}
 +\frac{t(t-3)+(n-1)H}{n^3}.
$$
In particular $B_3(t,H)=[n\binom t2-t+(n-1)H]/n^3$.

We can use the mean of $H$ over uniform circular orders. For each plane $P$ spanned by two selected lines put $g_P=\#\{i:L_i\subset P\}$ and $w_P=\binom{g_P}2/\binom t2$. Every pair determines its plane, so $\sum_P w_P=1$. Then
$$
 \overline H=t\sum_P w_P\frac{g_P-2}{t-g_P+1}.
$$
Indeed the $t$ arcs of a fixed length $\ell$ are uniform $\ell$-subsets. Each rank-two arc lies in a unique plane. Its contribution from $P$ is $t\binom{g_P}\ell/\binom t\ell$. Sum this for $3\le\ell\le g_P$ and put $a=g_P-2$, $b=t-2$. After factoring out $tw_P$, the remaining sum equals $\sum_{r=1}^a\binom ar/\binom br=a/(b-a+1)$. The left side is the expected initial run of successes in a uniformly ordered list of $a$ successes and $b-a$ failures. The failures divide the successes into $b-a+1$ exchangeable gaps, proving the identity. Since $B_R$ is affine in $H$, the strict inequality $B_R(t,\overline H)<1$ gives a cycle.

## 3. All fields and the boundary $t=q+1$

The empty set is immediate. For $q=2$ the assertion has $t\le3$. Any proper consecutive block has at most two distinct nonzero steps and cannot sum to zero. For $q>2$, a single line has the cycle with vertices $1,\lambda,\ldots,\lambda^{n-1},1$ in its own coordinates. Rank two follows from the [finite-plane theorem](plane-line-orderings.md).

If all but one line lie in a plane and $R\ge3$, the plane and the remaining line meet only at zero. Each part admits a cycle. Base both at zero and concatenate them. If $u$ immediately precedes the join and $v$ immediately follows it, interchange the two incident steps. This replaces the middle zero by $u+v$, outside both subspaces. The result is a simple cycle. This includes three independent directions. We can henceforth assume $t\ge4$ and $g_P\le t-2$ for all $P$.

The mean in Section 2 now gives $\overline H\le t(t-4)/3$. For $q\ge7$ replace $R$ by three in the bound. The resulting upper bound increases with $t\ge4$. At $t=n+2$ its distance below one, multiplied by $6n^3$, is $n^3-7n^2+8n+4$. This is 16 at $n=6$ and positive for $n\ge7$.

For $q=5$, $t\le5$ gives $B_3\le40/64$. At $t=6$ a plane holding four lines is unique, since two distinct planes share at most one line. Every other plane holds at most three. If no plane holds four, the mean is at most $6/4$. Otherwise its upper bound is
$$
 6\left(\frac{6}{15}\frac23+\frac{9}{15}\frac14\right)=\frac52.
$$
Hence $B_3\le123/128$. In the six-line example in Section 1, the exact mean is $19/10$.

For $q=4,t=4$, no triple is coplanar under the remaining assumption, so $B_3=14/27$. At $t=5$, each plane holds at most three lines. Two coplanar triples from different planes meet in at most one direction. On five directions two such triples must meet in exactly one and exhaust the set. A third triple could contain at most one direction from each of the first two, which is impossible. Label the two possible triples $abc$ and $ade$, augmenting the list of triples to two if necessary. The circular order $a,b,d,c,e$ has neither as an arc. Thus $H=0$ and $B_3=25/27$. For $q=3,t=4$ every proper arc is independent. The two possible ratios are $1,\lambda$. Both arc tests are therefore impossible, leaving only the four zero-vertex tests, of total probability at most $4/8$. These cases exhaust the prime powers.

## 4. More lines in higher rank

When $t>q+1$, each plane contains at most $q+1$ directions, giving $\overline H\le tn/(t-q)$. We can use the smaller of this bound and $t(t-4)/3$ after the plane-plus-one reduction.

For $R\ge4$, fix four independent directions as a consecutive block. Order the remaining $u=t-4$ directions uniformly in the remaining positions. Assume $u>q+1$. Exactly $\binom{u+1}2$ arcs contain the whole block, since their complements are nonempty intervals in the remaining string. These arcs have rank at least four. Their total contribution in Section 2 decreases by $\binom{u+1}2(n-1)/n^4$.

The expected number of rank-two long arcs within the remaining string is at most $un/(u-q)$, by applying the circular mean bound to those $u$ directions. An arc including all $u$ has rank at least three. An arc meeting the block partially can therefore have rank two and length at least three only when it takes one or two block directions at an end and continues into the random string. Three block directions are independent. For two block directions, the other directions must form an initial run in their plane. For one block direction, the first direction in the string determines their plane, and each further rank-two arc requires another consecutive direction in that plane. In either case at most $n=q-1$ further directions can lie in the specified plane. The expected run formula in Section 2 gives at most $n/(u-q)$ arcs, even after the first string direction has been fixed. There are two ends and two block lengths. The total expected $H$ is therefore at most $tn/(u-q)$. Thus a second sufficient condition is
$$
 B_R\left(t,\frac{tn}{u-q}\right)-
 \binom{u+1}{2}\frac{n-1}{n^4}<1.
$$

For each fixed $\epsilon>0$ and all sufficiently large $q$, the construction covers each of the following ranges.

| Total rank | Number of directions |
|---|---|
| Any | $t\le(\sqrt2-\epsilon)n$ |
| $R\ge4$ | $t\le(1-\epsilon)n^{3/2}$ |
| $R\ge5$ | $t\le(\sqrt2-\epsilon)n^{3/2}$ |

For $t\le1.05n$ the plane-plus-one reduction and $\overline H\le t(t-4)/3$ give $B_3\le5(1.05)^2/6+O(1/n)<1$ in rank at least three. For $t\ge1.05n$ both mean bounds involving the plane size are $O(n)$ uniformly as $n$ grows. The rank-three expression in Section 2 is at most $t^2/(2n^2)+O(1/n)$ for $t=O(n)$. With the four consecutive directions and $t=O(n^{3/2})$, the rank-four bound is at most $t^2/n^3+O(1/n)$. For $R\ge5$ the full-rank term in $B_R$ is $O(1/n)$ and the bound is at most $t^2/(2n^3)+O(1/n)$. Each bound has a fixed margin below one at the stated endpoint.

Run `python -B scripts/check_space_line_orderings.py` to compute the arc mean independently by listing circular orders in three examples. The same command verifies the cycles from their partial sums and step sets. At $q=101$ the rational inequalities certify contiguous ranges ending at 139, 996 and 1392 for the three rows, respectively.

**AI use.** I set the task. A GPT-6.2 Astra agent derived the construction and checked the examples.
