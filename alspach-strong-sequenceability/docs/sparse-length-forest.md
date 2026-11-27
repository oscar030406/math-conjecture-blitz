[简体中文](sparse-length-forest.zh-CN.md)

# Strong orders from the sizes of zero-sum subsets

Let $A$ consist of $n$ distinct nonzero elements of a finite abelian group. Write $s=\sum A$. An order is **strong** if its prefix sums at times $0,\ldots,n$ are distinct, with the last time omitted when $s=0$. Let $L\subseteq\{2,\ldots,n-1\}$ contain the sizes of all nonempty proper zero-sum subsets of $A$. On the same time indices, join times whose distance belongs to $L$. Write $D$ for the maximum degree.

**Theorem.** If $D\le n/2^{100}$, then $A$ has a strong order. In particular, if $A$ has no strong order, its nonempty proper zero-sum subsets have more than $n/2^{101}$ different sizes.

**Coset corollary.** Suppose a homomorphism sends every element of $A$ to a single element of order $q\ge2^{100}$. Then $A$ has a strong order for every $n$. Indeed we can take $L$ to consist of the positive multiples of $q$ below $n$. Each residue class of times has at most $\lfloor n/q\rfloor+1$ members. For example, this applies to every subset of $\{1\}\times C_m$ in $C_q\times C_m$, for any $m$. The assertion about the number of sizes follows by taking the exact set of sizes and using $D\le2|L|$.

## 1. Which prefixes can change together

Start with a uniformly random permutation $a_1,\ldots,a_n$ and write $X_i=\sum_{j=1}^i a_j$. Interchanging $a_i,a_{i+1}$ changes only the vertex at time $i$, from $X_i$ to $Y_i=X_i-a_i+a_{i+1}$. These values differ. For example, the word $(1,2,4,8,87)$ modulo 101 visits $0,1,3,7,15,1$. Interchanging its first two terms changes the first visit to 1 into a visit to 2, giving a strong order.

Call $X_i,Y_i$ the two states at an internal time. The endpoints have only their original states. At distinct times two states are compatible unless both require swaps at adjacent times. Any compatible pair occurs together after the specified swaps. Equality of its two values then gives a zero-sum interval of that time length. The two global endpoints cannot cause a conflict under the convention for $s$. Thus the time of one state leaves at most $D$ possible partner times.

If $D=0$, every order works. Otherwise put $\theta=D/n$. Our hypothesis implies $n\ge2^{100}$. First exclude every compatible equality having a time within five of either endpoint of $[0,n]$. There are at most $12\cdot2\cdot D\cdot2$ comparisons. The swaps preserve the uniform distribution. For any proper interval, take one position of the smaller of the interval and its complement and all positions of the larger part. Expose the other labels. Since the grand total is fixed, at most one of the remaining labels can go in the single position if the interval sums to zero. The probability is at most $2/n$. The boundary exclusion therefore costs at most $96\theta$.

## 2. Choosing the swaps in a forest

For each group value form a graph on the states having that value. Join compatible occurrences at distinct times. Keep each connected component having an edge, and choose a spanning tree in it. The selected equalities form a forest on the states. Different components can represent the same group value. Two compatible states of that value would be joined directly, so they belong to the same component.

Call a time active if one of its states belongs to a retained component. Split the active times at consecutive gaps greater than three. Each resulting cluster is a set of times in their linear order. Form a bipartite multigraph with one vertex per time cluster and one per retained value component. Each occurrence in a component gives one incidence with its cluster.

If this multigraph is a forest, root each tree at a time cluster. Allow each value component to be used only at its parent cluster. Every nonroot cluster has just one state to avoid, namely its incidence with its parent value component. If that state is original, flip there. If it is already the flipped state, leave the whole cluster unchanged. A root needs no flip. The boundary exclusion ensures all active centers are internal. Clusters are separated by at least four, so these swaps can be made together. In a forest there is at most one incidence between a cluster and a value component. Thus the resulting order uses at most one state from each component and has no repeated vertex.

## 3. Stop at the first cycle

Replace each value component by its chosen equality tree and identify occurrences in the same time cluster. In a connected component with $t$ clusters, $v$ value components and $r$ selected equalities, the bipartite graph has $r+v$ incidences and $t+v$ vertices. The new multigraph has $r$ edges and $t$ vertices. Both are connected. Each contains a cycle exactly when $r\ge t$. Here a loop is a cycle of length one and two parallel edges give a cycle of length two.

