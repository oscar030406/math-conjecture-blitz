[简体中文](open-full-fibers.zh-CN.md)

# A path of nonzero total and its complete fibers

Let $\pi:G\to Q$ be a surjection of finite abelian groups with odd kernel $H$. Let $B=\{b_1,\ldots,b_t\}\subset Q\setminus\{0\}$ have total $s$. Write $P_i=\sum_{k=1}^i b_k$ and $P_0=0$. We say exactly what we require of the given order: the $t$ points $P_0,\ldots,P_{t-1}$ are distinct modulo $\langle s\rangle$. Their projections then form a simple cycle when the endpoint $P_t=s$ is included. Distinct original steps may have the same image modulo $\langle s\rangle$.

**Theorem.** For $t\ge2$ the full inverse image $A=\pi^{-1}(B)$ has a strong ordering. If $t$ is even, if $3\nmid |H|$, or if the steps of $B$ are distinct and nonzero modulo $\langle s\rangle$, the new ordering can itself have all its vertices before closure distinct modulo $\langle\sum A\rangle$.

Every coset $g+H$ with $g\notin H$ also has a strong ordering. Section 4 deduces this separate one-color assertion. When $s=0$ the hypothesis in the theorem is the usual strong zero-sum ordering. [Zero-sum lift through odd kernels](full-fiber-cycles.md)

## 1. A layer of prime order

Here we construct a path whose vertices still form a simple cycle after division by its new total. This will permit several lifts in succession. For a kernel of prime order $p$ choose a generator $h$ and lifts $a_i$ of $b_i$. Put $g=\sum a_i$, $U_i=\sum_{k=1}^i a_k$, and $q=\operatorname{ord}(s)$, taking $q=1$ if $s=0$. The sum of all $pt$ colors is $pg$ since $p$ is odd. In $G/\langle pg\rangle$ let $\bar g,\bar h$ denote the images. They are killed by $p$. At least one is nonzero. In fact $\langle g,h\rangle$ has order $pq$ and $qpg=0$.

Call a residue $\lambda\in\mathbb F_p$ available if $\bar g+\lambda\bar h\ne0$. At most one residue is unavailable. If $p\mid q$, all are available, since $s$ does not belong to $\langle ps\rangle$. Choose available residues $\lambda_0,\ldots,\lambda_{t-1}$, assigning distinct residues to adjacent positions on the circle. This is possible with two residues for even $t$ and with three for odd $t$. In particular it is always possible for $p\ge5$ or $p\mid q$.

On lap $j=0,\ldots,p-1$ visit the actual vertices
$$
              U_i+j(g+\lambda_i h),\qquad 0\le i<t .
$$
After the last lap end at $p(g+\lambda_0h)=pg$. Within a lap each edge above $b_{i+1}$ uses height increment $j(\lambda_{i+1}-\lambda_i)$. The edge across laps above $b_t$ has increment $\lambda_0+j(\lambda_0-\lambda_{t-1})$. Each of these runs through every height. Distinct phases $i$ remain distinct in the further quotient $Q/\langle s\rangle$. At a fixed phase the $p$ vertices are distinct modulo $\langle pg\rangle$ by availability of its residue. Only the two ends agree there. This proves the assertion for this layer.

## 2. Obtaining an actual strong ordering

Apply Section 1 first to all prime factors at least five of $|H|$, using a subgroup chain inside $H$. At every stage the actual colors are distinct and the current order is simple modulo its total. The remaining kernel is a group of order a power of three. A zero current total permits the [zero-sum lift](full-fiber-cycles.md) at once. If its order $q$ is a multiple of three, Section 1 permits another layer of order three. These steps terminate or reach $q>1$ coprime to three.

While the remaining kernel has order at least nine, take a layer of order nine, with group $U=C_9$ or $C_3^2$. In that intermediate group choose a lift $g$ of $s$ of order $q$. Such a lift exists since $q$ acts bijectively on $U$: adjust any lift to cancel its $q$-fold multiple. Quotient by $\langle g\rangle$. The map to $Q/\langle s\rangle$ now has kernel $U$, and projection maps the nine actual colors above each separately labelled $b_i$ bijectively to the nine lifts of its quotient label. This assertion holds for each occurrence even when images of different $b_i$ coincide. The new total is $9g$, which generates $\langle g\rangle$.

