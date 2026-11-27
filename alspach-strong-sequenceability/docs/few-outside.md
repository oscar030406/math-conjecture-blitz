# Strong orderings with three or four elements outside a subgroup

[中文版](few-outside.zh-CN.md)

**Theorem 1.** Let $A$ be a finite set of distinct nonzero elements of an abelian group $G$, let $H\le G$, and put $K=A\cap H$. Suppose that $|K|\ge3$ and that $K$ has a strong ordering. Then $A$ has a strong ordering in the following cases.

1. Exactly three elements of $A$ lie outside $H$.
2. Exactly four elements lie outside $H$, and their images in $G/H$ are not four copies of the same element of order two.

A strong ordering has distinct prefix sums, including the initial zero, except that the last may equal the first. In particular, the four-element assertion covers all quotients of odd order.

The earlier Theorem B puts all $b$ outside elements in one coset of order $q>b$ and assumes $|K|<15\cdot2^{b-1}$. It allows any prescribed order of those elements and gives a path with distinct endpoints. At $b=3,4$, Theorem 1 uses a strong ordering of $K$ as its hypothesis. It allows arbitrarily large $K$, several outside cosets and zero total sum. The proof chooses the outside order. [Earlier Theorem B](strong-sequencings.pdf)

Write $\pi:G\longrightarrow G/H$ for the quotient map, $s=\sum A$ and $W=\sum K$. A *lift* of a quotient step means an original element with that image. If the multiset of outside images already has a strong ordering, the kernel insertion lemma lifts it and inserts the steps of $K$. We use that lemma only in this case. For the other image multisets, we give the orders below. [Kernel insertion lemma](independent-blocks.md)

## Three outside elements

The three-term proof of Theorem 1 reduces to one repeated pair. A quotient ordering of three nonzero terms is strong if adjacent steps never sum to zero. If an inverse pair has a third value different from both its members, put that value between them. Thus the only multiset requiring a lift has images $v,v,-v$, including the case $v=-v$.

Suppose first that $2v\ne0$. Write $x,y$ for the two lifts over $v$ and use the quotient path $0,v,2v,v$. If $W\ne0$, insert the whole kernel sequence at $2v$ and set $R$ equal to the empty list. If $W=0$, split its simple cycle into two nonempty proper segments $R,T$. Insert $R$ at zero and $T$ at $2v$. Each inserted segment visits distinct vertices in its own coset. The only remaining comparison is between $\sum R+x$ and $s$, the two vertices over $v$. Choose the first lift $x$ from the two distinct possibilities to avoid equality.

Now suppose $2v=0$. Write $S_0=0,S_1,\ldots,S_m=W$ for the prefix sums of a strong kernel order, where $m=|K|$. A cut after $j$ terms splits this list of steps into $R,T$. Give the three outside elements the names $x,y,z$ and use the word $R,x,T,y,z$. Its vertices in the two cosets are
$$
\begin{array}{c|l}
0 & S_0,\ldots,S_j,\ s-z\\
v & x+S_j,\ldots,x+S_m,\ s .
\end{array}
$$
We need $s-z$ outside the first list of kernel prefixes and $s-x$ outside the second. The three possible values $s-x,s-y,s-z$ are distinct.

For $W\ne0$ the kernel prefixes are distinct. If all three values occur, cut at the middle one in path order. Give the earliest to $x$ and the latest to $z$. If a value is absent, give it to $x$, cut at $j=0$ and choose $z$ with $s-z\ne0$.

For $W=0$ use an internal cut $1\le j<m$, so both kernel segments are simple paths. If none of the three values is zero, again cut at the middle one when all occur. When one is absent, give it to $x$, cut at $j=1$ and choose $z$ to avoid $S_1$. If one value is zero, give it to $y$. When either remaining value is absent, the other can lie strictly on its required side of an internal cut because $m\ge3$. When both occur with an intervening vertex, cut at that vertex.

It remains to arrange that the two nonzero values $a,b$ do not occupy consecutive interior positions. Choose a vertex $c$ as the origin of the rotated kernel cycle. Consecutive occurrences would require an edge between $c+a$ and $c+b$. If $u=b-a$ has order greater than two, the cycle has at most one directed step $u$ and one directed step $-u$, and each fixes $c$. If $u$ has order two, one undirected edge can give at most two choices for $c$. In both cases the step labels of the cycle are distinct. At most two origins fail this test, so one of the $m\ge3$ rotations succeeds.

For example, use the subgroup $C_7\times\{0\}$ of $C_7\times C_2$. Take kernel steps $(1,0),(2,0),(4,0)$ and outside steps $(1,1),(2,1),(6,1)$. The three values $s-x$ have first coordinates $1,0,3$. In the initial kernel cycle 1 and 3 are consecutive interior vertices. Rotate the kernel steps to $(2,0),(4,0),(1,0)$ and cut after the first. With $x=(1,1),y=(2,1),z=(6,1)$, the resulting vertices are
$$
(0,0),(2,0),(3,1),(0,1),(1,1),(3,0),(2,1).
$$

