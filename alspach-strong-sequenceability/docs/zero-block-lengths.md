# Strong orderings when few lengths can sum to zero

[中文版](zero-block-lengths.zh-CN.md)

Let $A$ be a set of $n$ distinct nonzero elements of an abelian group, with total $s$. A strong ordering has no nonempty proper interval with sum zero. Suppose the sizes of the nonempty proper zero-sum subsets lie in a set $L\subseteq\{2,\ldots,n-1\}$. The following criterion uses only these possible sizes.

Use the prefix positions $0,\ldots,n$ if $s\ne0$, and $0,\ldots,n-1$ if $s=0$. In the latter case the last vertex always equals the initial vertex, so the retained positions must all have distinct values. Join two positions by an edge when their distance belongs to $L$. Write $D$ for the maximum degree. Every vertex has at most $2|L|$ neighbors.

**Theorem.** The set $A$ has a strong ordering if $D=0$ or $n\ge207D+29D^{3/2}$. If the elements of $A$ all have the same image of order $q$ under a group homomorphism, it suffices that
$$
 n\le\max\left\{2q+1,\ \frac{q(q^2-117)}{320}\right\},\qquad q\ge2 .
$$
The second term gives 3,182 elements at $q=101$. It applies for every kernel and at every group order. The first term is the earlier single-coset theorem. The general large-set theorem has an unspecified lower threshold. Here we give an explicit check for each set size. [Earlier single-coset and large-set proofs](large-set-notes.md)

The degree criterion also permits elements inside the kernel. Suppose $h$ elements lie in the kernel and the other $n-h$ all map to a fixed element of order $q$. A zero-sum subset then has size $jq+i$ with $0\le i\le h$ and $0\le j\le\lfloor(n-h)/q\rfloor$. Thus one can use the general criterion with $D$ bounded by $2(h+1)(1+\lfloor(n-h)/q\rfloor)$. This includes sets meeting both cosets in which at least $q$ elements lie outside the kernel.

