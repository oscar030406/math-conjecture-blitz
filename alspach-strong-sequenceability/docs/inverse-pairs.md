# Ordering opposite pairs in cyclic groups

[中文版](inverse-pairs.zh-CN.md)

Let $A$ be a subset of the nonzero elements of $C_N=\mathbb Z/N\mathbb Z$. A strong ordering has no nonempty proper consecutive block of sum zero. Call $x\in A$ unpaired if $-x\notin A$. The involution $N/2$, when present, is its own negative.

**Theorem.** Every inverse-closed set $A=-A$ in $C_N$ has a strong ordering. If $A$ contains no involution, it suffices to have just one unpaired element, or two unpaired elements whose sum is a unit modulo $N$. If the involution is present, one unpaired element suffices when that element is a unit. In particular any subset of a cyclic group of odd prime order with at most two unpaired elements has a strong ordering. A zero-sum set in such a group can have three unpaired elements as well.

For the full set of nonzero elements of an odd cyclic group, Friedlander, Gordon and Miller joined a path and its translated reverse. Hicks, Ollis and Schmitt give that construction in their lemma numbered 4.1, the deletion of two adjacent steps in 4.4, and the prime case with all but two nonzero elements in 4.6. The argument below uses an arbitrary subset of the available distances. [Hicks, Ollis and Schmitt, §4](https://community.middlebury.edu/~jschmitt/papers/HicksOllisSchmitt2018.pdf)

## The two paths

We construct the strong ordering for an inverse-closed set. This construction will also let us place two prescribed steps next to each other. Write $0<d_1<\cdots<d_k<N/2$ for the shorter positive representatives of its opposite pairs. If the involution is absent, use $a=d_k$ as a connecting step and use $d_1,\ldots,d_{k-1}$ on the first path. If the involution is present, use $a=N/2$ and keep all $k$ distances on the first path. The empty set has the empty ordering.

On the first path, take the distances in increasing order with alternating signs. Write $P$ for its step list and $V$ for its integer vertices, starting at zero. Each new step is longer than the preceding step and points in the opposite direction. It therefore passes the preceding opposite extreme and creates a new extreme of the vertex set. To see this by induction, the last two vertices are the current minimum and maximum, and their distance is the last step length. The next step starts at one extreme and goes farther than this distance towards the other. Thus all vertices are distinct and their total span is the largest distance used, or zero for an empty path.

This span is smaller than both $a$ and $N-a$. After translating the first interval to start at zero, it and its translate by $a$ are disjoint intervals of integers inside $[0,N-1]$. The word consisting of $P$, then $a$, then the negatives of $P$ in reverse order, visits the vertices of $V$ and those of $a+V$ exactly once. It ends at $a$. In the absence of an involution append $-a$ to close the cycle. In the presence of the involution all elements have already been used. The proof also allows one to negate all steps of $P$, or to choose $-d_k$ as the connecting step of a cycle.

For example, in $C_{23}$ use distances $1,4,6,9$. Take $P=(1,-4,6)$, whose vertices are $0,1,-3,3$. Translation by $9$ gives $9,10,6,12$. The cycle has step list $(1,-4,6,9,-6,4,-1,-9)$ and returns to zero after meeting all eight nonfinal vertices once.

Every even-order multiplicative subgroup of $\mathbb F_p^\times$ contains $-1$. Hence the same construction orders the union of any number of its cosets, at every prime and every index. It also applies to the inverse-closed sets with no multiplicative symmetry beyond negation.

## Deleting missing steps

We derive the conclusions for unpaired elements from the preceding construction. Complete $A$ to $B=A\cup(-A)$ and call $B\setminus A$ the missing steps. When $B$ has no involution its ordering above is a simple cycle. Deleting one step, or two consecutive steps, leaves a simple path. Read the remaining edges from the head of the last deleted step. This proves the assertion with one missing step.

Suppose $u,v$ are the two missing steps, with $u+v$ a unit. Multiplying by $(u+v)^{-1}$ lets us assume $u+v=1$ in $C_N$. Their signed integer representatives in $(-N/2,N/2)$ then have integer sum one. For even $N$ their sum lies strictly between $1-N$ and $1+N$. For odd $N$ the lower endpoint $1-N$ would require both to equal $-(N-1)/2$, whereas $u,v$ are distinct. The two representatives are nonzero, so they have opposite signs and their absolute values differ by one. No selected distance lies strictly between them.

If both distances belong to $P$, their steps are consecutive there and have opposite signs. Choose the overall sign of $P$ so these steps are $u,v$ in their distance order. If one is the largest distance in $B$, choose it with the prescribed sign as the connecting step. Its two neighboring edges in the cycle are the last step of $P$ and its negative, so one is the other prescribed step. Now delete $u,v$ and undo the scaling. The sum of the two unpaired elements of $A$ is $-(u+v)$, which is a unit under exactly the same condition.

For an example, take $A=\{\pm1,\pm3,\pm6,\pm10,\pm11,2,7\}$ in $C_{31}$. The two missing elements are $-2,-7$. Scaling by $(-9)^{-1}$ gives short representatives $14$ and $-13$, with respective sum one. One resulting ordering in the original group is $(25,28,21,1,11,30,10,3,6,7,2,20)$.

If the involution is present and the single missing step is a unit, scale it to $1$. The smallest distance now occurs at the first and last edge of the constructed open path with opposite signs. Delete the end carrying $1$. Finally, if the original set in an odd prime group has sum zero and three unpaired elements, delete one of them, say $x$. The two remaining unpaired elements sum to $-x$, a unit. Their strong ordering together with the intact pairs gives an open path of total $-x$. Appending $x$ closes it.

The script checks the constructed words against every proper interval for moduli 2 through 19. It tests 2,026 inverse-closed sets, 11,780 single deletions from cycles, 1,590 single unit deletions from paths containing an involution, and 33,414 two-step deletions. [Construction and independent interval test](../scripts/check_inverse_pairs.py)

The same cycle also orders several classes with three or four unpaired elements. [Three and four unpaired elements](three-unpaired.md)

**AI use.** I set the task. GPT-6.2 Astra derived the construction for arbitrary distances and the adjacent-deletion criterion. Its height-and-torsion agent checked the interval bounds, the choice of signs and the connection with the earlier construction.
