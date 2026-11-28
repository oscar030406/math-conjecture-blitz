# Ordering the complement of a binary subspace

[简体中文](binary-subspace-complements.zh-CN.md)

**Theorem.** Let $H$ be any subspace of a finite vector space $G$ over $\mathbb F_2$. The complement $G\setminus H$ has a strong ordering, including after deletion of any one or two of its elements. If $\dim H\ge2$ and $\dim(G/H)\ge2$, then $(G\setminus H)\cup B$ has a strong ordering for every $B\subseteq H\setminus\{0\}$ that has a strong ordering in $H$.

In the last assertion one may also delete prescribed elements outside $H$ with linearly independent images in $G/H$. For quotient dimension $k\ge3$ any number through $k$ is allowed. For $k=2$ the bound is one.

An ordering is strong if the path starting at zero and successively adding the listed elements visits distinct vertices, with the sole permitted equality between its initial and final vertices. We call the difference of two adjacent vertices their color. In a binary vector space their difference equals their sum. A simple cycle whose edge colors constitute the desired set gives a strong ordering after translating any vertex to zero. Cutting the cycle at any one edge gives a strong ordering of all the other colors.

## Three labels on the height field

Write $G=Q\oplus H$ and display the quotient coordinate first. The desired colors are $Q^*\times H$, where $E^*=E\setminus\{0\}$. First suppose that $k=\dim Q$ and $r=\dim H$ are both at least two. Identify $Q,H$ additively with the binary fields of the corresponding orders. Let $\gamma,g$ generate their multiplicative groups. Our construction will use three different labels from $Q^*$ to specify the quotient coordinates above the heights $h\in H$.

Set $d=g^{-1}$ and $t=1+d$. We need labels $X(h)$ such that

$$
 X(h)=X(h+t),\qquad X(h)\ne X(gh)\quad(h\ne 0,d).
$$

Here is an explicit choice. Let $\ell(h)$ be the coefficient of $g^{r-1}$ in the polynomial-basis expansion of $h/t$, and encode $h$ by the binary word

$$
 D(h)=(\ell(h),\ell(gh),\ldots,\ell(g^{r-2}h)).
$$

This linear map has kernel $\{0,t\}$. It vanishes on $t$. If the polynomial for $h/t$ has degree $j\ge1$, multiplying it by $g^{r-1-j}$ gives leading coefficient one in degree $r-1$, without reduction. Hence $D(h)$ is nonzero in this case. The word $D(gh)$ shifts $D(h)$ one place to the left and appends a bit. The two words coincide precisely when $(1+g)h$ is zero or $t$, that is, $h=0$ or $h=d$.

