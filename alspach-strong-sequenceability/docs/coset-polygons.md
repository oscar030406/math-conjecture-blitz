# Strong orderings from multiplicative cosets

[中文版](coset-polygons.zh-CN.md)

Let $F$ be a finite field of order $Q$, let $H\le F^\times$ have index $d$, and put $m=(Q-1)/d$. A strong ordering uses each element of its input once and has nonzero sum on every nonempty proper consecutive block.

**Theorem.** Let $3\le t\le d$ and $m>1$. Choose $t$ distinct step cosets of $H$ in any order. Choose, independently, $t$ distinct vertex cosets in any order. Fix any generator $\lambda$ of $H$. Define
$$
 b=\frac{Q-2-3(d-1)-(d-1)(d-2)\sqrt Q}{d^2}.
$$
If $b>0$ and $b^{t-1}>m(\sqrt Q)^{t-2}$, there is a polygon whose successive vertices lie in the chosen vertex cosets, whose edge differences lie in the respective step cosets, and whose last vertex is $\lambda$ times its first. Following its $m$ scalar multiples gives a strong cyclic ordering of the union of the step cosets. The inequalities hold for $t\ge4$ when $Q\ge8d^5$, and for $t\ge3$ when $Q\ge16d^6$.

**Corollary for prime fields.** If $F=\mathbb F_p$, then every union of cosets of $H$ has a strong ordering whenever $p\ge8d^5$ or $d\le7$. The result for at most three cosets holds for every index. The proof of the small-index assertion uses 7,050 explicit polygon certificates. [One, two and three cosets](prime-multiplicative-cosets.md)

## Turning ratios into a cycle

This construction explains the conditions that we count in the next section. Label the step cosets $c_i H$ and the vertex cosets $w_i H$ for $0\le i<t$. All the representatives are nonzero. Set $w_t=w_0$, $u_i=w_{i+1}/w_i$, and $v_i=c_i/w_i$. Define
$$
 S_i=\{h\in H:u_i h-1\in v_iH\}.
$$
Choose $h_i\in S_i$ with $\prod_i h_i=\lambda$. Starting from $x_0=w_0$, put $x_{i+1}=x_i u_i h_i$. Each $x_i$ belongs to $w_iH$. The step $x_{i+1}-x_i=x_i(u_i h_i-1)$ belongs to $c_iH$. Since $\prod_i u_i=1$, the last vertex is $\lambda x_0$.

For $j=0,\ldots,m-1$, follow the edges of this polygon multiplied by $\lambda^j$. The end of each copy is the start of the next. For a fixed $i$, the vertices before the steps traverse $w_i H$ exactly once, and the steps traverse $c_i H$ exactly once. Distinct vertex cosets are disjoint, as are distinct step cosets. The result is a cycle with $tm$ different vertices and $tm$ different steps. Translating its start to zero preserves all edge differences and gives the required ordering.

For example, in $\mathbb F_{17}$ take $H=\langle13\rangle$ and $t=4$. The vertices $1,3,9,10,13$ are successive powers of $3$, and the last is $13$ times the first. Their four differences are $2,6,1,3$. These represent the four different step cosets. Multiplying the polygon successively by $1,13,16,4$ gives a cycle through all 16 nonzero elements. The construction also allows the vertex cosets and step cosets to be prescribed separately when the bound in the theorem holds.

## Counting the required product on the subgroup

We now give a lower bound for the number $N(\lambda)$ of ratio choices. Write $s_i=|S_i|$. For a multiplicative character $\psi$ of $H$ let $A_i(\psi)=\sum_{h\in S_i}\psi(h)$. Extend each character of $F^\times$, including the trivial character, by zero at zero. Choose a character $\chi$ of order $d$ with kernel $H$. The indicator of a coset $zH$ at $x$ is $d^{-1}\sum_{a=0}^{d-1}\chi^a(x)\overline{\chi^a(z)}$.

