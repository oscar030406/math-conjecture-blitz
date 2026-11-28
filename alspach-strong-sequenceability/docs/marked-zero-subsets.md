[简体中文](marked-zero-subsets.zh-CN.md)

# Many zero subsets through every color of a minimal obstruction

Let $A$ be a set of $n$ distinct nonzero elements of a finite abelian group, of nonzero total $s$. Put $F_x=|\{Z\subseteq A:x\in Z,\ \sum Z=0\}|$ for a specified $x\in A$. We show that a small value of $F_x$ gives a strong ordering, even if there are exponentially many zero subsets avoiding $x$.

**Theorem.** Suppose $F_x>0$ and write $y=-x$. If $y\in A\setminus\{x\}$ put $l=n-2$. Otherwise let $W$ be a smallest subset of $B=A\setminus\{x\}$ having sum $y$ or $s$, and put $l=|B\setminus W|\ge(n-1)/2$. For any integer $k\ge2$ a strong ordering exists when
$$
 l\ge1000(k+1)^3,\qquad 32(l+1)F_x\le\binom l{k+1}.
$$
If $F_x=0$ and $B$ has a strong order, append $x$ when that order is open. If it closes, insert $x$ in an interior gap instead. This breaks its only possible zero interval, the whole word on $B$. The empty case is immediate. In particular, for $n$ above an absolute constant, every element of an inclusion-minimal counterexample belongs to at least $\exp(cn^{1/3}\log n)$ zero-sum subsets, where $c>0$ is an absolute constant. Here a strong order may close only at its final step. A minimal counterexample has $s\ne0$ because a strongly ordered single deletion of a zero-total set closes by appending its missing color.

## Conditioning an order to avoid short intervals

This section controls the effect of conditioning on all short zero intervals, including those an adjacent transposition could introduce. Let $T$ be any $l$ distinct nonzero colors, uniformly randomly ordered. For $2\le d\le k$ use as position sets each interval of length $d$ and each image of such an interval under one adjacent transposition. For each such set mark the events that prescribe every color in it with sum zero. The number of position sets is at most $3(l-d+1)$. Each fixed position occurs in at most $3(d+1)$ of them, since each lies within a consecutive run of at most $d+1$ positions.

Two marked events are neighbors when they share a position or a prescribed color. For an arbitrary prescription of $r$ distinct colors at $r$ distinct positions, let $P$ denote its ordinary probability. Conditional on avoiding every marked event, its probability is at most
$$
                         P\exp(ar),\qquad a=32(k+1)^2/l.                     \tag{1}
$$
For this bound, any nonempty $d$-slot sum has atom probability at most $1/(l-d+1)$ after revealing the other $d-1$ positions. For one marked label $b$ the total probability that a specified $d$-slot set both contains $b$ and sums to zero is at most $d/[l(l-d+1)]$: fix the position of $b$ and leave another slot to be determined. Consequently the total neighboring mass for one prescribed position and one prescribed color together is at most
$$
 \sum_{d=2}^k\bigl(3(d+1)/(l-d+1)+3d/l\bigr)\ \le\ 8(k+1)^2/l.
$$
For a marked event $E$ set $z_E=2\Pr(E)$. The sum of $z_J$ over its neighbors is at most $16k(k+1)^2/l<1/2$. Hence $\Pr(E)\le z_E\prod_{J\sim E}(1-z_J)$.

For completeness, forcing the colors of a prescription into their slots one by one by swapping with their occupants gives the uniform conditional law. A prescription sharing neither labels nor positions that already holds stays true. By Bayes' rule, conditioning on avoidance of any family of nonneighbors does not increase the given probability. The usual induction now gives positive probability of avoiding all marked events and $\Pr(E\mid\text{avoid any other marked events})\le z_E$. Indeed drop the conditioned neighbors from the numerator, then divide by the probability of their absence given the nonneighbors. The chain rule and the inductive bound give at least the product of $1-z_J$. Apply the same argument to an arbitrary prescription, using its original probability in the numerator. Since $z_J\le1/2$ and $-\log(1-z_J)\le2z_J$, multiplying the factors for its neighbors proves (1). [Lu and Székely, random injections](https://doi.org/10.37236/981)

We use two consequences of (1). For any $j\le k+1$ nonempty fixed slots, a prescribed sum has conditional probability at most $2/(l-j+1)$. Sum over the disjoint assignments giving that sum and use $a(k+1)\le0.032$. For a fixed subset of $r$ colors required at given slots of the same size, one can instead specify its complement. Put $j=\min(r,l-r)$. If $k<j\le l/2$, the conditional probability is at most $2/\binom l{k+1}$. Indeed $\exp(aj)/\binom lj$ has increasing successive ratios, so check its two endpoints. At $k+1$ the factor is less than two. At $h=\lfloor l/2\rfloor$ use $\binom lh\ge2^l/(l+1)$ and $\binom l{k+1}\le(el/(k+1))^{k+1}$. With $u=(k+1)/l\le0.001$, one has $u\log(e/u)<0.008$, $a/2\le0.016$ and $\log(l+1)/l<0.007$. These bounds sum to less than $\log2$ and give the assertion.

## When the inverse is absent

The choice of $W$ prevents a small number of colors of $T$ from completing a short suffix of $W$ across $x$. Let $T=B\setminus W$ and $m=|W|$. The $y$-sum subsets of $B$ and their complements, which have sum $s$, both have size at least $m$. The set $W$ is zero-sum-free, since deleting a nonempty zero subset would give a smaller representative of its sum. Choose a last color $u\in W$ and a fixed order of $W'=W\setminus\{u\}$. Write the random order of $T$ as $v,T'$. After at most one adjacent swap inside each of $W',T'$ we use
$$
                                  W',\ v,\ x,\ u,\ T' .                         \tag{2}