To build a simple cycle over the given phase order, assign a permutation $f_i$ of the nine heights to each transition. Require $f_i(x)-x$ to permute the heights and $f_t\circ\cdots\circ f_1$ to be a single nine-cycle. These requirements ensure that every height occurs once above every phase and that every labelled edge uses its nine actual colors. The next paragraph supplies three such transitions. The even case already follows from Section 1 applied twice with $p=3$. Every odd length $t\ge3$ can use three transitions and pairs of a permissible map and its inverse.

For $C_9$ take the first two maps to be $x\mapsto 2x$. The third has values $(2,4,6,1,0,5,3,8,7)$ at $0,\ldots,8$. Its differences are $(2,3,4,7,5,0,6,1,8)$, and the composite visits $0,2,7,4,8,5,6,3,1,0$. For $C_3^2$ identify the additive group with $\mathbb F_9$. Let $J(x)=-x$ and $F(x)=\alpha x$ for $\alpha\notin\{0,1,-1\}$. Enumerate the two ternary coordinates in base three, and let $T$ add one with carry in that enumeration. The three maps are $F,JF^{-1},TJ$, composed in this time order. The first two and their differences with the identity are invertible scalar maps. The difference of the third at $-x$ is $T(x)+x$. This permutes the heights because its first digit determines the first input digit, hence the carry, and its second digit determines the second input digit. Their composite is the nine-cycle $T$. This proves the required nine-element construction.

Each nine-element lift preserves simplicity modulo the new total, so it can be used again. Only a final kernel of order three may remain. If $q\ge3$, read the original word in three successive laps, using all three lifts of each label in any order. At each phase the starts of the laps differ in $Q$ by $s,2s$. The final endpoint is new or projects back to the initial point when $q=3$. Distinct phases are separated modulo $\langle s\rangle$ as before.

The last case is $q=2$. Choose $g$ of order two above $s$, and lifts $a_i$ with sum $g$. Let $h$ generate the three-element kernel. Use signs $d_i=1,-1,1,-1,\ldots$ and write $D_i=\sum_{k=1}^i d_k,\ D=D_t$ in $\mathbb F_3$, with $D_0=0$. Choose constants $c_i$ with sum $C$ satisfying $2C+D=2$. Thus $C=1$ for even $t$ and $C=2$ for odd $t$. On lap $j=0,1,2$ use step $a_i+(c_i+j d_i)h$. It uses all colors. At a given phase only laps zero and two can collide. Their difference is $(2C+D+2D_i)h$, which is nonzero for $D_i=0,1$. At the final endpoint the comparison is with the start of lap one, and the difference is $2Ch\ne0$. These account for every possible repetition. We have proved the actual strong ordering.

## 3. When the lifted ordering can keep the quotient condition

For even $t$ or $3\nmid|H|$, use Section 1 for all prime layers. The parity of the length stays the same because all layer sizes are odd. We now allow odd $t$ and assume the original labels are distinct and nonzero modulo the total. Treat the three-primary part first and the other prime layers last.

If $3\nmid q$, choose a lift $g$ of order $q$ through the entire remaining three-group $J$. The set in the quotient by $\langle g\rangle$ is precisely the full inverse image of the set of distinct quotient labels. Apply the zero-sum lift to that set. The actual total $|J|g$ still generates $\langle g\rangle$. The zero-total case is included with $q=1$ and $g=0$.

Suppose $3\mid q$. Take any lift $g$ of $s$ through the remaining three-group $J$. If some subgroup $J'$ of index three contains $qg$, first pass to the layer $J/J'$. There $g$ has order exactly $q$. Use Section 1, which gives a new total $3g$ of order $q/3$. The map from $\langle 3g\rangle$ to the base group is injective. Consequently different heights over the same old label remain distinguishable modulo the new total. Distinct old labels already differ modulo the old total. Thus all new labels are distinct and nonzero modulo their total, and we can repeat the argument in the smaller kernel $J'$.

