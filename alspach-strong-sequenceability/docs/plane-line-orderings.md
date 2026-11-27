[中文版](plane-line-orderings.zh-CN.md)

# Strong orderings of unions of lines in a finite plane

**Theorem.** Let $q$ be any prime power. Choose any $t$ lines through the origin in $\mathbb F_q^2$, and let $A$ be the union of their nonzero vectors. The elements of $A$ admit a strong ordering: the nonempty prefix sums are distinct, and only the last one may equal zero.

For $q>2$ each punctured line sums to zero, so a strong ordering traces a simple cycle. Nguyen, Tran and Vu prove that all sufficiently large subsets of a finite abelian group admit an ordering with distinct nonempty prefix sums. On a zero-sum set the final sum is zero, so result 1.5 of their paper already gives a strong cycle when the set is sufficiently large. Here a polygon constructed from the chosen directions gives an ordering for every field size and every $t$. [Nguyen, Tran and Vu, §1](https://arxiv.org/html/2610.40712v1)

## 1. A polygon from the chosen directions

Write $n=q-1$ and choose a generator $g$ of $\mathbb F_q^\times$. A direction is a one-dimensional subspace. A vertex line is a line through the origin on which a vertex is required to lie. Order the $t$ edge directions cyclically and prescribe $t$ distinct vertex lines. Each edge direction must differ from its two incident vertex lines. Starting at any nonzero vertex, project onto each successive vertex line parallel to the prescribed edge. Every vertex and every edge is nonzero. On returning to the first vertex line the construction multiplies the initial vertex by a scalar $M$.

If $M$ is primitive, meaning that its order is $n$, take the $n$ successive copies of this polygon scaled by $1,M,\ldots,M^{n-1}$. Each vertex line supplies every nonzero point once, and each edge direction supplies every nonzero step once. Translate the initial vertex to zero to obtain the prefix sums. Section 2 varies a cut in the cyclic order and the vertex line at that cut. Sections 3 and 4 give conditions for a primitive multiplier. Section 5 checks the remaining choices using only the gaps between directions.

The empty set is immediate. For $q=2$ the three nonzero points form a triangle of steps, and either ordering works for any two of them. Suppose $q>2$. For a single line use a geometric progression with ratio $g$. For two lines use them as axes and start with $(1,1)\to(g,1)\to(g,g)$. For the full plane identify its additive group with $\mathbb F_{q^2}$: the successive powers of a primitive element have differences running through all nonzero elements.

For $3\le t\le\varphi(n)+2$, write $L_i$ for the prescribed edge directions and $P_i$ for their starting vertex lines, with indices modulo $t$. Fix $P_1=L_{t-1}$ and $P_{t-1}=L_0$. Choose distinct $P_2,\ldots,P_{t-2}$ greedily, avoiding $L_{i-1},L_i$ at position $i$. At most $t\le q$ of the $q+1$ directions are forbidden at any such choice. For nonzero representatives $w_i\in P_i$ and $d_i\in L_i$, the scalar on step $i$ is $\det(w_i,d_i)/\det(w_{i+1},d_i)$. As $P_0$ varies outside $L_0,L_{t-1}$, the product varies through every unit exactly once: its variable part is $\det(w_0,d_0)/\det(w_0,d_{t-1})$. Only $t-3$ further vertex exclusions remain. Some primitive value therefore survives.

## 2. Cutting the circular order

Use an invertible linear change to make one missing direction vertical and one present direction horizontal. Give the latter slope $0$ and write $E$ for the other $m=t-1$ nonzero slopes. Arrange $E$ cyclically and put $B=\{y/x:x\text{ follows }y\}$. Start the edge of slope $d$ on the line of slope $kd$. Take $k\notin B\cup\{0,1\}$. In a gap $y\to x$ insert the horizontal edge, starting on the vertical line. Its projection factor is $1/(kx)$ and the final factor at $y$ is $(k-1)y$. For each internal pair $d\to d'$ the factor is $(k-1)/(kd'/d-1)$. Including the omitted gap in the denominator gives


$$
M=C(k)(k-b),\qquad b=y/x,\qquad C(k)=
 \frac{(k-1)^m}{k\prod_{d\to d'\ \mathrm{cyclic}}(kd'/d-1)}. \tag{1}
$$