The proof starts with a uniform random order and chooses which endpoint of each collision to change. Nguyen, Tran and Vu use local exchanges for sufficiently large sets. We count simultaneous interval equations for this particular choice of adjacent swaps. [Nguyen, Tran and Vu, §4](https://arxiv.org/html/2610.40712v1#S4)

## Conditioning on two or three unknown entries

This step bounds the probability estimates in the proof. A position set has a prescribed sum when the elements placed in its slots have that sum. For two or three position sets, classify the slots by their membership bits. Keep a largest class of $c$ slots and choose a single extra slot in each of $d$ other classes. Condition on the values of every other slot. The remaining $c+d$ elements, and hence their total, are fixed. Before the conditioning, all their assignments were equally likely. Thus the ordered values in the $d$ extra slots are now uniform on ordered tuples of distinct remaining elements.

Subtract the membership vector of the large class times the remaining total from the equations. The coefficients of the unknown values are the differences between the chosen membership vectors and that of the large class. If these $d$ differences form a matrix of determinant $1$ or $-1$, the equations determine at most one ordered tuple. The inverse is an integer matrix and acts on every abelian group. The probability is at most $1/[(c+1)\cdots(c+d)]$.

Two different nonempty proper position sets that are not complements have at least three membership types in the square $\{0,1\}^2$. Any three different corners form a triangle with difference determinant $\pm1$. This gives the required matrix for $d=2$. For three sets, suppose the first two have at least three types, and some one of these types occurs with both third bits. If its projection is that of the largest class, take the other third bit and one slot at each of two other projections. Otherwise take both third bits at that type and one slot at a third projection. Subtract the two columns over the same projection. Expanding along the resulting vertical unit vector gives the same triangle determinant. This proves the estimate for $d=3$. [Lean statement for two equations](../lean/GroupSequencing/TwoSubsetStatement.lean)

## Choosing the endpoint of a collision

This step gives sufficient conditions on a random order for the swaps to produce a strong ordering. Write $P_i$ for the original prefix vertex at position $i$. Call an edge $e=\{v,w\}$ bad if $P_v=P_w$. Its position set is the interval $(\min(v,w),\max(v,w)]$ of slots. An *internal* position lies between 1 and $n-1$. At an internal $v$ interchange steps $a_v,a_{v+1}$. Only $P_v$ changes, to $P_v^*=P_v-a_v+a_{v+1}$, and $P_v^*\ne P_v$.

For example, the order $(1,2,4,8,87)$ in $C_{101}$ has vertices $(0,1,3,7,15,1)$. It has the single bad edge $\{1,5\}$. Interchanging the steps at slots 1 and 2 gives $(0,2,3,7,15,1)$ as the new vertices. In a larger set we must also account for collisions that two simultaneous swaps could create.

For a bad edge $e$ we call an internal endpoint $v$ blocked under either of the following conditions.

1. A different bad edge has an endpoint at distance one or two from $v$.
2. The new $P_v^*$ equals the original value at a neighbor $k$ of $v$ other than the opposite endpoint of $e$.

For the single-coset result we only use distance one in the first condition. When the cubic bound adds any cases we have $q\ge5$. Two centers at distance two then lie in different residue classes modulo $q$, so their changed vertices cannot collide.

If every bad edge has an unblocked endpoint, choose one on each edge and swap at all chosen positions. Multiple edges can choose the same position. Distinct chosen positions are never adjacent, since one would have blocked the other. The swaps are therefore disjoint. Every original bad edge has at least one changed endpoint. The partner on that edge cannot be hit if it stays in place, since $P_v^*\ne P_v$. The second blocking condition takes care of every other unchanged vertex. It remains to exclude collisions between two changed vertices. These two positions must be neighbors in the graph, and their choices came from different bad edges.

## Probability of two required equations

We use this bound for edges near the boundary and for two nearby collisions. For two distinct original edges the position intervals differ. If they are complements, simultaneous zero sums require $s=0$, but in that case all retained intervals omit slot $n$. For the second blocking condition the new position set, when $k>v$, is $\{v\}\cup[v+2,k]$. When $k<v$ it is $[k+1,v-1]\cup\{v+1\}$. The edge length is at least two, so this set has a gap and differs from the original interval of $e$. On the same side of $v$ it shares slot $v+2$ or $v-1$ with that interval. On opposite sides they share $v$ or $v+1$. Hence the two sets are not complements.

In all the two-equation tests below, a membership type has at most two slots. To see this for two original intervals with nearby endpoints, place the slots on a circle. Each of the two intervals has at most two cuts separating member slots from the rest. If all four types occur, there are exactly four runs, one per type. Two cuts at circular distance at most two force one run to contain at most two slots. This also applies to the exceptional pair of centers $1,n-1$. For a changed vertex versus an original vertex, the two intervals before the swap share the cut $v$ and have at most three types. The two slots modified by the swap have different membership bits for the first interval. Each formerly absent type can therefore acquire at most one slot.

The largest membership class thus has $c\ge(n-2)/3$. By conditioning on two entries, each required pair of equations has probability at most
$$
 p_2=\frac{9}{(n+1)(n+4)} .
$$

## Probability of three required equations

This step covers blocking at both ends of an edge and the collision of two changed vertices. Consider first an edge $v<w$ whose endpoints lie in $[3,n-3]$ and whose length is at least five. A witness that blocks $v$ has one remote endpoint $k$. Its position set agrees with an interval between $v$ and $k$ after changing at most two slots. For a witness of the first kind the local endpoint moves by one or two slots. For a witness of the second kind the adjacent swap exchanges two slots. The corresponding description holds at $w$.

Suppose both ends are blocked. If either witness uses a changed vertex, call that endpoint $w$ for this argument, reversing left and right if necessary. The witness indicator changes between slots at cuts $w-1$ and $w+1$. The original edge has neither cut. The local cuts of the other witness lie within two of $v$, and its single remote cut can account for at most one of these changes. Thus the third bit changes at a place where the first two bits stay constant.

If both witnesses are original edges, write their local cuts as $u=v+\epsilon$ and $z=w+\eta$, with $1\le|\epsilon|,|\eta|\le2$. If the first witness does not end at $z$, that cut again changes only the third bit. Otherwise an original edge joining $u$ and $z$ is bad together with $e$. We count this last case as a two-equation test. In the single-coset proof, $\epsilon,\eta$ are both $1$ or $-1$, and $q$ divides $\epsilon-\eta$. Thus $\epsilon=\eta$. The intervals of $e$ and its translate by one cannot both sum to zero because their two differing elements are distinct. In this case no separate test is needed.

For two changed vertices, write $v<w$ for the centers, with $w-v\ge3$. Their original edges provide the first two intervals. The third set is $\{v\}\cup[v+2,w-1]\cup\{w+1\}$. Among the cuts $v-1,v+1,w-1,w+1$ at least three are different internal cuts unless $(v,w)=(1,n-1)$. The first two intervals can change outside $v,w$ only at their two other endpoints. Thus the third bit again changes alone at some cut. For $(1,n-1)$ we count the two original bad edges directly.

In all three-equation cases, replace the input sets by the original intervals between their stated endpoints $v,w$ and the two remote endpoints. For two blockers this changes at most two slots at each end. For two changed vertices only the third set changes, in at most four slots. The three intervals on the circle have together at most four cuts and hence at most four runs. Away from the four modified slots some membership type still occupies at least $(n-4)/4$ slots. The isolated change of the third bit gives both heights over a common projection. Conditioning on three entries now bounds every such event by $p_3$ with
$$
 (n+1)p_3 < 64/n^2 .
$$
Indeed $c+1\ge n/4$, $c+2\ge(n+4)/4$, and $c+3\ge(n+8)/4$. Complementary first intervals contribute zero probability as above.

## Counting the choices

This step proves the two bounds in the theorem. Write $E$ for the number of edges, so $E\le(n+1)D/2$. In the general graph treat an edge separately if it touches $0,1,2,n-2,n-1,n$ or has length two, three or four. There are at most $6D+3(n+1)$ such edges. Assign each one any internal endpoint. It has at most $5D$ blocking witnesses, four nearby positions with at most $D$ incident edges each, and at most $D$ tests against old vertices. For every other edge either of its two ends will suffice. There are at most sixteen nearby original edges joining $v+\epsilon$ to $w+\eta$. The remaining pairs of blocking witnesses number at most $25D^2$ per edge.

Finally, the two changed centers determine an unordered edge of the graph. Each has at most $D$ choices for the original bad edge that chose it. This gives at most $ED^2$ tests with three equations and $D^2$ exceptional tests for centers $1,n-1$. By the two probability bounds and the union bound, the chance that the construction fails is less than
$$
 \frac{207D}{n}+\frac{279D^2+832D^3}{n^2}.
$$
In detail the two-equation count is at most $(6D+3(n+1))5D+16E+D^2$. The three-equation count is at most $26ED^2$. If $n\ge207D+29D^{3/2}$ and $D\ge1$, then $n(n-207D)>279D^2+832D^3$ by multiplication. The failure bound is less than one. If $D=0$, every ordering already works.

For the single coset take $L$ to be the proper positive multiples of $q$. Vertices can coincide only at equal residues modulo $q$, so $D\le\lfloor n/q\rfloor$. We have used only distance one in testing neighbors of a proposed swap. It now suffices to treat edges touching $0,1,n-1,n$ separately. Both endpoint witnesses of any other edge have their local cuts at distance at most one from the respective endpoint. Its length is at least $q\ge5$. The same proof of a lone third-bit change applies. There are at most $4D$ special edges. Each has at most $3D$ blockers for its assigned endpoint. At the other edges the two endpoints have at most $9D^2$ pairs of blockers. Including the double-swap tests, the total failure probability is less than
$$
 (12D^2+D^2)p_2+10ED^2p_3
 \ \le\ \frac{117D^2+320D^3}{n^2}.
$$
Substituting $D\le n/q$ proves the cubic term whenever it is positive and $n$ lies in its range. For $q<5$ that term is negative. The earlier single-coset theorem gives the $2q+1$ term. [Earlier proof](large-set-notes.md)

**AI use.** I set the task. GPT-6.2 Astra developed the swaps, the conditioning argument and the numerical bounds. Its prefix-constraints agent checked the cases independently. Its height-and-torsion agent formalized the two-coordinate uniqueness assertion.
