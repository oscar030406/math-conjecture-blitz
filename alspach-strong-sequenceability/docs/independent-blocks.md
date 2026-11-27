# Strong sequencings from independent blocks

[Chinese version](independent-blocks.zh-CN.md)

Let $A$ be a finite set of distinct nonzero elements of an abelian group. A *strong sequencing* orders $A$ so that its prefix sums, starting at $0$, visit each vertex once, except that the last vertex may equal the first. Equivalently, every nonempty proper consecutive block has nonzero sum. Write $\sigma(X)=\sum_{x\in X}x$. A block is *dissociated* if distinct subsets have distinct sums, including the empty subset. Linear independence over a field implies dissociation in its additive group.

We give a strong sequencing for the union of two dissociated sets at every size. We also treat sets of at least $87$ vectors that can be partitioned into three linearly independent sets. Proposition 3 uses a quotient to bound the rank of every inclusion-minimal counterexample in a vector space.

## Two dissociated blocks

Reversing one block turns each interval that crosses the join into a pair of prefixes. Counting these pairs will also let us use blocks with repeated values in a quotient.

**Proposition 1.** Suppose $A=B\sqcup C$, where both blocks are dissociated. Then $A$ has a strong sequencing. If the block sizes differ, the proof also works for labelled elements whose values may repeat across the two blocks. This form will be used in a quotient.

*Proof.* Write $h=|B|\le m=|C|$. An empty block leaves a single dissociated set, which works in any order. Fix an order on each nonempty block and concatenate the reverse of the $B$ order with the $C$ order. A zero block crossing the join consists of a nonempty prefix from each of the chosen orders, with opposite sums. The two full prefixes may meet in this way because they make the whole sequence. Every block on just one side has nonzero sum.

First choose the $B$ order so that no proper nonempty prefix sums to $-\sigma(C)$. Only one subset can have that sum. If it is a proper nonempty subset, we can start with an element outside it. Now consider a uniform random order on $C$. Each negative $B$ prefix sum is the sum of at most one subset of $C$. A prescribed subset of size $t$, with $0<t<m$, occurs as a prefix with probability $1/\binom mt\le1/m$. The choice of $B$ has already dealt with the full prefix of $C$. The chance of a forbidden meeting is therefore at most $h/m$. This proves the result for $h<m$.

Suppose $h=m\ge3$. If all $C$ orders fail for the chosen $B$ order, at least one forbidden proper prefix occurs every time. Equality throughout the probability bound then forces exactly $m$ subsets of $C$, each of size $1$ or $m-1$. Their prefix events must be pairwise disjoint. A singleton $\{i\}$ and an $(m-1)$-subset $C\setminus\{j\}$ can both occur precisely when $i\ne j$. A mixed family of pairwise disjoint events would therefore have only one event of each kind. Since $m\ge3$, the family must consist of all singletons or all complements of singletons.

Thus there are at most two possible sets of negative $B$ prefix sums for which all orders on $C$ fail. Each such set determines at most one $B$ order. Dissociation recovers the subset belonging to each prefix sum, and sorting these nested subsets by size recovers the order. At least $m!-(m-1)!\ge4$ orders on $B$ avoid $-\sigma(C)$ as a proper prefix, because the one possible proper subset occurs with probability at most $1/m$. One of these orders therefore admits a choice on $C$.

