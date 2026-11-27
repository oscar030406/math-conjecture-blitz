# Strong sequencings of ternary vector sets through size 22

[Chinese version](ternary-orders.zh-CN.md)

**Theorem 1.** Every set of at most $22$ distinct nonzero elements in a vector space over $\mathbb F_3$ has a strong sequencing.

An order is *strong* if its prefix sums, including the initial $0$, are distinct except that the last may equal the first. The proof uses two finite checks. The first covers all sets in dimension three. The second orders projected multisets for a four-dimensional space. A direction count and two local orderings handle every higher dimension. Corollary 4 also bounds the rank of a minimal counterexample.

## Choosing a quotient line

The direction count identifies a quotient with few repeated values. We will use it first for sets of at most nine elements, then with a larger allowance in dimension four and above.

Write $A$ for the set, $k=|A|$, $s=\sum A$ and $r=\dim\operatorname{span}(A)$. Work in its span $V$. A *direction* is a one-dimensional subspace $H=\{0,d,-d\}$. Denote the quotient map by $\pi:V\to Q=V/H$, and let $\kappa=|A\cap H|$. For $q\ne0$ in $Q$ put $m_q=|A\cap\pi^{-1}(q)|$. Count the unordered pairs in the same fiber by
$$
t_H=\binom{\kappa}{2}+\sum_{q\ne0}\binom{m_q}{2}.
$$
Each pair of distinct elements determines one direction by its difference. Thus $\sum_H t_H=\binom{k}{2}$. If $r\ge2$ and $s\ne0$, exclude $\langle s\rangle$. The remaining $(3^r-3)/2$ directions all have $\pi(s)\ne0$. In at least one of them,
$$
t_H\le\left\lfloor\frac{k(k-1)}{3^r-3}\right\rfloor.
$$

**Lemma 2.** Suppose $\pi(s)\ne0$, and the multiset containing $m_q$ copies of each $q\ne0$ has a strong order in $Q$. Then $A$ has a strong sequencing.

*Proof.* Assign the copies of each $q$ in that order to the distinct original elements above it. The projected path has distinct vertices, including its two endpoints, because its sum is $\pi(s)\ne0$. At any one of these vertices we can insert a single nonzero kernel element. The two vertices there have different lifts, and all other vertices lie over different quotient points. If $\kappa=2$, insert one of $d,-d$ at each endpoint. The two endpoints are distinct in $Q$, so each insertion has its own fiber. $\square$

When $t_H=0$ the multiset in Lemma 2 is a set. This gives the same kernel insertion used in the [independent-block proof, Lemma 2](independent-blocks.md). The [binary lifting argument](binary-lift.md) also groups elements by their quotient images. Here a nonzero fiber has three available points, so multiplicities two and three both occur.

## Lifting one repeated pair

Lemma 3 removes the need for a multiset computation in high dimension. It replaces a repeated fiber by a single step of a quotient *set*. We can expand this step in any strong ordering of that set.

**Lemma 3.** Suppose $\pi(s)\ne0$, $t_H\le1$ and $k\ge6$. If one nonzero fiber contains a pair, the construction below gives a set $C$ of distinct nonzero quotient steps with $|C|\le k$. Any strong ordering of $C$ lifts to a strong sequencing of $A$. When no such fiber contains a pair, Lemma 2 applies directly at every size.

*Proof.* A repeated nonzero fiber has exactly two elements $x,y$, with common image $v$. All other nonzero fibers contain at most one element and $\kappa\le1$, since two kernel elements would contribute a second pair. Write $e=y-x\in H\setminus\{0\}$.

If the fiber over $-v$ is empty, replace $x,y$ by their sum, whose image is $-v$. If that fiber contains $z$, replace $x,y,z$ by their sum, whose image is $v$. Together with the other singleton images the replacements form the set $C$. Its sum is still $\pi(s)$, so a strong ordering gives an open path with distinct vertices.

The step to be expanded lies on a three-point affine line of direction $\langle v\rangle$ in $Q$. If a kernel element remains, insert it first at a vertex outside that line. Even the three-element replacement leaves at least $k-\kappa-2\ge3$ steps in $C$, hence at least four vertices. At most three lie on the line. Fix the actual lifts of all the path steps, using the sum of the block for its step. Expanding the block leaves every later vertex unchanged. Translate the beginning of the block to $0$ for the following calculation.

For the two-element block, the two orders have middle vertices $x$ and $y$. Both lie over the third point of the line and they differ by $e$. That quotient point contains at most one existing vertex, so one choice avoids it.

For the three-element block let $b=x+y+z$. If $x+z$ and $y+z$ are both nonzero, use $(x,z,y)$. The middle vertex $x$ lies over the endpoint and differs from $b$ by $-(y+z)$. The other middle vertex $x+z$ lies over the base and differs from $0$. These two fibers were each visited once.

In the remaining case interchange $x,y$ if necessary to have $z=-x$, so $b=y$. The order $(x,y,z)$ has middle vertices $x$ and $x+y$. The order $(z,y,x)$ has middle vertices $z$ and $z+y=e$. In the first order $x\ne y$ protects the endpoint, and in the second $e\ne0$ protects the base. The two choices at the third point are $x+y=z+e$ and $z$. They are distinct and at most one is forbidden by the old path. $\square$

For example, take $x=(1,0)$, $y=(1,1)$ and $z=(2,0)$ in $\mathbb F_3^2$, projecting onto the first coordinate. If an old vertex occupies $(2,0)$, the order $(x,y,z)$ visits $(0,0),(1,0),(2,1),(1,1)$. Choosing the other order instead would visit that occupied point.

