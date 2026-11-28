[简体中文](two-opposite-steps.zh-CN.md)

# Two new steps with opposite quotient images

Let $\pi:G\to Q$ be a homomorphism of finite abelian groups. An ordering is strong if all its prefix vertices, including the initial zero, are distinct except for a possible equality of the initial and final vertices. Let $B$ be an ordered list of distinct nonzero elements whose images give a strong ordering in $Q$. Add two different nonzero elements $a,b$ outside $B$ with
$$
 \pi(a)=v=-\pi(b)\ne0,\qquad q=\operatorname{ord}(v),\qquad d=a+b\ne0 .
$$
Write $r=\sum B$ and $S=r+d$. The projected colors in $B$ may repeat. Denote its set of projected vertices by $W$.

If the projected ordering of $B$ is closed and $S\ne0$, one can always rotate it and insert the two new steps consecutively. If $S=0$, the forward sums on its arcs characterize exactly when an insertion is possible, even when the two new steps may be separated. On an open projected path the time order gives an exact criterion for all insertions preserving the old linear order.

If $v$ generates the cyclic quotient, the set $B\cup\{a,b\}$ always has a strong ordering. For even quotient order the proof uses two explicit orderings of the nonzero residues whose ascent counts differ by one.

## An open projected path

Write $\tau(w)$ for the time of the vertex $w\in W$ and $P(w)$ for its actual prefix in $G$. Suppose the projected endpoint differs from the start. Every insertion preserving the given linear order of $B$ fails if and only if $W+v=W$ and every $y=w+v$ satisfies
$$
 P(y)-P(w)=a-d\,\mathbf 1_{\{\tau(w)<\tau(y)\}}. \quad (1)
$$

Indeed, insert $a,b$ at $w$. The two visits to $w$ differ by $d\ne0$. Only the new middle vertex over $y$ can collide with another vertex. When $y$ is absent, the insertion works. When $y$ already occurs, its height moves by $d$ precisely when it follows $w$. This gives (1), and inserting $b,a$ at $y$ fails under exactly the same equality. Translation preserves the size of $W$, so any failure of invariance gives a point $w$ with $w+v\notin W$.

Suppose (1) holds. Insert $a$ after old time $i$ and $b$ after old time $j>i$. The set $J$ of old vertices from $i$ through $j$ has $j-i+1$ points. Only $j-i-1$ old times lie strictly between the two cuts, and $J+v\subseteq W$. Thus for some $x\in J$ the point $y=x+v$ has time at most $i$ or at least $j$. In the first case $P(y)-P(x)=a$, and the new middle height $P(x)+a$ meets the old height $P(y)$. In the second case $P(y)-P(x)=-b$, and it meets $P(y)+d$. In both cases the colliding positions are distinct since $v\ne0$. The same argument with $a,b$ exchanged follows by reversing each spatial edge in (1). Therefore separating the two steps gives no further solution when the consecutive insertions fail.

Let $h$ count the time ascents on a whole $v$-orbit. Summing (1) along that orbit gives
$$
                       qa=hd,\qquad 1\le h\le q-1. \quad (2)
$$
Thus $qa\notin\{d,2d,\ldots,(q-1)d\}$ guarantees success. For $q=2$, (2) would imply $a=b$. As an example with arbitrarily large $q$, take any odd $q\ge5$ and $G=C_q\times C_R$ with $R\ge q$. Project onto $C_q$ and take $a=(1,0)$, $b=(-1,1)$ and $B=((2,1),(2,2),\ldots,(2,q-1))$. The path visits every quotient vertex. Here $qa=0$ and $d$ has order $R$, so a consecutive insertion succeeds.

## A closed projected path

Read the colors of $B$ around its directed circle. Write $\alpha(w,y)$ for the actual sum on the forward arc from $w$ to $y$ for distinct $w,y\in W$. When $W+v\ne W$, rotate to place a point $w$ with $w+v\notin W$ strictly inside the word, then insert $a,b$ there. Only the initial and final vertices can still coincide, as permitted. The one-step case with $\pi(c)=0$ has the direct ordering $c,a,b$. For empty $B$ use $a,b$.

**Nonzero final sum.** Suppose $S\ne0$. If $q=2$ and $|W|\ge3$, choose the root distinct from $w,y=w+v$. Inserting either order at $w$ gives two different possible heights over the same $y$. Only one is occupied. If $|W|=2$ and $W$ is invariant, write the two old steps as $c,z$. Put $c$ before the insertion. Failure in both orders implies $\{c+a,c+b\}=\{0,S\}$. The other choice of root gives the analogous condition for $z$. Thus $c,z$ are precisely $-a,-b$, which would give $S=0$.

