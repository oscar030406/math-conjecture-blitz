# Deleting binary vectors with at most two independent relations

[简体中文](binary-two-relations.zh-CN.md)

**Theorem.** Let $D$ be a subset of the nonzero vectors $G^*$ of a finite binary vector space. If $|D|-\dim\langle D\rangle\le2$, then $G^*\setminus D$ has a strong ordering. There is no restriction on the number of missing vectors or on the ambient dimension. A strong ordering uses each specified color exactly once in a path whose vertices are distinct, with a possible return to its starting point at the end.

Nullity at most one is already known. For nullity two, each missing vector has one of four column types in a two-row basis of the relation code. Type zero gives extra vectors that are independent modulo the span of the other types. If one nonzero type is absent, the two others give disjoint circuits in independent subspaces. The rectangle theorem handles this case. [One-relation theorem](binary-circuit-complements.md) · [Rectangle theorem](binary-rectangle-margins.md)

Otherwise let $X,Y,W$ be the three nonempty classes. We call them arms. The three nonzero relations are their pairwise unions. Hence each arm sums to the same $t\ne0$. A single arm summing to zero would give a fourth relation. Write $S=\langle X,Y,W\rangle$. For example, in $\mathbb F_2^4$ with addition given by bitwise exclusive-or, the arms $\{4\},\{8,12\},\{1,2,7\}$ each sum to $4$. The remaining colors in the order $3,10,6,13,9,5,15,11,14$ give the distinct vertices $0,3,9,15,2,11,14,1,10,4$.

## Three missing colors outside a subspace

We first work in $S$ or in a one-dimensional extension of $S$. Choose an arm $W$ of size $k+3\ge3$. Reserve three of its vectors and put the other $k$ in $E$. Set $C=X\cup Y$, $m=|C|$, $T=\langle C\rangle$ and $e=\sum E$. The set $C$ is a circuit and has rank $m-1$. The elements of $E$ are independent modulo $T$. In $S$ use $H=\langle T,E\rangle$. In the one-dimensional extension add the extra direction to $H$. In both cases the quotient by $H$ has dimension two, and the three reserved vectors have distinct nonzero images. These statements follow from the three relation supports.

The sum of the reserved vectors is $d=t+e\ne0$. The three-hole construction reduces the problem to a strong path for $B=H^*\setminus(C\cup E)$ whose internal prefixes avoid $d$. It accepts an empty path. For a nonempty closed inner path it swaps the first inner edge with the adjacent exterior edge at the junction. In particular, for either an open or a closed nonempty inner path, its last edge remains the last edge of the full ordering. We use this fact when an extra independent vector is missing. [Three-hole construction](binary-circuit-complements.md)

## Prescribing missing vertices of a circuit-complement circle

Put $j=\min(|X|,|Y|)$. This is the minimum number of circuit elements summing to $t$, its **circuit weight**. The only relation on $C$ is its full sum. Thus every permutation of $C$ extends linearly to $T$, and all vectors of the same circuit weight belong to one orbit.

We need two properties of circles for $T^*\setminus C$. First, one can base such a circle at a vertex from which its translated path misses $t$. For $m\ge4$ the circle has $m+1$ missing vertices. If every image of the circle under a circuit permutation were invariant under translation by $t$, then the span of the entire orbit of $t$ would stabilize the missing vertices. This span contains all $c+c'$ with distinct $c,c'\in C$, by exchanging them in a size-$j$ representation containing just one of them. The pair sums span dimension at least $m-2$ in $\mathbb F_2^m/\langle\mathbf1\rangle$. But $2^{m-2}$ does not divide $m+1$. Thus some circle contains a vertex $v$ and misses $v+t$. Start it at $v$ and translate $v$ to zero. For $m=3$, $T^*\setminus C$ is empty and its path visits only zero.

Second, there is a zero-based circle with two missing vertices $a,a+t$. When $m=3$, both vertices in $T^*\setminus\{t\}$ are unused by the empty path. When $m=4$, five of the eight vertices are missing, so the missing set meets its translate by $t$.

