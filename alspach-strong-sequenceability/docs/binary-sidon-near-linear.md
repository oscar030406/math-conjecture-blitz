# An asymptotically sharp bound for anchored Sidon differences

[简体中文](binary-sidon-near-linear.zh-CN.md)

Let $T$ contain $t$ distinct nonzero binary vectors. An anchored matching for $T$ and a set $W$ consists of one edge $\{x,x+v\}$ of each difference $v\in T$. Its edges are disjoint and each meets $W$. For a set $D$, put $p_u(D)=|\{\{x,y\}\subset D:x+y=u\}|$ for $u\ne0$.

**Theorem.** Put $b=\max_{u\ne0}p_u(T)$, $E=\sum_{u\ne0}p_u(T)^2$, and
$$
 L=1+2\min\{\sqrt{bt},(tE)^{1/4}\}.
$$
In every finite binary vector space, $m=|W|\ge t+24576L$ guarantees an anchored matching. Consequently $t+O(\sqrt t)$ anchors suffice for a Sidon set $T$, meaning $b\le1$. An $o(\sqrt t)$ allowance cannot suffice uniformly. More generally $E=o(t^3)$ gives a sufficient bound $t+o(t)$. The lower example concerns the anchored matching problem.

### Internal edges

For a set $U$ of at most $2t$ vertices, connect two vertices in $U$ when their difference is in a subset $D$ of a translate of $T$, excluding 0. Its average degree is at most $L$. To see this, write $u=|U|$ and $\bar d$ for its average degree. Two neighbors $y,z$ of the same vertex give two distinct labels of sum $y+z$. Each unordered pair of such labels yields at most two common neighbors. Counting paths of length two,
$$
 \frac{u\bar d(\bar d-1)}2
 \le 2\sum_{a\ne0}p_a(U)p_a(D)
 \le \min\left\{2b\binom u2,\ u\sqrt{(u-1)E}\right\}.
$$
The last bound uses $\sum p_a(U)^2\le (u/2)\binom u2$. Hence $\bar d\le1+\min\{\sqrt{2b(u-1)},\sqrt2\,((u-1)E)^{1/4}\}\le L$.

If $L\ge t/8192$, then $m\ge4t$. Each difference has at least $m/2$ edges touching $W$. Fewer than $2t$ used vertices cannot block all of them when building the matching one edge at a time. Assume $L<t/8192$. Keep $\min(m,2t)$ anchors, again calling their number $m$. We still have $m\ge t+8192L$.

In the graph above with $U=W,D=T$, the sum of degrees is at most $mL\le2tL$. Call a color $v$ heavy if $2p_v(W)>t/64$. There are at most $128L$ heavy colors because $\sum_{v\in T}2p_v(W)$ is the same degree sum. Likewise at most $128L$ vertices of $W$ have degree above $t/64$. Greedily match the $h\le128L<t/64$ heavy colors using edges meeting $W$. This is possible since every color has at least $m/2$ such edges and fewer than $2h$ vertices must be avoided. At most $h$ occupied vertices are outside $W$.

Discard the high-degree anchors and all occupied endpoints from the candidate anchors. There are still at least $m-384L\ge t$ available. Let $T'$ be the remaining $r=t-h>63t/64$ colors and choose any $r$ available anchors $X$.

### A random bijection

Take a uniform bijection $\pi:X\to T'$. Forbid two kinds of atomic assignments.