Suppose $q\ge3$ and $W$ is invariant. If $w$ and $y=w+v$ are nonconsecutive on the time circle, choose a root strictly inside the complementary arc from $y$ to $w$. Failure at $w$ would require $\alpha(w,y)=-b$. A root strictly inside the other arc gives the requirement $\alpha(w,y)=a+r$. The difference is $S\ne0$, so one choice succeeds. Otherwise all the edges of a spatial $v$-orbit are edges of the undirected time circle. The orbit is itself a simple cycle, so it is the whole circle. Time follows $+v$ everywhere or $-v$ everywhere. For each time edge choose a third vertex as root and apply (1) to the relevant insertions. Failure everywhere would force every old color to equal $-b$ in the first orientation or $-a$ in the second. The old colors are distinct.

**Zero final sum.** Suppose $S=0$. All insertions preserving the cyclic order of $B$ fail if and only if
$$
                W+v=W,\qquad \alpha(w,w+v)=-b\quad(w\in W). \quad (3)
$$
Whenever (3) fails, a consecutive insertion works. To see this in the invariant case, start at $w$, traverse all of $B$, then append $a,b$. The visits over $w$ have heights $0,r=-d,0$, with only the allowed endpoints equal. The new middle height is $r+a=-b$. Its only possible collision is at $w+v$, whose height is $\alpha(w,w+v)$. Starting a consecutive pair in the other order at $w+v$ gives the complementary arc equation $\alpha(w+v,w)=-a$.

Assume (3). Since the total is zero, cut any proposed circle just before $a$. Suppose $j$ old steps occur between $a$ and $b$, with $0<j<m=|B|$. The first piece of the old circle has a set $J$ of $j+1$ vertices. Its complementary piece contains both endpoints and has $m-j+1$ vertices. All $j+1$ points of $J+v$ lie in $W$. At least one lies on the complementary piece, say $y=x+v$ for $x\in J$. Measure actual heights from the original cut. Use the occurrence of $x$ in old times $0,\ldots,j$ and that of $y$ in old times $j,\ldots,m$. Their time difference is strictly positive because $x\ne y$. In the proposed circle their heights are $P(x)+a$ and $P(y)+d$, at distinct circular positions. The forward arc equation gives $P(y)-P(x)=-b$, so these heights coincide. The remaining cases $j=0,m$ are the consecutive insertions already checked.

## Restrictions in the failure case

These apply to (1) and (3). In the circle case cut at any old vertex. With the cut vertex represented at time zero, the difference of the resulting heights from $w$ to $w+v$ is $-b$ on a time ascent and $-b-r=a$ on a descent. Thus both (1) and (2) also follow from (3).

Write $K=\langle a,b\rangle$ and let $t=|W|/q$. The heights on each $v$-orbit lie in one $K$-coset by (1). Different orbits give different cosets since $\pi(K)=\langle v\rangle$. One orbit contains the start. The other $t-1$ representatives generate $\langle B,a,b\rangle/K$, because every old step is a difference of actual heights and $r=-d\in K$ in the circle case. In particular when $Q=\langle v\rangle$ failure forces $\langle B,a,b\rangle=\langle a,b\rangle$. For an old step $c$ with $\pi(c)=iv$, $1\le i<q$, failure also requires
$$
                    c=ia-hd\quad\text{for some }1\le h\le i.
$$
Take the $i$ spatial edges from the start of $c$ to its end and telescope (1). In the circle case choose the start of $c$ as the time root. At least one spatial edge is an ascent since the end of $c$ follows its start.

## When the two quotient images generate the quotient

**Theorem.** If $Q=\langle v\rangle$, the set $B\cup\{a,b\}$ always has a strong ordering under the hypotheses above. The same conclusion holds if every old color projects into $\langle v\rangle$, by restricting the codomain.

We first allow the old colors with the same quotient image to change places. In a word satisfying (1), interchange two such colors at step indices $i<j$. The quotient path stays fixed. At old times $i,\ldots,j-1$ the actual heights change by the same nonzero amount. All other heights stay fixed. Equation (1) therefore survives exactly when these times give a union of whole $v$-orbits. The same argument applies to (3), since the total and the time cut stay fixed. Consequently all ways to permute the old colors within their quotient fibers and then insert $a,b$ can fail only if every such interval is a union of orbits. This condition also suffices in a word already satisfying (1) or (3), by writing each permutation as a product of transpositions. In particular any separation $j-i$ not divisible by $q$ guarantees a strong ordering.

