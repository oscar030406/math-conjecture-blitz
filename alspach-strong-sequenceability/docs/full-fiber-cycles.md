[简体中文](full-fiber-cycles.zh-CN.md)

# Lifting a simple zero-sum cycle through any odd kernel

Let $\pi:G\to Q$ be a surjection of finite abelian groups with odd kernel $H$. If a nonempty $B\subseteq Q\setminus\{0\}$ admits a strong zero-sum cycle, its full preimage admits one as well. Consequently deleting any one element of the preimage leaves a strong order. The proof below treats a kernel of order three directly, even for a nonsplit extension and odd cycle length.

## Two switches for a kernel of order three

Write $H=\{0,\delta,-\delta\}$. Let $V$ be the vertex set of the quotient cycle, with the closing repeat omitted, and $t=|V|=|B|$. Assume $t$ odd, so $t\ge3$. Start at any $q\in V$. Denote the next two edges by $a,b$ and their endpoints by $v=q+a,\ r=q+a+b$. Choose $z\in B$ with $q+z\notin V$. Such a label exists because $V-q$ contains only $t-1$ nonzero elements. Let $w$ be the head of the edge $z$ in the original oriented cycle. Put $u=w+q+b$ and choose any lift $g$ of $u$.

We choose lifts $s(x)$ of $x\in V$ satisfying
$$
    s(x)+s(u-x)=g\quad (x,u-x\in V),\qquad
    s(w)+s(q)+s(r)-s(v)=g.                                      \quad (1)
$$
The first equations pair the vertices by a reflection. Each pair of different vertices has one free height. At a fixed vertex $2x=u$, its lift is uniquely determined because multiplication by two permutes $H$. A vertex with no reflected partner in $V$ also has one free height.

The discrepancy in the second equation belongs to $H$. Let $n_x$ be the integer multiplicity of $x$ in the list $+w,+q,+r,-v$. A free height can remove the discrepancy if $n_x\ne0\bmod3$ at an unpaired vertex or $n_x-n_{u-x}\ne0\bmod3$ on a two-vertex pair. Otherwise every unpaired coefficient is zero and paired coefficients are equal **as integers**. Indeed $q,v,r$ are distinct, so the coefficients lie between $-1$ and $2$. A nonzero difference divisible by three could only pair a doubled $w=q$ or $w=r$ with $v$. But $u-w=q+b\ne q+a=v$. Thus the posited difference cannot occur. Equal coefficients on each reflected pair contribute their multiple of $g$. At every fixed vertex $2s(x)=g$. Doubling the discrepancy now gives zero since $\sum_x n_x=2$. In $H$ doubling is injective. This proves (1).

For each edge $j:x\to y$ of the quotient cycle let $E_j=s(y)-s(x)$. Build two cycles:

* The first follows the original cycle backwards on vertices $g-s(x)$. The reverse of the edge $x\to y$ runs from $g-s(y)$ to $g-s(x)$ and has the original color lift $E_j$.
* The second follows the original order twice. From $s(x)+h$ it takes the step $E_j+h$ to $s(y)-h$, where $h=\pm\delta$, since $2h=-h$. Odd $t$ means that it visits both signs at every vertex and forms a single $2t$-cycle.

The first part of (1) makes the two cycles vertex-disjoint: over any common quotient vertex the first uses $s(x)$ and the second uses $s(x)\pm\delta$. Together they use every actual color in the full preimage.

In the second cycle pick the occurrence at $s(q)+h$, with the choice of $h=\pm\delta$ still free. Interchange its two steps $E_a+h,E_b-h$. Only their midpoint changes. It becomes
$$
           s(q)+E_b=s(q)+s(r)-s(v)=g-s(w)
$$
by (1), independently of $h$. The new second cycle and the first cycle intersect only at this vertex. Join them there, directing the traversal from the incoming step $E_b-h$ of the second cycle into the outgoing step $E_z$ of the first. This uses the fact that $w$ was the head of $z$ in the original cycle. In the joined walk the common point occurs twice.

Interchange those two consecutive steps. The affected occurrence of the common point moves to $s(q)+h+E_z$, whose quotient image $q+z$ lies outside $V$. Every retained vertex of the second cycle lies over $V$, apart from the common point, which also belongs to the first cycle. The first cycle has at most one vertex over $q+z$, since its projection is the reflected simple cycle. The two signs give two different possible new vertices, so choose the sign that misses the first cycle. The second switch removes the sole repeated vertex. All colors are preserved, and the resulting $3t$-cycle is simple.

## Reduction of arbitrary odd kernels

For completeness an even number of transitions is available over every odd finite abelian kernel $U$. Write $U$ as a product of odd cyclic groups. The mixed-radix successor $T$ on their coordinates is one cycle. Its sum with the identity is a permutation, since one recovers the input digits of $T(x)+x$ from low to high, subtracting the known carry and dividing by two. Put $J=-\mathrm{id}$. Both $J$ and $T\circ J$ are orthomorphisms: they and their differences with the identity permute $U$. Their composition is $T$. An orthomorphism and its inverse may be inserted as two additional transitions. In a quotient cycle, a transition $x\mapsto f(x)$ between consecutive height fibers uses each lift of the edge precisely when $f$ is an orthomorphism. When the entire composite is one cycle on $U$, these transitions lift the quotient cycle to a single simple cycle on all its fibers. This proves the even-length case, including the three-element kernel.

If $3\nmid |U|$, take $F(x)=2x$. Both $F$ and $J\circ F^{-1}$ are orthomorphisms. The difference of the latter at $F(x)$ is $-3x$. Replacing $J$ by their composition yields three transitions, hence every odd length at least three as well. For a general odd kernel take a subgroup chain in its Sylow 3-subgroup with factors of order three. Lift through the other primary factors using the coprime-to-three construction, then through these order-three steps using the two-switch proof or the even-length construction. Only quotients by subgroups of $H$ are used. Finally, cutting any lifted simple cycle just after the edge to be removed proves the one-edge assertion.

## Two nonsplit examples

For $C_{36}\to C_{12}$, take $V=(0,1,3,6,5)$, $q=0,w=3,g=17$, with $a=1,b=z=2$. Initially choose $s(0)=0,\ s(5)=17$ as a reflected pair and $s(1)=1,\ s(3)=3,\ s(6)=6$. The second equation of (1) has discrepancy $24\bmod36$. Replacing $s(0),s(5)$ by $12,5$ removes it. The construction, translated back to zero, gives vertices
$$
      0,2,28,17,24,23,26,27,6,29,12,25,3,30,5
$$
before returning to zero. Here the second switch has the same **quotient** label on both steps, $z=b$, while its actual colors are distinct.

For $C_2^2\times C_9\to C_2^2\times C_3$, use the cyclic vertex list
$$
 (0,0,0),(1,0,0),(1,1,0),(0,0,1),(0,0,2),(0,1,0),(1,0,2).
$$
Take $q=(0,0,0), w=(0,1,0), g=(0,0,3)$. Here $u=0$, and $q,v,r,w$ are four fixed points of the reflection. At those points the last coordinate of the forced lift is $6\bmod9$. No free parameter changes the discrepancy. The doubled equation proves that it vanishes. To reconstruct both examples and check the vertices and colors directly, run $\texttt{python -B scripts/check_reflection_fibers.py}$ in this directory.

[Lean certificate for the reflection identity for paired lifts](../lean/GroupSequencing/ReflectionHeightStatement.lean)

**AI use.** I set the task. A GPT-6.2 Astra agent found the reflection and the two exchanges for the three-element kernel. GPT-6.2 Astra audited the switches and formalized the reflection identity.
