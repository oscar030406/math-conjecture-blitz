# Strong orderings after three deletions

[中文版](forbidden-prefixes.zh-CN.md)

Let $A$ be a finite set of distinct nonzero elements of an abelian group. Write $\sigma(A)$ for its sum. A **strong ordering** has distinct prefix sums, including the starting vertex $0$, except that the last vertex may equal the first. A set is **zero-sum-free** if every nonempty subset has nonzero sum. Every ordering of such a set visits distinct vertices.

**Three-deletion theorem.** If deleting at most three elements of $A$ leaves a zero-sum-free set, then $A$ has a strong ordering. For $h\ge1$ deletions, it suffices that at least $2h^2+2h+1$ elements remain.

Fehér and Nagy characterized the admissible sizes of position-dependent forbidden sets for distinct integer steps. They ask about positive characteristic in their closing remark (§5, 5.11). Here one fixed set of group elements is forbidden at every interior position of a zero-sum-free path. The argument also applies to groups with torsion. [Fehér and Nagy, §5](https://arxiv.org/pdf/1610.02539v4#page=12)

## Avoiding prescribed vertices

When an ordered block replaces a single step, its interior vertices must avoid the old path. We first bound the size of a block that can avoid any prescribed vertices.

Let $B$ be zero-sum-free, let $m=|B|$ and $t=\sigma(B)$, and let $F$ consist of $r\ge1$ vertices outside $\{0,t\}$. Some ordering of $B$ avoids $F$ whenever
$$
m\ge f(r),\qquad f(1)=1,\qquad f(r)=1+\binom{r+1}{2}\quad(r\ge2).
$$

**One or two vertices.** A word can visit a prescribed vertex only once. Swap the two steps on either side of the visit. Distinct steps give a different vertex there and preserve all other vertices. [Adjacent swap in Lean](../lean/GroupSequencing/AvoidVertexStatement.lean)

For two targets $u,v$, suppose every ordering meets at least one. Choose a nonempty proper subset $U$ whose sum is a target, say $u$. Set $V=B\setminus U$ and $d=v-u$. For any $a\in U\setminus\{-d\}$ and $b\in V\setminus\{d\}$, put $a$ last in $U$ and $b$ first in $V$. Both choices exist, since $U=\{-d\}$ would give $v=0$, and $V=\{d\}$ would give $v=t$. The vertices $0,u-a,u,u+b,t$ all avoid $v$. Order each of the two free blocks $U\setminus\{a\}$ and $V\setminus\{b\}$ to avoid $v$, using the one-target result relative to its starting vertex.

The path now meets $u$ only at the join and misses $v$. Swapping $a,b$ must change $u$ into $v$, since every ordering meets a target. Hence $b-a=d$ for every pair of choices. Fixing $a$ determines $b$, and fixing $b$ determines $a$. Thus $|U|,|V|\le2$. If both sizes are two, then $-d\in U$ and $d\in V$. These elements either form a zero-sum pair or are the same member of two disjoint sets. Hence $m\le3$. The threshold $f(2)=4$ is sharp. In $C_{10}$ the zero-sum-free set $\{1,5,6\}$ has total $2$. To avoid $1$ and $6$ one must start with $5$, and either next step hits a target.

**Induction.** Suppose $r\ge3$. Reversing a word sends each vertex $z$ to $t-z$. Among the subsets whose sum belongs to $F$ or $t-F$, choose one of least size. If there are none, any order works. Reverse the problem if needed so that the chosen subset $U$ has sum $u\in F$.

If $|U|\ge r$, every subset with sum in $F$ has size at most $m-r$, because its complement has sum in $t-F$. Choose the first $m-r$ steps successively to avoid $F$. Each time at least $r+1$ distinct steps remain, and at most $r$ lead to $F$. All later prefix lengths exceed $m-r$.

If $|U|\le r-1$, write $V=B\setminus U$ and fix $a\in U$. Choose $b\in V$ so that $u+b$ and $u-a+b$ both avoid $F$. Each condition rules out at most $r-1$ choices, since getting $u$ would require $b=0$ or $b=a$. The size assumption gives
$$
|V|\ge m-r+1\ge\max\{2r-1,\ f(r-1)+1\}.
$$
Order $U$ first with $a$ last, then place $b$. No earlier prefix hits $F$, by minimality of $|U|$. No later prefix equals $u$, because every nonempty subset of $V$ has nonzero sum. The remaining block starts at $u+b$ and ends at $t$. By induction it can avoid $F\setminus\{u\}$, translated by its starting vertex. Now swap $a,b$. Only the vertex $u$ changes, to $u-a+b\notin F$.

For example, work in $C_{47}$ and order the block $\{2,\ldots,8\}$ as $(2,3,5,4,6,7,8)$. Its only visit to $\{10,11,24\}$ is at $2+3+5=10$. After swapping $5,4$, the block avoids all three targets. We use this block below to expand an ordering with three deleted elements.

## Three deletions at every size

The ten-element theorem and its nine-element base settle $|A|\le10$. Otherwise write $A=B\sqcup E$ with $|E|=3$ and $B$ zero-sum-free. If fewer deletions suffice, move more elements from $B$ to $E$. Then $|B|\ge8$. Put $v=\sigma(B)\ne0$ and $s=\sigma(A)$. Compress $B$ to a distinguished step of value $v$. [Ten-element theorem and small-set base](ten-element-sets.md)

If the resulting four steps have a strong ordering, expand the distinguished step into $B$. The four-step path has at most three vertices outside the two ends of this step. Translate them by subtracting the start of the step. An interior prefix of $B$ automatically avoids $0,v$. The bound $f(3)=7$ handles the remaining targets and preserves any allowed endpoint coincidence. Four distinct steps have a strong ordering by the small-set theorem, so it remains to treat $v\in E$.

The four step values are then $v,v,w,z$, with $v,w,z$ distinct. A strong order must avoid adjacent inverse steps and keep $s$ out of its first and last *steps*. The second test checks the two intervals of length three.

- If $2v=0$, use $v,w,v,z$ unless $w+z=v$.
- If $2v\ne0$ and a singleton equals $-v$, call it $w$. Use $w,z,v,v$ unless $z=-2v$.
- Otherwise use $w,v,v,z$. If $w=s$, use $v,w,v,z$. If $z=s$, use $v,z,v,w$.

In the two exceptions, put one element $b$ of $B$ among the three elements of $E$ as follows.

| Hypothesis | First four steps | Vertices | Exclude for $b$ |
|---|---|---|---|
| $2v=0$, $w+z=v$ | $w,b,v,z$ | $0,w,w+b,w+b+v,b$ | $0,w,v,-w,v-w$ |
| $2v\ne0$, $E=\{v,-v,-2v\}$ | $-2v,-v,b,v$ | $0,-2v,-3v,b-3v,b-2v$ | $0,v,-v,2v,3v$ |

In the first row $s=v$, and in the second $s=-v$ with $3v\ne0$. The displayed exclusions make the five vertices distinct and keep $s$ out of the initial path. At most five choices are excluded. From the last vertex, the earlier vertex $0$ in the first row, or $-2v$ in the second, has relative value $-b$. No subset of $B\setminus\{b\}$ sums to $-b$, since adjoining $b$ would give a zero-sum subset of $B$. The remaining three earlier vertices are avoided using $|B|-1\ge f(3)$.

For the example in $C_{47}$, take $B=\{1,\ldots,8\}$ and $E=\{36,11,22\}$. Then $v=36$ and the second row applies. Choosing $b=1$ gives vertices $0,22,33,34,23$. At $23$ the four earlier vertices have relative values $24,-1,10,11$. The block ordered above finishes the path with vertices $25,28,32,37,43,3,11$, all distinct from one another and from the first five.

## An arbitrary number of deletions

For the size bound in the three-deletion theorem, write $A=B\sqcup\{e_1,\ldots,e_h\}$ with $B$ zero-sum-free and $m=|B|\ge2h^2+2h+1$. This ensures $m\ge5h$ and $m-h\ge f(2h)$. Build the word $b_1,e_1,\ldots,b_h,e_h$ using distinct $b_j\in B$. At stage $j$, require the next two vertices to avoid the $2j-1$ visited vertices and $s=\sigma(A)$. Each new vertex excludes at most $2j$ choices of $b_j$, and the two vertices differ because $e_j\ne0$. More than $4j$ choices remain at that stage.

At the final vertex $z$ of this word, append the remaining block $B'$. Relative to $z$, its interior vertices must avoid the $2h$ earlier vertices. These targets differ from $0$. A target can equal $\sigma(B')=s-z$ only if $s=0$ and the earlier vertex is the starting vertex. In that case only the final prefix of $B'$ attains its total. The avoidance bound with $|B'|\ge f(2h)$ handles all other targets and gives a strong ordering.

**AI use.** I set the task. GPT-6.2 Astra developed the avoidance and ordering proofs. A second GPT-6.2 Astra agent checked the induction and the exceptional four-step orders.