Suppose $m\ge5$ and $j\le m-5$. In the spanning-circuit construction reserve three elements outside a shortest representation of $t$. The other $m-3$ independent elements are deleted as a consecutive block from a field circle on the inner space. We can prescribe their order by an invertible linear map. Place one color before the $j$ summands of $t$ and one after them. The two endpoints of the $j$-edge segment are strictly internal vertices of the deleted block, so both are missing from the inner path. The outer path meets the zero column precisely at the endpoints of the inner path. The two missing vertices therefore remain missing after the join, and their difference remains $t$. [Spanning-circuit construction](binary-circuit-complements.md)

This covers every weight for $m\ge9$. The remaining six certificates use the existing spanning-circuit circles based at zero. The missing circuit is $C=\{1,2,4,\ldots,2^{m-2},2^{m-1}-1\}$. Weight always means the shortest representation using these actual labels. For example, $C=\{1,2,4,7\}$ when $m=4$, and $7$ has weight one.

| $(m,j)$ | $(5,1)$ | $(5,2)$ | $(6,2)$ | $(6,3)$ | $(7,3)$ | $(8,4)$ |
| --- | --- | --- | --- | --- | --- | --- |
| Missing pair | $(8,9)$ | $(4,8)$ | $(4,7)$ | $(4,24)$ | $(4,56)$ | $(4,112)$ |

## Starting on the zero column

Write $H=Q\oplus T$. When $\ell=\dim Q\ge2$, the subspace-complement construction joins a circle of colors $Q^*\times T$ to the inner circle of colors $T^*\setminus C$. Use the missing pair $a,a+t$ and choose $a$ as the unused attachment height. On the zero column the resulting circle visits the inner vertices and also $z=(0,a)$. Thus it misses $(0,a+t)$. For an empty inner set take the exterior circle alone, prescribe the same three small-circle vertices as below, and send its nonzero attachment height to $a$ by a linear map of $T$. Its only vertices on the zero column are zero and $z$. [Subspace-complement circle and its joins](binary-subspace-complements.md)

In the horizontal field circle the construction prescribed three consecutive vertices $0,\beta,u$. In the joined circle the neighbors of $z$ are $(u,0)$ and $(u+\beta,a)$. From $z$ towards $(u,0)$ the path continues along the field-circle arc from $u$ that avoids $\beta$. In the opposite direction it goes from $(u+\beta,a)$ to the next vertex of the rectangle circle. That next vertex has nonzero first coordinate different from $u+\beta$.

Start at $z$. Whenever the first $k$ quotient colors are independent, send them to the projections of the colors in $E$ by an invertible map of $Q$. A shear $Q\to T$ then prescribes their heights. These maps fix $T$ pointwise. Cut the $k$ initial colors. The remaining path starts at $z+e$, so its forbidden point in absolute coordinates is $z+e+d=(0,a+t)$, already missing.

**One extra dimension, $k\ge1$.** Here $\ell=k+1$. Walk towards $(u,0)$. Before the affine change of horizontal coordinates, let the three field vertices sent to $0,\beta,u$ be $1,\gamma,\gamma^2$, after scaling, with $\gamma$ primitive in $Q$. Up to the same invertible linear map and common nonzero factor $1+\gamma$, the first $k$ quotient colors are
$$
 1+\gamma,\ \gamma^2,\ldots,\gamma^k .
$$
The quotient color immediately before $z$ is represented by $\gamma$ in the same coordinates. Indeed, the first color projects to $u$, the subsequent colors start on the field edge out of $\gamma^2$, and the preceding color projects to $u+\beta$. For $k=1$ the list contains just $1+\gamma$. The $k+1$ colors together span $1,\gamma,\ldots,\gamma^k$, a basis. After the cut, the last edge therefore lies outside $\langle T,E\rangle=S\cap H$.

**Pure core, $k=2$.** Here $\ell=2$. Walk from $z$ towards $(u+\beta,a)$. Write $q'$ for the first coordinate of the next rectangle vertex. The first two projected colors are $u+\beta$ and $u+\beta+q'$. They are distinct and nonzero, so the two-edge cut applies.

