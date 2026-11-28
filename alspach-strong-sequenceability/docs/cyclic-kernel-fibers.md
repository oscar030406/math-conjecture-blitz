[简体中文](cyclic-kernel-fibers.zh-CN.md)

# Ordering inverse pairs in several fibers of a cyclic kernel

Let $H=\langle e\rangle$ be cyclic of order $h$ in a finite abelian group $G$, with $G/H=C_N$. Fix a generator of this quotient. Let $A=-A$ be a set of nonzero colors. For $0<j<N/2$, choose one lift $u_j$ of $j$ and write the colors over $j$ as $u_j+ke$ with $k\in F_j\subseteq C_h$. Their negatives give all the colors over $-j$. Changing the lift rotates $F_j$.

**Theorem.** Suppose there are no colors over $N/2$ when $N$ is even. Inside $H$ allow any inverse pairs of distinct elements. If each nonempty $F_j$ below the largest index $M$ has odd size and $|F_M|=1$, then $A$ has a strong ordering. This holds for every $h$. More generally, any size of $F_M$ works if the largest circular gap in $F_M$ exceeds $\lfloor h/2\rfloor$, or if the preceding nonempty fiber is a singleton. With odd $h$, the assumption on $A\cap H$ allows every inverse-closed subset of $H\setminus\{0\}$.

We prove a more precise test for the last fiber, allow some even-sized earlier fibers, and treat colors over $N/2$. The construction needs no splitting of $G$. When $A\subset H$, the cyclic result already applies. [Ordering opposite pairs in cyclic groups](inverse-pairs.md) · [Inverse pairs in two cosets](inverse-coset-lifts.md)

## Building one half of the ordering

Choose one signed step from each selected inverse pair except a reserved pair $\{\pm b\}$. Write the ordered steps as $P$ and their prefix vertices, including zero, as $V$. If the vertices of $P$ are distinct and $V\cap(b+V)=\varnothing$, use
$$
P,\quad b,\quad -P^{\mathrm{rev}},\quad -b .
$$
The two paths visit $V$ and $b+V$, and the last step closes the cycle. If $b=-b$ is the only selected involution, omit the last step. The endpoint is then $b$.

Start the half-path with the positive kernel distances $0<a_1<\cdots<a_s<h/2$, taking signs $+,-,+,-,\ldots$. Every new integer prefix is a new extreme, since the next distance exceeds the preceding span. The last prefix is therefore an endpoint of an interval of length $a_s$ containing all kernel vertices. For an empty kernel list this length is zero.

Process the nonempty $F_j$ by increasing $j$. A run uses sign $\epsilon$ on its first step and then alternates. In the first run choose $\epsilon$ so that, relative to the current vertex and in units of $\epsilon e$, the previously occupied heights on the current quotient layer form a set $C\subseteq[0,L]$, with $0\in C$ and $L=\max C$. At a kernel endpoint which is a minimum take $\epsilon=+1$, and at a maximum take $\epsilon=-1$. If both coincide either works. The following calculation maintains this convention.

Take a cyclic ordering of the heights, written as increasing integers $b_1<\cdots<b_f<b_1+h$. From an actual vertex $v$ the signs give two layers. Use origin $v$ on the entry layer and $v+\epsilon u_j$ on the other. In units of $\epsilon e$ their new heights are
$$
-A_0,-A_1,\ldots,\qquad b_1+B_0,b_1+B_1,\ldots ,
$$
where $A_0=B_0=0$. The $A_i$ are successive sums of the gaps $b_2-b_1,b_4-b_3,\ldots$, and the $B_i$ are successive sums of $b_3-b_2,b_5-b_4,\ldots$. Write $A_*,B_*$ for their last values. Then $A_*+B_*=b_f-b_1<h$. The old and new heights on the entry layer meet only at their joining point whenever $L+A_*<h$.

The quotient path starts at one extreme of its previous integer range. Its width equals the previous positive index, or zero initially. A step of length $j$ goes towards the opposite side and beyond it, so the other layer is new and the range now has width $j$. An odd run ends at that new extreme. The next sign changes to $-\epsilon$, and its previously occupied heights relative to the new endpoint are $C'=\{B_*-B_i\}$, with span $B_*$. An even run ends on the entry layer and keeps the next sign $\epsilon$. In that case
$$
C'=\{A_*+c:c\in C\}\cup\{A_*-A_i\},\qquad L'=L+A_* .
$$
These statements use integer quotient coordinates of width less than $N/2$, so reduction modulo $N$ preserves all comparisons. The two origins in the actual group account for every carry in a nonsplit extension.