Use one label for each last bit when its final run has odd length, and the third label when that run has even length. Two different words related by one shift receive different labels. Appending the opposite bit starts a run of length one. Appending the same bit to a nonconstant word increases the final run length by one. A constant word shifted with the same bit does not change. Applying this rule to $D(h)$ gives $X(h)$. This is the binary de Bruijn graph coloring described by Roy Dale Bryant. [Covering the de Bruijn Graph](https://upload.wikimedia.org/wikipedia/commons/b/bc/Covering_the_de_BRUIJN_graph._%28IA_coveringdebruijn00brya%29.pdf)

## A cycle for all colors with both coordinates nonzero

Read the heights in the order $1,g,\ldots,d$. On lap $j$ use vertex $(\gamma^jX(h),h)$ at height $h$. Concatenate the laps for $j=0,\ldots,|Q|-2$ and close the list. Every vertex of $Q^*\times H^*$ occurs once. For each fixed height edge $h\to gh$, its height color is $(1+g)h$, so these colors run through $H^*$ exactly once per lap. Inside a lap its quotient color is $\gamma^j(X(h)+X(gh))$, which runs through $Q^*$ over all $j$. For the connecting edge from $d$ to $1$ on the next lap it is $\gamma^j(1+\gamma)X(1)$, since $X(d)=X(1)$. This also runs through $Q^*$. The full cyclic list is therefore one simple cycle with each color of $Q^*\times H^*$ once.

We change just the segment in lap zero from height $1$ to height $d$. Reverse its list of edge colors. Equivalently, read its vertex list backwards and add the sum of its two endpoints to every vertex. This fixes both endpoints of the path. That sum is $(0,t)$, so a reversed vertex formerly at height $h$ becomes $(X(h),h+t)=(X(h+t),h+t)$. The heights now form $H\setminus\{t\}$. Thus the modified cycle replaces exactly one vertex $(X(t),t)$ with $w=(X(t),0)$ and preserves every edge color. It remains simple.

## Joining the colors of height zero

Let $v=(e,b)$ be the next vertex after $w$ on the modified cycle. Then $e,b$ are both nonzero. On the height-zero plane there is a cycle with all colors $Q^*\times\{0\}$ and with $u=w+(e,0)$ next to $w$. Indeed the cycle of vertices $1,\gamma,\ldots,\gamma^{-1}$ in $Q$ has all nonzero differences. Scaling by $e/(1+\gamma)$ and translating sends its first edge to $wu$.

The two cycles meet only at $w$. Traverse the small cycle so that its last edge is $u\to w$, then traverse the large cycle starting with $w\to v$. In the resulting closed walk, replace the middle vertex of $u,w,v$ by

$$ z=u+w+v=(0,b). $$

The two colors exchange places because $u+z=w+v$ and $z+v=u+w$. The new vertex is outside the large cycle, whose quotient coordinates are all nonzero, and outside the small cycle, whose heights are all zero. The other occurrence of $w$ remains. We now have a simple cycle of length $(|Q|-1)|H|$ using every color of $G\setminus H$ exactly once. Cutting any edge proves the deletion assertion in these dimensions.

## Adding an ordered subset inside the subspace

Take a nonempty $B$ with a strong ordering in $H$. Write $b_1$ for its first color, and choose a height $a_1$ outside its path starting at zero. Such a height exists. If $|B|\le |H|-2$ the path has at most $|H|-1$ vertices. Otherwise $B=H^*$ sums to zero, so its simple cycle also has only $|H|-1$ distinct vertices. In particular $a_1$ differs from both $0$ and $b_1$.

Write $w=(\beta,0)$ and $v=(e,b)$ as above. The reversal freed $(\beta,t)$ and deleted height $t$ from its lap. The point $w$ is internal to the reversed segment since $t$ differs from its endpoint heights $1,d$. Thus its neighbor has $b\ne0,t$. Use an invertible linear map of $H$ that sends $t,b$ to $b_1,a_1$, respectively. The two pairs each consist of distinct nonzero vectors. Now $(\beta,b_1)$ is free and $v=(e,a_1)$. Also $e\ne\beta$ because the edge $wv$ has nonzero quotient color.

Specify three consecutive vertices $0,w,u$ on the height-zero cycle, where $u=(\beta+e,0)$. These vertices are distinct. An affine binary map can send any ordered triple of distinct points to another, since the two differences from the first point are independent. Apply such a map to the small field cycle and make the same join as above. This preserves the edge $w\to0$ in a suitable orientation. The resulting circle meets $\{0\}\times H$ at just $0$ and $(0,a_1)$, and $(\beta,b_1)$ is still free.

Start that circle at zero and finish with the edge $w\to0$. Then run the path of $B$ at quotient coordinate zero. These two parts meet exactly at zero, as the second avoids $a_1$. Replace the junction of $w,0,(0,b_1)$ by $(\beta,b_1)$. This exchanges its two colors, eliminates the repeated visit at the junction, and creates no further collision. When the path of $B$ closes, the resulting full walk closes exactly at its end. Otherwise it is a simple open path.

The first $|Q|-3$ edges still traverse the small field cycle from $0$ to $u$ along the arc that avoids $w$. If $B$ is empty, choose the same three prescribed small-circle vertices and start at zero in the same way. Any string of at most $k$ consecutive colors on the primitive field cycle is independent. In the forward direction it is a nonzero multiple of $1,\gamma,\ldots,\gamma^{j-1}$ with $j\le k$. Reversal and an affine change of vertex coordinates preserve this independence of differences. Thus the first $\min(k,2^k-3)$ colors have independent projections in $Q$. Any independent list of projections extends to a basis of $Q$. Send the initial projections to the prescribed projections by an invertible map of $Q$ and add a linear map $Q\to H$ to supply the prescribed heights. This transformation fixes $H$ pointwise and preserves the full exterior color set. Delete the specified prefix. The suffix of a simple path or a cut simple circle gives the desired ordering.

## Deleting two prescribed colors

Still let $r,k\ge2$. We need a circle having consecutive colors of equal quotient projection and consecutive colors of different quotient projections. In the small cycle, $|Q|-2\ge2$ consecutive original edges survive consecutively through the join. Their quotient colors are distinct.

For equal projections, rename the three labels so that $X(g^{-2})=\gamma X(1)$. This is possible since $X(g^{-2})\ne X(d)=X(1)$. In the three vertices of heights $g^{-2},d,1$ between laps one and two, the outer quotient coordinates are then equal. Both laps are present since $|Q|-1\ge3$, and the modification affects only the inside of lap zero. Thus the two consecutive edge colors have equal quotient projection.

The invertible linear maps preserving $H$ are transitive on each of these two types of ordered color pairs. For different projections, send the independent projections to the target projections in $Q$, and prescribe a linear map $Q\to H$ on these two vectors to adjust their heights. For equal projections, first send the nonzero difference of the two heights to the desired difference by an invertible map of $H$. Align the common projection in $Q$ and adjust its height by one linear map $Q\to H$. In either case, put the two prescribed colors next to each other and delete their edges.

There is also an equal-projection deletion for nonempty $B$ of nonzero total $s$ when $k=2$. Prescribe two outside colors with sum $(0,s)$. For a singleton $B$, place these two colors consecutively on the exterior circle and replace them by their sum. For larger $B$ its first step differs from $s$. Repeat the construction for $B$ with $a_1=s$. Its path meets $s$ only at the end. The three vertices $0,w,u$ now exhaust the small circle. Writing $u=(u_0,0)$, the full walk starts with the vertices $0,u,(0,s)$. It visits $(0,s)$ again at its end. These are its only equal vertices. Delete the first two steps. The remaining walk is a simple circle and the two deleted colors have sum $(0,s)$. A linear map on $Q$ and a map $Q\to H$ can send these colors to the prescribed pair while fixing $H$ pointwise.

The same conclusion holds for $k\ge4$. Choose $H'\supset H$ of codimension two in $G$ excluding the common nonzero projection of the two colors modulo $H$. First include $B$ inside $H'$ using $\dim(H'/H)=k-2\ge2$. The inner set $(H'\setminus H)\cup B$ still has total $s$, as each full $H$-coset has sum zero. Now apply the case of quotient dimension two to $G/H'$.

## Dimensions zero and one

If $Q=0$ the complement is empty. When $H=0$ the nonzero elements of $G$ form the colors of the field cycle above for $\dim G\ge2$. A group of size at most two is immediate.

If $H=\{0,h\}$ and $Q\ne0$, first cut the full field cycle at the color $h$. To omit a further element $a$, use an invertible binary linear map that sends two consecutive colors of that cycle to $h,a$. Consecutive colors are distinct and nonzero, as are $h,a$, so each pair extends to a basis. Deleting the two neighboring edges leaves a simple path.

Finally suppose $|Q|=2$ and $r\ge2$. Use the field cycle on $H^*$ to order its nonzero colors. Insert one zero height step at an internal vertex, and attach quotient coordinate one to every step. The old height vertices were distinct except for the closing repetition. The insertion duplicates one internal height at two successive times, whose quotient parities differ. The total number of steps is $|H|$, which is even, so the result is a simple cycle using the whole nonzero coset. Again cut any edge to omit its color.

In this last case all pairs of distinct colors have the same projection and the transitivity proof applies. For $H=0$, any two colors are independent and can be placed consecutively on the field cycle. For $|H|=2$, let $h$ be its nonzero element and $a,b$ the additional deletions. If $h,a,b$ are independent, send the first three consecutive field colors to them by a linear map. Those first colors are a nonzero multiple of $1,g,g^2$, independent in dimension at least three. If $h,a,b$ are dependent, they are the three nonzero elements of a plane. Deleting them is exactly the complement of that plane, already proved above.

For quotient dimension one and $\dim H\ge2$ we can also include a nonempty inner set $B$ if its strong ordering has linearly independent distinct nonzero prefix sums. This includes an independent set or a minimal dependent set, in any size. On the exterior circle based at zero, let its last edge start at $(1,e)$. The circle visits exactly half the heights in each layer. Write $U,V$ for the unused heights in layers zero and one. Both $U$ and $e+V$ omit zero and have size $|H|/2$, so they intersect. Also $U$ spans $H$, since a proper subspace of that size contains zero. Choose $u_1\in U\cap(e+V)$ and extend it to a basis from $U$. An automorphism of $H$ sends the nonzero prefix vertices of $B$ to elements of that basis, with its first vertex sent to $u_1$. Follow the exterior circle with this inner path and replace the joining zero by $(1,e+u_1)$. The new height lies in $V$, and the two incident colors exchange places. Undo the automorphism to recover the specified inner set.

## Examples and earlier results

Encode a vertex by the integer $2^k h+u$ for quotient coordinate $u$ and height $h$ in polynomial bases. For $k=r=2$ the script produces the twelve colors $(1,3,15,2,9,13,5,10,14,6,11,7)$. For $k=2,r=3$ it gives $(3,2,26,1,14,18,15,27,30,21,5,10,19,13,25,31,22,6,11,17,9,7,23,29)$. The command `python -B scripts/check_binary_subspace.py` reconstructs both cycles and checks their colors and vertices directly.

Friedlander, Gordon and Miller proved that $\mathbb F_2^r$ has a directed $R^*$-terrace for $r>1$, $r\ne3$. Headley records this as Lemma 1 and gives the rank-three exception in Lemma 2. A directed $R^*$-terrace uses all nonzero elements and has three consecutive vertices $a,b,c$ with $a+c=b$. Our height labels above give one construction for every $r\ge2$, including three. [Headley, pp. 345–346](https://doi.org/10.1016/0012-365X(94)90396-4)

Costa, Morini, Pasotti and Pellegrini define relative difference families by collecting both signs of each undirected edge difference over a family of base graphs. In a binary group these signs coincide, so our single cycle has multiplicity two in their convention. Their constructions of relative Heffter arrays use cyclic groups. [A generalization of Heffter arrays, Section 2](https://arxiv.org/abs/1906.03932)

Bedert, Bucić, Kravitz, Montgomery and Müyesser give distinct nonempty prefix sums for every sufficiently large subset of a binary group. For zero-sum sets, the final prefix is zero, so their result already gives a strong cycle and hence also the single-deletion result in that range. The construction here specifies the vertices and needs no size threshold. [On Graham’s rearrangement conjecture over $\mathbb F_2^n$](https://arxiv.org/abs/2508.18254)

**AI use.** I set the task. The prefix-constraints agent of GPT-6.2 Astra derived the height labeling, the reversal, the first cycle join and the two-deletion argument, and wrote the checker. The coordinating GPT-6.2 Astra session proposed the subspace-complement problem and proved the extension to an ordered set in the subspace with independent outside deletions.