For a cyclic quotient generated by $v$, the only nonempty invariant $W$ is $Q$. A nonempty proper interval of old times cannot contain its whole orbit. On a closed projected path with $W=Q$ there are $q$ steps and only $q-1$ nonzero quotient colors, so two old steps have the same image. Their interchange solves this case. On an open path with $W=Q$ there are $q-1$ steps. Again a repeated label suffices. If the labels are distinct, they form $Q\setminus\{0\}$. For odd $q$ this set has sum zero and cannot give an open path. For $q=2$ apply (2).

It remains to consider $q=2k\ge4$ with every nonzero quotient color occurring exactly once. Identify $v$ with $1$. Use the quotient vertices $0,-1,1,-2,2,\ldots,k$, whose successive differences run through every nonzero residue. Along the spatial cycle of increments $+1$, the time ascends on the $k$ edges starting at $0,\ldots,k-1$. For an even color $i=2j$ the old step goes from $-j$ to $j$ and its spatial interval has $j$ ascents. Each odd step goes from some $j$ to $-j-1$, with $0\le j<k$ and $i=2k-2j-1$, so its spatial interval has $k-j$ ascents. Thus if this ordering fails, its actual color at label $i$ must be
$$
                      c_i=ia-\lceil i/2\rceil d. \quad (4)
$$

We give a second quotient ordering forcing a different value of $c_3$. Put $e=1$ for even $k$ and $e=2$ for odd $k$, and suppose $k>3e-1$. The odd number $m=k-e$ is coprime to $2k$. Multiply the preceding quotient vertices by its inverse $u$. Before multiplication the step whose new color is $3$ goes from $s=(k+3e-1)/2$ to $-s-1$. Indeed $0\le s<k$ and $-2s-1\equiv3m\bmod 2k$. Three spatial increments $+1$ in the new ordering correspond to the four old coordinates $s,s+m,s+2m,s+3m$. Their distances to zero on the residue circle are respectively
$$
                   s,\quad s+1-2e,\quad s-2e,\quad s+1 .
$$
An increase in distance here means an increase in time, and a decrease means a decrease in time, because the old ordering takes both points at each distance before moving to the next. Thus there is exactly one ascent. Failure for the new ordering would give $c_3=3a-d$, whereas (4) gives $c_3=3a-2d$. Since $d\ne0$, at least one ordering works. For $q=10$ use the same two quotient orderings with multipliers $1,3$ and inspect label $5$. The times along its five spatial increments are $(4,6,8,9,7,5)$ and $(4,1,7,6,0,5)$, respectively. The ascent counts differ by one.

For $q=4,6$ assume that (4) holds. Write $t=a-b$, $T=\langle t\rangle$. Equation (2) gives $kt=0$ and $\pi(t)=2$ has order $k$, so $|T|=k$. The even colors in (4) give $T\setminus\{0\}$, and the odd colors give $-b+T$. The coset of $b$ modulo $T$ has even order since it projects to the nonzero class modulo $2$. Its order exceeds two because $b\notin B$ and $B$ contains $-b+T$. Write $(j,h)$ for $jb+ht$, with $h$ taken modulo $k$. The following are the successive vertices of a strong ordering, including the initial zero.

| $k$ | Successive vertices |
|---|---|
| $2$ | $(0,0),(-1,0),(-2,1),(-2,0),(-1,1),(0,1)$ |
| $3$ | $(0,0),(0,1),(-1,2),(-2,2),(-2,1),(-3,0),(-2,0),(-1,1)$ |

Their successive differences use $T\setminus\{0\}$, $-b+T$, $b$ and $b+t$ exactly once. The first coordinates have width at most three. Since the coset of $b$ has order at least four modulo $T$, vertices with different first coordinates lie in different cosets of $T$. In each row, vertices with equal first coordinates have different second coordinates. This proves the theorem for both remaining orders.

