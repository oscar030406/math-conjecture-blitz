# Lifting a binary sequencing by inserting pairs

[Chinese version](binary-lift.zh-CN.md)

Every subset of the nonzero vectors of $\mathbb F_2^6$ has a strong sequencing. In every dimension, all sets of at most $53$ distinct nonzero vectors have one. A strong sequencing is an order whose prefix sums, including the initial $0$, are pairwise distinct except for a possible equality of the first and last sums. Proposition 3 reaches $25$ using the five-dimensional result. Theorem 4 verifies dimension six, and Theorem 6 gives the bound valid in every dimension.

## Pairs over a quotient

Lemma 1 gives a way to restore vectors with the same image in a quotient. The two possible orders of a pair give a choice between the two lifts of its middle vertex.

Let $V$ be a finite binary vector space, $A\subseteq V\setminus\{0\}$, $k=|A|$ and $s=\sum A$. Fix $d\ne0$ and write $\pi:V\to Q=V/\langle d\rangle$. Let $t=t_d$ count unordered pairs of elements of $A$ with sum $d$. They are disjoint pairs $\{x_i,x_i+d\}$, with distinct nonzero images $v_i=\pi(x_i)$. Set $\delta=1$ if $d\in A$, and $0$ otherwise. Removing the pairs and the possible singleton $d$ leaves $\ell=k-2t-\delta$ elements. Their images form a set $S$ of distinct nonzero vectors, disjoint from the $v_i$. Its sum is $\pi(s)$.

**Lemma 1.** Suppose $S$ has a strong sequencing with vertices $q_0,\ldots,q_\ell$. Choose a base $u_i$ among its internal vertices for each $v_i$, so that the edges $\{u_i,u_i+v_i\}$ have disjoint endpoints and $u_i+v_i\ne0$. If $\delta=1$, choose one more internal vertex outside all these edges. Then $A$ has a strong sequencing. If $\pi(s)\ne0$, all $\ell+1$ vertices may be bases, and a target $u_i+v_i$ may be zero.

*Proof.* Lift the ordered steps of $S$ to their unique representatives in $A$. At $u_i$ insert the two terms of the pair with image $v_i$. At the extra base insert $d$ if present. Each pair and the singleton contribute $d$ in $V$, regardless of the order within a pair. Thus the actual vertices immediately before and after every insertion are already determined. At a base these two vertices differ by $d$.

Only the middle vertex of a pair still has to be chosen. Its image is the target $u_i+v_i$. That target occurs at most once among the original quotient vertices, since it is nonzero or the quotient path is open. The matching makes it distinct from all bases and all other targets. The two orders of the pair give the two different lifts of this target, so at least one avoids the already determined vertex there. These choices are independent across pairs. On a closed quotient path the zero coset occurs only at the global endpoints. The definition allows them to agree. $\square$

For example, represent $\mathbb F_2^4$ by integers in binary and add using XOR. Take $A=\{1,2,4,6,8,14\}$ and $d=8$. The singleton steps $(1,2,4)$ have quotient vertices $(0,1,3,7)$. Insert the pair over $6$ at $1$ and the singleton $8$ at $3$. The pair targets the terminal quotient vertex $7$. The order $(1,14,6,2,8,4)$ visits $(0,1,15,9,11,3,7)$. Putting $6$ before $14$ instead would visit the actual vertex $7$ twice.

## The bound from counting pairs

The next argument uses the internal vertices even when the quotient path is closed. It bounds the order of the group in which a counterexample of a given size would first have to occur.

**Lemma 2.** For $t=0$, every strong sequencing of $S$ lifts. For $t\ge1$, the same holds if $k\ge6t$. For $t\ge2$ and $\delta=0$, $k\ge6t-1$ suffices.

*Proof.* When $t=0$ and $\delta=0$, lift the steps directly. If $\delta=1$ and $\ell\ge2$, insert $d$ at any internal vertex. For $\ell\le1$ the original set then has at most two nonzero elements and any order works.