First take $\psi$ trivial. Change the variable to $x=u_i h$ and insert indicators of $u_iH$ and $v_iH$ for $x$ and $x-1$. Each term in the resulting average is a Jacobi sum times a constant of modulus one. The term with two trivial characters is $Q-2$. The $2(d-1)$ terms with exactly one trivial character and the $d-1$ terms with both characters nontrivial and trivial product have modulus one. Each of the $(d-1)(d-2)$ other terms has modulus $\sqrt Q$. These Jacobi identities follow from Gauss sum orthogonality over any finite field, as in the last section of the three-coset proof. In particular $s_i\ge b$. [Jacobi sums and their proof](prime-multiplicative-cosets.md#bounding-a-translated-coset-intersection)

For $\psi\ne1$, extend it to a character $\widetilde\psi$ of $F^\times$. Such an extension exists because $F^\times$ is cyclic. The same two indicators now give first character $\widetilde\psi\chi^a$ and second character $\chi^e$. The first character and the product of the two restrict to $\psi$ on $H$, so both are nontrivial. The $d$ terms with $e=0$ have modulus one, and the other $d(d-1)$ have modulus $\sqrt Q$. Thus
$$
 |A_i(\psi)|\le\frac{1+(d-1)\sqrt Q}{d}<\sqrt Q .
$$

Character orthogonality on $H$ gives
$$
 N(\lambda)=\frac{1}{m}\sum_\psi \overline{\psi(\lambda)}
                   \prod_{i=0}^{t-1} A_i(\psi).
$$
The trivial character contributes $\prod_i s_i/m$. Bound the last $t-2$ factors of every other term by $\sqrt Q$. For the first two, Cauchy–Schwarz and $\sum_\psi|A_i(\psi)|^2=m s_i$ give total error at most $(\sqrt Q)^{t-2}\sqrt{s_0s_1}$. Dividing the main term by $\sqrt{s_0s_1}$ leaves at least $b^{t-1}/m$. The strict inequality in the theorem gives $N(\lambda)>0$. The preceding construction applies.

## Numerical bounds and small indices

This section proves the numerical claims of the theorem and the prime-field corollary. If $Q\ge8d^5$ and $d\ge2$, then $Q\ge16d^4$ and $d^2\sqrt Q\le Q/4$. Also $2+3(d-1)\le Q/4$, so $b\ge Q/(2d^2)>\sqrt Q$. At $t=4$ this gives $b^3\ge Q^3/(8d^6)>mQ$, using $Q\ge8d^5$ and $m<Q/d$. Increasing $t$ increases the ratio by $b/\sqrt Q>1$. When $Q\ge16d^6$, the same argument starts at $t=3$, since $b^2\ge Q^2/(4d^4)>m\sqrt Q$.

For prime fields, the one-, two- and three-coset theorem covers $t\le3$. An empty set has the empty ordering. For a full multiplicative group of size greater than one, the successive powers of a primitive element have no zero proper block by the geometric series formula. A singleton is immediate. It remains to handle $4\le t<d\le7$ and primes $p<8d^5$. [The three-coset theorem](prime-multiplicative-cosets.md)

Write $U=\lceil\sqrt p\rceil$ and let $L$ be the floor of the formula defining $b$ with $\sqrt p$ replaced by $U$. Then $L\le b$. Discard a case by the theorem only if $m>1$, $L>0$ and $L^{t-1}>m U^{t-2}$. For each remaining pair $(d,t)$ the table counts primes with $p\equiv1\bmod d$. If $g$ is primitive, the exponent subsets of cosets $g^iH$ need be tested only up to translation modulo $d$, since multiplying all steps by $g$ preserves strong orderings. The checker partitions all $\binom dt$ subsets into those orbits.

| $d$ | $t$ | Primes left | Exponent orbits | Polygons | Direct words |
|---:|---:|---:|---:|---:|---:|
| 5 | 4 | 177 | 1 | 177 | 0 |
| 6 | 4 | 809 | 3 | 2,424 | 3 |
| 6 | 5 | 519 | 1 | 518 | 1 |
| 7 | 4 | 531 | 5 | 2,655 | 0 |
| 7 | 5 | 336 | 3 | 1,008 | 0 |
| 7 | 6 | 268 | 1 | 268 | 0 |

For each polygon the checker verifies the order of $g$, takes $\lambda=g^d$, and finds step representatives $a_i$. It reconstructs $x_0=(\sum_i a_i)/(\lambda-1)$ and follows $x_{i+1}=x_i+a_i$. It checks the prescribed edge cosets, $x_t=\lambda x_0$, and that the $t$ values $x_i^m$ for $0\le i<t$ are nonzero and distinct. The map $x\mapsto x^m$ has kernel $H$ on $F^\times$, so these tests give precisely the disjoint vertex cosets needed above. At $p=7,d=6$, the four remaining exponent patterns have $m=1$. The checker verifies their partial sums directly. The finite proof takes about one second on a CPU. [Check 24](../README.md#how-to-check-the-results) · [Lean statement on scaled vertices](../lean/GroupSequencing/ScalarPolygonStatement.lean)

## An explicit bound in terms of the number of cosets

Here we remove the index from a sufficient condition in prime fields. If $t\ge4$ and $m\ge8t^6$, every union of $t$ multiplicative cosets in $\mathbb F_p$ has a strong ordering, for every prime $p$ and every index. Together with the three-coset theorem this gives an explicit bound on the subgroup order for each number of cosets. The proof counts the vertices of the same scalar polygon. It chooses their cosets when the index is large.

Put $e=\binom t2+1$ and $B=\lceil3e/2\rceil$. For $d<B$ we have $d<3e/2\le3t^2/4$. Write $x=\sqrt p/d^2$. Since $p=md+1$ and $m\ge8t^6$, we have $x>\sqrt{512/27}>4$. The formula for $b$ gives $b>p/d^2-\sqrt p$, because $(3d-2)\sqrt p>3d-1$. Thus $b/\sqrt p>x-1$ and $b/m>(1-1/x)/d$. For $t\ge5$ we have $3^{t-2}>t^2$, starting with $27>25$ and growing by a larger factor at each step. It follows that $(1-1/x)(x-1)^{t-2}>3t^2/4>d$. For $t=4$ we have $d\le10$ and $8\cdot4^6>25d^3$, so $x>5$ and the same left side exceeds $64/5>d$. In either case $(b/m)(b/\sqrt p)^{t-2}>1$. The product criterion supplies the cycle.

Suppose $d\ge B$. Let $R$ be the greatest number of pairs $(v,w)$ with $v+w=z$, where the two cosets for $v,w$ and the nonzero target $z$ are prescribed. We prove $R<m/e$ using the auxiliary polynomial from the three-coset proof. Take exponent ranges $0\le i<A$, $0\le j<B$, $0\le k<C$ and derivative orders $0,\ldots,D-1$, with

$$
 A=33e^2,\qquad B=\lceil3e/2\rceil,\qquad C=6e,\qquad D=8e^2 .
$$

Setting $u=v/z$ turns the two coset conditions into $u^m=\alpha$ and $(1-u)^m=\beta$ for fixed nonzero $\alpha,\beta$. Vanishing of the derivatives at these points imposes at most $AD+D(D-1)/2<296e^4$ linear conditions on at least $297e^4$ coefficients. Since $e\ge7$, we have $B\le11e/7$ and $AB<52e^3\le m$. The least nonzero $k$-block has at most $AB$ terms with distinct exponents $i+mj<p$, using $d\ge B$. The Vandermonde determinant on these exponents shows that this block cannot vanish to order $m$ at 1. Thus the polynomial is nonzero. Also $D<p$, so the root multiplicities give

$$
 R\le\frac{(B+C-2)m+A-1}{D}<\frac m e .
$$

Indeed $B+C-2\le15e/2-3/2$ and $A\le m$. [Auxiliary polynomial and its derivatives](prime-multiplicative-cosets.md#bounding-a-translated-coset-intersection)

Choose representatives $a_0,\ldots,a_{t-1}$ independently and uniformly in the step cosets. Fix a generator $\lambda$ of $H$. For $0\le i<t$ define $X_i=\lambda\sum_{r<i}a_r+\sum_{r\ge i}a_r$. The differences $X_{i+1}-X_i=(\lambda-1)a_i$, with $X_t=\lambda X_0$, show that $X_i/(\lambda-1)$ are the vertices of the required polygon if all $X_i$ are nonzero and lie in distinct cosets.

A specified $X_i$ vanishes with probability at most $1/m$, by fixing all but one representative. For $i<j$ and $h\in H$, consider $X_j=hX_i$. At $h=1$ or $h=\lambda$ at least one representative has a nonzero coefficient, so each event has probability at most $1/m$. For the other $h$, all $t$ coefficients are nonzero. Leave two representatives aside. The sum from the other $t-2$ terms is zero with probability at most $1/m$. Conditional on a nonzero target there are at most $R$ pairs of values for the last two terms. Scaling coefficients only changes their cosets. For a zero target there are at most $m$ pairs. This proves the probability bound $(R+1)/m^2$ for each such $h$. Adding over all pairs and all multipliers, the probability of failure is at most
$$
 \frac{t+\binom t2(R+3)}m
 < 1-\frac1e+\frac{t+3\binom t2}{m}<1 .
$$
The last inequality follows from $e\le t^2$, $t+3\binom t2\le2t^2$ and $m\ge8t^6$. Some polygon therefore has all the required vertices, and its scalar multiples give the asserted strong cycle.

**AI use.** I set the task. GPT-6.2 Astra derived the product criterion and implemented the first finite check. Its height-and-torsion agent checked the character estimates. Its independent-blocks agent sharpened the subgroup bound to eight times the sixth power of the coset count and wrote the deterministic polygon checker.