If the horizontal edge instead starts on a finite slope $v$, the first factor is $v/(kx)$ and the last is $(k-1)y/(v-y)$. Thus the multiplier acquires the factor $v/(v-y)$. For a chosen primitive multiplier $\lambda$ the required reciprocal slope $h=1/v$ is


$$
h=\frac1y-\frac{C(k)(k-b)}{y\lambda}. \tag{2}
$$

Here $h=0$ denotes the vertical line, and $h\ne1/y$ because $k\ne b$. Precisely the values in $F=\{1/(kd):d\in E\}$ duplicate an existing vertex direction. For example, over $\mathbb F_7$ take slopes $0,1,2,4$, cut between $4$ and $1$, and put $k=2$. The vertical starting line gives $M=1$. For $\lambda=3$, equation (2) gives $h=v=6$. The four steps have vertices $(1,6),(3,6),(1,4),(5,5),(3,4)$. The last is three times the first, and $3$ has order six. The six scaled copies give a 24-step cycle.

If only one line is missing, use the order $0,1,g,\ldots,g^{n-1}$. The product of the projection factors is $1-1/(kg)$. As $k$ avoids $0,1,g^{-1}$ the image omits only $0,1,1-1/g$. For $q\ge4$ there are at least two primitive elements. For $q=3$ use Section 1.

If two lines are missing, take them as axes. On $(\mathbb F_q^\times)^2$ use the permutation $(x,y)\mapsto(gx,h_xy)$, where $h_x=g$ except for one choice of $x$ at which $h_x=g^2$. For $q\ge4$ the first difference $(g-1)x$ determines $x$, and for that $x$ the differences $(h_x-1)y$ traverse every nonzero value. After $n$ steps the second coordinate has been multiplied by $\prod h_x=g$, giving a single cycle of length $n^2$. For $q=3$ two lines remain.

## 3. Choosing a primitive multiplier by averaging

Both choices in Section 2 use the same second moment. Extend every multiplicative character by zero at zero. For a nonprincipal character $\chi$ and any $X\subseteq\mathbb F_q$ of size $a$,


$$
\sum_{z\in\mathbb F_q}\left|\sum_{x\in X}\chi(x-z)\right|^2=a(q-a). \tag{3}
$$

In the expansion the diagonal terms contribute $q-1$ each. For $x\ne x'$ the ratio $(x-z)/(x'-z)$ traverses all field elements except $1$ as $z$ ranges outside $x'$, giving $-1$ off the diagonal.

Write $P$ for the primitive elements, $w=\omega(n)$ for the number of distinct prime factors, and $W=2^w$. By orthogonality on the cyclic group, the indicator of $P$ is $\theta\sum_{e\mid n}\mu(e)\sum_{\mathrm{ord}(\chi)=e}\chi/\varphi(e)$, where $\theta=\varphi(n)/n$. The principal coefficient is $\theta$ and the other coefficients have absolute values summing to $\theta\sigma$ with $\sigma=W-1$.

**Moving the cut.** Set $e=|B|$ and $L=q-e-2$. Sum the indicator of (1) over $b\in B$ and the $L$ admissible $k$. The principal contribution is $\theta eL$. By (3) and Cauchy–Schwarz on these $k$, each nonprincipal sum has absolute value at most $\sqrt{Le(q-e)}$, regardless of $C(k)$. Thus a primitive multiplier exists if


$$
L>0,\qquad eL>\sigma^2(L+2). \tag{4}
$$

For any $j\le\lfloor m/2\rfloor$, build a chain with $j$ different adjacent ratios. After $i$ ratios there are $m-i-1$ unused successors and at most $i$ repeat a ratio. Append the unused slopes in increasing order of their exponents relative to $g$, then close the cycle. Their internal positive exponent gaps sum to at most $n$ and have at most $\lfloor\sqrt{2n}\rfloor$ different sizes. The two joins add at most two ratios. This gives $j\le e\le\min(m,j+\lfloor\sqrt{2n}\rfloor+2)$. Lower bounds on $e$ and $L$ suffice in (4) because $(L+2)/L$ decreases.

