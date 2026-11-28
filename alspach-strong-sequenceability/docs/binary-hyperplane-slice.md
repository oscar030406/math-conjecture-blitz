# A binary hyperplane with at most two exceptions

[简体中文](binary-hyperplane-slice.zh-CN.md)

Let $K<H<G$ be binary vector spaces with $[G:H]=[H:K]=2$. Let $B_0\subseteq K\setminus\{0\}$ have a strong ordering, and let $E\subseteq H\setminus K$ have at most two elements. Then $(G\setminus H)\cup B_0\cup E$ has a strong ordering. A strong ordering visits distinct prefix vertices, including its start, except for a permitted final return. The proof uses a cycle on the whole outside coset that initially leaves one of the two cosets of $K$ in $H$ empty.

Write $G=C_2\oplus C_2\oplus K$ and $q=|K|$. The first coordinate distinguishes the lower half $H$ from the upper half $G\setminus H$. Write $L_0,L_1$ for the lower layers with second coordinate $0,1$, respectively, and $U_0,U_1$ for the corresponding upper layers. Write $K$-vectors without their two zero coordinates. A color is the sum of the two endpoints of its edge. We may assume $q\ge4$. For $q\le2$ the whole group has order at most $8$, within the verified finite-group bound of $39$. [Small-group verification, Section 6](large-set-notes.md)

We use two types of linear coordinate changes. Any member of $\mathrm{GL}(K)$ can act on the last coordinate of the outside cycle. The map $(i,j,z)\mapsto(i,j,z+jk)$, for $k\in K$, fixes $K$ pointwise, preserves the entire set of outside colors and acts by an arbitrary translation on $L_1$.

## The outside cycle

Choose a cyclic ordering of the nonzero elements of $K$ whose edges have distinct colors. For example, consecutive powers of a primitive field element $\lambda$ have successive differences $(1+\lambda)\lambda^i$. Insert the vertex $0$ between two adjacent vertices $x,y$. Let $u_0,\ldots,u_{q-1}$ be the resulting cyclic list of all of $K$, and write $d_j=u_j+u_{j+1}$ with indices read modulo $q$. The color $x+y$ disappeared, while $x$ and $y$ each occur twice. All other nonzero colors occur once.

Use the lower vertices $(0,0,u_j)$ in this order. Between the $j$th and the next lower vertex, insert $(1,j\bmod2,z_j)$. Start with $z_j=d_j$. Within each parity class there is at most one repeated value, because the two new edges of colors $x,y$ occupy positions of opposite parity. If a value repeats in one class, replace one of its occurrences by $0$. All upper vertices are now distinct, and each upper layer contains $q/2$ of them.

This simple cycle uses exactly the outside colors. In the two steps over the $j$th edge the last coordinates of the colors are $u_j,u_{j+1}$ in one order or the other: adding $d_j$ interchanges them and adding $0$ preserves them. For a fixed parity the edges $\{u_j,u_{j+1}\}$ match the elements of $K$ in pairs. Thus every color in each upper layer occurs exactly once.

Swap the two steps adjacent to one lower vertex $u$. Its neighbors have different second coordinates. The replacement vertex, the sum of both neighbors and $u$, is therefore a point $p\in L_1$. Call this cycle $O$. Its lower vertices are $L_0\setminus\{u\}$ and $p$. The upper vertices and the step set are unchanged. Exactly two outside edges of $O$ are incident with $L_1$.

## Inserting the kernel set

For nonempty $B_0$, fix a strong order starting with $b$. At a neighbor $z$ of $p$ choose an unoccupied point $z+b'$ of the same upper layer. There are $q/2$ choices, all with $b'\ne0$. Change the coordinates of $O$ by a linear map on $K$ taking $b'$ to $b$, using the same names for the new vertices. Read the cycle starting at $p$ with last edge $z\to p$, then follow the chosen order of $B_0$ based at $p$. This kernel path lies in $L_1$, where the cycle had just $p$. At the join $z,p,p+b$ exchange the two steps. The new middle vertex $z+b$ was unoccupied. The resulting path has distinct vertices apart from its return to the start when $B_0$ has total zero. If $B_0$ is empty, use the original outside cycle. This proves the case $E=\varnothing$.

When $B_0$ is nonempty and has total zero, this construction gives a cycle $C$. It occupies $q-1$ points of $L_0$, exactly $|B_0|$ points of $L_1$ and $q+1$ upper points. Exactly two outside edges have a lower endpoint in $L_1$: one leaves the initial $p$, and the other ends at $p+b$ after the exchange.

## One exceptional element