## Choosing cuts in the earlier fibers

For an odd run of $2k+1$ colors write the positive circular gaps as $g_i$ with indices modulo $2k+1$. For a cut beginning at gap $i$ the entry span is $D_i=g_i+g_{i+2}+\cdots+g_{i+2k-2}$ and the other span is $D_{i+1}$. We have $D_i+D_{i+1}=h-g_{i-1}<h$. There is a cut with $D_i<h/2$ and $D_{i+1}\le h/2$. Otherwise every value less than $h/2$ must be followed by one greater than $h/2$, and every value at least $h/2$ by one less than $h/2$. No value equal to $h/2$ could have a predecessor, and strict inequalities cannot alternate around an odd cycle. For a singleton both spans are zero.

Thus $L\le\lfloor h/2\rfloor$ remains true after each odd run, and the strict entry inequality prevents a collision also for even $h$. We may instead keep the exit span strictly below $h/2$ throughout a series of odd runs: apply the same adjacent-value argument to the indices in reverse to find $D_i\le h/2$, $D_{i+1}<h/2$. The initial kernel span is strictly below $h/2$.

The preceding update permits any even run for which $L+A_*<h$, provided subsequent runs still pass their tests. For an even run the two parities of cuts give complementary values of $A_*$, so one has $A_*\le h/2$. In particular a singleton immediately before an even run resets $L$ to zero. Such an even run can be followed by the usual odd runs. This also works when the initial kernel list is empty and the first exterior run is even.

## The last fiber and an exact cut test

If $F_M$ is a singleton, use its color as the bridge with the next sign. The previous quotient range has width less than $M$, and its translate by $\epsilon M$ is disjoint modulo $N$ since $2M<N$. This proves the singleton assertion.

In this singleton case **the unique kernel involution may also be selected for even $h$**. Reserve $c=(h/2)e$ during the construction. The endpoint $p$ of the half-path lies on a layer of span strictly below $h/2$, using strict exit cuts for the earlier odd runs. Thus $p+c$ lies outside the half-path, and the disjoint quotient ranges show that $p+c$ and $p+b+c$ both miss the two copies together. Start at $p$ by taking the first path in reverse with negated steps. The last part of the word, which starts at $p+b$, now takes $c,-b$ and visits the two new vertices $p+b+c,p+c$. Translation by $-p$ gives the desired prefix vertices starting at zero.

Otherwise let $r=|F_M|\ge2$. Choose a bridge height $b_0$ and record the other heights in circular order as $b_0<b_1<\cdots<b_{r-1}<b_0+h$. Use the ordinary run on $b_1,\ldots,b_{r-1}$ and the bridge $\epsilon(u_M+b_0 e)$. The two quotient ranges now have width $M$ and meet only at the far layer of the run. On that layer we must compare $b_1+B_i$ with the translates by $b_0$ of $C$ and of $-A_i$. The translates $b_0-A_i$ give no collision. Indeed $b_0<b_1$, and $b_0+h-A_*>b_1+B_*$ follows from $A_*+B_*=b_{r-1}-b_1$.

Let $g_0,\ldots,g_{r-1}$ be all the circular gaps starting at $b_0$, so $g_0=b_1-b_0$. Take these gaps first in increasing order of their even indices, then in decreasing order of their odd indices. Let $J$ contain the $r-1$ nonempty proper prefix sums of this new gap list. The cut works exactly when
$$
(C\setminus\{0\})\cap J=\varnothing .
$$
Indeed the forbidden old residues are $-A_i\bmod h$ for $i>0$ from collisions on the entry layer, and $g_0+B_i$ from collisions with the translated old vertices. The latter are increasing prefix sums along the even indices. The former, read from the end, use the odd indices. Together they are exactly the stated proper prefix sums, all between $1$ and $h-1$. A largest gap $g_0>L$ therefore suffices. After a singleton $C=\{0\}$, so every size works.

When the top heights form a proper circular interval of $r<h$ consecutive residues, the gaps are ones except for one gap of length $h-r+1$. As the cut varies, that gap can occupy any position in the reordered gap list. Consequently the omitted residues in $[1,h-1]\setminus J$ can be any interval of length $h-r$. This always accommodates one extra old height, for example after an odd run of three colors. In contrast the gaps of $\{0,3,6\}\subset C_9$ give $J=\{3,6\}$ for every cut. An old extra height $3$ obstructs these cuts. This statement concerns the specified two-path construction.

## A quotient layer of order two

