[中文版](weak-kernel.zh-CN.md)

# Lifting weak orderings in a kernel and a quotient

A weak ordering has distinct nonempty prefix sums. An open ordering also keeps the empty prefix distinct. A strong ordering permits just one possible equality, between the empty and final prefixes. Every suffix obtained by deleting the first step of a weak ordering is open: its vertices are exactly the nonempty prefix sums translated by the negative of the first step. The empty word is open.

**Theorem.** Let $\pi:G\to Q$ be a homomorphism of abelian groups and let $A\subset G\setminus\{0\}$ be finite. Put $K=A\cap\ker\pi$ and $O=A\setminus K$, and assume both are nonempty. If $K$ has a weak ordering and the multiset $\pi(O)$ has a weak ordering, then $A$ has a strong ordering. Different steps of $O$ may have the same image and keep their individual lifts.

For example, reduce modulo $5$ in $\mathbb Z/25\mathbb Z$. Take $K=\{5,20\}$ and $O=\{24,1,6\}$. Their outside labels $(-1,1,1)$ have a weak ordering in the displayed order. Every arrangement contains a proper adjacent inverse pair, so the quotient multiset has no strong ordering. The actual order $(5,1,6,20,24)$ repeats $6$ as a prefix sum. Changing which kernel element comes first gives $(20,1,6,5,24)$ with prefix sums $(20,21,2,7,6)$.

## Two cuts of the kernel order

We need two ways to order $K$ in two consecutive open segments $K_1,K_2$. Their first-segment totals must differ, and their first segments must have disjoint sets of noninitial vertices. For $|K|=1$ put the singleton first or last. For $|K|=2$ use the two different singleton first segments. For $|K|\ge3$ write a weak order as $b,R$. The tail $R$ is open, as is its reverse. Its two end steps are distinct. Choose the direction with first step $c\ne-b$. The first cut is $(b),R$. For the second take $(c,b)$ followed by the remainder of $R$. These segments are open. The first segments have noninitial vertices $\{b\}$ and $\{c,c+b\}$, which are disjoint since $b,c$ are distinct and nonzero.

## Inserting the two kernel segments

If $O$ consists of one step, place one open kernel segment on either side. They lie in different quotient fibers, and each has distinct vertices. For multiple outside steps with nonzero quotient total, write a weak quotient ordering as $x,P$, using the same symbols for the chosen lifts. The quotient path of $P$ is open. Write $t=\pi(\Sigma P)\ne0$ and $s=\pi(\Sigma O)$. Since $\pi(x)\ne0$, the quotient vertices $0,t,s$ are distinct. Use the order


$$
K_1,\quad P,\quad K_2,\quad x.
$$

The kernel segments are over $0$ and $t$, and the quotient path of $P$ visits these vertices only at its ends. A collision can therefore involve only the final vertex $\Sigma A$. If $P$ visits quotient vertex $s$, it does so only once. Write $w$ for the corresponding prefix sum of the lifted $P$ starting at zero. The actual vertex at that position is $w+\Sigma K_1$. Thus at most one first-segment total is forbidden. The two cuts have different totals. In the example $w=1$ and $\Sigma A=6$, so exactly $\Sigma K_1=5$ is forbidden.

If the quotient total is zero, its last nonempty prefix is zero, so weak ordering already gives a simple cycle. With at least three outside steps, put the two open kernel segments at different internal vertices of this cycle. Each fiber occurs once, apart from the permitted pair of global endpoints. With two outside steps $e_1,e_2$, use $K_1,e_1,K_2,e_2$. The nonzero quotient fiber contains only the open second segment. Over zero, the vertices are those of the first segment and the final vertex $\Sigma A$. If $\Sigma A=0$, only the global endpoints repeat. Otherwise one of the two first segments avoids $\Sigma A$ because their noninitial vertex sets are disjoint. This also handles zero-sum $K$ without inserting its entire closed word at a single vertex. $\square$

## One repeated outside label

Suppose $K$ has a weak ordering. Let $B$ be the set of distinct outside labels, and assume $B$ has a strong ordering. If the outside multiset consists of $B$ and one extra copy of a label $d\in B$, then $A$ has a strong ordering.

If $\Sigma B\ne0$, prepend $d$ to an open order of $B$. Its nonempty prefixes are the distinct vertices of the open path translated by $d$, so the lifting theorem applies. If $\Sigma B=0$, take a strong cycle on $B$ with vertex set $V$. If $v+d\notin V$ for some $v\in V$, rotate the cycle to start at $v$ and append $d$. The resulting nonempty prefixes form $V-v$ followed by $d$, again a weak order.

It remains to treat $V+d=V$. With two vertices, invariance would give $2d=0$, whereas the two distinct steps of $B$ would have to be $d$ and $-d$. Thus $|V|\ge3$. Choose a vertex $v$ for which $u=v-d$ is neither its predecessor nor its successor. A predecessor $u$ would give an incoming step $d$ and a successor $u$ an outgoing step $-d$. Each step occurs at most once, excluding at most two choices of $v$. Both directed arcs between the chosen $v$ and $u$ have an interior vertex.

Write $S=\Sigma A$. Of the two actual steps with label $d$, choose $y\ne S$ and start with $y$. Then follow the cycle from $v$, using the other lift on its $d$ edge. A cycle vertex $z$ now has quotient coordinate $d+z-v$. Only two quotient coordinates repeat. The first step and the final vertex are over $d$, and the initial vertex and the visit to $u$ are over $0$. Insert $K_1$ at an interior vertex of the directed arc from $v$ to $u$ and $K_2$ at an interior vertex of the return arc. Each insertion lies alone in its fiber and is open. The two actual vertices over $d$ are $y$ and $S$, which differ. If the actual vertex at $u$ before insertion is $w$, it becomes $w+\Sigma K_1$. Choose one of the two kernel cuts with $\Sigma K_1\ne-w$. This separates the two vertices over $0$ and finishes the construction.

For example, let $Q=C_{12}$, $d=3$, and take the cycle with successive vertices

$$
0,\ 3,\ 1,\ 6,\ 10,\ 7,\ 9,\ 4,\ 0.
$$

Its steps are distinct, and its vertices form two cosets of $\langle3\rangle$. In $G=C_2\times C_{12}$ lift each cycle step with first coordinate zero. Add $y=(1,3)$ and the kernel step $(1,0)$. Start with $y$ and use $v=0$, so $u=9$. Insert the kernel step on the return arc at cycle vertex $4$. The nonempty prefixes are

$$
(1,3),(1,6),(1,4),(1,9),(1,1),(1,10),(1,0),(1,7),(0,7),(0,3).
$$


Consequently, if $A$ has the least size of any counterexample over all finite abelian groups, every proper subgroup $H$ meeting $A$ with $A\setminus H\ne\varnothing$ satisfies

$$
|A\setminus H|-\big|\{\ a+H:a\in A\setminus H\ \}\big|\ \ge 2.
$$

Indeed both $A\cap H$ and the set of distinct nonzero images are smaller than $A$. Minimality supplies strong orderings of both. For zero excess apply the lifting theorem directly, and for one excess use the construction above.

Check 22 constructs both candidate orders for each of 9,016 pairs of weak input words in seven cyclic quotients. It also checks the periodic cycle in the example. [Command and output](verification-structures.md)

**AI use.** I set the task. The independent-blocks agent of GPT-6.2 Astra developed the weak-order lifting theorem and checked the example in $C_2\times C_{12}$. The prefix-avoidance agent of GPT-6.2 Astra found how to insert the kernel segments when the cycle is invariant under translation by $d$.