## Four outside elements

We complete Theorem 1 by listing the quotient multisets that need a lift. Let $t$ be the sum of the four quotient steps. An order of these steps is strong precisely when adjacent terms never sum to zero and neither endpoint equals $t$. The endpoint test checks both intervals of length three.

The following list uses multiplicities and allows relabeling. A letter with a superscript indicates that many copies.

- **Four equal.** For $v^4$ only orders two and three of $v$ cause a forbidden interval.
- **Three equal.** For $v^3,w$, an adjacent inverse can obstruct the order when $2v=0$ or $w=-v$. Otherwise the endpoints can both be $v$ unless $t=v$, which means $w=-2v$.
- **Two pairs.** For $v^2,w^2$, inverse values give the type $w=-v$. Two distinct involutions can alternate. If only $v$ is an involution, it must occupy both middle positions when $t=v=2w$. Otherwise the involution copies can be separated with allowed endpoints. With no involution or inverse pair, both copies of an allowed value can be endpoints.
- **One pair.** For $v^2,w,z$ with $2v=0$, the order $v,w,v,z$ works unless $t=v$, or $w+z=v$. Here $t=z$ would force $w=0$. For $2v\ne0$ and $w=-v$, use $w,z,v,v$ unless $z=-2v$. If neither singleton is $-v$, use $w,v,v,z$ when both singleton endpoints are allowed. If $w$ cannot be an endpoint use $v,w,v,z$, and interchange $w,z$ for the other case.
- **Four distinct.** The inverse pairs form a matching. Two such pairs give $t=0$ and allow alternation between the pairs. For just one pair, separate its members and put the one possible forbidden endpoint in an interior position. With no inverse pair, only the endpoints need to be chosen.

For each remaining type below, a point visited once by the quotient path can hold the whole kernel order when $W\ne0$. Two such points can hold two nonempty proper pieces of its cycle when $W=0$. At either kind of insertion we check every additional vertex in a repeated coset explicitly.

1. **$v^4$, with $3v=0$.** Use lifts $x,y,z,w$ in that order. The quotient vertices are $0,v,2v,0,v$. Put an open kernel path at $2v$ and set $r=0$. For a closed kernel put one step $r$ at the beginning and its remaining segment at $2v$. Choose $w$ so that $s-w$ avoids $0,r$. Of the three remaining lifts choose $x$ so that $r+x\ne s$. These choices separate both repeated cosets.
2. **$v^3,-v$, with $2v\ne0$.** Use lifts $x,y,w,z$ with images $v,v,-v,v$. Place an open kernel at zero and set $r=0$. For a closed kernel put its first segment at zero and the remaining singleton $r$ just after $x$. Over $v$ the visits are distinct if $y+w$ avoids $0,-r$. Over $2v$ the two visits differ by $w+z$. Choose $y$ from three lifts avoiding two values, then $z$ from two lifts avoiding one.
3. **$v^3,-2v$ with distinct labels and $2v\ne0$.** Here $v$ has order at least four. The quotient path $0,v,2v,3v,v$ has single visits at $2v,3v$. Use these for the kernel. Choose the first $v$-lift different from the final vertex $s$.
4. **$v^2,(-v)^2$ with $2v\ne0$.** Use the path $0,v,2v,v,0$. An open kernel goes at $2v$, with $r=0$. For a closed kernel take a singleton $r\ne s$ at the beginning and the rest at $2v$. The zero fiber contains $0,s$ and, for a closed kernel, $r$. Only the global endpoints can coincide. Fix the last negative lift $z$ and choose the first positive lift $x$ so that $r+x\ne s-z$.
5. **$v^2,-v,-2v$ with three distinct labels.** Use lifts $x,w,b,y$ of images $v,-v,-2v,v$. The quotient path is $0,v,0,-2v,-v$. Choose the first $v$-lift $x$ so that $x+w\ne0$. Put the kernel at either or both of the last two quotient vertices as required.
6. **$v^3,w$ with $2v=0$ and $w\ne v$.** Use the path $0,v,0,w,w+v$. Among the three lifts of $v$, choose the first two with nonzero sum. The two terminal sites each have one visit and can hold the kernel.
7. **$v^2,w,z$ with $2v=0$ and $w+z=v$.** This includes $w=z$. The order $v,w,v,z$ visits $0,v,v+w,w,v$. Put the kernel at the two singly visited sites $v+w,w$ as required. Choose the first $v$-lift different from $s$.

These orders cover the list except for four copies of a single involution, as required. In particular, if $A$ is an inclusion-minimal counterexample with at least seven elements, every proper subgroup of $\langle A\rangle$ omits at least four elements. If it omits exactly four, their images all equal one involution. For one or two outside elements, the quotient multiset always has a strong order, and the kernel insertion lemma applies directly.

**AI use.** I set the task. GPT-6.2 Astra developed the lifting orders, and another GPT-6.2 Astra agent checked the case list and the endpoint comparisons.