Suppose now that $N$ is even and the layer over $N/2$ is occupied. **If all earlier occupied fibers have odd sizes, every inverse-closed choice on the top layer is allowed for odd $h$. For even $h$ the same holds if at most one involution of that layer is selected.** We still require the kernel colors to occur in pairs of distinct elements. It suffices more generally that the earlier construction reaches this layer with $L<h/2$, which the strict exit cuts above ensure for odd runs.

First assume the top layer contains an involution $w$. With odd $h$ this holds automatically, since for any lift $u$ one can solve $2ke=-2u$ uniquely in $H$. If an involution is selected, use it as $w$. The remaining inverse pairs have form $\{w+ke,w-ke\}$, with distinct positive distances $0<k<h/2$. For a single inverse orbit use its representative as bridge, since the previous quotient range has width less than $N/2$ and its translate by $N/2$ misses it. For several orbits, choose a bridge $\epsilon(w+k_0e)$ and signed representatives $w+b_ie$ of the other pairs, with $b_1<\cdots<b_f$.

The bridge exchanges the two extreme quotient layers. Since $2w=0$, a collision across paths requires a difference between the far and entry heights equal to $+k_0$ or $-k_0$ modulo $h$. All such differences lie in $[b_1-L,b_f]$, by $A_*+B_*=b_f-b_1$. Also $L+A_*<h$ for each of the choices below, since their ordinary distances all have the same sign and magnitude below $h/2$.

* If $w$ is selected, take $k_0=0$ and use negative representatives for all other pairs. The difference interval lies in $(-h,0)$. Omit the closing step of the two-path word.
* Otherwise let $u_0,v_0$ be the smallest and largest selected positive distances. If $L<u_0+v_0$, take $k_0=v_0$ and use the other positive representatives. The difference interval lies in $(-v_0,v_0)$.
* If $L\ge u_0+v_0$, take $k_0=u_0$ and use the other negative representatives. Since $L<h/2$, we have $L<h-u_0-v_0$. The difference interval lies in $(-h+u_0,-u_0)$.

If the top layer contains no involution, we can still use an involution as a coordinate origin. Adjoin a generator $z$ of order $2h$ with $2z=e$, using $(G\oplus C_{2h})/\langle(e,-2z)\rangle$. Both factors embed: a multiple of the identified pair with either coordinate zero is zero in both coordinates. The enlarged kernel is $\langle z\rangle$. For a lift $u$ with $2u=ce$, take $w=u-cz$. Its double is zero. Original heights now have twice their old scale and the entry span is $2L<(2h)/2$. The last two bridge choices apply in the enlarged coordinates. Choosing signs of inverse pairs always yields actual colors of $G$, so the ordering lies in the original group.

There is also a case allowing both top involutions $w,w+c$ for even $h$, with $c=(h/2)e$. If $L=0$, reserve both involutions and use the negative representatives of all ordinary top pairs as in the first bridge choice. On each extreme layer the two copies together have heights in $(-h/2,0]$ relative to the corresponding origins. At the half-path endpoint $p$, its translate $p+c$ is therefore free. Starting at $p$, take the reversed half-path, the bridge $w$, the opposite return path, and $w+c$. The last step from $p+w$ reaches the new vertex $p+c$. If $c$ itself is selected, reserve it in the kernel and append it to close at $p$. When there are no ordinary top pairs, the same argument works for $L<h/2$ by disjointness of the two quotient ranges.

## A nonsplit example

Take $G=C_{27}\times C_3$, $g=(1,0)$ and $e=(3,1)$. Then $e$ has order nine, $\pi(x,y)=x-3y\bmod9$, and $9g=3e$. Every lift of quotient generator $1$ has order $27$, so the quotient map has no homomorphic section. Select both signs of $g+ke$ for $k=0,3,6$, and of $2g+ke$ for $k=0,\ldots,7$. The first run has heights $0,3,6$ and leaves $C=\{0,3\}$. The largest top gap is two. Use height three as bridge and the circular order $4,5,6,7,0,1,2$ for the other heights. The reordered gap list has its sole gap of length two in third position, so its proper prefix sums omit three. The cut gives a strong cycle on all 22 colors.

Run <code>python -B scripts/check_cyclic_kernel_fibers.py</code> to reconstruct this cycle from the group relation, check the gap calculation for small kernels, and test the order-two quotient case.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the odd-run construction and the terminal gap condition. Its independent-blocks agent checked the layer signs and nonsplit extensions, derived the exact gap test and the order-two extension, and wrote the examples and checker.