$$
Exclude $v=-\sum W'$ and $v=\sum T+u$. These two exclusions cost at most $4/l$ under (1). They permit the following choices of swaps. The suffix sums of $W'$ are distinct. If a proper suffix hits $-v$, swap the colors at its boundary. Only that suffix sum changes, by a nonzero amount. This orders $W',v$ with no zero interval. We will ensure that $T'$ and every single adjacent swap in it have no zero interval. Its prefix sums are then distinct, so the same boundary swap removes any proper prefix of sum $-u$ and gives a simple word $u,T'$.

Let us bound the cost of ensuring the last requirement and avoiding zero intervals across $x$. Condition on the preceding short-interval exclusions in $T$. The number of nonempty zero subsets of $T$ is at most $F_x-1$. If $\sum W=y$, adjoin $W$ to each such subset to get a new $y$-sum subset of $B$. Otherwise $\sum T=y$, and take complements in $T$. For a prohibited zero subset of $T$ of size $l-j$, $1\le j\le k$, there are at most $3j+1$ possible sets of complementary slots, allowing one adjacent swap. Their sum must be $\sum T\ne0$. By (1) all these lengths cost at most $5(k+1)^2/(l-k+1)$. For $k<\min(d,l-d)$ there are at most $3(l+1)$ shapes for each given zero subset of size $d$.

If a zero interval crosses $x$, deleting $x$ leaves a set $C\subset B$ of sum $y$. If $C$ misses $T$, it can contain at most the one neighbor $u$, and $y\notin B$. If $C$ contains $T$, it must include $v,u$ and all of $T'$ because $l>1$. Its complement is a prefix of $W'$ with sum $s$, which contradicts the choice of $W$. Write $r=|C\cap T|$ for the remaining cases. The slots in $T$ occupied by $C$ after the swaps form the first $r$ positions or the $r$ positions starting at position two. Since $T'$ has at most one adjacent swap, the original slots form one of at most four shapes: $[1,r]$, $[1,r-1]\cup\{r+1\}$, $[2,r+1]$ and $[2,r]\cup\{r+2\}$. Each nonempty $C\cap W$ consists of a suffix of $W'$ with or without $u$, including an empty suffix. For any one size there are at most four possible sets of these original colors, accounting for the position swap at the suffix boundary.

If $r=j\le k$, the condition $|C|\ge m$ gives $|C\cap W|\ge m-j$. If $r=l-j$ with $1\le j\le k$, the condition $|B\setminus C|\ge m$ gives $|C\cap W|\le j$. Thus for each $j$ there are at most $2\cdot4\cdot4(j+1)$ relevant choices of a fixed $j$-slot set and a prescribed sum. For the complementary slots use $\sum T-\sum(C\cap T)$ as the target. This count includes every allowed alteration of $W'$ before $v$ is revealed. Formula (1) bounds their total cost by $64(k+1)^2/(l-k+1)$. For $k<\min(r,l-r)$ it suffices to check the four $T$-slot shapes of each $C$ directly.

Combining the two classes with middle sizes costs at most $(6(l+1)+8)F_x/\binom l{k+1}\le1/4$. Adding $4/l+69(k+1)^2/(l-k+1)$ leaves the total below one. There is therefore a word (2) with no nonempty zero interval.

## When the inverse is present

Remove $x,y$ and call the remaining set $T$, of size $l$. It has total $s\ne0$. The numbers of its nonempty zero subsets and its $y$-sum subsets add to $F_x-1$, since a $y$-sum subset of $B$ either uses the actual color $y$ or omits it. Start with a random word $c,b,T''$ of $T$ and use $c,y,b,x,T''$. The two added vertices are $c+y$ and $c+y+b$. Collisions with the old initial vertices $0,c$ can occur only if $c+b=x$, costing at most $2/(l-1)$ by (1). Collisions with a later old vertex require a $y$-sum block from the second or third position of the old word.

Use (1) as before. For sizes $j$ or $l-j$ with $1\le j\le k$, the tests for these $y$-sum blocks cost at most $8k/(l-k+1)$, using the smaller slot set or its complement. Short zero intervals are already excluded. Long zero intervals have the same bound $5(k+1)^2/(l-k+1)$ as before. All remaining tests use at most $l+1$ shapes per subset, each with conditional probability at most $2/\binom l{k+1}$. Their total cost is less than $1/4$, and the sum of all bounds is less than one. This completes the proof. Choosing $k+1=\lfloor(l/1000)^{1/3}\rfloor$ for large $n$ gives the stated growth, by $\binom lj\ge(l/j)^j$.

## An explicit family

For any integer $l\ge7$, work modulo $l^2$. Put $W=\{1,\ldots,l-1\}$, $T=\{-1,\ldots,-l\}$, $S=l(l-1)/2$, and $x=-S$. Then $s=S$, and the only subsets of $B=W\cup T$ of sum $S$ are $W,T$. Indeed the integer range of subset sums is $[S-l^2,S]$ and only the two endpoints are congruent to $S$. Thus $F_x=2$, while the $l-1$ inverse pairs give at least $2^{l-1}-1$ nonempty zero subsets avoiding $x$. For $l=27000$ the theorem applies with $k=2$. In (2) take $u=l-1,v=-l$, order $W'$ increasingly, and order $T'$ as $-(l-2),-(l-1),-1,\ldots,-(l-3)$. The checker compares the 54,001 actual prefix residues. It independently counts the marked subsets for $7\le l\le30$ and enumerates the endpoint patterns on up to twelve slots. Run <code>python -B scripts/check_zero_subset_frequency.py</code>. The group and number of colors can both grow.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session proved the short-interval estimates and checked the constructions. Its prefix-constraints agent supplied the two placements of the marked color and the count of crossing subsets.