In a cyclic component record one selected equality. Continue adding selected equalities, each with at least one endpoint within three of a time already recorded. Such a traversal exists because the selected trees connect the clusters and the sites of each cluster form a chain of gaps at most three. Recompute clusters from the recorded times after each addition. Their multigraph stays connected. Stop at its first cycle. Call the recorded times, edges and states a certificate.

At stopping,
$$
t\le r\le t+2.
$$
If the first edge gives a cycle, $r=t=1$. Otherwise the preceding connected tree had $r-1$ edges and $r$ clusters. Each of the last two endpoints can reduce the cluster count by at most one. In a radius-three neighborhood three old clusters would require a span of eight, while the neighborhood spans six. This proves the upper bound. The selected edges still form a forest on the actual states even when they give a cycle on the clusters.

## 4. Probability for specified states and times

Suppose $t\ge2$. For each cluster with extreme times $u,v$, reserve the step positions $[u,v+1]$. A cluster with $h$ sites occupies at most $3(h-1)+2$ positions. The segments are disjoint. Consecutive segments leave gaps of at least two positions. Combine the two exterior pieces into one more gap. The boundary exclusion ensures that this gap also has at least two positions. If $M$ positions lie in the segments and $N=n-M$ in the gaps, then
$$
 M\le6r-t\le5t+12,\qquad N\ge2t,\qquad N\ge n/4.
$$
Indeed there are at most $2r$ recorded sites, and $n\le(7/2)N+12$ with $n\ge100$.

Choose a simple cycle in the cluster multigraph, including a loop or a parallel pair. Sum its equalities around the cycle. In each visited cluster the prefix immediately before its segment cancels. What remains there is the difference of the two subsets of segment positions used by the incoming and outgoing states. Different times use subsets of different sizes. At a fixed time the two states use different positions. If all these pairs coincided, the distinct selected edges would form a closed trail in the forest on actual states. Thus some segment position has coefficient $+1$ or $-1$, including when the cycle is a loop. Expose all local labels except at this position. At most one of $N+1$ remaining labels meets the equation.

Now condition on all local labels. The equalities of a spanning tree fix the differences of the prefixes immediately before the segments, since the offsets to their two states are known. In time order these differences prescribe the sums of the $t-1$ interior gaps. The grand total also fixes the exterior gap sum. Reveal the gaps in order of increasing size, leaving the largest for last. In each revealed gap the final label is prescribed after the others have been seen. After the $j$ smallest sizes are subtracted, at least $(t-j)N/t$ positions remain. Hence the probability of meeting all the required gap sums is at most
$$
 \frac{t^{t-1}}{(t-1)!\,N^{t-1}}\le\frac{\exp(t)}{N^{t-1}}.
$$
This bound holds for every local assignment. Including the local equation gives probability at most $(4\exp(1))^t/n^t$ for a fixed certificate.

## 5. Counting certificates of any size

Take a rooted spanning tree of the cluster multigraph. Order the children at each cluster by the time and state of the incident edge there, breaking ties arbitrarily. This gives a rooted plane tree. The following list bounds the choices for $t\ge2$. It counts multiple descriptions of a certificate whenever they occur.

| Data | Upper bound | Reason |
| --- | --- | --- |
| Plane tree shape | $2^{2t}$ | Record the down and up steps of a traversal. |
| Numbers $h_i$ of sites at its clusters | $2^{4t}$ | These positive integers sum to at most $2t+4\le4t$, giving $\binom{2t+4}{t}$ lists. |
| Gaps inside all clusters | $2^{5t}$ | At most $t+4$ gaps, each of size 1, 2 or 3. |
| Site and state receiving the parent edge | $2^{4t}$ | The product of $2h_i$ is at most $2^{\sum h_i}$. |
| Sites and states sending the child edges | $2^{9t}$ | With $d_i$ children the sorted list has at most $\binom{2h_i+d_i-1}{d_i}\le2^{2h_i+d_i}$ choices. |
| Times placed along the tree | $(n+1)D^{t-1}$ | Fix the earliest root site. Each parent site gives at most $D$ possible partner times, which determine the child's translation. |
| Remaining edges, loops included | $2^{13t}$ | There are one to three. Their ordered endpoints have at most $3(4t+8)^6$ descriptions. This is at most $2^{13t}$ at $t=2$ and grows by a smaller factor thereafter. |