For $t\ge2$ let $W$ be the set of internal vertices. The size assumptions give $|W|=\ell-1\ge4t-2$. After $i-1$ edges, a new base $u$ must avoid the $2(i-1)$ used endpoints and their translates by the next colour $v_i$. The extra restriction $u+v_i\ne0$ rules out at most one more choice. At most $4(i-1)+1\le4t-3$ candidates are forbidden. Choose an edge for each colour in turn. Since $4t-2>2t$, an unused internal vertex remains for the singleton if needed. Apply Lemma 1.

If $t=1$ and $k\ge6$, we have at least two internal vertices. At most one has target zero. Three or more internal vertices leave a spare one after choosing the edge. The only case with two internal vertices and a required spare is $k=6,\delta=1,\ell=3$. The difference of the two internal vertices is the middle step of $S$, which differs from the pair colour. Hence an edge of the pair colour cannot cover both internal vertices. $\square$

**Proposition 3.** If there is a binary counterexample with at most $k$ elements, one exists in a binary vector space of order less than $3k-2$. Every binary set with at most $25$ elements has a strong sequencing.

*Proof.* Choose an ambient space of minimum dimension among counterexamples with at most $k$ elements. Write $n$ for the size of the counterexample and $N$ for the order of its space. We may replace the space by the span of the set. Each unordered pair contributes to exactly one nonzero difference $d$, so
$$
\sum_{d\ne0}t_d=\binom n2.
$$
If $N\ge3n-2$, the average of $t_d$ over the $N-1$ directions is at most $n/6$. Choose a direction with $6t_d\le n$. The quotient has smaller dimension, and its singleton set has at most $n$ elements. Its strong sequencing lifts by Lemma 2. This contradicts minimality and gives $N<3n-2\le3k-2$.

All subsets in $\mathbb F_2^5$ have strong sequencings by the [five-dimensional certificate](../certificates/binary_five.json) and its [verifier](../scripts/binary_five_verify.py). This also covers smaller ranks by embedding. Thus a smallest-dimensional counterexample through size $25$ would have order $64$ and size $23$, $24$ or $25$. At sizes $24$ and $25$, $\binom n2<5\cdot63$, so some $t_d\le4$ and $n\ge6t_d$. At $n=23$ there are $253=4\cdot63+1$ pairs. If any $t_d\le3$, Lemma 2 applies. Otherwise all but one of the $63$ directions have $t_d=4$. Choose one outside $A$ to obtain $\delta=0$ and $n=6t_d-1$. Again the quotient lifts. $\square$

## All subsets in six dimensions

**Theorem 4.** Every subset of $\mathbb F_2^6\setminus\{0\}$ has a strong sequencing. The three size ranges below cover all $2^{63}$ subsets.

*Proof.* Proposition 3 covers sizes through $25$, including the empty set by the empty order. For sizes $26\le n\le43$, proceed by induction on $n$. If $s=\sum A=0$, delete any element $a$. The smaller set has a strong sequencing with nonzero last sum $a$. Appending $a$ closes the path at $0$ for the first time.

If $s\ne0$, there are $62$ directions other than $0$ and $s$. The pair count in Proposition 3 gives one such direction with
$$
t_d\le\left\lfloor\frac{n(n-1)}{124}\right\rfloor.
$$
For this direction $\pi(s)\ne0$. The strong sequencing of the singleton images $S$ is an open path, so all its vertices are available in Lemma 1. Write $T$ for the $t_d$ pair colours. The finite verification for this size range uses the following data.

1. For each value of $\delta$ and each $t$ up to the displayed bound, take $|S|=n-2t-\delta$. The five-dimensional certificate provides representatives of the sets $S$ of this size with nonzero sum, up to invertible linear maps. It also supplies orderings. The verifier checks each stored order before using its vertex set $W$.
2. For each representative $S$, take all $t$-element subsets $T$ of the nonzero vectors outside $S$.
3. For each case, use disjoint edges meeting $W$, with a spare vertex of $W$ if $\delta=1$. The open-path greedy bound applies when $|W|>4(t-1)$ and the spare condition holds. In the other cases the verification constructs the edges and checks every colour, endpoint and required spare. Linear maps carry the edges back to any set represented by $S$. Lemma 1 then gives a strong sequencing of $A$.

