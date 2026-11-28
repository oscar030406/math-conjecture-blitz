# Deleting binary vectors with at most one independent relation

[简体中文](binary-circuit-complements.zh-CN.md)

**Theorem.** Let $G$ be a finite binary vector space and $D\subseteq G\setminus\{0\}$. If $|D|-\dim\langle D\rangle\le1$, then $(G\setminus\{0\})\setminus D$ has a strong ordering. There is no bound on $|D|$ or on the ambient dimension. A strong ordering starts at zero and has distinct successive vertices, except that it may close at its last step.

For independent $D$, its elements can be consecutive edge colors of the multiplicative cycle of the ambient binary field. Indeed any first $j\le\dim G$ colors on this circle are independent powers of a primitive element times one fixed nonzero scalar. Apply an invertible linear map and cut out the consecutive block. A group of order at most two is immediate. It remains to treat nullity one. Then there is a unique nonempty zero-sum subset $C\subseteq D$, the *circuit*. The other elements of $D$ project to independent elements of $G/\langle C\rangle$. We first construct the complement when the circuit spans the whole group.

## Three exterior holes over a quotient of order four

Write $G=Q\oplus H$ with $Q=\mathbb F_4$ and $\dim H\ge2$. Write $E^*=E\setminus\{0\}$. Suppose three exterior colors are missing and have the three distinct nonzero projections. A shear $(q,h)\mapsto(q,h+L(q))$ can set the heights of two holes to zero. The holes now have the form

$$ (q_1,0),\quad(q_2,0),\quad(q_3,d),\qquad q_3=q_1+q_2. $$

Suppose $d\ne0$ and an included inner set $B\subseteq H^*$ has a strong ordering with total $d$. We will build a simple cycle with exactly these desired colors.

Take a primitive element $g$ of the binary field on $H$. Use the cyclic height order $1,g,\ldots,g^{-1}$ on each lap, and let $a,b,c$ be its first three vertices. Apply an invertible linear map of $H$ sending $b+c$ to $d$, and keep the letters $a,b,c$ for the transformed heights. Its height differences still run through $H^*$ once. In $Q^*$ take a primitive element $\lambda$. Start at quotient coordinate $q_3$, and multiply the coordinate along the first three height edges by $\lambda,\lambda,\lambda^{-1}$. On the remaining even number of edges use successive pairs $\lambda,\lambda^{-1}$. One lap multiplies the initial coordinate by $\lambda$. Traversing three laps gives a single cycle through all of $Q^*\times H^*$. For each height color, its quotient color on lap $j$ is $\lambda^j$ times a nonzero difference. Thus the colors also run through $Q^*\times H^*$ exactly once.

Write the first three vertices as $(A,a),(P,b),(R,c)$. Their quotient coordinates are the three elements of $Q^*$, with $A=q_3$. Swap the first two edges by replacing the middle vertex with the sum of the three vertices. The new vertex is $w=(0,z)$ where $z=a+b+c=a+d$. The two colors exchange places and all other vertices have nonzero quotient coordinate. The edge from $(A,a)$ to $w$ now has color $(q_3,d)$.

Start at $(0,a)$ and take the horizontal step to $(A,a)$. Follow the long arc to $w$, avoiding that last identified edge. This exchanges the unwanted color $(q_3,d)$ for $(q_3,0)$. Append the given ordering of $B$ starting at $w$. Its vertical path can meet the earlier path only at $w$ or $(0,a)$. Since its total is nonzero it is open, so it does not revisit $w$. It reaches $(0,a)$ exactly when its partial sum is $d$, and thus only at its end. This closes the required simple cycle.

Two variants use the same construction. For $d\ne0$ an empty $B$ gives a simple open path. More generally an open inner path works if its proper nonempty prefix sums avoid $d$. If a nonempty inner circle has this avoidance property, denote its first step by $y$. One can also prescribe $c=y$ when sending $b+c$ to $d$, since $d,y$ are distinct and nonzero. Move the junction of $(R,c),w,w+(0,y)$ to $(R,0)$, which exchanges the two colors and leaves only the terminal visit to $w$. The starting point $(0,a)$ stays clear. When $d=0$ all exterior holes are horizontal, so all required exterior colors are simply $Q^*\times H^*$. For nonempty $B$ arrange that $a$ is its first step. Start the modified circle at $w$, finishing with $(A,a)\to w$, and append $B$. Move this junction to $(A,0)$. That vertex is free, and the sole possible repeated vertex is the allowed final return to $w$. For empty $B$ the rectangular cycle already suffices.

## A circuit spanning the space or a hyperplane

Let the rank of the circuit be $r$, so $|C|=r+1$. If it spans $G$ and $r\ge4$, omit any three members from $C$ and let the remaining independent members span $H$. Then $\dim H=r-2$ and the three omitted vectors have distinct nonzero projections modulo $H$. After the shear above, their total is $(0,d)$ with $d$ equal to the sum of the independent vectors left in $H$. In particular $d\ne0$. Inside $H$, the desired set $B$ consists of $H^*$ minus those independent elements. It has a strong ordering by the independent-deletion argument, and its total is $d$ because $\sum H^*=0$. The three-hole construction applies.

For rank two, the spanning circuit is the whole punctured plane. For rank three choose binary coordinates making it $\{1,2,4,7\}$, where addition is exclusive OR. The remaining colors $3,5,6$ form a simple triangle.

If $\langle C\rangle$ is a hyperplane and $r\ge3$, omit two members of $C$ instead. The others form an independent basis of a subspace $H$ of dimension $r-1$ and $G/H$ has dimension two. The two omitted vectors have equal nonzero projection and sum $(0,d)$, with $d$ the sum of that basis. The inner set $B$ is the punctured subspace minus this independent basis and has a strong ordering and total $d\ne0$. Apply the equal-projection two-deletion construction, which includes singleton $B$. At rank two this is just the complement of a subspace. [Subspace complements and the equal-projection construction](binary-subspace-complements.md)

## Additional independent holes

Now put $H=\langle C\rangle$, $k=\dim(G/H)$ and $B=H^*\setminus C$. The spanning case gives a strong ordering for $B$, and its total is zero. The projections of the remaining holes are independent. For $k\ge3$ apply the extension by an ordered inner set and delete these independent outside colors. For $k=2$ that construction allows zero or one outside deletion directly. If there are two, its undeleted order is a circle because $B$ sums to zero. All exterior colors except at most one occur in a single consecutive block of that circle. This follows from the final exchange with the first inner edge. Each of the three quotient classes contributes $|H|\ge4$ exterior colors, so the block contains consecutive elements of different quotient projections. If $B$ is empty the exterior circle alone already has this property. A linear map of $Q$ and a shear fixing $H$ pointwise send these two adjacent colors to the two prescribed holes. Cut both edges. [Construction and independence of its initial colors](binary-subspace-complements.md)

For $k=1$ there is at most one outside hole. The hyperplane-circuit case gives a simple cycle before that last deletion, since the full punctured group and $C$ both have total zero. Cut the edge of the specified color if required. This proves the theorem.

Run `python -B scripts/check_binary_circuits.py` to construct the 120 nullity-one representatives through ambient dimension nine and 28 further instances of the three-hole construction. The script checks each color set and all its prefix vertices directly.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the three-hole construction and the reduction to a single circuit. Its prefix-constraints agent checked the proof, fixed the closed-inner-path variant and wrote the finite verification.
