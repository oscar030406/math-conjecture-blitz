# Adding an ordered subset to a binary hyperplane coset

[简体中文](binary-hyperplane-coset.zh-CN.md)

Let $H$ be a hyperplane of a finite binary vector space $G$. A strong ordering has distinct partial sums starting with zero, except that the last sum may return to zero. For $B\subseteq H\setminus\{0\}$, each of the following conditions suffices for $(G\setminus H)\cup B$ to have a strong ordering.

1. The set $B$ has a strong ordering and its span is a proper subspace of $H$.
2. The set $B$ has a strong ordering and $|B|+1<2\sqrt{|H|}/3$.
3. There is a hyperplane $K$ of $H$ such that $B$ consists of a strongly orderable subset of $K$ and one element outside $K$.

The first condition permits $B$ to contain all the nonzero vectors of a hyperplane of $H$. The other two also apply when $B$ spans $H$. Any one specified exterior color can be deleted. These statements follow by an explicit construction with two perfect matchings on a finite field.

## An exterior cycle on three of the four quotient classes

Take a hyperplane $K$ of $H$ and identify its additive group with $\mathbb F_m$, where $m=|K|\ge2$. Choose a complement of $K$ in $G$ to use coordinates in $G/K\oplus K$. In the quotient $G/K$ of order four, write $u,w$ for the two classes outside $H/K$ and $v=u+w$. We construct a cycle with edge colors $(u,x),(w,x)$ for all $x\in K$. Here an edge color is the sum of its two vertices. The quotient coordinates of the vertices will lie in $\{u,v,w\}$, so the whole zero class stays free.

Pair the heights $x\in K$ in two ways. The first matching pairs $x$ with $x+1$. Take $\omega\in\mathbb F_{m^2}$ of order $m+1$, set $\alpha=\omega/(1+\omega)$, and put $c=\alpha^{m+1}\in K^*$. The second matching pairs $x$ with $c/x$ for $x\notin\{0,\sqrt c\}$ and pairs $0$ with $\sqrt c$.

The two matchings form a single alternating cycle. On the projective line $K\cup\{\infty\}$ consider the involutions $T(x)=x+1$ and $J(x)=c/x$. They have the single fixed points $\infty$ and $\sqrt c$, respectively. The matrix of $JT$ has rows $(0,c)$ and $(1,1)$. Its two eigenvalues are $\alpha,\alpha^m$, since $\alpha+\alpha^m=1$ and $\alpha\alpha^m=c$. Their ratio is $\omega$. Every power $(JT)^i$ for $1\le i\le m$ has these same two eigenlines and distinct eigenvalues. Neither eigenline is defined over $K$ since $\alpha\ne\alpha^m$. Hence $JT$ acts regularly on all $m+1$ points. The non-loop edges of the two involutions form a connected path from $\infty$ to $\sqrt c$, with $0$ next to $\infty$. Delete $\infty$ and join $0$ to $\sqrt c$. This gives the required cycle on $K$. When $m=2$, the matchings supply two parallel edges joining the two heights.

Place each height $x$ on this alternating cycle at the vertex $(v,x)$. Subdivide its edges as follows.

* On a first-matching edge $\{x,x+1\}$ insert $(u,z)$ with $z=x^2+x$. Different pairs give different $z$, since $x^2+x=y^2+y$ implies $x+y\in\{0,1\}$. These heights form an additive subspace $Z$ of index two. The height of the edge incident to $(v,x)$ is $x+z=x^2$, so this matching uses every exterior color with quotient $w$ once.
* On a second-matching edge $\{x,c/x\}$ insert $(w,z)$ with $z=x+c/x$. For the exceptional pair $\{0,\sqrt c\}$ take $z=0$. The roots of $X^2+zX+c$ determine the nonexceptional pair from $z$, and none of these pairs gives zero. At each nonexceptional vertex the incident edge height is its partner, and at an exceptional vertex the edge height is the vertex height itself. Thus this matching uses every exterior color with quotient $u$ once.

The resulting circle is simple. At any center $(v,x)$ we can swap its two incident steps by replacing the center with the sum of itself and its two neighbors. The new vertex has quotient zero and height

$$t(0)=0,\qquad t(x)=x^2+x+c/x\quad(x\ne0).$$

The formula includes $x=\sqrt c$, where the second matching uses height zero. Several centers can be moved at once. Their pairs of incident edges are disjoint, and their neighboring peripheral vertices stay in place. Distinct new heights suffice for the new circle to remain simple.

## Joining the inner path

When $B$ is nonempty, take $K$ containing its first step. Apply an automorphism of $K$ so that this first step $b$ lies outside $Z$. Identify $B$ with its image under the induced automorphism of $H$, which preserves the set of all exterior colors. Let $P,R$ be the sets of distinct heights of its prefix vertices in quotient classes zero and $v$, respectively. Include the starting height $0$ in $P$.

We may translate every height in the $v$ class of this path by any fixed $y\in K$. The map is a linear shear on $H$ and extends to $G$, preserving the exterior color set. Put $X=y+R$. Suppose that $0\notin X$, that $t$ is injective on $X$, and that $t(X)\cap P$ is empty. Move the centers at $X\cup\{0\}$. Orient the resulting circle at $(0,0)$ with its last edge coming from $(u,0)$, the neighbor supplied by the first matching at $x=0$.

