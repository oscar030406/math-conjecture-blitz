# Three turns and the steps below the residue of the total

[简体中文](three-turn-minimum.zh-CN.md)

Let $A$ be a set of distinct integers in $[1,N-1]$. Suppose their integer sum is $2N+s$, where $s=\min A$. Then $A$ has a strong ordering modulo $N$. The same holds after multiplying the given residue set by a unit and taking positive representatives. The integer $s$ need not divide $N$.

More generally, for total $2N+s$ with $0<s<N$, it suffices that the sum of all elements at most $s$ is at most $s$. If this sum is less than $s$, no subset sums to $s$. If it equals $s$, the last section expands the single step $s$ into the actual small steps. [Single-target theorem](one-target-circle.md)

For $s=\min A$ set $B=A\setminus\{s\}$. Its positive total is $2N$, so it has a strong cycle by the two-turn theorem. Our construction starts from that cycle. [Two-turn theorem](cyclic-two-turns.md)

## A short edge or its complementary arc

Write $b=|B|$. Since each step is less than $N$ and $B$ sums to $2N$, we have $b\ge3$. For $b=3$, the only proper subset of sum $2N$ is $B$. A subset of sum $N$ must be a pair, since each step is less than $N$ and a singleton complement would have sum $N+s$. Two elements of $B$ cannot sum to $N$, since the third would equal $N$. Thus the pair must have the form $\{s,x\}$. There is at most one such $x$. Name the other two steps $c,d$, choosing $x$ arbitrarily if there is no such pair. The order $x,c,s,d$ separates the pair and breaks up $B$.

Now $b\ge4$. Since all $b$ steps exceed $s$ and their sum is $2N$, we have $2s<N$. Fix a strong cycle of $B$, with vertex set $W$ of size $b$ in $C_N$. Put
$$
 P=W\setminus(W+s),\qquad Q=W\setminus(W-s).
$$
If two consecutive cycle vertices $v,w$ belong to $P$, start the order at $v$, traverse that one edge, insert $s$ and follow the remaining cycle edges. The two initial actual vertices, in coordinates based at $v$, correspond to $v,w$. All later vertices are the translates by $s$ of the complementary arc, whose vertex set is $W$. The two portions are disjoint. If two consecutive vertices belong to $Q$, start at $w$, traverse the complementary arc first, insert $s$ and traverse $v\to w$ last. Now the two translated vertices $v+s,w+s$ are outside $W$. This also gives a strong order.

Suppose neither construction works. Each of $P,Q$ is then an independent set in a cycle of length $b$, so $|P|=|Q|\le b/2$.

## The possible runs of vertices spaced by $s$

View the original positive cycle on a real circle of circumference $2N$, with its strictly increasing prefix coordinates reduced modulo $2N$. Map it to the circle of circumference $N$. Strongness makes the projection injective on its $b$ vertices. Every closed arc of spatial length $s$ has two disjoint lifts, and each lift contains at most one vertex, because every step of $B$ exceeds $s$.

If $x,x+s$ belong to $W$, their lifts must be on different copies of this arc. No further vertex can lie between them. If $x,x+s,x+2s$ belong to $W$, the two outer vertices are on the same copy of the arc of length $2s$. They are consecutive along the actual positive cycle: two steps of $B$ already have sum greater than $2s$. Thus this triple uses a step exactly $2s$, and the middle vertex is the only other vertex of $W$ in that spatial arc. There can be at most one such triple because all steps are distinct. In particular no four consecutive points of a $+s$ progression lie in $W$. No entire translation orbit lies in $W$ either: its length would be at least three and would give three different starts of triples.

The directed adjacency $x\to x+s$ on $W$ therefore consists of singletons, pairs and at most one triple. Write $l,p,t$ for their respective counts, with $t\le1$. We have
$$
 b=l+2p+3t,\qquad |P|=|Q|=l+p+t.
$$
Thus $l\le t$. If $l=t=1$, both $P,Q$ have size $b/2$. The only independent sets of this size in an even cycle are its two alternating classes. The singleton belongs to both $P$ and $Q$, while the first point of the triple belongs only to $P$ and its last only to $Q$. The two sets can be neither equal nor disjoint, a contradiction. It remains to treat a union of pairs, possibly together with one triple, with no singleton.

## Reading the original increments