For a family needing no assumption on the old ordering, take one actual element over each nonzero residue in $C_q$, and one extra over each of $v,-v$. When $q=2$, take three elements over its nonzero residue. The resulting $q+1$ elements have a strong ordering. Each relevant fiber has at least two choices, so $a,b$ can be chosen with $a+b\ne0$. For even $q$ the displayed quotient ordering works for the remaining transversal. For odd $q=2k+1$, write $x_1,\ldots,x_k$ for the ordering $1,k,2,k-1,\ldots$ of the integers from $1$ to $k$. The absolute differences run from $k-1$ down to $1$. The quotient circle with vertices
$$
               x_1,\ldots,x_k,x_k+k,\ldots,x_1+k
$$
uses each nonzero residue as a step once, since the two joining steps are $k,-k$. This supplies a closed projected ordering after translating its start to zero. It also allows one ordinary base element to be omitted, by cutting the circle at that step and keeping the other steps. For this variant the two extra elements must still admit a choice with nonzero sum.

## A finite obstruction and an infinite family

In $C_{45}$ project onto $C_9$ and take
$$
 a=5,\quad b=4,\quad B=(-4,-3,-1,7,-11,6,1,-6,2).
$$
The actual vertices are $(0,-4,-7,-8,-1,-12,-6,-5,-11,-9)$. They satisfy (3). All $90$ insertions preserving the old cyclic order fail. The same set has the strong ordering $(7,6,1,2,5,4,-6,-11,-3,-1,-4)$. Removing the last old step $2$ gives an open path. All $90$ insertions preserving this linear order fail, including the $18$ consecutive ones. The ordering $(7,6,1,5,4,-6,-11,-1,-3,-4)$ works.

Both obstructions occur for every $q\ge3$. Choose a prime $k>q$, put $a=(q-1)k$, $b=k$ and $d=qk$, and first work over the integers with quotient $C_d$. Form $q$ consecutive rows of $k$ vertices. In row $x$ visit
$$
 P(x,j)=-kx+q(j+k5^j),\qquad j=i(x+1)\bmod k,\quad i=0,\ldots,k-1,
$$
for $x=0,\ldots,q-1$. Close the word to $P(0,0)-d$. Its successive differences give $B$. The residues of the $qk$ vertices are distinct. Modulo $k$ a residue determines $j$, and for fixed $j$ it determines $x$ modulo $q$. A spatial step $v=-k\bmod d$ goes from $(x,j)$ to $(x+1\bmod q,j)$. The forward time arc has sum $-k=-b$, including the last-to-first row since $r=-d$.

The true old colors have the form
$$
 qk(5^{j'}-5^j)+q(j'-j)-k\varepsilon,\qquad \varepsilon\in\{0,1\}.
$$
In row $x$, the ordered pairs $(j,j')$ use every $j$ once with offset $x+1$ modulo $k$, including the step to the next row. All these ordered pairs differ. The sign and the power of $5$ dividing $5^{j'}-5^j$ determine the smaller index, and the magnitude determines the larger. Thus the numbers $5^{j'}-5^j$ are distinct nonzero multiples of $4$. The leading terms therefore differ pairwise by at least $4qk$ and have magnitude at least $4qk$. The two remaining terms have total absolute value less than $(q+1)k$. Since $4qk>2(q+1)k$, the colors are distinct. They are nonzero and have magnitude greater than $(3q-1)k$, which exceeds $a=(q-1)k$ and $b=k$. Reduce all colors modulo any multiple $N$ of $d$ exceeding twice the sum of their absolute values, including $a,b$. This gives the claimed examples in the finite cyclic group $C_N$. Dropping the final color leaves an open path visiting every quotient vertex. The same heights satisfy (1).

Each of the actual integer sets has a strong ordering. To see this, order the positive colors and the magnitudes of the negative colors so that their nonempty prefix totals meet only at a common final total. Induct on the number of items, taking the side with larger or equal total. When that side has two or more items, choose a last item whose deletion leaves a total different from the other side's total. This is possible since its items are distinct. Apply induction and restore the last item. If the larger side has one item, only the final totals can meet. An empty side is immediate. Reverse the ordered positive colors, then append the ordered negative colors. A collision across the join would give equal positive-side and negative-side prefix totals, which only allows return at the end. Reduction modulo the chosen $N$ preserves this order.

Run the following command from the folder `alspach-strong-sequenceability`. It checks both short paths in the table and the ascent counts up to quotient order $2048$. It checks the two $C_{45}$ words directly and enumerates all indicated insertions for $(q,k)=(3,5),(4,5),(5,7)$.

~~~text
python -B scripts/check_two_opposite_steps.py
~~~

**AI use.** I set the task. A GPT-6.2 Astra agent derived the construction and checked the examples.
