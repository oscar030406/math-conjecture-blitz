[简体中文](quotient-rank-tails.zh-CN.md)

# Appending a tail to an independent pairing

Let $A$ be a finite set of distinct nonzero elements of an abelian group $G$, and let $\pi$ be a homomorphism to a vector space over $\mathbb F_p$. Let $m$ be the linear rank of $\pi(A)$ for odd $p$, and its affine dimension for $p=2$. A strong ordering has distinct prefix vertices including zero, with a final return to zero allowed.

**Theorem.** Suppose $|A|=2m+t$, where $t\ge1$. There is a strong ordering if
$$
m\ \ge\ \min\{15t+2,\ 5t+21,\ t+300\}.
$$
The projected elements may repeat or equal zero. We start with the independent pairing and graph orientation proved in [Strong orderings from an elementary quotient](pair-sums-and-rank.md).

For a finite group $\Gamma=\langle A\rangle$, write $d(\Gamma)$ for the minimum number of generators. In some elementary quotient $\Gamma/p\Gamma$ the linear rank is $d(\Gamma)$. Its affine dimension is at least $d(\Gamma)-1$. Thus $|A|\le3d(\Gamma)-303$ suffices, using the cited rank theorem when $|A|\le2m$. The constant is $300$ if an odd prime attains the maximum rank.

## Choosing the tail before the pairs

We construct the tail backwards so that only its prescribed vertices can obstruct the ordering of the core. Start at the actual total $s=\sum A$. At each step remove a color $a$ and subtract it from the current vertex. Require every new vertex to differ from zero and from every earlier vertex. Preserve the rank $m$ of the remaining projections.

Call an element a coloop if its deletion lowers the relevant rank. The coloops belong to every linear basis, or every affine basis in characteristic two, so there are at most $m+1$. With more than $2m+1$ colors remaining, at least $m+1$ preserve rank. Before the last removal at most $t$ actual values are forbidden. Indeed, each forbidden difference specifies one actual color, even when projections repeat. All three bounds of the theorem imply $m>t$.

At the last removal there are $2m+1$ colors left, with actual total $v$. We need $\pi(a)\ne\pi(v)$. If there is a coloop, a linear functional separates its projection from the span of the others. In characteristic two use an affine functional taking value one there and zero elsewhere. As there are an odd number of terms, this affine functional takes value one on their projected sum. In either case every noncoloop differs from $\pi(v)$ in projection. Without a coloop, at least $m-1$ colors have projection different from $\pi(v)$: a multiset with only $h$ exceptions to a single value has linear rank at most $h+1$ and affine dimension at most $h$. Only $t-1$ earlier vertices can now forbid an actual color, since the projected cut point will already be nonzero and the current vertex cannot recur in one nonzero step. A last removal is possible.

The remaining $2m$ colors have the same rank and nonzero projected total. By the pair exchange formula in the cited proof, they have $m$ pairs with independent projected sums $\pi(d_i)$. Write $S=\sum_i d_i$ in $G$. Let $T$ consist of the later tail vertices other than zero. Then $|T|\le t$, $S\notin T$, and all tail vertices are distinct. The possible final zero is allowed. It remains to order the pairs with all internal vertices outside $T$.

## Counting the obstructions for one target

For a uniform random block order let $P_0=0$ and let $P_j$ be the sum of the first $j$ pair sums. In a block with colors $x_i,y_i$, the two candidate middle vertices are the preceding endpoint plus $x_i$ or $y_i$.

Fix an actual target $g\notin\{0,S\}$. A block endpoint can equal $g$ for only one set of preceding labels, since the projected sums are independent. If this set has size $h$, its probability is $1/\binom mh\le1/m$. For a specified color $x$ in pair $i$, the middle vertex can equal $g$ only if the preceding labels have sum $g-x$. These labels exclude $i$ and form at most one set. The event has probability $1/[m\binom{m-1}h]$. For $h=0$ the color equals $g$. For $h=m-1$ its partner equals $S-g$. There are at most two such color events across all pairs. Each has probability $1/m$. All other color events have probability at most $1/[m(m-1)]$. Adding their probabilities gives at most $4/m$ for middle vertices and $5/m$ including block endpoints. The same bound applies to any translated core after subtracting its starting vertex.