**Moving the vertex line.** Put $s=q-m$ and $H=\mathbb F_q\setminus F$. For $s\ge3$ any cyclic order admits a $k$, since $|B|\le m\le q-3$. In (2) the $m$ centers $z=1/y$ are distinct. A cut succeeds if the corresponding nonzero multiple of $H-z$ contains a primitive element, since $P^{-1}=P$. Sum the primitive indicator over those sets. The principal term is at least $\theta m(s-1)$. By (3) and Cauchy–Schwarz on the $m$ centers, each nonprincipal sum contributes at most $\sqrt{ms(q-s)}=m\sqrt s$ in absolute value. It suffices that


$$
(s-1)^2>\sigma^2s. \tag{5}
$$

For the finite check an elementary sieve reduces $\sigma$. Let $R$ be an initial segment of the increasing prime divisors of $n$, $T$ its nonempty complement, $\ell=|T|$ and $\delta=1-\sum_{p\in T}1/p$. Write $I_R$ for the indicator that the exponent of a unit is divisible by none of $R$. The primitive indicator dominates $\sum_{p\in T}I_{R\cup\{p\}}-(\ell-1)I_R$, as one sees by counting failed primes. For $\delta>0$ the principal coefficient of this lower bound is $\theta_R\delta$, where $\theta_R=\prod_{p\in R}(1-1/p)$. Nonprincipal characters of orders supported on $R$ have total absolute coefficient $(2^{|R|}-1)\theta_R\delta$. Those involving each additional $p$ contribute $2^{|R|}\theta_R(1-1/p)$ by the same character expansion. Dividing by $\theta_R\delta$ shows that (4) and (5) also hold with $\sigma$ replaced by $2^{|R|}(2+(\ell-1)/\delta)-1$. The check takes the smallest available bound.

For $q\ge65536$, Section 1 and (4) already suffice. Suppose $t>\varphi(n)+2$ and take $j=\lceil5(W-1)^2/4\rceil$. If $w\le6$, the six smallest primes give $\varphi(n)/n\ge5760/30030>3/16$ and $2j\le9924$, so $m\ge2j$. If $w\ge7$, the seven smallest primes have product $510510$ and their decrements have product $92160$. Each further prime and its decrement exceed $4$. It follows that $n>30W^2$ and $\varphi(n)>5W^2$, again giving $m\ge2j$. In either case $j+\sqrt{2n}+2\le q-12$: use $j\le4962$ in the first case and $j\le n/24+1$ in the second. Thus $L\ge10$ and $e\ge5(W-1)^2/4$, as required in (4).

## 4. Bounds inside one finite field

Two field-specific bounds reduce the finite check to integer partitions. First compute $I=\max_{a,b\ne0}|P\cap(b+aP)|$. If all the cuts in (2) fail, $F$ contains $m$ sets $z+c_zP$ with distinct centers $z$ and nonzero $c_z$. After an affine change of variable, any two of them overlap in at most $I$ points. Cauchy–Schwarz applied to their multiplicities on the $m$ points of $F$ gives $(m\varphi(n))^2\le m[m\varphi(n)+m(m-1)I]$. A cycle therefore exists if


$$
\varphi(n)^2>\varphi(n)+(m-1)I. \tag{6}
$$

For the second bound fix $k=g$ and put $D_a=\{b\ne0:a(k-b)\in P\}$ for each unit $a$. Each $D_a$ has at least $\varphi(n)-1$ elements. There are at most $\operatorname{rad}(n)=\prod_{p\mid n}p$ different sets because shifting the exponent of $a$ by this product preserves primitivity. Bound below by $\gamma$ the real parts of the sums $\sum_{b\in D_a}\chi(b)$ over all $a$ and all nonprincipal $\chi$. For the directed edges $y\to x$ with $y/x\in D_a$ on $E$, the average outdegree is at least $[m(\varphi(n)-1)+(n-m)\gamma]/n$. Indeed the principal term of the edge count is $|D_a|m^2/n$. By Parseval the other squared character coefficients of the indicator of $E$ sum to $nm-m^2$. Pairing conjugate characters gives the asserted bound.