If no such $J'$ exists, $J$ is cyclic and $qg$ generates $J$. Indeed the maximal subgroups correspond to hyperplanes of $J/3J$. In dimension at least two a hyperplane contains the given vector. In dimension one its nonzero class generates the finite cyclic three-group. Put $m=|J|$ and $h=qg$. The element $g$ has order $qm$. In the quotient by $\langle mg\rangle$, every $g+\lambda h=(1+\lambda q)g$ has order $m$. Use the lap formula in Section 1 for $0\le j<m$, coloring the phase cycle with residues from $\{0,1,2\}$. Adjacent residues can be chosen distinct and their differences are units modulo $m$. The same edge and vertex counts work. This finishes the three-primary part. Section 1 handles every remaining prime at least five without any further condition on the images of the labels.

The distinction in the theorem can occur. In $Q=C_3\times C_4$ take $B=((1,0),(1,2),(1,3))$, with total $s=(0,1)$. Its three phases modulo $\langle s\rangle$ are distinct. Lift to $G=Q\times C_3$. The actual nine colors have an open strong order by Section 2. Modulo their total $(0,3,0)$ they become $(1,0),(1,1),(1,2)$ with three copies each in $C_3^2$. A simple nine-cycle would visit the three heights once in each column. Each transition permutes three heights. A reflection uses each height difference once. A translation uses one difference three times. To use three of each, either all three transitions are reflections, whose composite is a reflection, or all are translations with the three different constants, whose composite is the identity. Neither composite is a three-cycle. The nine colors therefore have no ordering with the stronger quotient property.

## 4. One complete coset

Finally suppose all colors lie in a single full coset $x+H$. Put $q=\operatorname{ord}(\pi x)>1$, $m=|H|$. If $m=1$ use its only element. If $\gcd(q,m)=1$, take a lift of $\pi x$ of order $q$ as above. The generated extension is the direct sum of this cyclic subgroup and $H$. The nonzero elements of the odd group $H$ have a strong zero-sum ordering by the Friedlander–Gordon–Miller theorem. Insert height zero at an internal vertex of that cycle and use the fixed lift of $\pi x$ as the other coordinate of each step. The only extra repeated height is the adjacent pair at the insertion, which the nonzero quotient step separates. The initial and final heights zero are already the global ends. [Alspach, Kreher and Pastine, Thm. 1.2](https://ajc.maths.uq.edu.au/pdf/67/ajc_v67_p011.pdf)

If a prime $p$ divides both $q$ and $m$, choose a subgroup $H'<H$ of index $p$. The coset in $G/H'$ has $p$ distinct colors and its total maps to $p\pi x$. In $Q/\langle p\pi x\rangle$ the common step has order $p$. Every order of these $p$ colors therefore has distinct phases modulo its total. The actual ordering part of the theorem lifts this entire coset through $H'$.

Run <code>python -B scripts/check_open_full_fibers.py</code> to check the lap constructions, both nine-element transitions and the nine-color obstruction from the definitions.

The sufficiently large case of the single-coset conclusion also follows from the existing weak ordering theorems. For total zero the weak order is strong. For total $S\ne0$, one can adjoin $-S$ unless $-S$ belongs to the coset. In that case $q$ divides $m+1$, so the coprime construction above applies. [Kuang and Wang, Thm. 1.6](https://arxiv.org/html/2610.34424v1) · [Nguyen, Tran and Vu, Thm. 1.5](https://arxiv.org/html/2610.40712v1)

**AI use.** I set the task. GPT-6.2 Astra derived the prime-layer construction, the argument that preserves distinct labels and the reduction for a single coset. A second GPT-6.2 Astra agent independently derived the last three-element case, checked the constructions and found the nine-color obstruction. Both developed the reduction for repeated projected labels.
