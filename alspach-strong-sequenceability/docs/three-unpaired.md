# Three unpaired elements in a cyclic group

[简体中文](three-unpaired.zh-CN.md)

Let $A$ be a set of nonzero residues modulo an odd prime $p$. An element $a\in A$ is *unpaired* if $-a\notin A$. Write $s=\sum A$. If exactly three elements are unpaired and $s\notin A$, then $A$ has a strong ordering. The conclusion also holds if the three unpaired elements form an arithmetic progression, even when $s\in A$. In the remaining case the construction gives either a strong ordering of $A$ or a simple closed ordering of $A\setminus\{s\}$. A strong ordering permits only the initial and final vertices to coincide.

We also prove two four-element consequences. A set with four unpaired elements and total zero has a strong ordering modulo an odd prime. Over any odd modulus the same holds, with nonzero total, if its four unpaired elements form two pairs with the same unit sum.

For sufficiently large primes, the case of three missing elements from the whole nonzero group already follows from the dense-set path theorem of Müyesser and Pokrovskiy. Its threshold on the number of colors is $p-\sqrt p$ for a path with prescribed distinct endpoints, so it also applies after deleting one more step to close a zero-sum set. The constructions here allow arbitrary choices of the intact pairs and impose the stated conditions on the three holes. [Müyesser and Pokrovskiy, result 6.9](https://arxiv.org/pdf/2204.09666)

## Unit distances in the reflected cycle

The reflected cycle orders $R=A\cup(-A)$. We need to know how close two vertices differing by a unit step are in time. Hicks, Ollis and Schmitt, §4, attribute the two-copy construction for the full odd cyclic group to Friedlander, Gordon and Miller. Here the set of lengths can be sparse. [Cyclic inverse pairs](inverse-pairs.md) · [Lifts to opposite cosets](inverse-coset-lifts.md) · [Hicks, Ollis and Schmitt](https://community.middlebury.edu/~jschmitt/papers/HicksOllisSchmitt2018.pdf)

Choose two missing elements $x,y$ of $R\setminus A$. They belong to different inverse pairs, so $x+y\ne0$. Multiply all residues by $(x+y)^{-1}$ and use the new coordinates throughout the construction. The centered representatives of $x,y$ have opposite signs and consecutive absolute values. Indeed their sum is $1$ as an integer. Two distinct negative representatives have sum at least $2-p$, and the largest possible sum is less than $p$.

Let the absolute lengths of $R$ be $l_1<\cdots<l_t<M\le(p-1)/2$. Form $L=(l_1,-l_2,l_3,\ldots)$ or its negative and let $L^*$ be its reversed list with signs changed. Use the circular word
$$L,\quad hM,\quad L^*,\quad -hM,\qquad h\in\{1,-1\}.$$
Two consecutive lengths smaller than $M$ with opposite desired signs occur together in one of $L,L^*$. If one length is $M$, the central bridge $hM$ has both signs of the last step of $L$ as neighbors. We can therefore make $x,y$ consecutive.

Every pair of vertices differing by $\pm1$ lies at cyclic time distance at most two. To see this, write $U_i$ for the vertices of $L$, starting at $U_0=0$. Each step reaches a new extreme. Thus the width of $U$ is $l_t$ and its extremes are $U_{t-1},U_t$. In spatial order the even-index vertices form one monotone part and the odd-index vertices form the other, joined at $U_0,U_1$. Consecutive spatial vertices in one copy differ by at most two time steps. The other copy, $U+hM$, is traversed in reverse. Reflect space if needed to take $h=1$. On the residue circle the two gaps between the copies have lengths $M-l_t$ and $p-M-l_t\ge2$, so the copies are disjoint. If the first gap has length one, its endpoints occur at times $t,t+2$ or $t-1,t+1$. This proves the distance claim and the simplicity of the cycle.

## Three missing steps

Write $c$ for the third hole. Then $s=-1-c$ in the scaled coordinates. First assume $s\ne0$. If all three holes are consecutive, their complement is a simple path. Otherwise cut just after $c$, traverse the cycle and skip the neighboring steps $x,y$. Let $P$ be the original arc before this skipped pair and $Q$ the arc after it, ending just before $c$. Both arcs include their endpoints. The new vertices form $P$ and $Q-1$, sharing the join once.

Any further repetition would give $u\in P$, $v\in Q$ with $v-u=1$. A connecting arc of at most two steps must cross one of the deleted gaps. Crossing $x,y$ uses exactly those steps and gives the join. Crossing $c$ goes forward from $v$ to $u$ with sum $-1$. The single step $c=-1$ would give $s=0$. A two-step crossing requires the step just before or just after $c$ to be $s$. These two neighbors survive because the holes are not consecutive. This proves the claim when $s\notin A$. If $s\in A$, it occurs only once. As the step after $c$ it would be the first step of the new word, repeating the terminal vertex $s$. As the step before $c$ it would be last, repeating $0$ just before it. Deleting that boundary step leaves a simple closed ordering of $A\setminus\{s\}$.

There is a further choice if $s\in A$ and one of $c,s$ has maximum absolute length $M$ after scaling. These two distinct elements sum to $-1$, so their absolute lengths are $M,M-1$. They and $x,y$ lie in four different inverse pairs. For example, $s=-x$ would give $y=-c$. Place the element of length $M$ on the closing bridge $-hM$. Its neighbors have length $l_1<M-1$, so $c$ and $s$ are separated. The pair $x,y$ still occurs together inside a half of the cycle. In particular, if the holes form an arithmetic progression, choose the outer two as $x,y$. Then $2c=1$ after scaling, and the centered representative of $c$ is $-(p-1)/2$. Negation preserves arithmetic progressions, so this also covers the stated condition on the actual unpaired elements. Likewise, if $x+y=2s$ before scaling, $s$ has maximum length after scaling.

If $s=0$, delete one unpaired step $a$. The two holes in the smaller set's inverse closure sum to $a\ne0$. The neighboring-pair construction puts these two holes together, and deleting them leaves a simple path of total $-a$. Append $a$ to close it. The nonzero-total argument above also works over an odd composite modulus whenever the chosen holes $x,y$ have unit sum.

For example, modulo $17$ take $R=\{\pm1,\pm2,\pm3,\pm6,\pm8\}$ and delete $1,2,3$. The total $s=11$ belongs to $A$. Scaling by $4^{-1}$ makes the missing midpoint $2$ the closing bridge $-8$, and the other holes become $-4,5$. In the original coordinates the order $8,6,15,11,14,16,9$ has vertices $0,8,14,12,6,3,2,11$.

## Four missing steps

If $s=0$ and there are four unpaired elements, delete one of them, $a$. The remaining three-unpaired set has total $-a$ outside it, so the three-hole result gives a simple path. Append $a$.

For the equal-sum case over an odd modulus $N$, the four missing elements also form two pairs with the same unit sum. Scale that sum to $1$. The centered representatives in each pair have opposite signs and consecutive lengths. The four lengths are distinct. Each pair avoiding $M$ therefore occurs together in $L$ or $L^*$, and the choice of $h$ realizes a pair using $M$ at the central bridge. Cut at one missing pair and skip the other. As before, any repetition apart from the join must use a connecting arc of at most two steps that crosses the opening in the opposite direction. Its forward sum would be $-1$, but its two steps have sum $1$. Since $N$ is odd, these residues are distinct.

**AI use.** I set the task. GPT-6.2 Astra and its agents derived the deletion arguments and checked the distance bound, boundary cases and example.