Call the pairs and the possible triple the runs. Their occupied spatial arcs are disjoint: between two neighboring points in a run there is no other vertex of $W$. Order the $M=p+t$ runs around the spatial circle. For each run denote its first position by $x_i$. Its two entry points in the two lifted passes are $x_i,x_i+s$. Its two exit points have the form $z_i,z_i+s$, with $z_i=x_i$ for a pair and $z_i=x_i+s$ for a triple. Relative to these two ordered points label the possibilities 0 and 1. In a pair the entry label is also the exit label. In the triple the entry at $x_i$ uses the step $2s$ to reach $x_i+2s$ and the entry at $x_i+s$ is unchanged, so both exit labels are reversed.

Let $g_i$ be the positive forward distance from $z_i$ to $x_{i+1}$, using cyclic indices. There are two steps between these runs, one per lifted pass. Matching exit label 0 to entry label 0, and 1 to 1, would give two equal increments $g_i$. Distinctness of the elements of $B$ forces the crossed matching, giving increments $g_i-s,g_i+s$. Thus $g_i>2s$, the $g_i$ are pairwise distinct, and
$$
 \sum_i g_i=N-ts.
$$
On one complete spatial turn one changes to the other pass over the starting run. Otherwise a proper arc of the original strong cycle would have sum $N$. The crossed matchings and the triple together change the labels $M+t$ times, so $M+t$ is odd.

The next construction can reorder the pairs of increments arbitrarily. Define $G_0=0$ and $G_j=\sum_{i=1}^j g_i$. At each $i$ the first pass takes $g_i+(f_i-f_{i-1})$ where $f_0=0$ and consecutive differences are $s$ or $-s$. The second pass uses the opposite sign. A phase $j$ is a visit above $G_j$ modulo $N$.

### Pairs only

Here $M$ is odd and at least three, and $G_M=N$. Choose the index named $M$ so that $g_M\ne3s$. For $j\le M-2$ take $f_j=0$ at even $j$ and $-s$ at odd $j$. Set $f_{M-1}=-2s$ and $f_M=-s$. Take both passes and insert the extra step $s$ immediately before the last step of the second pass.

The offsets at phase 0 are $0,-s,s$. At phase $M-1$ they are $-2s,s,2s$. At every other phase they are $0,-s$, since the second pass starts at $-s$ and uses the opposite increments. All values within each phase are distinct. At neighboring phases a collision could occur only when their gap is a difference of two offsets. In the forward direction the largest such difference is at most $2s$ except for the last gap from phase $M-1$ to phase 0, where it can be $3s$. Every gap exceeds $2s$, and $g_M\ne3s$. Two or more consecutive gaps have sum greater than $4s$, the largest possible absolute offset difference. This accounts for collisions modulo $N$ in both directions and proves that the order is strong.

### One triple and the other runs pairs

Here $M$ is even, $G_M=N-s$, and $B$ also contains the single step $2s$. None of the $g_i$ equals $3s$, since otherwise the pair of increments at its gap would use $2s$ again. Take $f_j=0$ at even $j<M$ and $-s$ at odd $j<M$, then set $f_M=-2s$. Use the two passes followed by the steps $s,2s$ in that order.

The offsets over phase 0 are $0,-3s,-2s,-s,s$. In fact the first pass ends at $-3s$, and the two passes together end at $-2s$. Other even phases have offsets $0,-3s$ and odd phases have offsets $-s,-2s$. The spatial gaps are $g_1,\ldots,g_{M-1},g_M+s$. Between neighboring phases the largest forward offset difference is at most $3s$. A gap strictly between $2s$ and $3s$ cannot cause equality because each offset is a multiple of $s$. No gap is $3s$, and any two consecutive gaps total more than $4s$. Also $N>4s$ because $M\ge2$ and each $g_i>2s$. Hence the displayed vertices are all distinct modulo $N$. This disposes of the last case.

## Expanding the step $s$

Suppose $C=\{a\in A:a\le s\}$ has total $s$, and hence all steps in $B=A\setminus C$ exceed $s$. We already have the result when $C=\{s\}$. For $|C|\ge2$ introduce one temporary step $s$, which differs from every step of $B$. The order just constructed for $B\cup\{s\}$ will provide positions for the members of $C$.