## The four-dimensional calculation

For $10\le k\le22$ in dimension four, the quotient has order $27$. We check exactly the multiplicities needed for Lemma 2. Different original sets can use the same verified ordering.

For $s\ne0$ there are $39$ eligible directions, so the required cases satisfy
$$
\begin{aligned}
0\le\kappa\le2,\qquad &0\le m_q\le3,\qquad
\kappa+\sum_{q\ne0}m_q=k,\\
t_H\le\left\lfloor\binom{k}{2}/39\right\rfloor,\qquad
&\sum_{q\ne0}m_q q\ne0.
\end{aligned}
$$
Let $S=\{q:m_q>0\}$, $D=\{q:m_q=2\}$ and $T=\{q:m_q=3\}$. The verifier groups supports $S$ by invertible linear maps of $Q$. Among the maps preserving $S$, it chooses representatives for $T$, then uses the maps preserving both $S,T$ to choose representatives for $D$. At this range of $k$ the cost bound is at most five, so there is at most one triple fiber. For each full-rank representative, the search constructs an order of the projected multiset. A separate check counts the occurrences of every value and recomputes every prefix in base-three coordinates.

Here is an independent count of what the orbit enumeration must cover. Use symbols $e_a$ indexed by $a\in Q$ with multiplication $e_ae_b=e_{a+b}$. For fixed $\kappa$, expand
$$
 X^\kappa Y^{\binom{\kappa}{2}}
 \prod_{q\ne0}\left(\sum_{j=0}^{3} X^jY^{\binom{j}{2}} e_{jq}\right).
$$
For each $k,t$, sum the coefficients of $X^kY^t e_a$ over $a\ne0$. This counts all labelled multiplicities with that size, pair count and nonzero quotient sum. For the count of actual subsets above a fixed kernel, multiply each local term by $\binom{3}{j}$ and the full product by $\binom{2}{\kappa}$. The program evaluates both products one fiber at a time. In the orbit enumeration each representative has weight $|\operatorname{GL}(3,3)|$ divided by the order of its stabilizer. For actual subsets multiply that weight by $\binom{2}{\kappa}3^{|S|-|T|}$. The two pairs of totals agree separately for every $(k,t,\kappa)$.

The run covered $24\,268\,261$ orbits when $\kappa$ is included. It verified a path for each of the $13\,622\,716$ distinct full-rank multiplicity representatives. It reused the same path when several kernel sizes were possible. There was one distinct representative with $\dim\operatorname{span}(S)<3$. In that case $A$ lies in the inverse image of a quotient plane, a space of dimension at most three. The original three-dimensional verification applies directly. [Ternary order verifier](../scripts/ternary_orders.cpp) · [Order-27 enumeration](../certificates/brute-force.txt)

The lower-rank case explains why the verifier counts the dimension of the support. Let $S$ consist of all eight nonzero vectors of a quotient plane. Duplicate one vector $v$ and take $\kappa=1$. Then $k=10$, $t_H=1$ and the projected multiset has sum $v$. Its nine steps would need ten distinct vertices in a plane of order nine. Its original set still belongs to a three-dimensional space.

From the conjecture folder, the following commands replay the four-dimensional check.

```sh
g++ -std=c++17 -O3 scripts/ternary_orders.cpp -o /tmp/ternary_orders
/tmp/ternary_orders 10 22
```

## Completing the proof in every dimension

*Proof of Theorem 1.* Suppose the assertion fails. Choose a counterexample of minimum size, then of minimum dimension of its span. The empty set has the empty ordering. If $s=0$, remove any $a\in A$. The smaller set has a strong order with nonzero last sum $-a$. Appending $a$ closes the path at $0$ for the first time. We may therefore take $s\ne0$.

For $r\le3$, embed $A$ in $\mathbb F_3^3$. Direct enumeration found strong orders for all $2^{26}=67\,108\,864$ subsets of its nonzero vectors. For $r\ge4$ and $k\le9$, there are at least $39$ eligible directions and at most $\binom92=36$ pairs. Choose one with $t_H=0$. The quotient singleton set has a strong order by minimality, since its size is at most $k$ and its dimension is smaller. Lemma 2 lifts it. For $r=4$ and $10\le k\le22$, the four-dimensional check and Lemma 2, or the checked lower-rank case, give the result. [Order-27 enumeration](../certificates/brute-force.txt)

For $r\ge5$ there are at least $120$ eligible directions. Through $k=15$, at most $\binom{15}{2}=105$ pairs occur, so some $t_H=0$. For $16\le k\le22$, the least $t_H$ is at most $\lfloor231/120\rfloor=1$. If every nonzero fiber is simple, minimality supplies a strong order of the quotient set. Lemma 2 lifts it even if both kernel elements occur. Otherwise Lemma 3 gives a quotient set of smaller dimension whose strong order lifts. This contradicts the choice of $A$. $\square$

**Corollary 4.** If there is a ternary counterexample, take one of minimum size $k$, and among these take one of minimum rank $r$. Then $k\ge23$ and $3^r\le\binom{k}{2}+3$.

*Proof.* Theorem 1 gives the size bound. As above its sum is nonzero. If $\binom{k}{2}<3^r-3$, the average pair count over the $(3^r-3)/2$ eligible directions is less than two. Choose a direction with $t_H\le1$ and apply Lemma 2 or Lemma 3 to the smaller-dimensional quotient. This contradicts minimality. $\square$
