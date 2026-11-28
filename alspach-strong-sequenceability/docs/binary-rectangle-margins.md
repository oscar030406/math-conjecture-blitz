# Adding two ordered axes to a binary rectangle

[简体中文](binary-rectangle-margins.zh-CN.md)

Let $Q,H$ be finite vector spaces over $\mathbb F_2$, each of dimension at least two. Write $E^*=E\setminus\{0\}$ and put $G=Q\oplus H$. A **strong ordering** uses each prescribed vector once as an edge color and visits distinct vertices, except that it may end where it began. The edge from $p$ to $q$ has color $p+q$. Translating a path preserves its colors, so we can start it at zero.

**Rectangle theorem.** If $U\subseteq Q^*$ and $B\subseteq H^*$ each have a strong ordering, then so does
$$
  (Q^*\times H^*)\ \cup\ (U\times\{0\})\ \cup\ (\{0\}\times B).
$$
Either axis set may be empty or a singleton. After proving the theorem we apply it to the complement of several binary circuits in independent subspaces.

## Two changes of a middle vertex

We use the rectangle cycle from the subspace-complement construction. Its original version visits all of $Q^*\times H^*$ and has precisely this same set of edge colors. Its modified version replaces just the vertex $(\beta_0,t)$ with $w_0=(\beta_0,0)$. It still has the same colors and is simple. In one orientation its next vertex after $w_0$ is $(e_0,a_0)$, where $\beta_0,e_0$ are distinct nonzero vectors of $Q$ and $t,a_0$ are distinct nonzero vectors of $H$. Each pair is therefore linearly independent. [Rectangle cycle and reversal](binary-subspace-complements.md)

In a binary group one can replace the middle vertex $z$ of $p,z,q$ by $p+z+q$. This exchanges the two incident colors and preserves both endpoints. We use this change to remove repeated vertices when we join walks.

Suppose $|U|\ge2$. The first three vertices of a strong $U$ path starting at zero are $0,\beta,u$. They are distinct, since its first two colors are distinct and nonzero. Reverse this path on the $Q$-axis so that it ends at $(u,0),w,0$, where $w=(\beta,0)$.

If $B$ is nonempty, choose a strong $B$ path starting at zero, with first color $b$. Choose $a\in H$ outside its vertex set. Such a point exists if $|B|\le|H|-2$ by counting its vertices. Otherwise $B=H^*$ and its sum is zero since $\dim H\ge2$, so it visits only $|H|-1$ distinct vertices. In particular, $a$ is nonzero and differs from $b$.

Apply an invertible map of $Q$ to the rectangle cycle sending $(\beta_0,e_0)$ to $(\beta,u+\beta)$. If $B$ is nonempty, apply an invertible map of $H$ sending $(t,a_0)$ to $(b,a)$. For $B$ empty, keep the old height coordinates and write $a=a_0$. These maps change only the chosen cycle. Its edge colors still cover the entire rectangle. Its vertex at height zero is now $w$, followed by $v=(u+\beta,a)$. For nonempty $B$ the point $(\beta,b)$ is absent.

The reversed $U$ path and the modified cycle meet only at $w$. When the path reaches $w$, traverse the cycle and then finish with $w\to0$. In the resulting walk change the middle of $(u,0),w,v$ to $(0,a)$. This point was on neither part of the walk. The other occurrence of $w$ remains and the last edge is still $w\to0$. We now have a strong path for all rectangle and $U$ colors. Its only vertices on the $H$-axis are $0$ and $(0,a)$, with a possible second occurrence of $0$ at the endpoints if the $U$ path was closed. This finishes the case $B=\varnothing$.

For nonempty $B$, append its path at the final zero on the $H$-axis. It avoids $(0,a)$. Replace the middle of $w,0,(0,b)$ by $(\beta,b)$, the point freed on the rectangle cycle. This removes the joining zero. The initial zero remains if the $U$ path was closed, and the final zero occurs if the $B$ path is closed. When both occur, they are the two global endpoints. All other vertices are distinct. This proves the rectangle theorem when either axis set has at least two elements, by interchanging the roles of $Q$ and $H$ if necessary.

## Singleton axes

The original rectangle cycle handles two empty axes. For one or two singletons, interchange the axes if necessary so that $U$ contains one element. We can prescribe the horizontal singleton as $x=(e_0,0)$ on the modified rectangle cycle by a change of coordinates in $Q$. If $B$ is a singleton, we can likewise prescribe it as $y=(0,t)$ by a change in $H$. The horizontal and vertical nonzero vectors form separate orbits under the coordinate-preserving group $\operatorname{GL}(Q)\times\operatorname{GL}(H)$, which acts transitively on the ordered pairs consisting of one from each orbit.

Write $V$ for the modified vertex set, $w=(\beta_0,0)$, and $v=(e_0,a_0)$. Start at $w$, follow the edge to $v$, insert $x$, and follow the remaining rectangle colors in circle order. The new path ends at $w+x$ and visits $\{w,v\}\cup(x+V)$. The union is disjoint: $w+x=(\beta_0+e_0,0)$ and $v+x=(0,a_0)$ are both outside $V$. If the second singleton is present, append $y$. The new endpoint $w+x+y$ is outside $x+V$ because $w+y=(\beta_0,t)$ was removed. Its first coordinate $\beta_0+e_0$ distinguishes it from $w$ and $v$. This completes the rectangle theorem.

For an example take $Q=H=\mathbb F_2^2$ and encode $(q,h)$ as $q+4h$ using two-bit coordinates. Addition is bitwise exclusive-or. With singleton colors $2$ and $8$ on the two axes, the construction gives the vertices
$$
 1,14,12,5,8,13,7,9,15,4,3,11 .
$$
They are distinct. Their successive colors are $15,2,9,13,5,10,14,6,11,7,8$, precisely the nine rectangle colors and the two singletons.

## Deleting circuits in independent subspaces

A binary **circuit** is a minimal nonempty dependent set. Suppose the missing vectors $D\subseteq G^*$ consist of disjoint circuits $C_1,\ldots,C_j$ whose spans $V_i=\langle C_i\rangle$ form a direct sum, and further vectors whose images modulo $\bigoplus_i V_i$ are linearly independent. Then $G^*\setminus D$ has a strong ordering.

With no circuit the missing vectors are independent. The theorem for missing vectors with at most one independent relation covers this case. For $j\ge1$, enlarge $V_1$ to a direct summand $V'_1$ that contains the further missing vectors and all remaining ambient dimensions. To do this, extend bases of the $V_i$ together with the independent extra vectors to a basis of $G$, and assign the added basis vectors to $V'_1$. The missing set in $V'_1$ has just one independent relation, given by $C_1$. Each remaining $V_i$ has only its own circuit missing. The one-relation theorem gives a strong ordering of the remaining nonzero vectors in each summand, including an empty remainder. [One-relation theorem](binary-circuit-complements.md)

Every circuit has at least three elements and spans at least two dimensions. At each direct-sum join, all vectors with both coordinates nonzero are present because the missing vectors lie in individual summands. The rectangle theorem therefore joins any two of the ordered remainders. Repeating it gives the required order in $G$. Assigning the unused ambient dimensions at the start also covers a single unused dimension.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the construction with two ordered axes and the application to several circuits. Its independent-blocks agent checked the open and closed paths, supplied the singleton construction and verified the four-dimensional example.