The six powers of two sum to $37t$ in the exponent. Absorbing $n+1\le2n$ gives at most $n2^{38t}D^{t-1}$ descriptions. Use the probability bound only for descriptions satisfying the state-forest and cycle conditions of Section 3. With $K=2^{42}>2^{38}\cdot4\exp(1)$, the total probability for $t\ge2$ is at most
$$
 \sum_{t\ge2}K^t\theta^{t-1}=\frac{K^2\theta}{1-K\theta}.
$$

## 6. Short intervals and single clusters

First seek a permutation with no compatible equalities of lengths 2 or 3. For length $\ell$ there are at most $4(n-\ell+1)$ tests. Each uses exactly $\ell$ original positions, possibly changed by the two endpoint swaps. Exposing all but one gives probability at most $1/(n-\ell+1)$, so the sum $\mu$ of the failure probabilities is at most 8.

Split each test into the disjoint events specifying failing injective assignments of labels to its positions. Join two such events when they share a position or a label. This is a lopsided dependency graph. To see why, force the labels of one event $E$ into their positions, successively interchanging each desired label with the current occupant. This gives the uniform law conditional on $E$, since every step has a constant number of preimages. A true event disjoint in positions and labels stays true. Bayes' rule gives $\Pr(E\mid\text{avoiding any collection of nonneighbors})\le\Pr(E)$ whenever the conditional probability exists. This is the random-permutation case of the injection lemma. [Lu and Székely, 2007](https://doi.org/10.37236/981)

A fixed position belongs to at most $4[(2+2)+(3+2)]=36$ tests, counting all possible starts and boundary swaps. For a fixed label, its contribution to a failing test of length $\ell$ is at most $\ell/[n(n-\ell+1)]$. Indeed place it at one of the $\ell$ sites, then leave a different label to be forced at the end. Summing over tests gives at most $20/n$. An atomic event uses at most three positions and three labels. The sum of its neighbors' probabilities is at most $3[36/(n-2)+20/n]$. Set $x_E=(65/64)\Pr(E)$. Since $n\ge2^{100}$, the neighbor product is at least $1-\sum x_F\ge64/65$. The lopsided local lemma gives
$$
 \Pr(\text{no length 2 or 3 failure})\ \ge\prod_E(1-x_E)
 \ \ge\exp[-8(65/64)^2]\ >\exp(-9).
$$
Here $x_E\le1/65$ implies $\log(1-x_E)\ge-(65/64)x_E$.

It remains to bound a certificate with $t=1$ and no length 2 or 3 equality. Its $r\le3$ edges use at most six times in a span of 15. A single edge could form one cluster only at distance at most three, so there are at least two distinct edges. Each has length at least four. Its contributing set of original positions determines both endpoint states. Indeed the interval at times $i<j$ uses $i+1,\ldots,j$ before flips. The left flip replaces $i+1$ by $i$, and the right flip replaces $j$ by $j+1$. Immediately after the smallest contributing position there is a hole exactly when the left endpoint was flipped. Immediately before the largest there is a hole exactly when the right endpoint was flipped. For length at least four the tests at the two ends are separate.

The two edges therefore prescribe zero sums on distinct nonempty sets of positions. Their union is contained in at most 17 consecutive slots. The positions outside their union have membership vector $00$. Among the other vectors $01,10,11$ at least two types occur, because both sets are nonempty and distinct. Take a pivot position of each of two different types and leave the $00$ positions unexposed. Conditional on every other label, the two equations uniquely determine both pivot values in the abelian group, since the two column vectors have determinant $\pm1$. The probability is at most $1/[(n-16)(n-15)]\le4/n^2$. There are at most $n+1$ starting times and at most $32^4$ descriptions of the endpoints of two edges on 16 time sites with two states each. The loss from these certificates is less than $2^{24}/n$.

The boundary comparisons, the certificates with $t\ge2$, and the remaining certificates with $t=1$ together cost at most
$$
 96\theta+\frac{K^2\theta}{1-K\theta}+\frac{2^{24}}{n}
 <2^{-14}<\exp(-9).
$$
This is an unconditional union bound, so we can subtract it from the probability given by the local lemma. Some permutation avoids all three losses and all length 2 and 3 failures. Its incidence multigraph is a forest. Section 2 gives the required strong order.

The numerical inequalities and finite mask checks can be reproduced with `python -B scripts/check_zero_lengths.py` from the project directory.

**AI use.** I set the task. The prefix-constraints agent of GPT-6.2 Astra developed the state forest and the count at the first cycle. The coordinating GPT-6.2 Astra session supplied the exposure of gaps in increasing size, the local lemma for short intervals and the common constant for arbitrary lengths. The height-and-torsion agent independently checked the boundary cases, local lemma and constants.