For $h=m=2$, write $B=\{b,b'\}$, $C=\{c,d\}$, $T=b+b'$ and $U=c+d$. A choice of $b$ as the first term in the auxiliary $B$ order can fail only if $b=-U$ or $\{-b,-T\}=\{c,d\}$. Indeed, if the first condition fails, only the singleton prefix of $C$ can be forbidden. If both its choices are forbidden, the second condition holds. Each condition rules out at most one choice of $b$. If both choices failed, relabel so $b'=-U$, $b=-c$ and $T=-d$. Substituting into $T=b+b'$ gives $2c=0$, hence $b=c$, contrary to disjointness. For $h=m=1$, both entries are nonzero and the only blocks to check are the singletons. $\square$

For example, in $\mathbb Z/101$ take $B=\{1,2\}$ and $C=\{4,8,87\}$. The order $(1,2)$ on $B$ avoids $-\sigma(C)=2$ as a proper prefix. The concatenation $(2,1,4,8,87)$ has vertices $(0,2,3,7,15,1)$. Reversing the first two terms makes the ending vertex $1$ coincide with the first nonempty prefix.

## Inserting the kernel elements

A quotient ordering distinguishes vertices in different cosets. To apply Proposition 1 after projection, we need to control the vertices that remain in a single coset.

**Lemma 2.** Let $H$ be a subgroup and put $K=A\cap H$, $E=A\setminus K$. Suppose $K$ has a strong sequencing and that the labelled images of $E$ have a strong sequencing in $G/H$. Then $A$ has a strong sequencing. Keeping the labels lets distinct elements of $E$ have the same image.

*Proof.* Empty $K$ or $E$ is immediate. Lift the steps of the ordered quotient path to their labelled elements of $E$. A run of elements of $K$ inserted at a vertex stays over that quotient vertex. Vertices over different quotient vertices cannot coincide.

If $\sigma(K)\ne0$, the strong sequencing of $K$ has distinct vertices including both ends. Insert it at any vertex of an open quotient path, or at an internal vertex of a closed one. A closed path has such a vertex because its steps are nonzero. The only possible repeat outside that run is the pair of global endpoints.

If $\sigma(K)=0$, its strong sequencing forms a simple cycle. Every proper consecutive segment of that cycle has distinct vertices including both ends. Cut its order into two nonempty pieces. On an open quotient path insert one piece at each endpoint. On a closed quotient path of length at least three, use two different internal vertices. Each piece stays over its own vertex, and the only other pair with equal images on the closed path is the pair of global endpoints.

It remains to handle a closed quotient path of length two with $\sigma(K)=0$. Let $e_1,e_2$ be the two lifts and set $s=\sigma(A)$. The nonempty zero-sum set $K$ contains at least two distinct elements. Choose $x\in K$ with $x\ne s$ and rotate its cycle to the order $(x,R)$. Use the order $(x,e_1,R,e_2)$. The vertices over the zero coset are $0,x,s$, so only the global endpoints can agree. The other coset contains the vertices of the proper segment $R$, translated by $x+e_1$. They are distinct. $\square$

For example, identify vectors in $\mathbb F_2^3$ with integers from $0$ to $7$ by binary expansion and add by bitwise XOR. Take $H=\{0,1,2,3\}$, $K=\{1,2,3\}$ and $(e_1,e_2)=(4,5)$. The lifted order $(2,4,1,3,5)$ visits $(0,2,6,7,4,1)$. Here $s=1$ and $x=2$.

## Rank of a minimal counterexample

Lemma 2 lets us test a putative minimal counterexample by projecting outside a subspace. Proposition 3 turns this test into inequalities for all its subsets.

**Proposition 3.** Let $A$ be an inclusion-minimal counterexample in the additive group of a vector space over a field. Thus every proper subset of $A$ has a strong sequencing. For $X\subseteq A$, let $r(X)$ be the dimension of its span, and put $f(X)=|X|-2r(X)$. Then
$$
f(A)>0,\qquad f(A)\ge f(X)\quad(X\subseteq A).
$$
In particular $|A|>2r(A)$, and deleting $A\setminus X$ removes at least $2(r(A)-r(X))$ elements.

*Proof.* Edmonds' matroid partition theorem says that a labelled vector family partitions into two independent sets exactly when $|X|\le2r(X)$ for every subfamily $X$. By Proposition 1, such a partition of $A$ would give a strong sequencing. Hence $\max_{X\subseteq A}f(X)>0$. [Edmonds, *Minimum Partition of a Matroid Into Independent Subsets*, Theorem 1](https://doi.org/10.6028/jres.069b.004)

If $f(A)$ falls below this maximum, choose a maximizer $K$. It is a nonempty proper subset. It contains every element of $A$ in $H=\operatorname{span}(K)$, since adding another such element would increase $f$. Put $E=A\setminus K$ and project its labelled elements modulo $H$. For $T\subseteq E$, their quotient rank is $r_H(T)=r(K\cup T)-r(K)$. Maximality and the strict inequality at $A$ give
$$
|T|\le2r_H(T)\quad(T\subseteq E),\qquad |E|<2r_H(E).
$$
Edmonds' theorem partitions these images into two independent blocks. Extend one of them to a basis of the quotient span by moving elements from the other block. The block left behind remains independent, and it is strictly smaller than the basis. Proposition 1 for unequal labelled blocks gives a quotient sequencing. Minimality supplies the sequencing of $K$, and Lemma 2 lifts the two sequencings to $A$. This contradicts the choice of $A$. $\square$

The strict inequality in the quotient is useful. For independent $u,v$ in $\mathbb F_2^2$, the labelled list $(u,u,v,u+v)$ partitions into two independent pairs. Its sum is $u\ne0$, so a strong sequencing would need five distinct vertices in a group of order four. This example concerns a projected list with a repeated value.

## Three independent blocks of size at least 29

With three blocks, a zero interval can cross two joins. Proposition 4 counts coincidences between positions in all three pairs of blocks.

**Proposition 4.** A set in the additive group of a vector space has a strong sequencing if it partitions into three linearly independent blocks of size at least $29$ each. In particular, it suffices that $|A|\ge87$ and $|X|\le3r(X)$ for every $X\subseteq A$.

*Proof.* Each block sum is nonzero. We first arrange that the four boundary vertices for our three blocks are distinct except possibly the first and last. This requires precisely that both adjacent pairs of block sums have nonzero sum. If a middle block can be chosen with this property, use it. Otherwise at least two pairs have opposite sums, so the block sums can be labelled $x,-x,x$.

Exchange an element between the two blocks of sum $x$ while preserving their independence. To see that an exchange exists, denote the smaller block by $P$ and the larger by $Q$. In the vector matroid on $P\cup Q$, allow independent sets of size at most $|Q|$ (the rank-$|Q|$ truncation). Extend $P$ to a basis $P'$ with elements of $Q$. For any $a\in P$, symmetric basis exchange gives $b\in Q\setminus P'$ such that exchanging $a,b$ preserves both bases $P',Q$. The exchanged $P$ is contained in the exchanged $P'$. As $A$ is a set, $\delta=b-a\ne0$. The new sums are $x+\delta$ and $x-\delta$. Place the unchanged block of sum $-x$ between them. The two adjacent sums are $\delta$ and $-\delta$. [Brualdi, *Comments on bases in dependence structures*, Theorem 2](https://doi.org/10.1017/S000497270004140X)

Fix this order of the blocks and choose their internal orders independently and uniformly. A block of length $n$ has internal positions $a=1,\ldots,n-1$, each at depth $d=\min(a,n-a)$. At position $a$, any specified group value occurs with probability at most $1/\binom nd$. Indeed, the prefix set is uniform at its size and its sum determines it by dissociation. Two internal vertices in distinct blocks, at depths $d,e$ in blocks of lengths $n,t$, therefore agree with probability at most $\min(1/\binom nd,1/\binom te)$. To get each bound, condition on the other block. All block boundaries are fixed before the random orders are chosen.

Inside one block all vertices are distinct, including its endpoints. Each of the three blocks has two other boundary positions to avoid, giving six block-boundary comparisons. There are three pairs of blocks to compare internally. Write $M=29$. At depth $d\le4$, one block has at most two positions. At maximum depth $d\le4$ a pair of blocks has at most
$$
(2d)^2-(2d-2)^2=4(2d-1)
$$
pairs of positions, by counting the two possible positions at each depth in each block. The sum of the collision bounds for depths at most four is thus at most
$$
\sum_{d=1}^{4}\frac{6\cdot2+3\cdot4(2d-1)}{\binom Md}
=24\sum_{d=1}^{4}\frac{d}{\binom Md}.
$$

For a block of length $n$, every depth at least five contributes at most $1/\binom n5$ per comparison. Its total contribution against one boundary is at most $n/\binom n5$. For a pair of lengths $n\ge t$, the pairs deep in the longer block contribute at most $n^2/\binom n5$. If the longer block has depth at most four while the shorter is deep, at most eight long-block positions can occur. These pairs contribute at most $8t/\binom t5$. Both $n/\binom n5$ and $n^2/\binom n5$ decrease for $n\ge5$, as follows by dividing consecutive terms. All three block lengths are at least $M$. Adding the six boundary counts and the three block-pair counts bounds the probability of any forbidden collision by
$$
24\sum_{d=1}^{4}\frac{d}{\binom Md}
+\frac{3M(M+10)}{\binom M5}
=\frac{39511}{39585}<1.
$$
Some choice of the orders therefore works. For the last assertion, apply Edmonds' theorem with three independent sets. When two blocks differ in size by at least two, independence augmentation moves an element from the larger to the smaller. Each move lowers the sum of the squared sizes, so eventually the three sizes differ by at most one. With at least $87$ elements, each block then has at least $29$. $\square$

For every $r\ge29$ consider the coordinate basis $D$ of $\mathbb F_5^r$ and take $A=D\cup2D\cup3D$. These are three disjoint bases. Since $|A|=3r$, no two independent blocks can cover $A$. Proposition 4 supplies a strong sequencing, including at $r=29$.