Let $d$ be the floor of this outdegree bound and $u=m-d$, with $0<u<m$. The bipartite relation that avoids $D_a$ has mean row degree at most $u$. For positive row degrees $r_i$, Brégman's permanent bound gives at most $\exp(\sum_i f(r_i))$ allowed permutations, where $f(j)=\log(j!)/j$. A zero row gives count zero. In the entropy proof expose a uniform allowed permutation in an independent random row order. The entropy of each row choice is at most the expected logarithm of its number of still available columns. For any fixed allowed permutation, the owners of the $r_i$ columns have uniform relative order, so the number left at row $i$ is uniform on $1,\ldots,r_i$. Summing these bounds gives Brégman's inequality. [Radhakrishnan's proof](https://doi.org/10.1006/JCTA.1996.2727)

The function $f$ is increasing and discretely concave. Indeed $2f(j+1)\ge f(j)+f(j+2)$ rearranges to $(j+1)^{j(j+3)}\ge(j!)^2(j+2)^{j(j+1)}$. This follows from $j!\le((j+1)/2)^j$ and $(1+1/(j+1))^{j+1}<4$. By linear interpolation, the mean-degree bound gives at most $(u!)^{m/u}$ allowed permutations. Among the $(m-1)!$ directed cyclic orders, the probability of missing some $D_a$ is therefore at most $\operatorname{rad}(n)m(u!)^{m/u}/m!$. Since $(u!)^{1/u}\le(u+1)/2$, this probability is below $1/5$ whenever


$$
5\operatorname{rad}(n)m(u+1)^{m-u}u!<2^{m-u}m!. \tag{7}
$$

Meanwhile the probability of avoiding the ratio $k$ is greater than $1/5$ for $m\ge6$. The forbidden arrows on $E$ are disjoint paths because they belong to the cycle of multiplication by $k^{-1}$ on all $n>m$ units. Extend these paths to one $m$-cycle. A uniform directed cyclic order avoids all arrows of that cycle with probability at least $1-m/(m-1)+m/[2(m-2)]-m/[6(m-3)]>1/5$. This is inclusion-exclusion through triples: contracting any specified $j\le3$ arrows leaves $(m-j-1)!$ cycles. The inequality follows by clearing denominators and substituting $m=6+x$. Thus (7) yields a cyclic order that avoids $k$ and hits every $D_a$. Use its hit for $a=C(k)$ in (1).

## 5. Checking all remaining gap patterns

For each remaining $(q,t)$ put $E$ in increasing order of exponents around the multiplicative circle. Its $m$ positive cyclic gaps sum to $n$. Let $c_j$ count gaps of length $j$. Subtracting one from each gap gives a partition of $n-m$ into at most $m$ positive parts after zeros are discarded. Conversely, padding any such partition with zeros restores all possible gap counts. After cutting a gap of length $b$ and inserting the horizontal edge there, the ratio of last to first nonzero slopes is $g^{-b}$. The product of the projection factors in Section 2 becomes


$$
M=\frac{g^{-b}(k-1)^m}{k\prod_j(kg^j-1)^{c_j-\mathbf1_{\{j=b\}}}}. \tag{8}
$$

The right side depends only on the counts and the length of the chosen gap. For each partition the script tries $k\ne0,1$ and $b$ with $c_b>0$. It checks all factors actually used in the denominator and requires the exponent of $M$ to be coprime to $n$. If a factor vanishes only at the single omitted occurrence, the broken polygon still has all its projections. Formula (8) then applies directly.

For $q<65536$ the script enumerates prime powers by a prime sieve. It tests (4) and (5) on the range left by Sections 1 and 2. A fixed chain length from the smallest eligible $t$ can sometimes certify every larger $t$ in the same field. Exactly 742 pairs $(q,t)$ in 22 fields reach Section 4. In each nonprime field, a full multiplicative orbit of length $q-1$ checks the polynomial representation. Pair differences give $I$ in (6), excluding zero center difference. To compute $\gamma$, use $0\le i\le n/2$ and bound $\cos(2\pi i/n)$ below by the cosine Taylor sum through degree 14 at $6.283i/n$, less $1/10000$. The bound follows from $3.1415<\pi<3.1416$ and the Lipschitz bound for cosine. Round each rational lower bound down to a multiple of $1/10000$ before summing. All tests in (4)–(8) use exact arithmetic.

The 160,106 partitions in the output all reach (8). Each certifies every placement of gaps with the same counts. [Check 21 and its output](verification-structures.md)

**AI use.** I set the task. The independent-blocks agent of GPT-6.2 Astra developed the polygon construction and wrote the checker. The coordinating GPT-6.2 Astra session checked the proof, constants and criteria. Its height-and-torsion agent independently implemented the field arithmetic, verified all 160106 gap profiles by direct coordinate projection, and checked the intersection and Fourier bounds in all 22 fields.