We will also need the bounds away from the ends. At positions $2,\ldots,m-2$ a block endpoint hits $g$ with total probability at most $2/[m(m-1)]$. At block positions $3,\ldots,m-2$ a middle candidate has $2\le h\le m-3$. Its probability is at most $2/[m(m-1)(m-2)]$ per color. Consequently all such events for $T$ have total probability at most
$$
D=\frac{2t}{m(m-1)}+\frac{4t}{(m-1)(m-2)}.
$$

## Two bounds from a random block order

The graph construction uses a rule for each pair $i$ that contains a color $-\sum_{j\in J}d_j$ with nonempty $J$ excluding $i$. Such a $J$ is unique. The rule occurs when $J$ immediately follows $i$ in the block order. It has probability $1/\binom m{|J|}$. An order avoiding every rule admits a choice of distinct middle vertices disjoint from the block endpoints.

Suppose $z$ rules are single directed adjacencies. Their arrows have distinct sources and targets and contain no two-cycle, by distinctness of the actual colors and their partners. Any two rules therefore occur together with probability $1/(m)_2$, and any three together with probability at most $1/(m)_3$. Here $(m)_j=m(m-1)\cdots(m-j+1)$. The first three inclusion-exclusion terms bound the probability $\rho$ of avoiding these single rules from below by
$$
B(z)=1-\frac zm+\frac{\binom z2}{(m)_2}-\frac{\binom z3}{(m)_3}.
$$
We have $B(m)=1/3$ and $B(z)-B(z+1)\ge1/(2m)$: after multiplying by $m$, the difference is $1/2+(m-1-z)(m-2-z)/[2(m-1)(m-2)]$. At most one of the other rules uses all $m-1$ labels, since its partner color would be $S$. The remaining rules each cost at most $2/[m(m-1)]$. Thus for $m\ge5$ the probability of avoiding every rule is at least $1/3-1/(2m)$. Indeed, if $k=m-z\ge1$, the additional loss is at most $1/m+2(k-1)/[m(m-1)]$, whereas $B(z)\ge1/3+k/(2m)$. Subtracting $5t/m$ proves the bound $m\ge15t+2$.

The middle bound uses one dependence between events. If an event prescribes the first or last $q$ labels in a fixed order, the conditional probability of avoiding all single rules is at most $\rho+2q/m$. To couple the two orders, remove those $q$ labels from a uniform order and put them in the prescribed positions at one end. Every old adjacency between untouched labels survives. At most $2q$ single rules touch the moved labels, and each occurs in the old order with probability $1/m$.

For one target, the extreme endpoint event fixes one label. An extreme middle event fixes one label, and a middle event with $h=1$ or $m-2$ fixes two in order. Together their probabilities are at most $5/m$. Intersecting them with avoidance of single rules costs at most $5\rho/m+14/m^2$. The endpoint contributes at most $2/m^2$ to the correction. If $e\le2$ middle events are extreme, the rest of the correction is at most $2e/m^2+4(2m-e)/[m^2(m-1)]\le12/m^2$. All non-single rules together cost at most $3/m$. Using $D$ for the deep events gives a positive probability whenever
$$
\rho(m-5t)>3+t\left(\frac{14}{m}+\frac2{m-1}+
                     \frac{4m}{(m-1)(m-2)}\right).
$$
For $m\ge5t+21$ the left side is at least seven and the right side is strictly less than seven. This proves the second bound.

## Orienting four outer pairs first

This construction proves $m\ge t+300$. It lets the first two and last two pairs choose their actual middle vertices before we orient the middle part. We still sample the block permutation uniformly, and take a fixed choice whenever two orientations qualify.

