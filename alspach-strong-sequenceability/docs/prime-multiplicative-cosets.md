# Strong orderings of multiplicative cosets in a prime field

[中文版](prime-multiplicative-cosets.zh-CN.md)

**Theorem.** Let $p$ be prime and let $H$ be a subgroup of $\mathbb F_p^\times$. The union of one, two or three distinct cosets of $H$, viewed as an additive subset of $\mathbb F_p$, has a strong ordering. Here an ordering is strong if every nonempty proper consecutive block has nonzero sum. When $m=|H|>1$, the whole union has sum zero, so the resulting ordering can be read cyclically.

The one- and two-coset constructions also work over arbitrary finite fields. For three cosets the proof constructs an ordering from three representatives for all $m\ge4$. It uses a finite integer calculation for $4\le m<288$ and estimates intersections of translated cosets for $m\ge288$. When $m=1,2,3$, the set has at most nine elements, so the small-set theorem applies. The three-coset assertion here concerns prime fields. [Alspach and Liversidge, nine-element corollary (5.2)](https://doi.org/10.26493/2590-9770.1291.c54)

## One or two automorphism orbits

Orbit order proves the one-coset case and also supplies the construction for some two-coset unions. Let $U$ be any automorphism of a finite abelian group, and let a nonzero element $a$ have orbit length $h$. Applying $U-I$ to a block of $s$ successive orbit elements beginning with $U^i a$ gives $U^{i+s}a-U^i a$. This is nonzero for $1\le s<h$, so the orbit order is strong.

Suppose now that an automorphism $T$ has order $m>1$, and every power $T^j$ with $0<j<m$ fixes only zero. Each nonzero orbit has $m$ elements and its total sum is zero, since that sum is fixed by $T$. We prove that the union of any two distinct nonzero orbits has a strong ordering. Multiplication by a generator of a nontrivial multiplicative subgroup in any finite field satisfies these hypotheses.

If the second orbit is the negative of the first, $m$ must be odd. Indeed, for even $m$ the involution $J=T^{m/2}$ satisfies $(J-I)(J+I)=0$. Injectivity of $J-I$ forces $J=-I$, which keeps the first orbit invariant under negation. For odd $m$, the even powers of $-T$ traverse the first orbit and the odd powers traverse its negative. Apply the single-orbit construction to $-T$.

In the other case fix $a$ in the first orbit and choose $b$ in the second. Order the steps in rows $(T^ja,T^jb)$ for $0\le j<m$. Applying $T-I$ to the vertices just before the two steps and adding $a+b$ gives $T^j(a+b)$ and $T^j(Ta+b)$. Both initial values are nonzero. Their orbits intersect only if
$$
 (T^k-I)b=(T-T^k)a\qquad\text{for some }0\le k<m.
$$
At $k=0$ the equation is impossible. At each $k>0$ it rules out at most one $b$. The second orbit has $m$ elements, so one choice works. The affine map on vertices is injective. This proves the two-orbit assertion. When $H$ is trivial, one or two cosets contain at most two nonzero elements and every order is strong.

## Three vertices determine the ordering

We now handle three cosets by reducing collisions to three field values. Let $H=\langle\lambda\rangle$ have order $m>1$, and denote the three input cosets by $\mathcal A,\mathcal B,\mathcal C$. For representatives $a,b,c$ in these cosets, list the rows
$$
 (\lambda^j a,\lambda^j b,\lambda^j c),\qquad 0\le j<m.
$$
Each element occurs once. Define
$$
 X=a+b+c,\qquad Y=\lambda a+b+c,\qquad Z=\lambda a+\lambda b+c.
$$
The total sum is zero because $\sum_{j=0}^{m-1}\lambda^j=0$. If a prefix vertex is $s$, the invertible affine map $s\mapsto(\lambda-1)s+X$ sends the three vertices in row $j$, taken just before its three steps, to $\lambda^jX,\lambda^jY,\lambda^jZ$. Hence the row word is strong exactly when $X^m,Y^m,Z^m$ are nonzero and pairwise distinct. To find the rows, test generators and representatives, fixing $a$ from the start by simultaneous multiplication by $H$.

For example, take $p=61$, $m=12$, $\lambda=32$, and the cosets represented by $1,2,4$. These representatives already give $X,Y,Z=7,38,39$. Their twelfth powers are $34,20,9$. Thus the 36 steps given by the rows have 36 different vertices before the final return.

## An integer test for all small subgroup orders

This test detects a generator and representatives even when some choices have a zero seed. Write
$$
 A=a^m,\quad B=b^m,\quad C=c^m,\quad \kappa=(-1)^m,\quad t=(\lambda-1)^m.
$$
The quantities $A,B,C$ are fixed on the entire grid of representatives. Use the signed Vandermonde
$$
 \Delta(u,v,w)=(v-u)(w-u)(w-v)
               =uv^2+vw^2+wu^2-u^2v-v^2w-w^2u .
$$
Write $K(\lambda)$ for the coefficient of $a^m b^m c^m$ in $\Delta(X^m,Y^m,Z^m)$. Each of $a,b,c$ divides that polynomial by the identities $Y-X=(\lambda-1)a$, $Z-Y=(\lambda-1)b$ and $\lambda X-Z=(\lambda-1)c$, with $(\lambda X)^m=X^m$. The sum of a power of the representatives in one coset vanishes unless $m$ divides the exponent. Since all three exponents are positive and the total degree is $3m$, summing over the grid gives the exact field identity
$$
 \sum_{a,b,c}\Delta(X^m,Y^m,Z^m)=m^3ABC\,K(\lambda).                    \tag{1}
$$
Here and below the sum ranges over $\mathcal A\times\mathcal B\times\mathcal C$.

Put
$$
 \Omega(T)=\sum_{j=0}^m {m\choose j}{2m\choose m-j}T^j .
$$
The coefficient in $X^{2m}Y^m$ is ${2m\choose m}\Omega(\lambda)$. First treat $b+c$ as one variable, then extract $b^mc^m$ from $(b+c)^{2m}$. In $X^mY^{2m}$ the same calculation gives ${2m\choose m}\Omega(\lambda^{-1})$, using $\lambda^m=1$. The substitution $(a,b,c)\mapsto(b,c,\lambda a)$ cycles $(X^m,Y^m,Z^m)$ and preserves the desired coefficient. Expanding our signed $\Delta$ therefore gives
$$
 K(\lambda)=3{2m\choose m}\,[\Omega(\lambda^{-1})-\Omega(\lambda)].       \tag{2}
$$
We have $p>3m$, since at least three cosets exist and $p-1\ge3m$, so the displayed constant is nonzero modulo $p$.

Let $M$ be the number of grid triples satisfying $a+b+c=0$. Each of the events $X=0,Y=0,Z=0$ has $M$ triples by scaling input coordinates by $\lambda$. The events are disjoint by the three nonzero differences above. For each such triple the powered seeds and its contribution to (1) are as follows.

| Zero seed | $(X^m,Y^m,Z^m)/t$ | $\Delta/t^3$ |
|---|---|---|
| $X$ | $(0,A,\kappa C)$ | $\kappa AC(\kappa C-A)$ |
| $Y$ | $(\kappa A,0,B)$ | $-\kappa AB(B-\kappa A)$ |
| $Z$ | $(C,\kappa B,0)$ | $\kappa BC(\kappa B-C)$ |

Thus all triples with a zero seed contribute $Mt^3E_\kappa$, where
$$
 E_\kappa=AC^2+A^2B+B^2C-\kappa(A^2C+AB^2+BC^2).                      \tag{3}
$$
If no generator admits a good triple, every nonzero contribution to (1) must come from this table. It follows that
$$
 \frac{K(\lambda)}{(\lambda-1)^{3m}}=\frac{M E_\kappa}{m^3ABC}
                   \quad\text{for every generator }\lambda.               \tag{4}
$$
The right side is independent of $\lambda$.

For even $m$, replacing $\lambda$ by its inverse changes the sign of (2) and preserves the denominator in (4). Since $p$ is odd, any generator with nonzero $K(\lambda)$ gives a contradiction. For odd $m$, equation (4) requires the functions $\Omega(T)-\Omega(T^{-1})$ and $(T-1)^{3m}$ to be proportional on all primitive $m$-th roots. The integer polynomial $\Phi_m(T)$ reduces modulo $p$ to the product of the distinct linear factors for those roots. Proportionality is thus equivalent to proportionality of the coefficient vectors of the two remainders modulo $\Phi_m$. The second remainder is nonzero modulo $p$, because $T\ne1$ at each primitive root.

## The finite certificate

The following exact integer calculation tests (4) for all orders below 288 and simultaneously for all primes $p>3m$. Define two vectors $k,t'$ as the remainders modulo $\Phi_m(T)$ of the following polynomials of degree less than $m$:
$$
 \sum_{j=1}^{m-1}{m\choose j}
       \left[{2m\choose m-j}-{2m\choose j}\right]T^j,\qquad
 \sum_{j=0}^{m-1} T^j\!
       \sum_{\substack{0\le u\le3m\\u\equiv j\bmod m}}
            (-1)^{3m-u}{3m\choose u}.                                    \tag{5}
$$
The first polynomial represents $\Omega(T)-\Omega(T^{-1})$ on $m$-th roots. Take the gcd of the entries of $k$ when $m$ is even. When $m$ is odd take the gcd of $k_it'_j-k_jt'_i$ for $i<j$. If (4) holds then $p$ divides the corresponding gcd. Remove all factors at most $3m$. Keep a zero gcd as zero. Monic division over the integers computes every remainder. The recurrence $T^m-1=\prod_{d\mid m}\Phi_d(T)$ supplies the divisors.

For instance, at $m=5$ the two coefficient vectors in ascending degree are $(1000,2000,1750,250)$ and $(-3625,-7250,2250,-9500)$. Their minors have gcd $8\,593\,750=2\cdot5^8\cdot11$, so no prime $p>15$ survives. For $2\le m\le287$, all remaining gcds are 1 except for the following four.

| $m$ | Remaining gcd | Resolution |
|---:|---:|---|
| 2 | 0 | Six-element theorem |
| 3 | 0 | Nine-element theorem |
| 6 | 19 | All of $\mathbb F_{19}^\times$ |
| 12 | 61 | Two explicit representatives below |

The three-coset union for $m=6,p=19$ is the full multiplicative group. Its successive powers of a primitive element $g$ give a strong ordering by the geometric sum formula. Group the powers in consecutive triples to obtain the row form with $\lambda=g^3$. For $m=12,p=61$, 2 is primitive because $2^{30}=-1$, $2^{20}=47$ and $2^{12}=9$ in $\mathbb F_{61}$. Thus $\lambda=2^5=32$ generates $H$. The three input cosets correspond to three distinct exponents of 2 modulo 5. Scaling all three inputs translates the three exponents. Their complements are pairs separated by either one or two around the 5-cycle, so there are exactly two classes. The following certificates cover both.

| Exponents mod 5 | $(a,b,c)$ | $(X,Y,Z)$ | $(X^{12},Y^{12},Z^{12})$ |
|---|---|---|---|
| $\{0,1,2\}$ | $(1,2,4)$ | $(7,38,39)$ | $(34,20,9)$ |
| $\{0,1,3\}$ | $(1,2,8)$ | $(11,42,43)$ | $(1,9,58)$ |

To reproduce (5) and the gcd table, run this standard-library calculation from the conjecture directory.

~~~sh
python -B scripts/check_multiplicative_cosets.py
~~~

## Counting good representatives for large subgroups

We now assume $m\ge288$. Let $R$ be the largest number of solutions to $v+w=s$ with $s\ne0$, where $v,w$ belong to any two prescribed cosets of $H$. The two cosets in this definition may be equal. We first prove that $R<m/3$ guarantees good representatives.

Choose $a,b,c$ independently and uniformly. Compare the cyclic list $X,Y,Z,\lambda X$. In any consecutive pair the two terms have the form $x+v+w,\lambda x+v+w$. Here $x$ lies in one input coset and $v,w$ in the other two. Multiplying some representatives by $\lambda$ preserves their cosets and independence. Condition on $x$. The first term vanishes for at most $R$ ordered choices of $(v,w)$. Its second term is $h$ times the first for $h\in H$ precisely when
$$
  v+w=\frac{\lambda-h}{h-1}x,\qquad h\ne1 .
$$
The case $h=1$ is impossible. Each of the $m-2$ choices $h\ne1,\lambda$ gives at most $R$ choices of $(v,w)$. The choice $h=\lambda$ requires $v+w=0$ and yields $m$ choices only when those two input cosets are negatives of one another. Among three distinct input cosets at most one pair can be negatives. Indeed negation is an involution of the set of cosets. Taking the union bound over the three consecutive pairs gives
$$
 \Pr(\text{some zero or repeated powered seed})
 \ \le\ \frac{3(m-1)R+m}{m^2}<1 .
$$
These cyclic comparisons include every pair of the three powered seeds because $(\lambda X)^m=X^m$.

## Bounding a translated coset intersection

To finish the representative count, we prove the required bound on $R$ at every index above three. Write $d=(p-1)/m$ for the index of $H$. At $d=3$ the desired set is again the full multiplicative group. For $4\le d\le7$ we use an elementary character estimate. Scaling by $s^{-1}$ lets us count $u$ and $1-u$ in prescribed multiplicative cosets. Choose a multiplicative character of order $d$. Each coset indicator is the average of the $d$ character powers with the matching phases. Extend each character, including the trivial one, by zero at 0. The count is then an average of $d^2$ Jacobi sums. The trivial pair contributes $p-2$. The $2(d-1)$ pairs with exactly one trivial character and the $d-1$ nontrivial pairs with trivial product contribute terms of modulus one. For the latter case use $x\mapsto x/(1-x)$.

Every remaining Jacobi sum has modulus $\sqrt p$. Indeed each nontrivial Gauss sum has squared modulus $p$, by changing variables $x=uy$ in its squared modulus and summing the additive character over $y\ne0$. For nontrivial $\chi,\psi,\chi\psi$, grouping terms of the product of their Gauss sums by $x+y$ gives $G(\chi)G(\psi)=J(\chi,\psi)G(\chi\psi)$. Consequently
$$
 R\le\frac{p-2+3(d-1)+(d-1)(d-2)\sqrt p}{d^2}.
$$
For $d=4,5$ this is less than $m/4+1+\sqrt{5m+1}/2$. Since $\sqrt{5m+1}\le m/7$ at $m\ge288$, this is less than $m/3$. For $d=6,7$ the displayed bound is less than $m/6+1+2\sqrt{7m+1}/3$. In this range $\sqrt{7m+1}\le m/6$, which again suffices.

For $d\ge8$ fix nonzero $\alpha,\beta$ and bound the common solutions of $u^m=\alpha$, $(1-u)^m=\beta$. Scaling converts each intersection counted by $R$ into a system of this form. Use an auxiliary polynomial over $\mathbb F_p$
$$
 P(U)=\sum_{\substack{0\le i<36\\0\le j<8\\0\le k<13}}
       c_{ijk}\,U^{i+mj}(1-U)^{mk}.
$$
For $r=0,\ldots,57$, multiply the $r$-th ordinary derivative by $[U(1-U)]^r$. For each monomial this gives the same monomial times a polynomial of degree at most $r$, by the product rule. At a common solution the original monomial equals $u^i\alpha^j\beta^k$. The resulting polynomial in $u$ has degree at most $35+r$. Require all its coefficients to vanish, separately for each $r$. The number of equations is smaller than the number of unknown coefficients, since
$$
 \sum_{r=0}^{57}(36+r)=3741 < 36\cdot8\cdot13=3744.
$$
Choose a nonzero solution of this homogeneous system.

We check that these coefficients give a nonzero polynomial. Take the smallest $k$ for which its coefficient block is nonzero and form $Q(U)=\sum_{i,j} c_{ijk} U^{i+mj}$. Its nonzero terms have distinct exponents less than $p$, because $35+7m<p$ and $m\ge288$. If $P$ vanished identically, then $(1-U)^m$ would divide $Q$. Write $s$ for the number of nonzero terms of $Q$. We have $s\le288\le m$. The first $s$ derivatives of orders $0,\ldots,s-1$ at 1 give a square system whose entries are the falling factorials of those exponents. Its determinant is the Vandermonde in the distinct exponents modulo $p$, because the falling factorials are monic of consecutive degrees. It is nonzero, contradicting the chosen nonzero coefficients of $Q$.

Each common solution differs from 0 and 1. The first 58 derivative conditions therefore force it to be a root of multiplicity at least 58, since $p>58$. The degree of $P$ is at most $35+19m$. Thus
$$
 R\le(35+19m)/58<m/3\qquad(m\ge288).
$$
The representative count now gives a strong row ordering at every remaining index and subgroup order.

**AI use.** I set the task. GPT-6.2 Astra and its agents derived the orbit constructions, the coefficient test and the intersection estimate. They wrote the integer calculation and checked the grid identities and example orderings.