Let $E=\{e\}$. First assume $B_0$ has nonzero total or is empty. Use the outside cycle before the lower-vertex swap, so $L_1$ is empty. Read it from a lower vertex $c$ with last upper neighbor $w$. Choose $e'\in L_1$ with $w+e'$ unoccupied in the opposite upper layer. After the cycle use $e'$ and the strong order of $B_0$, which now visits distinct points only in $L_1$. Exchange the two steps at $w,c,c+e'$. This replaces the repeated occurrence of $c$ by $w+e'$. The coordinate change fixing $K$ then sends $e'$ to $e$.

For a nonempty closed $B_0$, use $C$ and choose a missing point $h\in L_1$. At least $q-1$ upper points are missing. Choose an outside color $z$ such that $h+z$ is missing and the edge of color $z$ does not have its lower endpoint in $L_1$. This excludes only two colors from the $q-1$ candidates. Write its endpoints as $c\in L_0$ and $w$ upper. For $e'=h+c$ both $c+e'=h$ and $w+e'=h+z$ are missing. Traverse the complementary arc, insert $e'$ and finish by traversing this edge translated by $e'$. Again send $e'$ to $e$.

## Two exceptional elements

Let $E=\{e,f\}$ and $g=e+f\in K\setminus\{0\}$. We first choose an edge $w\to c$ of $O$, with $w$ upper and $c\in L_0$, and a nonzero $g'=u+c$ such that both endpoints have their $g'$ translates missing. Indeed there are $q$ empty upper points and just two outside colors whose edges end in $L_1$. We can choose a color $z=w+c$ with $u+z$ unoccupied and $c\in L_0$. Then $c+g'=u$ and $w+g'=u+z$ are both missing.

Suppose $B_0$ has a strong open order or is empty. Put $t=g+\sum B_0$. If $t=0$, the preceding case orders the set without $f$, whose total is $f\ne0$. Append $f$ to close it. Otherwise change the coordinates of $O$ to send $g'$ to $t$. Start with $w\to c$, insert the block $e',B_0,f'$ with $f'=e'+g$, and traverse the rest of $O$ translated by $t$. The interior portion between $e'$ and $f'$ is a translate of the vertex set of the open $B_0$ path, or a singleton for empty $B_0$. It contains at most $q-1$ distinct points: the full nonzero set of $K$ has total zero. Choose $e'\in L_1$ so that this portion avoids the sole point $p+t$ of the translated cycle in $L_1$. The two initial vertices have missing $t$-translates, and the translated cycle shares exactly its joining time with the block. A change of coordinates fixing $K$ takes $e',f'$ to $e,f$.

Finally suppose $B_0$ is nonempty and closed. Choose its first step $b\ne g$ by rotating its cycle, which has at least three steps. Choose the upper neighbor $z$ of $p$ in the layer opposite $w$. Among the $q/2\ge2$ unoccupied points $z+b'$ choose one with $b'\ne g'$. The opposite layers give $z+b'\ne w+g'$. The distinct nonzero vectors $b',g'$ are independent in a binary space, as are $b,g$. Change the coordinates of $O$ to send both pairs as prescribed. Insert $B_0$ at $p$ by the exchange in the second section. The edge $w\to c$ survives, and both its $g$-translates remain missing, since the only new upper point $z+b$ differs from $w+g$. The resulting cycle $C$ occupies $|B_0|\le q-1$ points in $L_1$. Traverse $w\to c$, insert $e',e'+g$, then traverse the rest of $C$ translated by $g$. Choose $e'\in L_1$ so that the lone intermediate vertex $c+e'$ avoids those $|B_0|$ translated points. This gives a strong order and the same coordinate change fixing $K$ realizes $e,f$.

## Example

Write the vectors in $\mathbb F_2^5$ as five-bit integers, with addition given by bitwise XOR. Take $K=\{0,\ldots,7\}$, $H=\{0,\ldots,15\}$, $B_0=\{1,2,3\}$ and $E=\{8,9\}$. Use the lower vertices $0,1,2,4,3,6,7,5$ in the outside cycle. The swap at $0$ gives $p=12$ and leaves the edge $17\to1$. Attach the kernel cycle starting with $3$ at the neighbor $z=29$. After translating the start to zero, the construction gives the vertices

$$
0,16,24,17,11,18,6,20,15,19,5,22,9,23,2,21,13,14,31,30,28,1.
$$

The XOR of each consecutive pair gives every element from $16$ to $31$ once, along with $1,2,3,8,9$. All $22$ vertices are distinct.

**AI use.** I set the task. GPT-6.2 Astra and its agents constructed the outside cycle, derived the insertions with one and two exceptions, and checked the endpoints.