Append the sheared inner path at this zero. Its $v$-class vertices can occupy exactly the heights just vacated in $X$. Its zero-class vertices avoid $t(X)$. Swap the last exterior edge and the first inner edge, changing the joining zero to $(u,b)$. This vertex was free since $b\notin Z$. The remaining vertices are distinct, except for a final return to the starting zero when the inner path closes. Undo the coordinate changes to get the requested colors.

If $\langle B\rangle$ is proper in $H$, choose $K$ containing all of $B$. Then $R$ is empty and the construction applies with $X$ empty. For empty $B$ use the exterior cycle alone. When $\dim H\le1$ the group has at most four elements. The exterior colors consist of at most two distinct steps, and including the unique nonzero inner step, if present, gives the triangle of all nonzero colors.

## Counting shifts when the inner path spans the hyperplane

Write $p=|P|$ and $r=|R|$. At most $r$ choices of $y$ put zero in $X$. For nonzero arguments, the equation $t(x)=a$ has at most three solutions, since it gives $x^3+x^2+ax+c=0$. Therefore at most $3pr$ further shifts put an element of $t(X)$ in $P$. Finally, for distinct nonzero arguments $x,x'$ the equality $t(x)=t(x')$ implies

$$xx'(1+x+x')=c.$$

For a fixed difference $d=x+x'\ne0$ this is impossible when $d=1$, and otherwise gives the quadratic $x(x+d)=c/(1+d)$. Each pair of distinct elements of $R$ excludes at most two shifts. Consequently $m>r^2+3pr$ suffices. Since $p+r\le |B|+1$, completing the square gives $r^2+3pr\le9(|B|+1)^2/8$. Now $m=|H|/2$, which proves the stated size bound. The condition on $K$ containing the first step is automatic in the applicable nonempty cases, since then $\dim H\ge2$.

## One more inner color across a second hyperplane

Let $B=C\cup\{j\}$ for a strongly orderable $C\subseteq K^*$ and $j\in H\setminus K$. For an open nonempty order of $C$ use this order followed by $j$. There is just one vertex in the $v$ class. Choose the shear to put it at height zero. Moving the center at zero alone vacates that vertex. The zero-class part of the path meets the exterior only at its junction and we exchange the two edges there as before. For empty $C$ use the first condition or the small group case.

Suppose $C$ has a nonempty closed order, with first color $b$ and last color $a$. These colors are distinct, and $m\ge4$. Insert $j$ immediately before $a$. The zero-class part now has all the $|C|$ vertices of the old circle. They include $0,b,a$ and omit at least one height $z$ because $|C|\le m-1$. The two vertices in the $v$ class have height difference $a$.

Write $\operatorname{Tr}:K\to\mathbb F_2$ for the absolute trace. Its kernel is $Z$, the image of $x\mapsto x^2+x$. Indeed all these values have trace zero and the trace map is nonzero, as its polynomial has degree $m/2<m$. Since $X^2+X+c$ is irreducible, $c\notin Z$, so $\operatorname{Tr}\sqrt c=\operatorname{Tr} c=1$. The exceptional pair $\{0,\sqrt c\}$ of the second matching therefore joins opposite trace classes. Each trace class has even size. Counting endpoints in one class shows that an even number of matching edges cross between the classes. Pick another crossing edge and let $d$ be its endpoint of trace zero. The formula for $t$ gives

$$\operatorname{Tr}(t(d)+d)=\operatorname{Tr}(d+c/d)=1.$$

Thus $d,t(d)$ are independent and both $t(d)$ and $d+t(d)$ have trace one. Send $a$ to $d$ and $z$ to $t(d)$ by an invertible linear map. If $z=a+b$, the image of $b$ already has trace one. Otherwise $a,z,b$ are independent and $\dim K\ge3$. Choose the image of $b$ in trace one outside the span of $d,t(d)$. Such an element exists since that plane has only two trace-one vectors. Extend the map to an automorphism of $K$.

After a shear, the two inner vertices in the $v$ class now occupy heights $0,d$. Move just these two centers of the exterior cycle to zero-class heights $0,t(d)$. The inner path omits $t(d)$ by the choice of $z$. Exchange the two edges at the junction using the first inner color of trace one. This gives the claimed strong ordering.

In each construction the first edge is an exterior color. Cut it and use a linear map fixing $H$ pointwise to send the deleted color to any specified exterior color. For the first condition one can also delete two exterior colors whose sum lies outside $\langle B\rangle$. Choose $K$ containing $\langle B\rangle$ and missing that sum. Only the center at zero needs to move. The first two edges, routed through $(w,0)$ and $(v,\sqrt c)$, have sum in $H\setminus K$. A linear map fixing $K$ pointwise and preserving $H$ can send them to the two specified colors, since their sum completes a basis of $K$ inside $H$ and the first edge completes it inside $G$. Then cut both edges. If $m=1$, the two exterior colors make up all of $G\setminus H$ and their removal leaves $B$ itself.

The checker constructs both matchings by field arithmetic and checks the colors and partial sums. Run <code>python -B scripts/check_binary_hyperplane.py</code>. It covers 34 inner sets in proper subspaces, six spanning inner sets satisfying the size test, and 32 single extensions of open or closed inner sets.

**AI use.** I set the task. The prefix-constraints agent of the GPT-6.2 Astra session derived the two matchings and the shift bound and wrote the checker.
