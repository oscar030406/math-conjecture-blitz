# Strong sequencings of large sets

Research notes for independent verification, 27 November 2026. [Chinese version](large-set-notes.zh-CN.md)

**Theorem 1.** There is an absolute integer $N_0$ with the following property. If $G$ is a finite abelian group and $S\subseteq G\setminus\{0\}$ has $n\ge N_0$ elements, then $S$ has an ordering with no nonempty proper consecutive block of sum zero.

Write $s=\sum S$. For an ordering $(a_1,\ldots,a_n)$ put $P_0=0$ and $P_j=a_1+\cdots+a_j$. A block from $i+1$ to $j$ sums to $P_j-P_i$. We call an ordering *weak* if $P_1,\ldots,P_n$ are distinct. To prove Theorem 1 we also need $P_j\ne0$ for $1\le j<n$. If $s=0$, a weak ordering already has this property since $P_n=0$. In what follows $s\ne0$. No condition on membership of $-s$ is needed.

Nguyen, Tran and Vu (NTV) prove weak sequencing for large sets. Sections 1–3 strengthen their two constructions. Sections 4–6 give a coset bound, a finite search at each size and a complete check through group order 39. [NTV, arXiv:2610.40712v1](https://arxiv.org/html/2610.40712v1)

## 1. The local exchanges

This section protects the starting vertex during the local exchanges. We will use Lemma 2 in three of the four cases in Section 3.

**Lemma 2.** Let $\sigma$ be a uniform ordering of $S$. Fix a nonnegative integer $b$. Let $\pi$ range over permutations of the positions with $|\pi(i)-i|\le b$ for every $i$. The probability that *some* $\sigma\circ\pi$ has a zero nonempty proper prefix is at most
$$
  2^{2b}\sum_{k=1}^{n-1}\Pr(P_k(\sigma)=0).
$$

*Proof.* Fix a prefix length $k$ and write $[k]=\{1,\ldots,k\}$. Each possible set $\pi([k])$ contains all positions at most $k-b$ and no position greater than $k+b$. Only the at most $2b$ positions between these ranges can vary. There are at most $2^{2b}$ candidate sets, each of size $k$. For each fixed candidate, uniformity gives the same sum distribution as that of the first $k$ entries of $\sigma$. Sum these probabilities over candidates and then over $k$. This counts every allowed permutation, including one chosen after seeing $\sigma$.

In NTV §4, the proof of Prop. 4.1 gives an event of probability greater than $1/2$ on which some product of **disjoint** transpositions of span at most $5D$ produces a weak ordering. Thus the final permutation moves each position by at most $5D$. Their estimate (9), with the retained set equal to $S$ and target zero, bounds the sum in Lemma 2 by $q$. Whenever $2^{10D}q<1/2$, some repairable ordering avoids every zero proper prefix under all such exchanges. Applying the chosen exchanges gives Theorem 1 in these cases. The probability estimates use the same initial ordering, so their intersection needs no independence. [NTV, Prop. 4.1, (9) and the proof following NTV 4.4](https://arxiv.org/html/2610.40712v1#S4)

For example, in $\mathbb Z/101$ the set $\{1,2,4,8,87\}$ has just one nonempty zero-sum subset, $\{2,4,8,87\}$. A uniform ordering has a zero proper prefix exactly when $1$ comes last, with probability $1/5$. When $b=1$, a permitted exchange can produce this prefix exactly when $1$ lies in one of the last two positions. The probability rises to $2/5$, within the bound $4/5$ in Lemma 2.

## 2. The reserved endpoint

This section closes a path that uses all but one colour. We give the modifications for both random partitions that occur in the dense case of Section 3.

In the directed Cayley graph an edge of colour $a$ goes from $v$ to $v+a$. A *rainbow path* has distinct vertices and distinct edge colours. Start it at $0$. If it uses every colour of $S$ but $d$, its endpoint is $s-d$. Thus it can append $d$ exactly when $s$ has not yet occurred among its vertices.

For example, take $S=\{1,2,3,4\}$ in $\mathbb Z/6$, with $s=4$ and $-s=2$. The colour word $(1,3,4)$ gives vertices $(0,1,4,2)$, so appending $2$ repeats $4$. The word $(1,4,3)$ gives $(0,1,5,2)$, and appending $2$ visits $4$ for the first time. The construction below obtains the second property by reserving $s$ before it starts.

**Lemma 3.** Let $V$ be a random subset of a finite set, drawn by including each element independently with probability $p<1$. Suppose a property of $V$ fails with probability at most $\eta$. For any fixed point $s$, the same property fails for $V\setminus\{s\}$ with probability at most $\eta/(1-p)$.

*Proof.* Outside $s$ the inclusion decisions are independent of the decision at $s$. Thus the law of $V\setminus\{s\}$ is the conditional law of $V$ given $s\notin V$. Divide the unconditional failure bound by the probability $1-p$ of that condition. This argument also holds conditional on auxiliary data independent of the vertex choices.

### 2.1. A dense subgroup with exceptional colours

We strengthen the construction in NTV, Prop. 5.18. Its hypotheses are a subgroup $K$, density $\delta=|S\cap K|/|K|>0$, at most $2^{-30}|S\cap K|$ colours outside $K$, and $|S\cap K|\ge C\delta^{-28500}$ for a sufficiently large absolute $C$. NTV obtain a subgroup $H$ of $K$. Write $h=|H|$, $a_0=|S\cap H|$ and $J=S\setminus H$. They have $a_0\ge(1-2^{-35})|S\cap K|$, so $h$ can be made large by increasing $C$. The case $J=\varnothing$, $a_0>3h/4$ uses Section 2.2. In the other cases their construction splits the palette when $a_0>3h/4$ and uses one palette otherwise. [NTV, Prop. 5.18 and 5.19–5.21](https://arxiv.org/html/2610.40712v1#S5)

Keep NTV's independent colour choices. Each vertex of $G$ is assigned independently to one of four disjoint sets $V_A,V_R,V_M,V_T$ with probabilities $p,p,q,p$, where $p=1/32$ and $q=29/32$. The following are the properties of their construction that we need.

- NTV 5.19 supplies main paths between any two prescribed distinct endpoints in the chosen subgroup coset. All internal vertices lie in $V_M$.
- NTV 5.20 supplies a path for the exceptional colours and a set of alternative paths from which the construction selects one. After their respective starting vertices, these paths stay in $V_A$ and $V_R$. The claim also ensures that $V_M$ has at least two vertices in each needed coset.
- The last path, called the absorber, uses the remaining colours and some reserved pairs. All vertices after its starting vertex lie in $V_T$. Its choice determines which earlier alternatives are used. The disjoint colour bookkeeping in NTV 5.21 gives a simple rainbow path using all but at most one colour of $S$. The source of the absorber assertion, conditional on good colour data, is NTV, Lem. 5.14. It holds for *all* allowed remaining colour sets and starting vertices, with failure probability at most $(h a_0)^{-2}$.

Require $s\in V_T$. In the split case also require $0\in V_M$. In the unsplit case require $0\in V_A$. Since $s\ne0$, these two prescribed memberships have joint probability $pq$ or $p^2$. In addition to the original good events, require the absorber assertion for $V_T\setminus\{s\}$. By Lemma 3 its additional failure probability, conditional on any good colour data, is at most $(ha_0)^{-2}/(1-p)$. NTV bound the original combined failure probability by $52/h$. For $h\ge 65536$ their sum is less than $p^2$. Thus some partition and colour choices meet all requirements.

In the split case take $0$ as the initial vertex of the first main path $P_2$ in $V_M\cap H$. The other endpoint is a different vertex there. In the unsplit case the exceptional path $P_A$ starts at $0\in V_A\cap H$, even if it is the single vertex $0$. The paths occur in the order $P_2,P_A,P_R,P_1,P_T$, with $P_2$ absent in the unsplit case. Here $P_R$ is the selected alternative path and $P_T$ the absorber. The alternative paths start at the end of $P_A$ and finish in $V_R$. The next main path starts there and finishes in $V_M$. In the split case its subgroup coset is disjoint from $H$. The final absorber starts at this last vertex. All these junctions avoid $s$, as do the internal vertices before the absorber. Choose the absorber in $V_T\setminus\{s\}$ after its start. This restriction retains the same choices of reserved colours and the same disjointness properties. NTV 5.21 therefore gives a simple path from $0$ avoiding $s$ and missing at most one colour. Exactly one colour is missing, since a path using all colours would end at $s$. Append that colour.

### 2.2. A set with more than three quarters of a subgroup

This subsection covers the branch set aside in Section 2.1. Now $S\subseteq H$. Put $\gamma=2^{-20}$. When $|S|\ge h-h^{1-\gamma}$, Bedert, Bučić, Kravitz, Montgomery and Müyesser construct a simple rainbow path of length $|S|$ between prescribed distinct endpoints $x,y$ with $y-x=s$ in the abelian case. This is the argument in the first and last paragraphs of the proof of their Thm. A.2. Take $x=0$, $y=s$. Two labels in that proof can be checked by counting the paths: the backward collection has $\ell-1$ paths and uses $(t-1)(\ell-1)$ internal vertices from $V'_{\rm mid,2}$ and colours $C'_1$. The forward collection has $\ell$ paths and uses $(t-1)\ell$ internal vertices from $V'_{\rm mid,1}$ and colours $C'_0$. Here $t$ is the common length. To check that these sizes fit, let $w$ be the number of edges in their initial path. The two collections use $2t\ell-t=|S|-w$ colours. Their internal vertices and the two sets of $\ell$ endpoints occupy $2t\ell-t+1=|S|+1-w$ vertices. Removing the extra $t-1=O((\log h)^7)$ internal vertices fits the perturbation allowance in their Lem. A.1. The exchanges of disjoint triples to adjust the sums preserve these sizes. Their Claim A.3 checks the colour sum in the forward orientation. [Bedert et al., Appendix A](https://arxiv.org/html/2508.18254v1#A1)

It remains to treat $3h/4<|S|<h-h^{1-\gamma}$. NTV's Appendix B.2 assigns vertices of $H$ independently to $V_R,V_M,V_T$ with probabilities $p,q,p$, where $p=h^{-2\gamma}/2$ and $q=1-2p$. There are three path segments in order. The main path has both endpoints and all its internal vertices in $V_M$. The next segment stays in $V_R$ after its starting vertex. The final absorber stays in $V_T$ after its starting vertex. Their construction meets the original path and colour requirements except with probability at most
$$
 e^{-h/192}+9/h+(1+h)(1-q)^{h-1}.
$$
The absorber input is now NTV, Prop. 5.12, with failure probability at most $1/h$ conditional on the good colour choices.

Require $0\in V_M$, $s\in V_T$, an event of probability $qp$. Require the absorber assertion also for $V_T\setminus\{s\}$. Lemma 3 adds at most $1/[h(1-p)]$ to the preceding failure bound. The total is $O(1/h)=o(qp)$, since $2\gamma<1$. Choose an admissible outcome. Choose $0$ as the first endpoint of the main path and another vertex of $V_M$ as its last endpoint. At least two are available. All junctions lie in $V_M$ or $V_R$. Select the last absorber outside $s$, then append the single missing colour as in Section 2.1. [NTV, Appendix B.2](https://arxiv.org/html/2610.40712v1#A2.SS2)

## 3. Completion of the large-set proof

We now deduce Theorem 1. NTV §6 fixes $\varepsilon=10^{-5}$ and $D=400000$ and considers four exhaustive cases. In Case 1 there is a set with distinct subset sums at each fixed size. In Cases 2(a) and 2(b) a large part of $S$ lies in a coset with either large quotient order or large subgroup order. In all three cases NTV prove (9) and (10) with $q+nF=o(1)$ uniformly over groups, where $F$ bounds the sum of joint probabilities in (10). Their proof of Prop. 4.1 then succeeds with probability greater than $1/2$. Also $2^{10D}q<1/2$ for sufficiently large $n$. Section 1 applies.

In Case 2(c) NTV obtain $K$ with $|S\setminus K|\le 2^{-30}|S\cap K|$ and $|S\cap K|\delta^{28500}$ growing at least as a fixed positive constant times $n^{0.43}$. Section 2 applies. If $s=0$, use NTV's weak ordering as in the introduction. This finishes the proof of Theorem 1. The constants in NTV and the almost-full-group result include unspecified sufficient sizes. The additional local condition is $q<2^{-4000001}$. The dense argument adds the inequalities in Section 2. A numerical value for $N_0$ would also need numerical cutoffs for the cited results. [NTV, §6](https://arxiv.org/html/2610.40712v1#S6)

## 4. A single coset, with an explicit size bound

Theorem 4 treats colours from a single coset. Theorem B of *Strong sequencings in finite abelian groups* allows fewer than $q$ colours in that coset along with some subgroup colours. Here the number in the coset can reach $2q+1$, and there are no subgroup colours. The argument applies at every size in this range independently of Theorem 1. [Lin, aiXiv:2611.03107, Theorem B](https://aixiv.online/abs/2611.03107)

**Theorem 4.** Suppose a homomorphism on $G$ takes every element of $S$ to the same element of order $q\ge2$. If $|S|\le 2q+1$, then $S$ has a strong sequencing.

*Proof.* Write $m=|S|$. First observe that for any set of $m$ distinct elements, any fixed target, and any length $2\le k<m$, one can avoid that target in every consecutive $k$-block. Call a $k$-subset bad if its sum is the target. Each $(k-1)$-subset has at most one completion to a bad $k$-subset. If there are $M$ bad sets, counting their $(k-1)$-subsets gives $kM\le\binom{m}{k-1}$. Thus $M/\binom{m}{k}\le1/(m-k+1)$. Each of the $m-k+1$ windows of a random ordering is uniform. The expected number of bad windows is at most one.

If there are at least two bad subsets $B,C$, order the four disjoint sets $B\setminus C,B\cap C,C\setminus B,S\setminus(B\cup C)$ in that sequence. This places $B$ and $C$ in two distinct windows. There is positive probability of at least two bad windows. The expectation bound forces positive probability of none. If there is just one bad subset, place an outside element between two of its elements. If there are none, any ordering works.

A zero-sum block has length divisible by $q$. For $m\le q$ every proper block is too short. For $q<m\le 2q$, the only possible length is $q$ and the preceding observation applies with target zero.

Suppose $m=2q+1$. A block of length $2q$ can sum to zero only if the omitted endpoint is $s=\sum S$. If $s\notin S$, avoid length $q$ as above. Otherwise put $s$ at the middle position $q+1$ and permute the other $2q$ elements uniformly. Their sum is zero. The left and right $q$-blocks have opposite sums, so either both are bad or neither is. The bound from counting completions gives probability at most $1/(q+1)$ for this event. Each of the other $q$ windows of length $q$ uses $s$ and a uniform $(q-1)$-subset of the remaining $2q$ elements. Its chance of being bad is at most $1/(q+2)$, by the same counting bound with target $-s$. For $q=2$ this is just the bound for a uniform singleton. Therefore the probability of any bad window is at most $1/(q+1)+q/(q+2)<1$. The middle position already rules out both length-$2q$ windows.

For example, $S=\{1\}\times\mathbb Z/(2q-1)$ in $\mathbb Z/q\times\mathbb Z/(2q-1)$ has size $2q-1$. Its sum is $(-1,0)$, and its negative belongs to $S$. Theorem 4 supplies a strong sequencing for every $q\ge2$.

## 5. Finite search at a fixed size

Proposition 5 bounds the group order in terms of the subset size alone. Together with Theorem 1 it leaves finitely many group orders to check.

**Proposition 5.** If some $k$-element set fails the strong sequencing conjecture, with $k\ge1$, such a set exists in an abelian group of order at most $(3 k^{k/2})^k$.

*Proof.* Label a counterexample $a_1,\ldots,a_k$. Let $e_i$ be the standard basis of $\mathbb Z^k$. Let $L$ be the integer span of the indicator rows of its nonempty proper zero-sum subsets. Every permutation has one such row as a consecutive block. The map $e_i\mapsto a_i$ kills $L$, so none of the vectors $b=e_i$ or $e_i-e_j$ for $i\ne j$ belongs to $L$.

Take $r$ independent rows from these generators spanning their rational row space. Form the matrix $B$ from them. Let $D$ be the largest absolute value of an $r$-column minor of $B$. Take $D=1$ for $r=0$. In particular $D\ge1$. We will keep the rows as relations in the finite group
$$
          U=\mathbb Z^k/(L+3D\,\mathbb Z^k).
$$
We must prove that none of the vectors $b$ just listed vanishes in $U$.

Suppose $b=\lambda+3D y$ with $\lambda\in L$ and $y\in\mathbb Z^k$. If $b$ lies outside the rational row space of $B$, the matrix obtained by adjoining $b$ has a nonzero $(r+1)$-column minor. Expansion in its last row bounds its absolute value by $2D$, since $b$ has at most two nonzero entries, each of magnitude one. Replacing $b$ by $\lambda+3D y$ makes the same minor divisible by $3D$, because the term with $\lambda$ is zero. This is impossible.

If $b$ lies in the row space, so does $y$. Restrict a rational expression of $y$ in the rows of $B$ to pivot columns with determinant $\pm D$. Cramer's rule gives integer coefficients for $Dy$ in these rows. For $r=0$ this says $y=0$. Thus $Dy\in L$ and $b\in L$, again impossible. The images of the $e_i$ in $U$ are distinct and nonzero. The chosen block in each permutation still sums to zero, so they form another counterexample. Hadamard's determinant bound gives $D\le r^{r/2}\le k^{k/2}$ when $r\ge1$. The order of $U$ is at most $(3D)^k$, which proves the bound.

Only the sizes $k<N_0$ remain.

## 6. Computation in orders 33 through 39

Theorem 6 and the earlier Theorem A cover every group of order at most 39. This bound is on the group order, while Theorem 1 bounds the subset size from below.

**Theorem 6.** Every abelian group of order from 33 through 39 is strongly sequenceable.

*Proof.* By the classification of finite abelian groups there is one cyclic group at each of the seven orders. Order 36 also has the three groups with invariant factors $(2,18),(3,12),(6,6)$. To check these ten groups, it suffices to find strong sequencings in two classes of subsets. The first class consists of all sets of sum zero. The second consists of those with $s\ne0$ and $-s\in S$. For any other nonempty set, $S\cup\{-s\}$ is a zero-sum set in the first class. Its sequencing forms a simple cycle. Start just after the edge of colour $-s$ and delete that edge to obtain a simple path listing $S$. This is Theorem C of the earlier paper. [Lin, aiXiv:2611.03107](https://aixiv.online/abs/2611.03107)

For $G=C_a\times C_b$, with $a=1$ in the cyclic case, a homomorphism is determined by the images $x,y$ of the generators. The checker enumerates all such pairs with $ax=by=0$ and retains the maps whose images cover $G$. These are exactly the automorphisms. They preserve zero sums, proper intervals and the two classes. First choose a representative total in each orbit of group elements. For that total, divide the nonzero elements into two fixed halves. Enumerate their subsets, requiring $-s$ in its own half when $s\ne0$. Pair two halves exactly when their sums add to the chosen total. This produces every required subset with that sum once.

The stabilizer of the chosen total permutes these subsets. Keep the least binary mask in each orbit. A depth-first search constructs an ordering for it, and an independent loop checks that each element occurs once and that the partial sums satisfy the definition. If the search finds no checked witness within its node budget, the program stops with an error. Every representative in the reported runs produced a witness. Automorphisms transport it to the whole orbit.

To check coverage, weight each representative by the size of the stabilizer of its total divided by the size of the stabilizer of its subset within that group. An independent count keeps the number of subsets at each size and sum. For each new element, add the counts for adjoining it to the counts for omitting it. When a specified element is compulsory, place it in the initial subset. The orbit weights agree with these counts separately at each size and representative total. A second program computes the number of orbits by averaging fixed-set counts over the stabilizer. The fixed subsets are unions of cycles of the automorphism, so it can count them by their sums. Commands and results are listed in the [verification record](verification-2026-11-27.md).