At fixed $(n,\delta,t)$ the replay compares the number of explicit matchings with the number of representatives times $\binom{31-|S|}{t}$ whenever the greedy bound does not apply. The run covers 22,413,388 cases. It checks 20,166,553 explicit matchings and covers 2,246,835 cases by the greedy bound. [Case generator](../scripts/check_binary_lifts.py) and [matching verifier](../scripts/check_binary_lifts.cpp)

For $44\le n\le63$, use the missing set $D=(\mathbb F_2^6\setminus\{0\})\setminus A$. Its size ranges from $0$ to $19$. Start with the full set and check its order. At each following layer add every possible missing vector to every representative in the preceding layer. If the new set shares an orbit with a stored representative, the verifier checks an invertible linear map carrying the missing sets onto one another. Otherwise it keeps a representative and checks an ordering of its complement. In either case the complement inherits a strong sequencing under the inverse map. Every missing set arises by a one-vector extension, so induction on $|D|$ proves coverage. The run uses rank $6$ and maximum missing size $19$. [Missing-set verifier](../scripts/binary_six_orbits.cpp) $\square$

## All dimensions through size 53

Theorem 4 handles small dimension regardless of the set size. The next lemma uses the larger number of directions above dimension six to cover all dimensions up to an explicit set size.

**Lemma 5.** Let $W$ be a $31$-element set or larger in a binary vector space. For nine distinct nonzero colours one can choose nine disjoint edges, one of each colour and each with an endpoint in $W$. For ten colours $T$, the same holds if $0\in W$, $|W|\ge32$, and $\dim\operatorname{span}(W\cup T)\ge6$.

*Proof.* Leave a colour $v$ until last. If $W$ contains no pair $u,u+v$, choose eight edges greedily. At step $i\le8$, the previously used endpoints exclude at most $4(i-1)\le28$ bases. For the last colour each used endpoint excludes at most one base in $W$, since its $v$-pair meets $W$ in at most one point. At most $16$ bases are lost.

Otherwise take $u,u+v$ in $W$. Choose two of the other eight colours $w_1,w_2$ with $w_1+w_2\ne v$. For each choice of $w_1$ at most one of the other seven choices violates this inequality. Place the $w_1$-edge at $u$ and the $w_2$-edge at $u+v$. These edges are disjoint, since $w_1,w_2$ differ from $0,v$ and $w_1+w_2\ne v$. Choose six more edges greedily as above. For the last colour each of the $16$ used endpoints excludes itself and its translate by $v$ as bases. The endpoints $u,u+v$ exclude the same two bases, so at most $32-2=30$ bases are lost. One remains.

For ten colours assume $0\in W$, $|W|\ge32$, and $\dim\operatorname{span}(W\cup T)\ge6$, where $T$ is the colour set. Write $m=|W|$. For each colour $v$, let $p_v$ count its pairs with both ends in $W$. The number of its pairs meeting $W$ is $m-p_v$. If this exceeds $18$, apply the nine-colour part to the other colours. Their $18$ endpoints cannot block all the pairs of colour $v$.

We may now assume $p_v\ge m-18\ge14$ for all ten colours. If $m=32$, choose two colours $v,z$ for which $W+v\ne W$ and $W+z\ne W$. To see why they exist, suppose that at least nine colours belong to the subgroup $H=\{x:W+x=W\}$. Then $|H|\ge16$, and $W$ is a union of its cosets including $H$. As $|W|=32$, it is either $H$ or the union of $H$ and one other coset. In a binary space either union is a five-dimensional subspace. Each $p_w>0$ implies $w\in W$ for this subspace, contrary to the span assumption. For $m>32$, any two distinct colours may serve as $v,z$.

