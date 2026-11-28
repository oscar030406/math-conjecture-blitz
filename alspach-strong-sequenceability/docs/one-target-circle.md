# Cutting a circle when only one positive sum is forbidden

[简体中文](one-target-circle.zh-CN.md)

**Theorem.** Let $A$ be a set of distinct integers in $[1,N-1]$ with integer sum $S>2N$. Suppose every nonempty proper subset whose sum is divisible by $N$ has sum exactly $N$. Then $A$ has a strong ordering modulo $N$. Thus its prefix sums, including the empty prefix, are distinct except for a permitted final return to zero.

In particular, suppose $S=2N+s$ with $0<s<N$. If no subset of $A$ sums to $s$, the theorem applies. Indeed, a subset summing to $2N$ would have a complement of sum $s$. This includes $s<\min A$. Both statements apply to the positive representatives after multiplying by a unit modulo $N$.

For example, take $N=101$ and $A=\{20,27,34,40,41,82,83\}$. Its sum is $327>3N$. The only proper subset sums divisible by $N$ come from $\{20,40,41\}$ and $\{27,34,40\}$. The order $(40,20,27,34,41,82,83)$ has vertices $0,40,60,87,20,61,42,24$ modulo 101.

## Choosing where to cut

For the positive-integer statement, keep the assumptions that the steps are distinct elements of $[1,N-1]$ and $S>2N$. If every two subsets of sum $N$ intersect, then $A$ can be ordered with no interval of sum $N$. The hypotheses of the theorem imply this intersection condition. Two disjoint such subsets would have a proper union of sum $2N$, since $S>2N$.

If there is no subset of sum $N$, any order works. Otherwise choose such a set $Z$ of minimum cardinality $k$ and let $Y=A\setminus Z$, of size $l$. Write $T=S-N$ and $h=T-N>0$. Because $T>N$ and each step is less than $N$, we have $l\ge2$. Also $k\ge2$. The intersection assumption ensures that no subset of $Y$ has sum $N$.

Place the two ordered blocks $Z,Y$ on a circle. Write their integer prefix sums as $0=z_0<\cdots<z_k=N$ and $0=y_0<\cdots<y_l=T$. Choose an internal vertex $z_t$ and cut the circle there, so the new linear word starts just after that point. The whole $Z$ is now split between the ends. Other circular intervals of sum $N$ must cross one join. Positivity prevents such an interval from containing either whole block.

An interval crossing from $Z$ to $Y$ has sum $N-z_i+y_j$. It equals $N$ when $y_j=z_i$. To avoid it as a linear interval the cut must lie strictly inside, which holds when $i<t$. An interval crossing from $Y$ to $Z$ has sum $T-y_j+z_i$. It equals $N$ when $y_j=z_i+h$, and the cut lies strictly inside when $i>t$. Hence it suffices to keep the internal $Y$ prefixes away from
$$
 \{z_i:t\le i<k\}\ \cup\ \{z_i+h:1\le i\le t\}.
$$
These are at most $k$ integers strictly between $0$ and $T$. Both sets include a condition at $i=t$ because an interval ending or starting at the cut survives in the linear word.

The grasshopper theorem orders $d$ distinct positive steps to avoid any $d-1$ specified internal integer coordinates. Fewer forbidden coordinates suffice as well: add points beyond the final sum. The same statement applies to a translated interval. [IMO 2009, Problem 6 and its solution](https://www.imo-official.org/assets/documents/problems/2009/IMO2009SL.pdf)

## Ordering the blocks

If $l>k$, fix any order and internal cut in $Z$. The grasshopper theorem orders $Y$ to avoid the displayed set.

If $k>l$, start $Z$ with any $x\in Z$ and cut immediately after $x$, so $t=1$. First order $Y$ so its internal prefixes miss $x$ and $x+h$. For $l\ge3$ this uses at most two forbidden points. For $l=2$ the only internal prefix is its first step, which differs from $x$ by distinctness and can be chosen different from $x+h$. Now order the remaining $k-1$ steps of $Z$ on $[x,N]$. They must avoid at most $l-1\le k-2$ internal $Y$ prefixes. The two fixed endpoints cause no conflict: $x$ was already avoided, and $z_k=N$ does not appear in the test.

It remains to handle $k=l$. If every element of $Z$ is smaller than every element of $Y$, $Z$ is the unique minimum-sum $k$-subset, and every larger subset has sum greater than $N$. Minimal cardinality excludes smaller subsets of that sum. Thus $Z$ is the only one, and any cut inside it works.

Otherwise choose $x\in Z$ and $c\in Y$ with $c<x$, and start the two blocks with these steps. Keep the cut after $x$. For $k\ge4$, order the $k-1$ steps of $Y$ remaining after $c$ to avoid $x,x+h$. At most two internal sites are forbidden and the first prefix $c$ is safe. In ordering the $k-1$ remaining steps of $Z$ on $[x,N]$, the $Y$ prefix $c<x$ needs no test, so only $k-2$ others remain. The grasshopper theorem again applies.

For $k=l=3$ we can choose the inversion $c<x$ so that the same construction works. Once the two first steps are fixed, at least one order of the last two $Y$ steps avoids $x,x+h$ unless their two possible second prefixes are exactly $x,x+h$. In that exceptional case the other two $Y$ steps are $x-c,x+h-c$. Since $T=N+h$, their total with $c$ forces $c=2x-N$. If every inversion were exceptional, the pairs $(x,c)$ with $c<x$ would form a matching, since this equation determines either end from the other. Such a matching contains only one inversion. Indeed the largest $Z$ element and the smallest $Y$ element form one, and any other inversion produces a second inversion sharing one of those endpoints. But the exception at this unique inversion gives another $Y$ element $x-c<x$, a contradiction. Choose a nonexceptional pair and finish the $Z$ block as before.

Finally, for $k=l=2$, the only possible pair of sum $N$ meeting $Z$ is $Z$ itself: either of its steps uniquely determines the other. A triple contains all of $Z$ or all of $Y$, so it exceeds $N$. This completes the positive-integer proof and hence the cyclic theorem.

**AI use.** I set the task. The prefix-constraints agent of GPT-6.2 Astra derived the cut test and the block orderings. The coordinating GPT-6.2 Astra session extended the criterion to unrestricted total $S>2N$ and supplied a second construction for $s<\min A$.