Put $U=T\cup\{0,S\}$ and $u=|U|\le t+2$. The two sets $\{d_i\}$ and $\{S-d_i\}$ are disjoint. Write $L$ for their union, $a,b$ for the numbers of members of $U$ in these two sets, and $c=u-a-b$. No two distinct elements of $L$ sum to a pair sum $d_i$. For two members of the first set this follows from independence. A mixed pair would express $S$ using at most three labels, impossible for $m\ge4$. Two members of the second set would express $2S$ using at most three labels. In odd characteristic consider a coordinate outside those labels. In characteristic two the projected equality would equate a sum of two distinct basis vectors to a single basis vector.

An unusable first pair either has its sum in $U$ or has both colors in $U$. In the latter case one color lies outside $L$. Since the actual colors are distinct, the number of unusable first pairs is at most $a+\min(u/2,c)$. Reading backwards from $S$ replaces $U$ by $S-U$ and interchanges the two parts of $L$. The corresponding last-pair bound is $b+\min(u/2,c)$. Both bounds are at most $u$, and their sum is at most $3u/2$ since $2\min(u/2,c)-c\le u/2$. Expose the end with the larger bound first. There is an admissible orientation with probability at least $(m-t-2)/m$. At the other end, also avoid the two new vertices already chosen. Each such vertex excludes at most one extra row by its block sum and at most one by its middle colors. The conditional success probability is therefore at least
$$
1-\frac{3(t+2)/4+4}{m-1}\ \ge\ \frac14+\frac{200}{m-1}.
$$

Next expose the second pair from the left. Require its new block endpoint to avoid the six vertices fixed so far. Require its chosen middle vertex to avoid both those vertices and $T$. The block sums are distinct and the two translated actual colors from each pair are disjoint from the options of all other pairs. At most $6+(t+6)/2$ available pairs fail. On the right the corresponding bound is $8+(t+8)/2$. Each conditional success probability is at least $1/2$ because $m\ge t+300$. We leave possible hits on $T$ by the two new block endpoints in the estimate $D$. All ten vertices of the two outer paths are now distinct, including their four-step endpoints.

Condition on these four pair choices. The middle $k=m-4$ pairs are still uniformly ordered and have independent projected sums. The chance that they avoid their own rules is at least $1/3-1/(2k)$. Of the ten fixed vertices, two are the shared endpoints of this middle path and eight must be avoided. Each of the eight costs at most $5/k$ by the one-target count after translation. Thus the conditional probability is at least $1/3-41/(m-4)$. The graph orientation then chooses distinct middle vertices in the middle part.

The last bound is at least $1/6$ for $m\ge301$. Its product with $1/4+200/(m-1)$ is at least $1/12$, since $200/[6(m-1)]\ge41/[4(m-4)]$. Multiplying the four exterior probabilities and the conditional middle probability therefore gives at least $(m-t-2)/(48m)$. The as yet unchecked hits on $T$ are all among the deep events counted by $D$ in the original uniform permutation. Subtract their unconditional probability. For $t\le m-3$ we have $D\le6/m$, while $m-t-2\ge298>288$. The difference is positive, as required.

## A check with repeated projections

Let $m=17$, take $G=\mathbb F_3^{17}\times C_{40}$, and project onto the first factor. For each coordinate basis vector $e_i$, use the pair $(0,i),(e_i,-i)$, with $1\le i\le17$. Append the additional color $(0,18)$. In the indicated order the two vertices of a block have successive projected basis sums, and its intermediate vertex differs from its starting vertex by the nonzero last coordinate $i$. The tail ends over $\sum e_i$, at height $18$. These 35 steps give an example at $m=15t+2$ with 18 actual colors projecting to zero.

Run <code>python -B scripts/check_quotient_rank_tails.py</code>. The script also counts the adjacency and endpoint events directly among the 720 permutations of six pairs.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the reverse tail construction and the bound $15t+2$. Its independent-blocks agent checked the coloop and probability arguments and derived the two stronger bounds.
