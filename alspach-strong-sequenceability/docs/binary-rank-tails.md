# Extra elements after an independent binary pairing

[简体中文](binary-rank-tails.zh-CN.md)

Let $A$ consist of $n$ distinct nonzero binary vectors, with linear rank $r$ and affine rank $m$. Every such set with $n\le2r+1$ has a strong ordering. For $n=2m+t$ with $t\ge1$, the inequality $4t+2\le m$ also suffices. Thus the second bound reaches $n\le(9m-2)/4$ above $2m$. If the affine span omits zero, a stronger sufficient condition is

$$t<m,\qquad \lfloor t/2\rfloor+\tfrac32\lceil t/2\rceil\le m.$$

The block construction proves $n\le2r$ and treats the affine and zero-sum parts of the next size. We prove the remaining case and the bounds for longer tails here. [Independent pair differences and their maximum rank](binary-rank-pairs.md)

## Choosing a tail

Keep an affine basis of $m+1$ elements and select the last $t$ steps in reverse order from the others. Start at $s=\sum A$. At each choice require the next vertex reached backwards to be nonzero and distinct from the vertices already listed. After choosing $j$ steps, the step zero is unavailable and at most $j+1$ other values are forbidden. Even on the last choice the pool has at least $m$ elements. Thus $t<m$ suffices. The remaining set $B$ has $2m$ elements, still has affine rank $m$, and has nonzero total $d$. By the pairing formula it has $m$ independent pair differences. The prescribed tail vertices other than its start $d$ are distinct and omit $d$. Ignore a final zero when $s=0$, since it is an allowed return.

As in the block construction, put $D=\langle d_i\rangle$, write $p_j$ for the partial sums of the pair differences, and let $E_i$ be the candidate edge for the middle of pair $i$. We randomize the block order uniformly. We need to keep the tail vertices away from both the $p_j$ and the chosen middle vertices. We first bound the probability that the forest of candidate edges already joins two $p_j$.

## Frequency of a component containing two prescribed block endpoints

For each pair in $D$ draw arrows from $i$ to the support of $a_i$ with $i$ omitted, using the $d_i$ as a basis of $D$. Mark pairs outside $D$. Suppose a path of candidate edges runs from $p_j$ to $p_k$, with $j<k$. By independence it traverses exactly the interval $I=(j,k]$, in an order $\sigma$. The endpoint just before edge $i$ equals $p_j$ plus the differences already traversed. It also equals $p_{i-1}+a_i$ or $p_i+a_i$. Comparing coordinates shows that $I$ has no marked vertex or outgoing arrow, and that the arrows inside $I$ occur in reciprocal pairs. The undirected edges are exactly the pairs of labels whose order is reversed in $\sigma$.

Form the components of reciprocal arrows. Only components $C$ with no marked vertex and every outgoing arrow reciprocal can occur within $I$, and then the whole component occurs. Within such a component no two open neighborhoods are equal and no two closed neighborhoods are equal. Indeed each pair of actual colors has as coordinate supports the open and closed neighborhood of its label. Each vertex has positive degree since a zero color is forbidden. Thus $k=|C|\ge4$: complete components would repeat closed neighborhoods, and a three-vertex path repeats its two leaf neighborhoods.

The component must be consecutive in the global block order. If an inversion has endpoints on opposite sides of another label, that label is inverted with at least one endpoint. Applying this to the edges of a connected component fills its entire interval. The probability that a specified $k$-set is consecutive equals $(m-k+1)/\binom mk$.

Conditional on this event, the relative order inside $C$ is uniform. Given its first vertex $i$, every neighbor must precede every nonneighbor in $\sigma$. Thus adjacency fixes all the comparisons between the neighbors and the nonneighbors in the original order. Once the internal orders of the two classes are fixed there is at most one permissible interleaving. If $1\le\deg(i)\le k-2$, the conditional probability is at most $1/\binom{k-1}{\deg(i)}\le 1/(k-1)$. There is at most one universal vertex, since two would have the same closed neighborhood. Averaging over $i$ gives at most $2/k$.