* A single assignment $x\mapsto v$ is forbidden if $x+v\in W$ or $x+v$ is a previously used outside endpoint. For each row $x$ there are at most $t/64+h<t/32$ such assignments, because $x$ has low degree. The same count holds for each column $v$, because $2p_v(W)\le t/64$.
* A double assignment $x\mapsto v,\ y\mapsto w$, for distinct anchors and colors, is forbidden if $x+v=y+w$. For a given row $x$, its number is at most
$$
 2\sum_{y\ne x} p_{x+y}(T')\le 2\min\{tb,\sqrt{tE}\}\le L^2/2.
$$
For a fixed column $v$, the number is $2\sum_{w\ne v}p_{v+w}(X)$. Apply the average-degree bound to $X$ and $D=(v+T')\setminus\{0\}$. The result is at most $rL$.

The events have probabilities $1/r$ and $1/[r(r-1)]$, respectively. At each individual row or column the sum of probabilities of its events is at most
$$
 \frac{t}{32r}+\max\left\{\frac{L^2}{2r(r-1)},\frac{L}{r-1}\right\}<\frac1{24}.
$$
Indeed $t>8192L$, $L\ge1$, $r>63t/64$, and $r-1>0.98t$. Connect two events that share a row or a column. This includes the conflict graph of canonical injections, so it is a negative dependency graph. Each event uses at most four rows and columns altogether, giving neighborhood probability sum less than $1/6$. For the lopsided local lemma take $x_A=2\Pr(A)$. The product of $1-x_B$ over the neighbors is at least $1-\sum_B x_B>2/3$. Thus there exists a bijection avoiding all the forbidden assignments. [Lu and Székely, Using Lovász Local Lemma in the Space of Random Injections](https://doi.org/10.37236/981)

The $r$ anchors are distinct and unused. Their outputs are distinct, outside $W$, and outside every previously used vertex. Their edges therefore complete the anchored matching.

### A square-root obstruction

For $q=2^j$ let $H=\mathbb F_q^2$ with its additive group, let $W=H$, and put $U=\{(x,x^3):x\in\mathbb F_q^\times\}$. The set $U$ is Sidon. From the sum of two different points one learns $a=x+y\ne0$ and $x^3+y^3=a^3+a\,xy$, hence $xy$ and the unordered pair of roots of the quadratic.

Write $m=q^2$, $k=q-1$, $t=m-k+1$. Enlarge the ambient binary vector space by $t-k$ independent coordinate directions outside $H$, and take $T$ to be $U$ together with these directions. The enlarged set is still Sidon. Pair sums using one or two external directions project to supports of size one or two in the new coordinates. For a fixed external direction the internal summands give different sums.

Each of the $k$ internal differences needs an edge with both ends in $W=H$ whenever the edge touches $W$. The other $t-k$ edges need at least one anchor each. Thus a matching requires at least $t+k=m+1$ anchors and $W$ has only $m$. In this infinite sequence $m-t=q-2=(1+o(1))\sqrt t$.

For comparison, without assumptions on $T$, applying the general rainbow matching theorem to all edges that touch $W$ gives the uniform sufficient bound $2t+40t^{15/16}$ for sufficiently large $t$. The lower example and the theorem here concern the smaller class of Sidon differences. [Munhá Correia, Pokrovskiy and Sudakov, Thm. 1.2](https://people.math.ethz.ch/~sudakovb/rainbow-matchings-short-proofs.pdf)

## Independent differences

If $T$ is linearly independent, the sufficient bound improves to
$$
 |W|\ge t+24576\log_2(2t).
$$
Indeed a graph on a set of $m$ points with differences from linearly independent directions has average degree at most $\log_2 m$. In each coset of the directions' span this is the cube edge-isoperimetric inequality. To prove it, split a cube into two halves containing $a,b$ points. At most $\min(a,b)$ edges cross. Induction closes since
$$
 a\log_2 a+b\log_2 b+2\min(a,b)\le(a+b)\log_2(a+b).
$$
This follows from concavity of binary entropy between 0 and $1/2$, and between $1/2$ and 1. Sum the coset bounds and use $\log_2 m_i\le\log_2 m$.

For every fixed $v\in T$, the directions $\{v+w:w\in T\setminus\{v\}\}$ are also independent because any relation would contain a different basis element $w$ with nonzero coefficient. Thus for all the degree estimates in both parts of the proof take $L=\log_2(2t)$. The double assignments through a given row number at most $2(t-1)$ because $T$ is Sidon. In the non-greedy case $t>8192L$, so their probability sum is at most $2t/[r(r-1)]<3/t$. The total at any row or column still lies below $1/24$.

For the lower bound take $W=H=\mathbb F_2^j$ and include a basis of $H$ in $T$, with every other direction independent outside $H$. At $t=2^j-j+1$, every matching needs $t+j=|W|+1$ anchors. Since $|W|-t=j-1$, no uniform $o(\log t)$ allowance is possible.

For example, take the sixteen four-bit words as anchors, choose the three internal differences 5, 6, 7, and add the eleven external directions $2^4,\ldots,2^{14}$. The fourteen differences have 91 distinct pair sums. Their edges would require seventeen anchors. For the independent example take eight anchors and the six coordinate differences $1,2,4,8,16,32$. The first three are internal, so nine anchors would be required.

**AI use.** I set the task. A GPT-6.2 Astra agent derived the bounds for anchored differences and constructed the lower examples.