Leave $v$ for last and $z$ for next to last. From the other eight colours choose four and group them into two pairs so that neither pair sums to $v$. One can choose each pair in turn since a specified colour has at most one partner summing to $v$. For the first pair use the two ends of a $v$-pair in $W$ as bases, as in the nine-colour proof. These two edges occupy just three cosets of $\langle v\rangle$. To place the second pair, with colours $c,d$, choose another full $v$-pair in $W$. Its coset $F$ must make $F,F+c,F+d$ avoid the three occupied cosets. At most nine choices of $F$ are forbidden, while $p_v\ge14$. The first four edges are now disjoint. Choose edges five through eight greedily.

At the ninth step the $16$ used endpoints and their translates by $z$ exclude at most $32$ bases. The excluded set is invariant under translation by $z$. Even when $m=32$ it cannot contain $W$, by the choice of $z$. At the last step the $18$ endpoints would exclude at most $36$ bases. Each of the two chosen full $v$-pairs of bases saves two in this count, leaving at most $32$ excluded points. This excluded set is invariant under $v$, so it also leaves a base in $W$. $\square$

**Theorem 6.** Every set of at most $53$ distinct nonzero binary vectors has a strong sequencing.

*Proof.* Choose a smallest counterexample by size $n$, and then by the dimension of its span. Theorem 4 forces this dimension to be at least seven. Proposition 3 gives $128\le|\operatorname{span} A|<3n-2$, so it suffices to consider $44\le n\le53$. As in Theorem 4, a zero-sum set follows by deleting one term and appending it at the end. Assume $s\ne0$.

There are at least $126$ directions other than $0,s$. In one of them,
$$
 t=t_d\le\left\lfloor\frac{\binom n2}{126}\right\rfloor.
$$
For $n=44,\ldots,53$ these bounds are $7,7,8,8,8,9,9,10,10,10$. The singleton set in the quotient has a strong sequencing by minimality. Its path is open and its vertex set $W$ has size $n-2t-\delta+1\ge n-2t$. The span of $W$ equals the span of $S$, since each vertex is a prefix sum and each step is a difference of consecutive vertices. As $A$ spans its ambient space, $W\cup T$ spans the quotient, of dimension at least six.

For $44\le n\le48$ we have $|W|>4(t-1)$, so the open-path greedy argument in Theorem 4 supplies the edges. At larger sizes it does so whenever $t\le8$. When $t=9$, $n\ge49$ gives $|W|\ge31$, and Lemma 5 applies. When $t=10$ and $n\ge52$, it applies with $|W|\ge32$.

At $n=51$ we can choose either $t\le9$, or $t=10$ with $d\notin A$. Otherwise every direction in $A$ other than $s$ would contribute at least $10$ pairs, and every direction outside $A$ other than $0,s$ would contribute at least $11$. In a space of order at least $128$ this gives at least $51\cdot10+76\cdot11-11=1335$ pairs, exceeding $\binom{51}{2}=1275$. With $t=10$ and $d\notin A$, we have $|W|=51-20+1=32$. In each case $|W|>2t$, leaving a spare vertex if needed. Lemma 1 completes the proof. $\square$

## An application to groups of higher exponent

Theorem 4 and Theorem 6 also give sets of unbounded size in abelian $2$-groups. Let $A\subseteq G\setminus\{0\}$ for a finite abelian $2$-group $G$. Put $G_j=2^jG$ and $A_j=A\cap(G_j\setminus G_{j+1})$. Suppose the images of $A_j$ in $G_j/G_{j+1}$ are distinct at every level. If each level has at most $53$ elements or its images span at most six dimensions, then $A$ has a strong sequencing. Indeed the quotient at each level is binary. Theorem 6 or Theorem 4 orders the images of $A_j$. The kernel insertion lemma joins this order to a strong ordering of $A\cap G_{j+1}$, giving one for $A\cap G_j$. Starting at $G_j=0$ and descending in $j$ proves the assertion. [Kernel insertion, Lemma 2](independent-blocks.md)

For example, in $G=(\mathbb Z/2^h)^6$ take all $2^jv$ with $0\le j<h$ and $v$ a nonzero vector with entries in $\{0,1\}$. Each of the $h$ levels has 63 distinct images. This gives a strong ordering for a set of $63h$ elements for every $h\ge1$.