**Pure core, $k\ge3$.** Use instead the zero-based circle of the subspace-complement construction. Choose the inner path to miss $t$ by the single-target argument above. Choose its unused attachment height different from $t$. This is possible since at least three heights are missing even for the empty path. The resulting circle misses $(0,t)$. Its first $k$ colors have independent projections by the subspace-complement theorem. Match them to $E$ and cut them. The forbidden absolute point is $e+d=t$.

## Cutting a single exterior edge

One further construction handles $k=1$ in the pure core and $k=0$ with one extra dimension. In both cases $H$ extends $T$ by one dimension. We need a circle for $H^*\setminus C$ based at zero, missing $t$ and having an incident edge of color $f\notin T$.

For $m\ge5$ use the hyperplane-circuit construction. Its two exterior holes have the same nonzero projection $u$ in a quotient of order four. The inner kernel has $m-2$ independent missing colors $c_1,\ldots,c_{m-2}$ of sum $d_0$. The construction cuts two edges from a walk beginning $0,(u,0),(0,d_0)$ and ending at $(0,d_0)$. Start the resulting circle at $(0,d_0)$. Its next edge goes to $(u+\beta,d_0)$, with projection different from $0,u$, so the edge color is outside $T$. The visited kernel-column heights come from the surviving inner field path and its endpoint $d_0$. Relative to that endpoint the strict partial sums $c_1+\cdots+c_i$ for $1\le i\le m-3$ are missing: these are the internal vertices of the deleted block of field colors, read from the end of the surviving field path. As $j\le\lfloor m/2\rfloor\le m-3$, put a shortest representation of $t$ first in this block. The matching shear fixes the kernel column. This gives the claimed circle. [Hyperplane circuit and equal-projection cut](binary-circuit-complements.md) · [Equal-projection construction](binary-subspace-complements.md)

For $m=3$, $H^*\setminus C=H\setminus T$ has four colors, all outside $T$. If every circuit permutation made a fixed circle invariant under $t$, all translations by $T$ would preserve its four vertices. They would form one coset of $T$, whereas its edge differences lie outside $T$. Thus a base missing $t$ exists and either incident edge works. For $m=4$ the verified hyperplane example uses $C=\{1,4,8,13\}$ and base zero. It misses $13$ and $9$, of weights one and two, respectively, and its incident color $15$ lies outside $T$.

For $k=1$ in the pure core, orient $f$ from zero to $f$ and cut it. A linear map fixing $T$ sends $f$ to the prescribed missing vector $e$. The remaining path starts at $e$ and avoids $t+e$ relative to its start. For $k=0$ with one extra dimension, orient the circle to finish with $f$. Its path omits $d=t$ and its final edge lies outside $S$.

## Completing the theorem

If an arm has length at least three, choose it as $W$. In the pure core the cases $k\ge3$, $k=2$ and $k=1$ were proved above. For $k=0$ the inner space is $T$ and the single-target circuit circle suffices. With one extra dimension the construction for $k\ge1$ or $k=0$ supplies an inner path with a final edge outside $S$. The three-hole construction preserves that edge. If one independent vector outside $S$ is missing, cut the final edge and send its color to that vector by an automorphism fixing $S$ pointwise. If every arm has length at most two, $\dim S=|X|+|Y|+|W|-2\le4$. The core and its one-dimensional extension then follow from the verified binary result through dimension five. [Small binary groups](binary-lift.md)

If $\dim(G/S)\ge2$, choose a linear complement $L$ of $S$ containing the independent extra missing vectors. The pure-core result orders the remaining colors in $S$. The independent-deletion theorem orders the remaining colors in $L$. All colors with both coordinates nonzero are present, so the rectangle theorem gives the claimed strong ordering in $G$.

Run [the vertex checker](../scripts/check_binary_theta.py) with the command shown below. It reconstructs the circles, checks their color sets and tests the listed vertex positions.

~~~text
python -B scripts/check_binary_theta.py
PASS: 6 missing pairs, 2 hyperplane targets and the three-arm example
~~~

**AI use.** I set the task. The coordinating GPT-6.2 Astra session proposed the reduction to three reserved colors and the circuit-stabilizer argument. Its independent-blocks agent derived the marked starts and single-edge cuts, completed the dimension cases and checked the finite vertex certificates.