If $|C|\ge3$ and $b\ge4$, consider the open spatial arc traversed by the temporary step. Its lifts to the real line are spaced by $N$. Since $2s<N$ and the entire path has length $2N+s$, at most three copies meet the path. One is the interior of the temporary step itself. Each other copy contains at most one old vertex, since all other steps exceed $s$. Thus there are at most two old vertices strictly inside the insertion arc. The grasshopper theorem orders the $|C|$ distinct positive elements to avoid these two positions. [IMO 2009, Problem 6](https://www.imo-official.org/assets/documents/problems/2009/IMO2009SL.pdf) The new internal vertices are distinct by positivity and $s<N$. If $b=3$, the original four-step word has five vertices, leaving at most three forbidden points other than the ends of the temporary step. Use the same theorem for $|C|\ge4$. The remaining case $|C|=3$, $b=3$ has six steps and follows from the independent certificate through seven elements. [Finite certificate](../certificates/universal-7.json)

Now let $C=\{p,q\}$ with $p+q=s$. The certificate through seven elements handles $b\le5$, so suppose $b\ge6$. In particular $N>3s$. Reuse the cycle $W$ of $B$ and the sets $P,Q$ above. Suppose first that a cycle edge $v\to w$ has both ends in $P$. Try the edge followed by $p,q$ in either order and then the complementary arc. Among $w+p,w+q$ at most one belongs to $W+s$: the arc $[w-s,w]$ already contains $w$ and can contain at most one further vertex of $W$. If neither order works, one proposed midpoint must therefore be $v=w+t$, for $t\in\{p,q\}$, and the other is in $W+s$, giving $w-t\in W$. The actual edge from $v$ to $w$ then has length $N-t$. Also $w+s\notin W$, since $w,v$ already occupy the arc $[w,w+s]$.

If $v+s\notin W$, both $v,w$ belong to $Q$. Traverse the complementary arc first and insert the two small steps starting at $v$, using $t$ first. The new midpoint $v+t=w+2t$ is outside $W$. Otherwise the four vertices $w-t,w,w+t,w+2t$ would force two distinct steps of length $2t$ by the same two-lift argument, now with $t<s$. The midpoint also differs from $w+s$ since $p\ne q$. This gives a strong order.

If $v+s\in W$, then $w$ and $v+s$ occur in the same lift: the successive gaps $t,s$ from $w$ to $v$ to $v+s$ each change lifts. Their distance $s+t<2s$ makes them consecutive in the actual positive cycle. Also $v+2s\notin W$: a triple starting at $v$ would give $v$ an outgoing step of length $2s$, whereas its outgoing step is $N-t>2s$. We now have an edge $w\to v+s$ with both ends in $Q$. Traverse its complementary arc first and insert $p,q$ before this final edge. Of the two proposed midpoints $w+p,w+q$ at most one is in $W$. Neither can coincide with the translated far end of the edge: that would require its positive length to be $N-p$ or $N-q$, but its length is $s+t<2s<N-s$. If the original available edge has both ends in $Q$ instead of $P$, reverse the step order of $B$. Its new vertex set is a translate of $-W$, which turns the given pair into an edge in the new $P$.

If neither kind of edge exists, use the two explicit words above. In the pairs-only word the temporary step goes from offset $s$ to $2s$ at phase $M-1$. Only the immediately following phase can put a vertex in this open arc. Its offsets $-s,0,s$ are spaced by $s$, so at most one does. In the triple word the temporary step runs from $-2s$ to $-s$ at phase 0. The previous phase has offsets $-s,-2s$ at distance $g_M+s$ before it, and the next phase has offsets $-s,-2s$ at distance $g_1>2s$ after it. Neither contributes an interior point. All more distant phases in both constructions are separated by more than $4s$. Therefore in either word at least one of the two possible internal vertices avoids the old path. This completes the expansion.

## Example

For $N=34$, $s=3$ and $g_1,g_2,g_3=7,11,16$, take $A=\{3,4,8,10,13,14,19\}$. Its sum is $71=2N+3$. The pairs-only construction gives $(4,8,19,10,14,3,13)$. Its vertices modulo 34 are $0,4,12,31,7,21,24,3$. The example has $s\nmid N$. Splitting its step 3 into 1 and 2 gives the order $(4,8,19,10,14,1,2,13)$ with the additional vertex 22.

For the triple construction take $N=15$, $s=2$ and the base cycle $(4,3,10,7,6)$. Its vertices form the triple $0,2,4$ and the pair $7,9$. One resulting order is $(3,6,7,10,2,4)$, with vertices $0,3,9,1,11,13,2$.

**AI use.** I set the task. The prefix-constraints agent of GPT-6.2 Astra derived the two-pass classification, the explicit orders for the remaining configurations, and the expansion into small steps. The coordinating GPT-6.2 Astra session supplied the two-turn result used for the initial cycle and worked on the complementary case in which no subset sums to $s$. The height-and-torsion agent independently checked the proof for $s=\min A$, including the four-step case and the example modulo 15.