Consequently the probability of a component joining two block endpoints is at most $2/m$. A component of size $m$ gives this bound directly. A component of size $m-1$ is the only eligible component and contributes at most $4/[m(m-1)]$. For $4\le k\le m-2$, write its contiguity probability as $(m+1)/\binom{m+1}k$, at most $6/[m(m-1)]$. Multiply by $2/k\le1/2$ and sum over at most $m/4$ components. The resulting bound is $3/[4(m-1)]$.

## One target vertex and the combined bound

Fix a nonzero tail vertex $v\ne d$. If $v\in D$, its support is a nonempty proper subset of the $m$ labels. The probability that this support is a prefix set, so that $v$ equals some $p_j$, is at most $1/m$. If $v\notin D$ there is no such event.

For $v$ to belong to $E_i$, we must have $v+a_i\in D$, and the set of labels preceding $i$ must be exactly the support of $v+a_i$ with $i$ omitted. For a set of size $h$ this has probability $1/[m\binom{m-1}h]$. At $h=0$ the pair contains $v$. At $h=m-1$ it contains $v+d$. Each of these extreme cases occurs in at most one row because the colors are distinct. Thus for $m\ge4$ the probability that any candidate edge meets $v$ is strictly less than $3/m$. The total probability cost for this target is strictly below $4/m$. Together with the forest bound this proves existence when $4t+2\le m$. Orient each tree away from its one prescribed endpoint or from an arbitrary root. The selected middle vertices then avoid all targets, and appending the reserved tail gives the required ordering.

When the affine span omits zero, all candidate edges lie in one nonzero coset of $D$, and all $p_j$ lie in $D$. There is no failure between the block endpoints. Counting the tail vertices from $d$, the odd-numbered ones lie outside $D$ and the even-numbered ones lie in $D$. The latter cost at most $1/m$ each. It suffices for at most one outside target to meet the candidate forest, since its tree can then be rooted there. The probability of two or more such targets is at most half the expected number, strictly below $3\lceil t/2\rceil/(2m)$. This proves the stronger affine condition.

## The full odd boundary

Only $n=2r+1$ with full affine rank $m=r$ and nonzero total remains from the block theorem. Choose one reserved tail step $a\ne s$ as above. The only target is $s$, and $s+d=a$ lies outside the paired set, so there is at most one extreme row. Its total probability cost including a low vertex is at most $3/m$. For $m\ge6$ this suffices with the forest bound.

For $m=5$ the forest bound is strictly below $2/m$. The only issue is a full component with a universal vertex. The remaining four vertices still have distinct open and closed neighborhoods. They form a four-vertex path: the only connected alternatives are a star, a four-cycle, a triangle with a pendant vertex, or a complete graph with at most one missing edge, all with twin neighborhoods. A disconnected graph on four vertices has two isolated vertices, an isolated edge, or twin vertices in a three-vertex component. The two internal vertices and the two ends of the path have different degrees. In the full component the two ends have degree two and give $1/\binom42<1/4$ in the first-vertex bound, making the bound strict. For $m=4$ a full component is the same four-vertex path. Whichever vertex comes first, exactly one of its neighbors or nonneighbors is on the smaller side. The two cross comparisons force that singleton to come between the two vertices on the other side. At most one of the six remaining orders works, yielding forest probability at most $1/6$. The total failure probability is at most $1/6+3/4<1$. Finally $m\le3$ admits no such set: at rank three the seven elements must be the full punctured space, whose total is zero.

The probability proof gives deterministic certificates. For a contiguous component with fixed first vertex, the forced cross comparisons either give a cycle of inequalities or impose ordered groups of labels. In the latter case the current minimal labels all lie on the same side and must all precede the opposite side, so the groups follow by deleting successive minimal layers. A target event also prescribes consecutive groups, namely a prefix set, possibly one specified next label, and the remaining labels. Counting completions of each group event at each successive choice produces a permutation with no forbidden event whenever the sum of counts is below the total. For the affine bound one may instead select an order whose number of outside targets on the forest is at most one.

Run <code>python -B scripts/check_binary_rank_tails.py</code>. The checker compares completion counts with independent permutation enumeration through seven blocks and constructs sets with up to five reserved elements in full affine span and up to ten in nonzero affine cosets. At each construction it checks the final vertex sequence directly.

**AI use.** I set the task. The prefix-constraints agent of the GPT-6.2 Astra session derived the component estimate and multiple-target extension from the coordinating session's independent-pair construction and wrote the checker.
