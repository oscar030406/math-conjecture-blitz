[简体中文](packing-two-swaps.zh-CN.md)

# Two zero-sum-free blocks and a bound of two on disjoint zero sums

Let $X$ be a finite list of nonzero elements of an abelian group, with total zero. Give every occurrence its own label. Let $\nu(X)$ be the greatest number of pairwise disjoint nonempty subsets of labels of sum zero. A block is *zero-sum-free* if every nonempty subset has nonzero sum. An *atom* has sum zero and every nonempty proper subset has nonzero sum.

**Theorem.** Assume $\nu(X)\le2$. If $X$ partitions into two nonempty zero-sum-free blocks, with distinct values inside each block, then $X$ has a strong cyclic ordering. Equal values in different blocks are allowed. A strong cyclic order visits distinct vertices before the closing return.

If all values of $X$ are distinct, every $X$ with $\nu(X)\le2$ has a cyclic order with at most one vertex visited twice before closure. When $X$ is an atom every order already works. To obtain the one-repeat bound in all other cases we apply the very same argument to two atoms.

For a set $A$ of nonzero total $s$ with $\nu(A)\le1$, append a labeled copy of $-s$. The resulting list $X$ has $\nu(X)\le2$, because at most one of any disjoint family uses the new copy. A partition meeting the first assertion gives a strong order of $A$ by rotating the cycle to end with the new label and deleting it. This includes $-s\in A$ if the two copies lie in different blocks. [Cycle deletion](strong-sequencings.pdf)

## Removing a common interior vertex

This argument proves both assertions. Let $U,V$ be the two blocks, which are either both zero-sum-free or both atoms. Write $t=\sum U=-\sum V$. Order $U$ as a path $P$ from $0$ to $t$. Independently order the negatives of the entries of $V$ as a path $Q$ with the same ends. Every ordering of either path has distinct interior vertices and avoids both endpoints there, by the definition of its block. In the atom case the ends coincide.

If $P_i=Q_j$ and $P_{i'}=Q_{j'}$ at interior indices with $i<i'$ and $j<j'$, split each path at its two indicated indices. Each of the three resulting pairs of segments has the same two endpoints. Its steps from $U$ together with the original steps from $V$ therefore give a nonempty zero-sum subset. The three subsets are disjoint, contrary to $\nu(X)\le2$. Thus the common interior vertices occur in opposite orders on the two paths.

Minimize the number of common interior vertices over all pairs of orders. If the minimum is positive, choose a minimizing pair and a common vertex $P_i=Q_j$ with $i$ as small as possible among all minimizing pairs. Among these choices take $j$ as large as possible.

Exchange the two consecutive steps on either side of $P_i$. Only $P_i$ changes, and its new value is different because those steps have different values. The new path is still an order of the same block. By minimality it must meet $Q$ at a unique new index $j'\ne j$. The number of intersections stays at its minimum, so $j'<j$ by the maximal choice of $j$. Instead exchanging at $Q_j$ makes it meet $P$ at a unique $i'\ne i$. The minimal choice of $i$ gives $i'>i$. Now do both exchanges. Both matches $(i,j')$ and $(i',j)$ survive since the exchanges changed different paths and $i'\ne i,\ j'\ne j$. These two matches occur in the same order, contradicting the preceding paragraph. Therefore the two paths can have disjoint interiors.

Traverse $P$ and then return along $Q$ in reverse, using the original colors of $V$. In the zero-sum-free case $t\ne0$, and this gives a strong cycle. In the atom case $t=0$, and only the joint at zero repeats before closure. If $X$ is not an atom, choose any proper nonempty zero subset $U$. Its complement $V$ also has sum zero. Each must be an atom since splitting either into two nonempty zero sets would give $\nu(X)\ge3$. This proves the second assertion.

## An example with a repeated color

In $C_{13}$ take $U=(1,3,8)$ and let $V$ have the values $12,8,7$. Both $U$ and $-V=(1,5,6)$ consist of positive representatives of integer sum 12, so they are zero-sum-free. There are six entries and only one inverse pair, $1,12$. Three disjoint nonempty zero sets would all have to be pairs. Thus $\nu(X)\le2$.

The displayed two paths meet at 1. Exchange the first two steps of $U$. Their vertex lists become $0,3,4,12$ and $0,1,6,12$. Returning along the latter gives the cycle $3,1,8,7,8,12$. Removing one 8 after a rotation gives $7,8,12,3,1$, which visits $0,7,2,1,4,5$.

The partition assumption can fail. All seven nonzero vectors of $\mathbb F_2^3$ sum to zero and $\nu=2$. Every zero subset has at least three members and a line and its complement give two. Every block of at least four vectors is dependent, so two zero-sum-free blocks cannot cover seven. With the vectors numbered in binary, the order $1,2,4,3,6,7,5$ is a strong cycle. Thus the one-repeat bound leaves an actual distinction between its hypotheses and the hypotheses of the first assertion.

Run <code>python -B scripts/check_packing_swaps.py</code> for these examples and all qualifying ordered partitions in $C_7$ and $C_9$ with at most three colors per block. The [formal statement](../lean/GroupSequencing/OppositeIntersectionsStatement.lean) covers the extremal choice of indices used in the exchange proof. The path interpretation and the partition into three zero sets are proved above.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the exchange proof. Its prefix-constraints agent independently checked the two exchanges, the atom case and the case of equal values in different blocks.
