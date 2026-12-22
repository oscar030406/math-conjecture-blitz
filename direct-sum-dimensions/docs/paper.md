---
title: The largest DS and graph dimensions of direct sums
author: Zexin Lin
date: 22 December 2026
abstract: |
  A direct sum of two concept classes predicts a pair of labels, one for each task, from a pair of inputs. Hanneke, Moran and Waknine asked how its graph, Natarajan, Littlestone and Daniely–Shalev-Shwartz (DS) dimensions depend on those of the two classes. Exact answers are known for the Natarajan and Littlestone dimensions, while the DS and graph dimensions were known only up to constant factors. We construct classes whose direct sum has DS dimension within a square-root term of twice the smaller plus the larger factor dimension, which matches an upper bound of Wang to leading order. For two classes of equal large dimension the direct sum can thus almost triple the DS dimension, while earlier constructions reached two and a half times. We also show that the largest graph dimension of a direct sum equals Dudley's maximal VC dimension of pairwise intersections of two set families. For equal dimensions this maximum grows linearly with a constant between 4.770 and 8.3826, where earlier results gave 3.5 and 9.089.
---

## 1. Introduction

In a direct sum of two learning tasks, one example $(x,x')$ carries two labels. A hypothesis is a pair $f\otimes g$ of hypotheses for the two tasks, acting by $(f\otimes g)(x,x')=(f(x),g(x'))$. For concept classes $\mathcal F$ and $\mathcal G$, we write $\mathcal F\otimes\mathcal G$ for the class of all such pairs. Hanneke, Moran and Waknine [9, Open Question 6] asked how $\dim(\mathcal F\otimes\mathcal G)$ scales in terms of $\dim(\mathcal F)$ and $\dim(\mathcal G)$ when $\dim$ is the graph, Natarajan, Littlestone or Daniely–Shalev-Shwartz (DS) dimension. The same question is Open Question 7 of [10]. These dimensions govern multiclass learning, with the DS dimension characterizing learnability [1] and the graph dimension controlling uniform convergence and empirical risk minimization [3]. In learning terms, the question asks whether learning two tasks jointly can cost more than learning each task alone.

For two of the four dimensions the answer is exact. Write $a$ and $b$ for the dimensions of the two factors. The Natarajan dimension of the direct sum lies between $a+b-2$ and $a+b$ [9]. Shmalo [18] and Wang [21] gave exact formulas in terms of the dimensions of the subclasses that fix the label at one point. For the Littlestone dimension, Dewasurendra [5] refuted the additivity stated in [9], and Wang [21] proved an exact formula of the same kind, whose value is the sum of the two dimensions or one less.

The other two dimensions were known less precisely. For the DS dimension, Shmalo [19] refuted the lower bound $a+b-1$ stated in [9, Prop. 3(2)] and proved the sharp lower bound $\max(a,b,a+b-2)$, which also appears in [14, 21]. At the upper end, Shmalo [19] and Omar [14] proved bounds of about $2(a+b)$, which Wang [21, Thm. 6.2] improved to $\min(2a+b-1,a+2b-1)$, together with constructions reaching $a+b+\lfloor\min(a,b)/2\rfloor$. For two classes of DS dimension $d$, the largest possible value was thus known to lie between about $2.5d$ and $3d-1$. For the graph dimension, Omar [14] and Wang [21] proved an upper bound of a constant times $a+b$, which settles the order and leaves the constant open.

We show that the DS dimension of a direct sum can nearly reach Wang's upper bound. Let $M(a,b)$ be the largest DS dimension of $\mathcal F\otimes\mathcal G$ over classes with $\mathrm{DS}(\mathcal F)\le a$ and $\mathrm{DS}(\mathcal G)\le b$.

**Theorem 1.1.** For all integers $1\le a\le b$,
$$2a+b-6\sqrt a\le M(a,b)\le 2a+b-1.$$
In particular, $M(d,d)/d\to3$ as $d\to\infty$.

For large equal dimensions the direct sum can almost triple the DS dimension, with $3$ the exact leading constant. The upper bound is Wang's [21, Thm. 6.2], with its short proof included in Section 3.1. The lower bound is new and comes from an explicit finite construction, Theorem 3.5. This construction improves on the earlier lower bound $a+b+\lfloor a/2\rfloor$ of Wang [21] for all $a\ge133$ and for $121\le a\le129$ (Section 3.3).

The construction makes the two factors share part of a shattered set. Each factor gives colours to $k$ *colour points* $\tau_i$, and the direct sum uses the diagonal points $(\tau_i,\tau_i)$. Each factor also has $k$ *follower points*, one for each colour point, whose labels make its colour move around a cycle. This gives $3k$ points in total. Each group of about $2\sqrt k$ colour points has a colour of its own, which no function may give to the whole group. A set shattered by one factor that contains a whole group with its followers would have to realize this forbidden pattern, so each factor alone has DS dimension about $k+2\sqrt k$. In the direct sum, at each diagonal point one of the two factors can change its colour without completing a forbidden pattern, and a set of indices, the *certificate*, decides which one. The direct sum therefore shatters all $3k$ points.

For the graph dimension, the worst case is a classical quantity of Dudley. Let $S(a,b)$ be the largest VC dimension of the family of pairwise intersections $A\cap B$, with $A\in\mathcal A$ and $B\in\mathcal B$, over set families with $\mathrm{VC}(\mathcal A)\le a$ and $\mathrm{VC}(\mathcal B)\le b$ [6]. Its growth was known only up to a constant factor. We show that the limit $\sigma=\lim_{k\to\infty}S(k,k)/k$ exists and bound it from both sides.

**Theorem 1.2.** (a) For all integers $a,b\ge0$, the largest graph dimension of $\mathcal F\otimes\mathcal G$ over classes with $\mathrm d_G(\mathcal F)\le a$ and $\mathrm d_G(\mathcal G)\le b$ equals $S(a,b)$. (b) The limit $\sigma$ exists, $4.770<\sigma\le8.3826$, and $S(k,k)\le8.3826\,k$ for every $k\ge1$.

For comparison, Dudley's results and Lemma 4.2 give $3.5\le\sigma\le9.089$ (Section 4.1).

Part (a) holds because graph shattering asks two binary questions at each point: whether $f$ hits the pivot label, the reference label fixed at that point, and whether $g$ does. A direct sum thus graph-shatters a set exactly when two binary families realize all subsets of it as intersections. This reduction also appears in [14]. For the lower bound in (b), one family is a Hamming ball and the other consists of random sets of finitely many sizes with small deletions; the random sets match every subset up to errors that the Hamming ball repairs. For the upper bound, we pass to unions, where every subset is written as $A\cup B$ and the larger of $A$ and $B$ covers at least half of it. Counting through this larger part improves Dudley's counting bound.

Section 2 fixes definitions. Sections 3 and 4 prove Theorems 1.1 and 1.2, respectively. Section 5 lists open questions. Section 6 describes the computations and the formal proof of Theorem 3.5 in Lean 4.

### 1.1 Related work

**Direct sums in learning theory.** Hanneke, Moran and Waknine [9] posed the question together with three propositions: bounds on the Natarajan dimension that differ by two, additivity of the Littlestone dimension, and the lower bound $a+b-1$ for the DS dimension. The second was refuted by Dewasurendra [5] and the third by Shmalo [19], who proved the sharp lower bound $\max(a,b,a+b-2)$. Exact formulas are now known for the Natarajan dimension [18, 21] and the Littlestone dimension [21]. Omar [14] settled another question of [9] and bounded the graph dimension of a direct sum of $r$ classes by $2D\log_2(3r)$, where $D$ is the sum of their graph dimensions. More, Das and Gupta [12] study agnostic learning of direct sums.

The work closest to ours is that of Wang [21], who proved the upper bound $\min(2a+b-1,a+2b-1)$ for the DS dimension and constructed classes attaining $a+b+\lfloor\min(a,b)/2\rfloor$. Wang also found the small values $M(1,b)=b+1$, $M(2,b)=b+3$ for $b\ge2$, and $M(3,3)\in\{7,8\}$, and bounded the graph dimension up to constant factors. The present paper determines the leading constant of $M(d,d)$. It identifies the worst graph dimension with Dudley's function $S(a,b)$, for which it gives new constants.

**The density method for the DS dimension.** The upper bound in Section 3.1 rests on a density bound for classes of bounded DS dimension, which Daniely and Shalev-Shwartz [4] conjectured and Pabbaraju [15] proved by an algebraic argument. Wang [21, Lemma D.1] gives the form used here. The construction in Section 3.2 is new and shows that the coefficient 2 of $a$ in Wang's bound $2a+b-1$, for $a\le b$, cannot be lowered.

**VC dimension of unions and intersections.** Dudley [6, 7] defined $S(a,b)$, proved that intersections, unions and product sets give the same maximum, and bounded it by counting traces with the Sauer–Shelah lemma. He also obtained $S(1,k)\le 2k+1$, with equality for $k\le 3$. Van der Vaart and Wellner [20] survey these facts and give explicit bounds for combinations of $m$ classes. Eisenstat and Angluin [8] and Csikós, Mustafa and Kupavskii [2] showed that for $d\ge5$, $k$-fold unions of classes of VC dimension $d$ can have VC dimension of order $dk\log k$. Their constructions target growth in the number of classes, whereas Theorems 4.3 and 4.4 concern the constant for two classes of equal dimension. The upper bound in Theorem 4.4 refines Dudley's count.

## 2. Definitions and basic facts

This section fixes the definitions of direct sums, of the DS and graph dimensions, and of the VC dimension of a family of sets, and then proves the elementary facts about pseudo-cubes used later. We write $[k]=\{1,\dots,k\}$ and $\mathbb Z_\ell$ for the integers modulo $\ell$.

**Concept classes and direct sums.** A concept class is a nonempty set $\mathcal H\subseteq Y^X$ of functions from a nonempty domain $X$ to a label set $Y$, where both sets may be infinite. For $W\subseteq X$ we write $\mathcal H|_W=\{h|_W:h\in\mathcal H\}$ for the class of restrictions to $W$. The direct sum of $\mathcal F\subseteq Y^X$ and $\mathcal G\subseteq Z^{X'}$ is the class
$$\mathcal F\otimes\mathcal G=\{f\otimes g:f\in\mathcal F,\ g\in\mathcal G\},\qquad (f\otimes g)(x,x')=(f(x),g(x')),$$
of functions on $X\times X'$ with labels in $Y\times Z$ [9]. A learner for the direct sum sees an example $(x,x')$ and must predict both labels.

**Pseudo-cubes and the DS dimension** [1, 4]**.** Let $W$ be a finite set and let $p,q:W\to Y$. For $x\in W$, we call $q$ an $x$-neighbour of $p$ if $q(x)\ne p(x)$ and $q(z)=p(z)$ for every $z\in W\setminus\{x\}$. A pseudo-cube on $W$ is a finite nonempty set $P$ of functions $W\to Y$ such that every $p\in P$ has an $x$-neighbour in $P$ for every $x\in W$. The class $\mathcal H$ DS-shatters a finite set $W\subseteq X$ if $\mathcal H|_W$ contains a pseudo-cube on $W$. The DS dimension $\mathrm{DS}(\mathcal H)$ is the largest size of a DS-shattered set, or $\infty$ if there is no largest. For $Y=\{0,1\}$ the only $x$-neighbour of $p$ is $p$ with its value at $x$ flipped. The only nonempty set closed under all flips is $\{0,1\}^W$, so the DS dimension of a binary class is its VC dimension.

**Graph dimension** [3, 13]**.** A finite set $W\subseteq X$ is graph-shattered by $\mathcal H$ if there is a function $\psi:W\to Y$, called the pivot, such that for every $T\subseteq W$ some $h\in\mathcal H$ satisfies
$$\{x\in W:h(x)=\psi(x)\}=T.$$
The graph dimension $\mathrm d_G(\mathcal H)$ is the largest size of a graph-shattered set, with the same convention for $\infty$.

**VC dimension of a family of sets.** A family $\mathcal A$ of subsets of a set $\Omega$ shatters a finite set $W\subseteq\Omega$ if $\{A\cap W:A\in\mathcal A\}=2^W$. The largest size of a shattered set is $\mathrm{VC}(\mathcal A)$. Shattering is hereditary: subsets of shattered sets are shattered. Put
$$\Phi_d(n)=\sum_{i=0}^{d}\binom ni.$$
The Sauer–Shelah lemma [16, 17] bounds the number of traces on a finite set: if $\mathrm{VC}(\mathcal A)\le d$ and $|W|=n$, then $|\{A\cap W:A\in\mathcal A\}|\le\Phi_d(n)$. For a binary class $\{\mathbf 1_A:A\in\mathcal A\}$ the graph dimension equals $\mathrm{VC}(\mathcal A)$, as shown in the proof of Proposition 4.1.

To estimate these counts we use the binary entropy $H(x)=-x\log_2x-(1-x)\log_2(1-x)$, with $H(0)=H(1)=0$. The standard estimates are $\binom{n}{xn}=2^{(H(x)+o(1))n}$ and, for $0\le x\le 1/2$, $\Phi_{xn}(n)\le2^{H(x)n}$.

**The two extremal functions.** For the DS dimension we study
$$M(a,b)=\max\{\mathrm{DS}(\mathcal F\otimes\mathcal G):\mathrm{DS}(\mathcal F)\le a,\ \mathrm{DS}(\mathcal G)\le b\},$$
the largest DS dimension of a direct sum over all classes satisfying the two bounds, which is finite by Proposition 3.2. Section 4 studies the analogous maximum for the graph dimension, which Proposition 4.1 identifies with Dudley's function $S(a,b)$, defined in Section 4.1. Both functions are symmetric and nondecreasing in each argument.

The following lemma says that pseudo-cubes survive restriction, that a point where all functions agree cannot be shattered, and that a direct sum has at least the DS dimension of each factor.

**Lemma 2.1.** Let $P$ be a pseudo-cube on a finite set $W$.

(a) For every nonempty subset $W'\subseteq W$, the set of restrictions $P|_{W'}=\{p|_{W'}:p\in P\}$ is a pseudo-cube on $W'$.

(b) For every $x\in W$, two elements of $P$ take different values at $x$. In particular, if all functions of a class $\mathcal H$ take the same value at a point $x$, then $x$ lies in no set DS-shattered by $\mathcal H$.

(c) For all concept classes $\mathcal F$ and $\mathcal G$, $\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge\max(\mathrm{DS}(\mathcal F),\mathrm{DS}(\mathcal G))$. Consequently $M(a,b)\ge\max(a,b)$.

*Proof.* (a) The set $P|_{W'}$ is finite and nonempty. Let $p\in P$ and $x\in W'$. Let $q\in P$ be an $x$-neighbour of $p$ on $W$. Then $q|_{W'}$, differing from $p|_{W'}$ at $x$ and agreeing with it on $W'\setminus\{x\}$, is an $x$-neighbour of $p|_{W'}$ in $P|_{W'}$.

(b) Every $p\in P$ has an $x$-neighbour in $P$, and this neighbour takes a different value at $x$. For the second sentence, a pseudo-cube inside $\mathcal H|_W$ with $x\in W$ would consist of functions all taking the common value at $x$, which the first sentence excludes.

(c) Suppose $\mathcal F$ DS-shatters $W$ with a pseudo-cube $P\subseteq\mathcal F|_W$. Fix a point $x'_0$ of the domain of $\mathcal G$ and a function $g_0\in\mathcal G$. The points $(x,x'_0)$, $x\in W$, are distinct. The functions
$$(x,x'_0)\mapsto(p(x),g_0(x'_0)),\qquad p\in P,$$
form a pseudo-cube on them, because the second label is constant and the first inherits its neighbours from $P$. Each of these functions is the restriction of some $f\otimes g_0$ with $f\in\mathcal F$, so $\mathcal F\otimes\mathcal G$ DS-shatters a set of size $|W|$. The argument for the other factor is symmetric.

For the consequence, assume $b\ge a$ by symmetry, and $b\ge1$ since the case $b=0$ is trivial. The class $\{0,1\}^{[b]}$ of all binary functions on $[b]$ has DS dimension $b$. A class with one function has DS dimension $0$ by (b). Their direct sum therefore has DS dimension at least $b=\max(a,b)$. $\square$

We use Lemma 2.1(a) repeatedly in the following form: the projection of a pseudo-cube onto some of its coordinates is again a pseudo-cube.

## 3. The DS dimension

This section proves Theorem 1.1. Section 3.1 gives the upper bound $M(a,b)\le 2a+b-1$, Section 3.2 constructs classes that nearly reach it, and Section 3.3 combines the two.

### 3.1 The upper bound

We prove Proposition 3.2, due to Wang [21, Thm. 6.2], which supplies the upper half of Theorem 1.1. The short proofs below follow [21]. The idea is to fix one function of the first factor that the pseudo-cube can change at only a few points. At all other points the second factor must change, so it shatters them.

Let $V\subseteq\prod_{i\in I}Y_i$ be a finite nonempty set of functions on a finite set $I$ of coordinates, with $N=|V|$. With $V$ viewed as a class on the domain $I$, $\mathrm{DS}(V)$ is the largest $|W|$, $W\subseteq I$, such that $V|_W$ contains a pseudo-cube on $W$. For a coordinate $i$, two elements of $V$ are in the same *$i$-fibre* if they agree at all coordinates other than $i$. The $i$-fibres partition $V$. A coordinate $i$ is *active* at $v\in V$ if the $i$-fibre of $v$ has at least two elements, that is, if $v$ has an $i$-neighbour in $V$.

The next lemma says that a class of small DS dimension has a member with few active coordinates.

**Lemma 3.1 (density; [15], in this form [21, Lemma D.1]).** If $\mathrm{DS}(V)\le a$, then
$$\sum_{i\in I}\sum_{E}(|E|-1)\le a(N - 1),$$
where $E$ runs over the $i$-fibres. Consequently, if $a\ge1$, some $v\in V$ has at most $2a-1$ active coordinates.

*Proof.* We first show that products depending on at most $a$ coordinates span all real functions on $V$, then count the elements of a basis made of such products.

*Step 1 (spanning).* We claim that the real functions on $V$ are spanned by the products $v\mapsto\prod_{i\in T}u_i(v_i)$ with $T\subseteq I$, $|T|\le a$ and arbitrary $u_i:Y_i\to\mathbb R$. The proof is by induction on $|I|$. If $|I|\le a$, the indicator of a single element $v$ is the product of the indicators of its coordinates, giving the claim.

For $|I|>a$, let $w:V\to\mathbb R$ be orthogonal to all these products, meaning that $\sum_{v\in V}w(v)g(v)=0$ for every such product $g$. Fix $i\in I$. Deleting coordinate $i$ maps $V$ onto a set $V_{-i}$ of functions on $I\setminus\{i\}$. Here $\mathrm{DS}(V_{-i})\le a$ because $V_{-i}|_W=V|_W$ for $W\subseteq I\setminus\{i\}$. By induction the products with $T\subseteq I\setminus\{i\}$ and $|T|\le a$ span the functions on $V_{-i}$. Since these products do not depend on coordinate $i$, the push-forward of $w$ to $V_{-i}$, summing $w$ over each $i$-fibre, is orthogonal to a spanning set and vanishes. Thus the values of $w$ sum to zero on every $i$-fibre.

Suppose $w\ne0$ and let $Z$ be its support. For each $v\in Z$, since the values of $w$ on the $i$-fibre of $v$ sum to zero and $w(v)\ne0$, this fibre contains another element of $Z$, an $i$-neighbour of $v$. This holds for every $i\in I$, making $Z$ a pseudo-cube on $I$. Hence $\mathrm{DS}(V)\ge|I|>a$, a contradiction. So $w=0$, proving the claim.

*Step 2 (counting).* Extend the constant function $1$ by products from the spanning set to a basis of the $N$-dimensional space of real functions on $V$. For each basis element $g$ fix a set $T(g)$ of at most $a$ coordinates from which it is formed, with $T(1)=\emptyset$. Then $\sum_g|T(g)|\le a(N - 1)$.

Fix $i$ and let $n_i$ be the number of $i$-fibres. The basis elements with $i\notin T(g)$ are constant on every $i$-fibre and therefore lie in a space of dimension $n_i$. Being linearly independent, they number at most $n_i$. Hence at least $N-n_i=\sum_E(|E|-1)$ basis elements have $i\in T(g)$. Summing over $i$ gives
$$\sum_{i\in I}\sum_E(|E|-1)\le\sum_g|T(g)|\le a(N - 1).$$

*Step 3 (consequence).* Let $a\ge1$. Since $|E|\le2(|E|-1)$ when $|E|\ge2$, the number of pairs $(v,i)$ with $i$ active at $v$ is
$$\sum_{i\in I}\sum_{|E|\ge2}|E|\le2\sum_{i\in I}\sum_E(|E|-1)\le2a(N - 1)<2aN.$$
The average number of active coordinates is therefore below $2a$, giving some $v$ with at most $2a-1$. $\square$

In a direct sum, one factor can therefore contribute at most about twice its dimension.

**Proposition 3.2 ([21, Thm. 6.2]).** If $\mathrm{DS}(\mathcal F)\le a$ with $a\ge1$ and $\mathrm{DS}(\mathcal G)\le b$, then $\mathrm{DS}(\mathcal F\otimes\mathcal G)\le 2a+b-1$. Hence $M(a,b)\le\min(2a+b-1,\,a+2b-1)$ for $a,b\ge1$.

*Proof.* Let $X$ and $X'$ be the domains of $\mathcal F$ and $\mathcal G$. Let $P$ be a pseudo-cube on $m$ distinct points $(x_1,x'_1),\dots,(x_m,x'_m)$ of $X\times X'$, consisting of restrictions of functions in $\mathcal F\otimes\mathcal G$. Put $A=\{x_1,\dots,x_m\}$, where repetitions among the $x_j$ are possible. Every $p\in P$ is the restriction of some $f\otimes g$. Its first components determine $f|_A$. Write $p^{(1)}=f|_A$. Let $V=\{p^{(1)}:p\in P\}\subseteq\mathcal F|_A$, so that $\mathrm{DS}(V)\le a$. By Lemma 3.1 with coordinate set $A$, choose $v\in V$ with at most $2a-1$ active points of $A$.

Let $J$ be the set of indices $j$ such that $x_j=x_l$ for some $l\ne j$, or $x_j$ is not active at $v$. Since each index $j\notin J$ has its own active point $x_j$, at most $2a-1$ indices lie outside $J$. Let $P_v=\{p\in P:p^{(1)}=v\}$, which is nonempty.

We claim that for $j\in J$ and $p\in P_v$, every $(x_j,x'_j)$-neighbour $q$ of $p$ in $P$ lies in $P_v$. Since $q$ agrees with $p$ at every point $(x_l,x'_l)$ with $l\ne j$, the function $q^{(1)}$ agrees with $v$ on $A\setminus\{x_j\}$. If $x_j=x_l$ for some $l\ne j$, it also agrees with $v$ at $x_j$. Otherwise $x_j$ is not active at $v$ and $q^{(1)}\in V$ agrees with $v$ off $x_j$, giving $q^{(1)}=v$. This proves the claim. It follows that $q$ differs from $p$ at $(x_j,x'_j)$ only in the second component.

The points $x'_j$, $j\in J$, are distinct. Indeed, the second component at $(x_j,x'_j)$ is the value of a function of $\mathcal G$ at $x'_j$. If $x'_j=x'_l$ for $j\ne l$ in $J$, the change from $p$ to $q$ at $(x_j,x'_j)$ would also change the second component at $(x_l,x'_l)$, where $p$ and $q$ agree.

Hence the tuples of second components at the points with index in $J$, taken over all $p\in P_v$, form a pseudo-cube on $\{x'_j:j\in J\}$ consisting of restrictions of functions in $\mathcal G$. So $\mathcal G$ DS-shatters this set, $|J|\le b$, and $m\le b+2a-1$. The second bound on $M(a,b)$ follows by exchanging the factors. $\square$

Lemma 3.1 with $a|V|$ in place of $a(|V|-1)$ is Pabbaraju's density theorem [15]; it gives $2a+b$ in place of $2a+b-1$, which would suffice for the leading term.

### 3.2 A construction that nearly reaches the upper bound

We now prove Theorem 3.5, which supplies the lower half of Theorem 1.1. Section 6 describes a formal proof of it in Lean 4.

As outlined in the introduction, both factors share $k$ *colour points* $\tau_i$ through the diagonal points $(\tau_i,\tau_i)$, and each factor has $k$ *follower points* $\xi_i$, each paired with a fixed point of the other factor. Within one factor, a forbidden pattern on the colours caps how many colour points and follower points can move together (Lemma 3.3). In the direct sum, a certificate decides which factor moves at each diagonal point (Lemma 3.4).

**The class.** Let $k\ge0$ and $\varphi\ge1$ be integers. We use the following objects.

- $\mathcal K$ is the family of $\varphi$-element subsets of $[k]$.
- The label set is $\mathbb Z_\ell$ for a fixed integer $\ell\ge\max(2,|\mathcal K|+1)$.
- $\chi:\mathcal K\to\mathbb Z_\ell$ is an injective map, with $\chi(K)$ the *private colour* of $K$.
- $\nu\in\mathbb Z_\ell$ is a *neutral colour* outside the image of $\chi$.
- The domain is $\Omega=\{\ast,\tau_1,\dots,\tau_k,\xi_1,\dots,\xi_k\}$, with $2k+1$ points, where $\ast$ is a base point.

A *colouring* is a vector $t\in\mathbb Z_\ell^k$. A *follower vector* for $t$ is a vector $x\in\mathbb Z_\ell^k$ with $x_i\in\{t_i,t_i+1\}$ for every $i$. For such a pair define $f_{t,x}:\Omega\to\mathbb Z_\ell$ by
$$f_{t,x}(\ast)=0,\qquad f_{t,x}(\tau_i)=t_i,\qquad f_{t,x}(\xi_i)=x_i .$$
The admissible colourings are those without a *forbidden pattern*, a set $K$ coloured entirely with its private colour:
$$\mathcal T=\{t\in\mathbb Z_\ell^k:\ \text{for every }K\in\mathcal K\text{ some }i\in K\text{ has }t_i\ne \chi(K)\}.$$
The class is
$$\mathcal F=\{f_{t,x}:\ t\in \mathcal T,\ x\text{ a follower vector for }t\}.$$

The followers make each pair $(t_i,x_i)$ move on a cycle. For fixed $t_i$ exactly two values of $x_i$ are allowed. For fixed $x_i$ exactly two values of $t_i$ are allowed, namely $x_i$ and $x_i-1$, which are distinct as $\ell\ge2$. The allowed pairs therefore form a cycle of length $2\ell$ in $\mathbb Z_\ell^2$,
$$(0,0),\ (0,1),\ (1,1),\ (1,2),\ \dots,$$
whose steps alternately change $x_i$ and $t_i$.

**The DS dimension of one factor.** If a pseudo-cube uses both $\tau_i$ and $\xi_i$ for all $i$ in some $K\in\mathcal K$, it must run through all the cycles and hence meet the forbidden pattern on $K$. This gives the following bound.

**Lemma 3.3.** $\mathrm{DS}(\mathcal F)\le k+\varphi-1$.

*Proof.* Let $Z\subseteq\mathcal F|_W$ be a pseudo-cube on $W\subseteq\Omega$. By Lemma 2.1(b), $\ast\notin W$ since all functions in $\mathcal F$ take the value $0$ at $\ast$. Let $Q=\{i:\tau_i\in W\text{ and }\xi_i\in W\}$. Then $|W|\le k+|Q|$.

Suppose $|Q|\ge\varphi$ and take $K\subseteq Q$ with $|K|=\varphi$. By Lemma 2.1(a) the restriction $Z_K$ of $Z$ to the $2\varphi$ points $\tau_i,\xi_i$ with $i\in K$ is a pseudo-cube on these points. Each element of $Z_K$ is a tuple of pairs $(t_i,x_i)_{i\in K}$ on the cycles above. A $\tau_i$-neighbour must change $t_i$ while keeping $x_i$, and only one other value of $t_i$ is allowed; likewise, a $\xi_i$-neighbour must change $x_i$ to the only other value allowed for $t_i$. So $Z_K$ is closed under moving any single pair one step along its cycle in either direction. The cycles are connected, so $Z_K$ is the whole product of the $\varphi$ cycles.

In particular $Z_K$ contains an element with $t_i=\chi(K)$ for all $i\in K$. It is the restriction of some $f_{t,x}\in\mathcal F$, whose colouring $t$ has $t_i=\chi(K)$ on all of $K$, contradicting $t\in \mathcal T$. Hence $|Q|\le\varphi-1$ and $|W|\le k+\varphi-1$. $\square$

The bound is attained when $\varphi\le k+1$. Fix $Q\subseteq[k]$ with $|Q|=\varphi-1$. Every $K\in\mathcal K$ has an index outside $Q$, so all colourings with $t_i=\nu$ for $i\notin Q$ are admissible. The corresponding functions $f_{t,x}$, restricted to the $k+\varphi-1$ points $\xi_1,\dots,\xi_k$ and $\tau_i$ with $i\in Q$, form a pseudo-cube: each pair $(t_i,x_i)$ with $i\in Q$ moves freely on its cycle, and each $x_i$ with $i\notin Q$ takes both values allowed for $\nu$.

**Certificates.** For the direct sum we need a set of pairs $(t,t')$ of admissible colourings in which, at every index, one of the two colourings can be changed. We describe it by certificates. For a colouring $t$ and $K\in\mathcal K$, the *agreeing indices* are $\mathrm{agr}_t(K)=\{i\in K:t_i=\chi(K)\}$. Fix an integer $h$ with $1\le h\le\varphi$, and call $K$ *high* for $t$ if $|\mathrm{agr}_t(K)|\ge h$. A high set is one that has come close enough to the forbidden pattern to need protection. A set $L\subseteq[k]$ *certifies* the pair $(t,t')$ if

1. every $K$ high for $t$ contains an index $i\in L$ with $t_i\ne \chi(K)$, and
2. every $K$ high for $t'$ contains an index $i\notin L$ with $t'_i\ne \chi(K)$.

Let $R$ be the set of pairs $(t,t')$ that some $L$ certifies. We write $t[i\mapsto y]$ for $t$ with its $i$-th entry replaced by $y$.

A certificate splits the indices between the two factors: each high set of the first colouring keeps a *witness*, an index whose colour differs from the private colour of the set, inside $L$, and each high set of the second colouring keeps a witness outside $L$. To change the colour at index $i$, we change the second colouring if $i\in L$ and the first colouring otherwise, so no witness is touched. The next lemma says that this rule always leaves a pair in $R$.

**Lemma 3.4.** (a) $R\subseteq \mathcal T\times \mathcal T$. The pair of constant colourings $(\nu,\dots,\nu)$, $(\nu,\dots,\nu)$ lies in $R$.

(b) If $k<h(\varphi-h)$, then for every $(t,t')\in R$, every index $i$ and all $y,y'\in\mathbb Z_\ell$, at least one of $(t[i\mapsto y],t')$ and $(t,t'[i\mapsto y'])$ lies in $R$.

*Proof.* (a) Let $L$ certify $(t,t')$ and let $K\in\mathcal K$. If $K$ is high for $t$, condition 1 gives an index of $K$ where $t$ differs from $\chi(K)$. Otherwise fewer than $h\le\varphi=|K|$ indices of $K$ agree, leaving an index that differs. So $t\in \mathcal T$. Likewise $t'\in \mathcal T$ by condition 2. Since the constant neutral colourings have no agreeing index, no set is high for them and $L=\emptyset$ certifies the pair.

(b) The idea is to keep the old witnesses and, if the change makes a new set high, to move one index into or out of $L$ as its witness. We use two facts.

First, for a fixed colouring $t$ the sets $\mathrm{agr}_t(K)$ of different $K$ are disjoint, because an index has one colour and the colours $\chi(K)$ are distinct. Hence at most $k/h$ sets are high for $t$. Second, changing one entry of a colouring to $y$ can increase the number of agreeing indices only for the unique $K$ with $\chi(K)=y$, if $y$ is a private colour at all, and by at most one.

Let $L$ certify $(t,t')$. For each $K$ high for $t$ fix a witness $w(K)\in K\cap L$ with $t_{w(K)}\ne \chi(K)$. For each $K$ high for $t'$ fix a witness $w'(K)\in K\setminus L$ with $t'_{w'(K)}\ne \chi(K)$. Let $W_1$ and $W_2$ be the sets of witnesses $w(K)$ and $w'(K)$, respectively. Then $W_1\subseteq L$, $W_2\cap L=\emptyset$ and $|W_1|,|W_2|\le k/h$.

*Case $i\in L$.* Put $t''=t'[i\mapsto y']$. We show that $(t,t'')\in R$. The first colouring and its witnesses are unchanged. A set $K$ high for both $t'$ and $t''$ keeps its witness $w'(K)$, which lies outside $L$ and therefore differs from $i$ and keeps its colour. If every set high for $t''$ is also high for $t'$, then $L$ itself certifies $(t,t'')$.

Otherwise, a set high for $t''$ but not for $t'$ is the unique $K_0$ with $\chi(K_0)=y'$. It contains $i$ and has exactly $h$ agreeing indices for $t''$, leaving $\varphi-h$ indices of $K_0$ with a colour other than $\chi(K_0)$ in $t''$. As $\varphi-h>k/h\ge|W_1|$, one of these indices, $j$, is not in $W_1$; also $j\ne i$, because $i$ agrees. Then $L\setminus\{j\}$ certifies $(t,t'')$: we have $W_1\subseteq L\setminus\{j\}$, the old witnesses $w'(K)$ lie outside $L$, and $j$ is a witness for $K_0$ outside $L\setminus\{j\}$.

*Case $i\notin L$.* Put $t''=t[i\mapsto y]$. We show that $(t'',t')\in R$. The second colouring and its witnesses are unchanged. A set $K$ high for both $t$ and $t''$ keeps its witness $w(K)$, which lies in $L$ and therefore differs from $i$ and keeps its colour. If no set becomes high, $L$ itself certifies $(t'',t')$.

Otherwise the newly high set is the unique $K_0$ with $\chi(K_0)=y$. It contains $i$ and has exactly $h$ agreeing indices for $t''$, leaving $\varphi-h>k/h\ge|W_2|$ of its indices with a colour other than $\chi(K_0)$ in $t''$. Choose one of them, $j\notin W_2$. Then $L\cup\{j\}$ certifies $(t'',t')$: it contains $W_1$, it is disjoint from $W_2$, and $j$ is a witness for $K_0$ inside $L\cup\{j\}$. $\square$

**The direct sum.** For $e=0$, the next theorem says that the direct sum shatters $3k$ points while each factor shatters at most $k+\varphi-1$. The parameter $e$ serves unequal dimensions.

**Theorem 3.5.** Let $h\ge1$ and $k,\varphi,e\ge0$ be integers with $k<h(\varphi-h)$. There are finite classes $\mathcal F$ and $\mathcal G$ with $\mathrm{DS}(\mathcal F)\le k+\varphi-1$, $\mathrm{DS}(\mathcal G)\le k+\varphi-1+e$ and $\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge 3k+e$.

*Proof.* The hypothesis gives $\varphi>h\ge1$. Take $\mathcal F$ to be the class above, with certificates for this $h$. For $\mathcal G$, add $e$ extra points $\varepsilon_1,\dots,\varepsilon_e$ to the domain $\Omega$. Let the functions of $\mathcal G$ be all pairs $(f,\beta)$ of a function $f\in\mathcal F$ on $\Omega$ and an arbitrary $\beta\in\{0,1\}^e$ on the extra points.

*The factors.* Lemma 3.3 bounds $\mathrm{DS}(\mathcal F)$. If $\mathcal G$ DS-shatters a set $W$, then $W\cap\Omega$ is empty or, by Lemma 2.1(a), DS-shattered by $\mathcal F$. With Lemma 3.3 this gives $|W|\le k+\varphi-1+e$ and hence $\mathrm{DS}(\mathcal G)\le k+\varphi-1+e$.

*The points and the pseudo-cube.* Consider the $3k+e$ distinct points
$$(\tau_i,\tau_i),\quad(\xi_i,\ast),\quad(\ast,\xi_i)\quad(i\in[k]),\qquad(\ast,\varepsilon_j)\quad(j\in[e]).$$
On these points $f_{t,x}\otimes(f_{t',x'},\beta)$ takes the values
$$(t_i,t'_i),\quad(x_i,0),\quad(0,x'_i),\qquad(0,\beta_j),$$
respectively. Let $P$ be the set of these value tuples over all $(t,t')\in R$, all follower vectors $x$ for $t$ and $x'$ for $t'$, and all $\beta\in\{0,1\}^e$. By Lemma 3.4(a), $P$ is nonempty and consists of restrictions of functions in $\mathcal F\otimes\mathcal G$. It is finite because all the sets involved are finite.

*Neighbours.* Take the element of $P$ given by $t,t',x,x',\beta$. At $(\xi_i,\ast)$, replacing $x_i$ by the other value allowed for $t_i$ gives a neighbour in $P$. At $(\ast,\xi_i)$ we do the same with $x'_i$. At $(\ast,\varepsilon_j)$ we flip $\beta_j$.

At $(\tau_i,\tau_i)$, let $y=t_i+1$ if $x_i=t_i+1$, and $y=t_i-1$ if $x_i=t_i$. Then $y\ne t_i$ and $x_i\in\{y,y+1\}$, which keeps $x$ a follower vector for $t[i\mapsto y]$. Define $y'$ from $t'_i$ and $x'_i$ in the same way. By Lemma 3.4(b), $(t[i\mapsto y],t')$ or $(t,t'[i\mapsto y'])$ lies in $R$. With the same $x,x',\beta$ it gives an element of $P$ that differs from the old one exactly at $(\tau_i,\tau_i)$.

So $P$ is a pseudo-cube on the $3k+e$ points, giving $\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge3k+e$. $\square$

**Example 3.6.** Take $h=2$, $k=5$ and $\varphi=5$, so that $k=5<h(\varphi-h)=6$. The only $\varphi$-set is $[5]$. We take $\ell=2$, $\chi([5])=1$ and $\nu=0$. Then $\mathcal T=\{0,1\}^5\setminus\{11111\}$, with $\mathcal F$ consisting of $31\cdot2^5=992$ functions on $11$ points. Lemma 3.3 gives $\mathrm{DS}(\mathcal F)\le9$.

The set $[5]$ is high for $t$ when $t$ has at least two entries $1$. A set $L$ certifies $(t,t')$ if two conditions hold. When $t$ has two or more $1$s, some index in $L$ has $t_i=0$. When $t'$ has two or more $1$s, some index outside $L$ has $t'_i=0$. For example, $L=\{3\}$ certifies $(11000,00011)$.

To see a step of Lemma 3.4(b), start from $(t,t')=(10000,00000)$ with $L=\emptyset$ and change $t_2$ to $1$. Here $2\notin L$. The change makes $[5]$ high for $t''=11000$. Since its indices $3,4,5$ have colour $0$ and none of them is a witness for $t'$, we may add index $3$. Then $L=\{3\}$ certifies $(11000,00000)$.

Theorem 3.5 with $e=0$ gives $\mathrm{DS}(\mathcal F\otimes\mathcal F)\ge15$ on the points $(\tau_i,\tau_i),(\xi_i,\ast),(\ast,\xi_i)$. This bound is below $9+9$, so the example only illustrates the mechanism. The construction beats Wang's lower bound $a+b+\lfloor a/2\rfloor$ [21] only for larger parameters (Section 3.3).

### 3.3 Proof of Theorem 1.1

Theorem 1.1 states that $2a+b-6\sqrt a\le M(a,b)\le2a+b-1$ for all integers $1\le a\le b$, and that in particular $M(a,a)/a\to3$. It remains to choose the parameters of Theorem 3.5 so that $\varphi-1$, the excess of each factor over $k$, is of order $\sqrt a$.

*Proof of Theorem 1.1.* The upper bound is Proposition 3.2. For the lower bound, note first that $M(a,b)\ge b$ by Lemma 2.1(c). This settles $a\le9$, because then $2a\le6\sqrt a$.

For $a>9$, let $n$ be the least positive integer with $n(n+3)>a$. The integer $n_0=\lceil\sqrt a\,\rceil-1$ is positive and satisfies $n_0\ge\sqrt a-1$, giving
$$n_0(n_0+3)\ge(\sqrt a-1)(\sqrt a+2)=a+\sqrt a-2>a.$$
Hence $n\le n_0<\sqrt a$, and $2n<2\sqrt a<a$.

Apply Theorem 3.5 with $h=n$, $\varphi=2n+1$, $k=a-2n$ and $e=b-a$. The condition $k<h(\varphi-h)=n(n+1)$ is equivalent to $a<n^2+3n$, which holds by the choice of $n$. Since $k+\varphi-1=a$, we get $\mathrm{DS}(\mathcal F)\le a$, $\mathrm{DS}(\mathcal G)\le a+e=b$ and
$$\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge3(a-2n)+(b-a)=2a+b-6n>2a+b-6\sqrt a .$$

For $a=b$ the two bounds give $3-6/\sqrt a\le M(a,a)/a\le3-1/a$ and therefore $M(a,a)/a\to3$. $\square$

The bound $2a+b-6n$ obtained in this proof exceeds Wang's lower bound $a+b+\lfloor a/2\rfloor$ [21] for every $a\ge133$ and for $121\le a\le129$; for the remaining values of $a$ Wang's bound is at least as large.

## 4. The graph dimension

The largest graph dimension of a direct sum of two classes is exactly Dudley's function $S(a,b)$, a quantity defined through intersections of set families. Section 4.1 proves this identity and collects the known values of $S$. Sections 4.2 and 4.3 prove the lower and upper bounds on $S(k,k)$ stated in Theorem 1.2. Section 4.4 assembles the theorem. We treat direct sums of two factors.

### 4.1 Reduction to Dudley's function

This subsection proves Proposition 4.1, which turns the graph-dimension question into a question about VC dimensions of set families.

**Dudley's function.** For families $\mathcal A,\mathcal B$ of subsets of a set $\Omega$, write
$$\mathcal A\sqcap\mathcal B=\{A\cap B:A\in\mathcal A,\ B\in\mathcal B\},\qquad \mathcal A\sqcup\mathcal B=\{A\cup B:A\in\mathcal A,\ B\in\mathcal B\}.$$
We define $S(a,b)$ as the largest value of $\mathrm{VC}(\mathcal A\sqcap\mathcal B)$ over all sets $\Omega$ and all families with $\mathrm{VC}(\mathcal A)\le a$ and $\mathrm{VC}(\mathcal B)\le b$. Dudley [6, Thm. 9.2.7] showed that unions $\mathcal A\sqcup\mathcal B$ and product sets $\{A\times B\}$ attain the same maximum (see also [20]). Dudley requires VC dimensions exactly $a$ and $b$. This gives the same maximum, since a family can be extended on new points to any larger VC dimension without changing it on the old points.

For intersections and unions the equality follows from complements. The family $\mathcal A^c=\{\Omega\setminus A:A\in\mathcal A\}$ has the same VC dimension as $\mathcal A$. Also $(\Omega\setminus A)\cup(\Omega\setminus B)=\Omega\setminus(A\cap B)$. Dudley's counting bound [6] states that
$$S(a,b)\le\max\{r:\Phi_a(r)\,\Phi_b(r)\ge2^r\},$$
with a finite right side.

**Finite form.** The number $S(a,b)$ is the largest $m$ for which there are families $\mathcal A,\mathcal B$ of subsets of $[m]$ with $\mathrm{VC}(\mathcal A)\le a$, $\mathrm{VC}(\mathcal B)\le b$ and $\mathcal A\sqcap\mathcal B=2^{[m]}$. To see this, restrict the families to a set $W$ of size $m$ shattered by $\mathcal A\sqcap\mathcal B$. Taking traces does not increase the VC dimension. Also $(A\cap W)\cap(B\cap W)=(A\cap B)\cap W$. By complements, the condition $\mathcal A\sqcap\mathcal B=2^{[m]}$ can be replaced by $\mathcal A\sqcup\mathcal B=2^{[m]}$, which we call the union form.

Graph shattering of a direct sum is a pair of binary questions, "does $f$ hit the first pivot label" and "does $g$ hit the second". The function $f\otimes g$ hits the pivot at a point when both answers are yes. The next proposition makes this precise.

**Proposition 4.1.** For all integers $a,b\ge0$, the largest graph dimension of $\mathcal F\otimes\mathcal G$ over all classes with $\mathrm d_G(\mathcal F)\le a$ and $\mathrm d_G(\mathcal G)\le b$ equals $S(a,b)$.

*Proof.* *Upper bound.* Let $\mathcal F\otimes\mathcal G$ graph-shatter distinct points $z_j=(x_j,x'_j)$, $j\in[m]$, with pivot $\psi(z_j)=(y_j,y'_j)$. For $f\in\mathcal F$ and $g\in\mathcal G$ let
$$\alpha_f=\{j\in[m]:f(x_j)=y_j\},\qquad \beta_g=\{j\in[m]:g(x'_j)=y'_j\}.$$
Since $(f\otimes g)(z_j)=\psi(z_j)$ exactly when $j\in\alpha_f\cap\beta_g$, the families $\mathcal A=\{\alpha_f:f\in\mathcal F\}$ and $\mathcal B=\{\beta_g:g\in\mathcal G\}$ satisfy $\mathcal A\sqcap\mathcal B=2^{[m]}$.

We claim that $\mathrm{VC}(\mathcal A)\le\mathrm d_G(\mathcal F)$. Let $\mathcal A$ shatter $J\subseteq[m]$. We first show that the points $x_j$, $j\in J$, are distinct. Suppose $x_j=x_l$ with $j\ne l$ in $J$.

- If $y_j=y_l$, then $j\in\alpha_f$ exactly when $l\in\alpha_f$, so no $\alpha_f$ cuts out $\{j\}$ from $J$.
- If $y_j\ne y_l$, then no $\alpha_f$ contains both $j$ and $l$, so no $\alpha_f$ cuts out $\{j,l\}$ from $J$.

Both cases contradict shattering. So $\{x_j:j\in J\}$ has $|J|$ points. The class $\mathcal F$ graph-shatters it with pivot $x_j\mapsto y_j$, because the sets $\alpha_f\cap J$ run over all subsets of $J$. Hence $|J|\le\mathrm d_G(\mathcal F)\le a$. The same argument gives $\mathrm{VC}(\mathcal B)\le\mathrm d_G(\mathcal G)\le b$. The finite form then gives $m\le S(a,b)$.

*Lower bound.* Let $m=S(a,b)$; if $m=0$ there is nothing to prove. By the finite form there are families $\mathcal A,\mathcal B$ on $[m]$ with $\mathrm{VC}(\mathcal A)\le a$, $\mathrm{VC}(\mathcal B)\le b$ and $\mathcal A\sqcap\mathcal B=2^{[m]}$. Let $\mathcal F=\{\mathbf 1_A:A\in\mathcal A\}$ and $\mathcal G=\{\mathbf 1_B:B\in\mathcal B\}$, which are binary classes on $[m]$. For a pivot $\psi:W\to\{0,1\}$ on a set $W\subseteq[m]$,
$$\{x\in W:\mathbf 1_A(x)=\psi(x)\}=(A\cap W)\,\triangle\,\{x\in W:\psi(x)=0\}.$$
Since the map $T\mapsto T\triangle N$ is a bijection of $2^W$ for each fixed $N\subseteq W$, $\mathcal F$ graph-shatters $W$ exactly when $\mathcal A$ shatters $W$. Therefore $\mathrm d_G(\mathcal F)=\mathrm{VC}(\mathcal A)\le a$. Likewise $\mathrm d_G(\mathcal G)=\mathrm{VC}(\mathcal B)\le b$.

Consider the diagonal points $(i,i)$, $i\in[m]$, with pivot $(1,1)$. We have $(\mathbf 1_A\otimes\mathbf 1_B)(i,i)=(1,1)$ exactly when $i\in A\cap B$. Since the sets $A\cap B$ run over all subsets of $[m]$, the class $\mathcal F\otimes\mathcal G$ graph-shatters these $m$ points. $\square$

Omar [14] uses the same reduction and bounds this maximum by $2(a+b)\log_26\approx5.17(a+b)$.

Placing two constructions on disjoint sets of points adds their dimensions, which makes $S$ superadditive and gives the growth rate of $S(k,k)$ a well-defined limit.

**Lemma 4.2 (superadditivity).** For all integers $a_1,a_2,b_1,b_2\ge0$,
$$S(a_1+a_2,\,b_1+b_2)\ge S(a_1,b_1)+S(a_2,b_2).$$
Hence, by Fekete's lemma, the limit $\sigma=\lim_{k\to\infty}S(k,k)/k$ exists and equals $\sup_{k\ge1}S(k,k)/k$.

*Proof.* Let $m_i=S(a_i,b_i)$ for $i=1,2$. By the finite form, choose families $\mathcal A_1,\mathcal B_1$ on $[m_1]$ and families $\mathcal A_2,\mathcal B_2$ on a disjoint set of $m_2$ points, with $\mathrm{VC}(\mathcal A_i)\le a_i$ and $\mathrm{VC}(\mathcal B_i)\le b_i$, such that $\mathcal A_i\sqcap\mathcal B_i$ contains all subsets of its ground set. Take
$$\mathcal A=\{A_1\cup A_2:A_i\in\mathcal A_i\},\qquad\mathcal B=\{B_1\cup B_2:B_i\in\mathcal B_i\}.$$
Since a set shattered by $\mathcal A$ splits into a part shattered by $\mathcal A_1$ and a part shattered by $\mathcal A_2$, we have $\mathrm{VC}(\mathcal A)\le a_1+a_2$. Likewise $\mathrm{VC}(\mathcal B)\le b_1+b_2$. The intersections
$$(A_1\cup A_2)\cap(B_1\cup B_2)=(A_1\cap B_1)\cup(A_2\cap B_2)$$
give all subsets of the union of the two ground sets, which has $m_1+m_2$ points. This proves the inequality.

The sequence $s_k=S(k,k)$ is therefore superadditive, with $s_k=O(k)$ by Dudley's counting bound. Fekete's lemma gives the limit and its equality with the supremum. $\square$

**Known values.** We recall the earlier bounds, which serve only for comparison. Dudley [7, Thm. 4.27 and Prop. 4.38] proved $S(1,k)\le2k+1$ for all $k\ge1$, with equality for $k=1,2,3$ (see also [20]). In particular $S(1,1)=3$, which matches the result of [14] that the largest graph dimension for $a=b=1$ is 3. With Lemma 4.2 we get $S(4,4)\ge S(1,3)+S(3,1)=14$, and hence $S(k,k)\ge3.5k$ when 4 divides $k$. In the other direction, Dudley's counting bound gives $S(k,k)\le(9.0886+o(1))k$, because $\Phi_k(r)^2\ge2^r$ forces $H(k/r)\ge1/2$ up to $o(1)$. Here the solution of $H(x)=1/2$ in $[0,1/2]$ is $x=0.11003$. The bounds before this paper were thus $3.5\le\sigma\le9.089$.

### 4.2 The lower bound

This subsection proves Theorem 4.3 by building the two families directly, in the union form. One family is a Hamming ball, consisting of all sets of at most $\alpha m$ points, which repairs small errors. The other consists of random sets of finitely many sizes, each allowed to lose up to $\delta m$ points.

**Theorem 4.3.** Let $\alpha=0.212$ and $\delta=0.136$. Let $c$ be the constant defined in (4.2) below, which is $0.07125$ to five decimals. For every $\varepsilon>0$ and every large enough $m$ there are families $\mathcal A,\mathcal B$ of subsets of $[m]$ with $\mathrm{VC}(\mathcal A)\le\alpha m$, $\mathrm{VC}(\mathcal B)\le(\delta+c+\varepsilon)m$ and $\mathcal A\sqcup\mathcal B=2^{[m]}$. Consequently $\sigma\ge2/(\alpha+\delta+c)>4.770$.

**Idea.** We write a set $U$ of size $um$ as $A\cup B$. Here $B$ is a random set $C$ (a *codeword*) roughly matching $U$, with the extra points of $C$ deleted. The set $A$ collects the points of $U$ that $C$ missed. Few codewords are needed when $U$ may differ from $C$ in many places. The Hamming ball pays for the misses, and the deletions pay for the extras. The codeword family has small VC dimension because a random family of $N$ sets of density $s$ shatters only about $\log_2N/\log_2(1/s)$ points: each set contains about a fraction $s^t$ of the $t$-subsets of a given set, so the family misses some of them once $Ns^t<1$.

**Parameters.** We ignore the rounding of $\alpha m$, $s_jm$ and similar quantities to integers, which changes every density by $O(1/m)$ and is absorbed in the $o(1)$ terms. In Step 1 the bounds $|A|\le\alpha m$ and $|C\setminus U|\le\delta m$ have no slack, and there we round $u_jm$ up and $a'_jm$ and $d'_jm$ down. Let $\eta=10^{-4}$ be the grid step. The *grid densities* are the numbers $u_j=j\eta$ with $\alpha-\eta<u_j<1-\delta$; there are 6520 of them.

For a grid density $u=u_j$ put $a'_j=\alpha-\eta$, $d'_j=\min\big(\delta,(1-u)(1-a'_j/u)\big)$, $s_j=u-a'_j+d'_j$ and
$$I_j=H(s_j)-u\,H\Big(\frac{a'_j}{u}\Big)-(1-u)\,H\Big(\frac{d'_j}{1-u}\Big),\qquad c_j=\frac{I_j}{\log_2(1/s_j)}.\tag{4.1}$$
Up to a factor $2^{o(m)}$, the number $2^{-I_jm}$ is the probability that a uniformly random set $C$ of size $s_jm$ misses exactly $a'_jm$ points of a fixed set $U'$ of size $um$ and has exactly $d'_jm$ points outside it. Indeed this probability equals
$$\binom{um}{a'_jm}\binom{(1-u)m}{d'_jm}\Big/\binom{m}{s_jm}.$$
We call $c_j$ the *cost* of $u_j$. It is finite because $s_j\le u+\delta<1$. If $d'_j<\delta$, then $s_j=1-a'_j/u$ and $I_j=0$. Let
$$c=\max_jc_j.\tag{4.2}$$
The largest cost is $c=0.0712469\ldots$, attained at $u=0.6094$ where $d'_j=\delta$, so that $\alpha+\delta+c<0.41925$ (Section 6).

*Proof of Theorem 4.3.* Let $\varepsilon>0$. Put $\zeta=c+\varepsilon/3$ and $y=c+\delta+2\varepsilon/3$, so that $y>\zeta+\delta$. Let $\lambda=\min_j\log_2(1/s_j)$, which is positive because every $s_j<1$. Put
$$\gamma=y\,H(\zeta/y)-(\zeta+\delta)\,H\big(\zeta/(\zeta+\delta)\big).$$
The function $x\mapsto xH(\zeta/x)$, which is the exponential growth rate of $\binom{xm}{\zeta m}$, is strictly increasing for $x>\zeta$, so $\gamma>0$. Fix $\varepsilon'$ with $0<\varepsilon'<\min(\gamma,\varepsilon\lambda/9)$.

Let $\mathcal A=\{A\subseteq[m]:|A|\le\alpha m\}$, for which $\mathrm{VC}(\mathcal A)=\lfloor\alpha m\rfloor$. For each grid index $j$ let $\mathcal C_j$ be a list of $N_j=2^{(I_j+\varepsilon')m}$ independent uniformly random subsets of $[m]$ of size $s_jm$. Let
$$\mathcal B=\{\emptyset\}\cup\{[m]\setminus D:|D|\le\delta m\}\cup\bigcup_j\{C\setminus D:C\in\mathcal C_j,\ |D|\le\delta m\}.$$
Step 1 shows that the unions cover $2^{[m]}$. Steps 2 and 3 bound $\mathrm{VC}(\mathcal B)$. Step 4 deduces the bound on $\sigma$.

**Step 1 (covering).** We show that with probability $1-o(1)$ every $U\subseteq[m]$ is a union $A\cup B$ with $A\in\mathcal A$ and $B\in\mathcal B$. Let $u=|U|/m$. If $u\le\alpha$, take $A=U$ and $B=\emptyset$. If $u\ge1-\delta$, take $A=\emptyset$ and $B=U=[m]\setminus D$ with $D=[m]\setminus U$.

Otherwise let $j=\lfloor u/\eta\rfloor$, so that $u-\eta<u_j\le u$ and hence $\alpha-\eta<u_j<1-\delta$. Choose $U'\subseteq U$ with $|U'|=u_jm$. Suppose some $C\in\mathcal C_j$ satisfies
$$|U'\setminus C|=a'_jm\quad\text{and}\quad|C\setminus U'|=d'_jm.\tag{4.3}$$
Put $A=U\setminus C$ and $B=U\cap C=C\setminus(C\setminus U)$, which gives $A\cup B=U$. We have
$$|A|\le|U\setminus U'|+|U'\setminus C|<(\eta+a'_j)m\le\alpha m,$$
which gives $A\in\mathcal A$. Also $B\in\mathcal B$, because $|C\setminus U|\le|C\setminus U'|=d'_jm\le\delta m$.

It remains to find such a $C$ for every $U'$. For a fixed $U'$ of size $u_jm$, each codeword in $\mathcal C_j$ satisfies (4.3) with probability $p_j=2^{-(I_j+o(1))m}$. The probability that no codeword does is at most
$$(1-p_j)^{N_j}\le\exp(-p_jN_j)=\exp\big(-2^{(\varepsilon'-o(1))m}\big).$$
A union bound over the at most $2^m$ sets $U'$ and the 6520 grid indices finishes Step 1.

**Step 2 (counts of codewords meeting a set).** For a set $Y\subseteq[m]$, a grid index $j$ and an integer $\rho$ with $0\le\rho\le m$, let $n_j(Y,\rho)$ be the number of $C\in\mathcal C_j$, counted with multiplicity, with $|C\cap Y|=\rho$. Let $p_j(Y,\rho)$ be the probability that one random codeword of size $s_jm$ has $|C\cap Y|=\rho$, which gives $\mathbb E\,n_j(Y,\rho)=N_jp_j(Y,\rho)$. We show that with probability $1-o(1)$,
$$n_j(Y,\rho)\le2^{\varepsilon'm}\big(1+N_jp_j(Y,\rho)\big)\quad\text{for all }Y,\ j\text{ and }\rho\text{ simultaneously}.\tag{4.4}$$
Write $n_j$ and $p_j$ for $n_j(Y,\rho)$ and $p_j(Y,\rho)$. Since $n_j$ is a sum of $N_j$ independent indicators, every integer $q\ge1$ satisfies
$$\Pr[n_j\ge q]\le\binom{N_j}{q}p_j^q\le\Big(\frac{eN_jp_j}{q}\Big)^q.$$
Let $q$ be the least integer with $q\ge2^{\varepsilon'm}\max(1,N_jp_j)$. Since $eN_jp_j/q\le e2^{-\varepsilon'm}$ and $q\ge2^{\varepsilon'm}$, for large $m$ the probability is at most $(e2^{-\varepsilon'm})^{2^{\varepsilon'm}}$. If $n_j<q$, then $n_j\le2^{\varepsilon'm}\max(1,N_jp_j)$, which implies the bound in (4.4). A union bound over the $2^m\cdot(m+1)\cdot6520$ cases proves (4.4).

**Step 3 (VC dimension of $\mathcal B$).** Fix outcomes of the random lists for which the conclusions of Steps 1 and 2 hold. Suppose that $\mathcal B$ shatters a set $Y$ with $|Y|=ym$. We count the sets $Z\subseteq Y$ with $|Z|=\zeta m$ that have the form $Z=B\cap Y$ with $B\in\mathcal B$, and show that there are fewer than $\binom{ym}{\zeta m}$ of them.

- The set $B=\emptyset$ gives only $Z=\emptyset$, which has the wrong size.
- A set $B=[m]\setminus D$ with $|D|\le\delta m$ gives $|B\cap Y|\ge(y-\delta)m>\zeta m$, again the wrong size.
- A set $B=C\setminus D$ with $C\in\mathcal C_j$ and $|D|\le\delta m$ gives $Z\subseteq C\cap Y$ with $\zeta m\le|C\cap Y|\le(\zeta+\delta)m$. One $C$ with $|C\cap Y|=\rho$ yields at most $\binom{\rho}{\zeta m}$ such sets $Z$.

By (4.4), the number of realized sets $Z$ is therefore at most
$$\sum_j\sum_{\rho=\zeta m}^{(\zeta+\delta)m}2^{\varepsilon'm}\big(1+N_jp_j(Y,\rho)\big)\binom{\rho}{\zeta m}.\tag{4.5}$$

The part of (4.5) coming from the summand 1 is at most
$$6520\,(m+1)\,2^{\varepsilon'm}\binom{(\zeta+\delta)m}{\zeta m}=2^{((\zeta+\delta)H(\zeta/(\zeta+\delta))+\varepsilon'+o(1))m}.$$
Since $\varepsilon'<\gamma$, this part is exponentially smaller than $\binom{ym}{\zeta m}=2^{(yH(\zeta/y)+o(1))m}$.

For the part of (4.5) containing $N_jp_j(Y,\rho)$, we count the expected number of $t$-subsets of $Y$ inside a random codeword $C$ of size $s_jm$ in two ways:
$$\sum_\rho p_j(Y,\rho)\binom{\rho}{t}=\mathbb E\binom{|C\cap Y|}{t}=\binom{ym}{t}\frac{\binom{m-t}{s_jm-t}}{\binom{m}{s_jm}}\le\binom{ym}{t}s_j^{\,t}.$$
With $t=\zeta m$ and $N_j=2^{(I_j+\varepsilon')m}$, this part is at most
$$\binom{ym}{\zeta m}\sum_j2^{(I_j+2\varepsilon'-\zeta\log_2(1/s_j))m}.$$
For every $j$ we have $I_j=c_j\log_2(1/s_j)\le c\log_2(1/s_j)$, and hence
$$I_j-\zeta\log_2(1/s_j)\le-\frac{\varepsilon}{3}\log_2(1/s_j)\le-\frac{\varepsilon\lambda}{3}<-3\varepsilon'.$$
Every exponent is therefore less than $-\varepsilon'm$, and this part is also exponentially smaller than $\binom{ym}{\zeta m}$.

So for large $m$ fewer than $\binom{ym}{\zeta m}$ sets $Z\subseteq Y$ of size $\zeta m$ are realized, which contradicts the assumption that $\mathcal B$ shatters $Y$. Since every subset of a shattered set is shattered, $\mathrm{VC}(\mathcal B)<ym<(\delta+c+\varepsilon)m$ for all large $m$. With Step 1, this proves the statement about the families.

**Step 4 (from families to $\sigma$).** By the union form,
$$S\big(\lfloor\alpha m\rfloor,\lfloor(\delta+c+\varepsilon)m\rfloor\big)\ge m.$$
By the symmetry of $S$, Lemma 4.2 applied to this pair and the swapped pair gives $S(k,k)\ge2m$ for
$$k=\lfloor\alpha m\rfloor+\lfloor(\delta+c+\varepsilon)m\rfloor\le(\alpha+\delta+c+\varepsilon)m.$$
Since $\sigma=\sup_kS(k,k)/k$ by Lemma 4.2, we get $\sigma\ge2/(\alpha+\delta+c+\varepsilon)$. As $\varepsilon>0$ was arbitrary, $\sigma\ge2/(\alpha+\delta+c)>2/0.41925>4.770$. $\square$

The same families give $S(a,b)\ge(2.385-o(1))(a+b)$ along the ratio $a:b=0.212:0.20725$.

### 4.3 The upper bound

This subsection proves Theorem 4.4 by counting, and improves Dudley's counting bound by splitting each set according to its larger part. Every subset is a union $A\cup B$. Since the larger of $A$ and $B$ already covers at least half of it, the other one only has to be described on the remaining points.

**Theorem 4.4.** $S(k,k)<8.3826\,k$ for every large enough $k$. Consequently $\sigma\le8.3826$. Since $\sigma=\sup_kS(k,k)/k$, in fact $S(k,k)\le8.3826\,k$ for every $k\ge1$.

*Proof.* We first bound the number of sets of a given size, and then compare exponents. For real $x\ge0$ we read $\Phi_d(x)$ as $\Phi_d(\lfloor x\rfloor)$.

**Claim.** Let $\mathcal A,\mathcal B$ be families on $[m]$ with $\mathrm{VC}(\mathcal A)\le a$, $\mathrm{VC}(\mathcal B)\le b$ and $\mathcal A\sqcup\mathcal B=2^{[m]}$. Then for every $0\le u\le1$ with $um$ an integer,
$$\binom{m}{um}\le\Phi_a(m)\,\Phi_b\big((1-u/2)m\big)+\Phi_b(m)\,\Phi_a\big((1-u/2)m\big).$$

*Proof of the Claim.* Write each $U\subseteq[m]$ with $|U|=um$ as $U=A_U\cup B_U$ with $A_U\in\mathcal A$ and $B_U\in\mathcal B$. At least one of the two parts has at least $um/2$ points. Suppose first that $|A_U|\ge um/2$. Then $U=A_U\cup(B_U\setminus A_U)$ is determined by $A_U$ and by the trace of $B_U$ on $[m]\setminus A_U$. By the Sauer–Shelah lemma on $[m]$, there are at most $|\mathcal A|\le\Phi_a(m)$ choices for $A_U$. Since the set $[m]\setminus A_U$ has at most $(1-u/2)m$ points, for each $A_U$ there are at most $\Phi_b((1-u/2)m)$ choices for the trace. This gives the first term. The case $|B_U|\ge um/2$ is symmetric and gives the second term, which proves the Claim.

*Comparison of exponents.* Let $m=S(k,k)$ and $\theta=k/m$. By the union form there are families $\mathcal A,\mathcal B$ on $[m]$ of VC dimension at most $k$ with $\mathcal A\sqcup\mathcal B=2^{[m]}$, to which the Claim applies with $a=b=k$. We use the estimate $\Phi_d(n)\le2^{nH(\min(1/2,\,d/n))}$, whose right side is nondecreasing in $n$, and the estimate $\binom{m}{um}\ge2^{H(u)m}/(m+1)$. Taking logarithms and dividing by $m$ gives
$$H(u)\le H\Big(\min\Big(\tfrac12,\theta\Big)\Big)+\Big(1-\frac u2\Big)H\Big(\min\Big(\tfrac12,\tfrac{\theta}{1-u/2}\Big)\Big)+O\Big(\frac{\log m}{m}\Big)\tag{4.6}$$
for all $u\in[0,1]$ with $um$ an integer.

Let $\theta_0=1/8.3826$. Suppose that $\theta\le\theta_0$. Since the right side of (4.6) without its $O$-term is nondecreasing in $\theta$, (4.6) also holds with $\theta$ replaced by $\theta_0$. At $u=0.522$ we have $1-u/2=0.739$ and $\theta_0/0.739=0.161427\ldots<1/2$. Then
$$H(0.522)-H(\theta_0)-0.739\,H(\theta_0/0.739)=2.89\cdot10^{-6}>0.$$
Because the difference is small, $\theta_0/0.739$ must be used without rounding. By continuity the difference stays bounded below by a positive constant at a density within $1/m$ of $0.522$ for which $um$ is an integer. So (4.6) fails there once $m$ is large. Since $m=S(k,k)\ge k$, large $k$ means large $m$, giving a contradiction for every large enough $k$. Hence $\theta>\theta_0$, that is, $S(k,k)=m<8.3826\,k$.

Dividing by $k$ and letting $k\to\infty$ gives $\sigma\le8.3826$. By Lemma 4.2, $S(k,k)/k\le\sigma$ for every $k\ge1$, which gives the last statement. $\square$

Without its $O$-term, (4.6) holds at every $u$ of a grid of step $1/20000$ once $\theta\ge0.1192953$ (Section 6). This suggests that the Claim cannot give a constant much below $8.3826$. Dudley's bound is the case where the larger part is not used: comparing $\binom{m}{um}$ summed over $u$ with $\Phi_a(m)\Phi_b(m)$ gives $9.0886$.

### 4.4 Proof of Theorem 1.2

Theorem 1.2 states that the largest graph dimension of a direct sum of classes of graph dimension at most $a$ and $b$ equals $S(a,b)$. It also states that the limit $\sigma=\lim_{k\to\infty}S(k,k)/k$ exists with $4.770<\sigma\le8.3826$, and that $S(k,k)\le8.3826\,k$ for every $k\ge1$.

*Proof of Theorem 1.2.* The identity with $S(a,b)$ is Proposition 4.1. The existence of the limit is Lemma 4.2. The lower bound $\sigma>4.770$ is Theorem 4.3. The upper bound $\sigma\le8.3826$ and the bound on $S(k,k)$ for every $k\ge1$ are Theorem 4.4. $\square$

## 5. Open questions

With the exact Natarajan and Littlestone formulas of [18, 21], the worst case for two factors is now known up to lower-order terms for three of the four dimensions in the question of [9], and up to a constant factor for the graph dimension. The Natarajan and Littlestone dimensions are additive up to a constant. For the DS dimension with $a\le b$, the worst case is $2a+b$ to leading order, so the factor of smaller dimension counts twice. For the graph dimension, the worst case $S(a,b)$ is of order $a+b$, and for $a=b=k$ it is $(\sigma+o(1))k$, where we know $\sigma$ only to within $4.770<\sigma\le 8.3826$.

Two gaps remain for two factors. The first is the lower-order term of $M(a,b)$: is $M(a,b)=2a+b-\Theta(\sqrt a)$ for $a\le b$? With the parameters of Section 3.3, our construction loses $6n<6\sqrt a$: each factor spends $2n$ of its $a$ dimensions on the forbidden patterns, so $k=a-2n$ and the direct sum shatters $3k+e=2a+b-6n$ points. A cheaper way to forbid the patterns would raise the lower bound. Wang's values $M(1,b)=b+1$ and $M(2,b)=b+3$ for $b\ge2$ attain the upper bound $2a+b-1$, which makes $M(3,3)\in\{7,8\}$ [21] the first case to decide. The second gap is the value of $\sigma$. We do not know whether either of its two bounds is sharp. The lower bound uses one fixed shape of families, a Hamming ball together with random codewords and their deletions. The upper bound counts the larger part of each union and the trace of the other part separately. Varying the shape, or counting the two parts jointly, are natural next steps. In the unbalanced case, we ask whether $S(1,k)=2k+1$ for all $k$, which is known for $k\le 3$ [7].

Our theorems concern direct sums of two classes. For $r$ factors, the proof of Proposition 4.1 goes through with $r$-fold intersections in place of pairwise ones, since a point is hit exactly when every factor hits its pivot label. Their VC dimension is at most a constant times $(a_1+\dots+a_r)\log r$ [14, 20], this order occurs when all $a_i$ equal some $d\ge5$ [2, 8], and the leading constant is open. For the DS dimension we do not know the worst case for three or more factors.

## 6. Computations and formal proof

The proofs in Section 4 use two numbers that come from a finite computation of explicit formulas. The first is the constant $c$ of (4.2), the largest of the 6520 costs $c_j$. It is $c=0.0712469$, attained at $u=0.6094$ with $I_j=0.064581$ and $s_j=0.53350$, which gives $\alpha+\delta+c=0.4192469$. The second is the value $2.89\cdot10^{-6}$ at $\theta=1/8.3826$ and $u=0.522$ in the proof of Theorem 4.4, which can be checked with a calculator. The Python and C++ programs in [11] compute both numbers and the least $\theta=0.1192953$ discussed after Theorem 4.4.

Theorem 3.5 is also proved in Lean 4 (version 4.35.0-rc4 with Mathlib), using only the three standard axioms of Lean's classical logic: propositional extensionality, choice and quotient soundness. The formal statement reads: for all natural numbers $h,k,\varphi,e$ with $0<h$ and $k<h(\varphi-h)$ there are finite sets $X_1,X_2,Y$ and classes $\mathcal F\subseteq Y^{X_1}$, $\mathcal G\subseteq Y^{X_2}$ such that every set DS-shattered by $\mathcal F$ has at most $k+\varphi-1$ points, every set DS-shattered by $\mathcal G$ has at most $k+\varphi-1+e$ points, and $\mathcal F\otimes\mathcal G$ DS-shatters a set of $3k+e$ points. Pseudo-cubes and DS-shattering are defined as in Section 2. The formal proof takes $\ell=2^k+1$ labels and gives every subset of $[k]$ its own colour, with only the $\varphi$-element subsets forbidden. This is the class of Section 3.2 for one choice of $\ell$ and $\chi$. Lemma 3.1, Proposition 3.2, the arithmetic of Theorem 1.1 and Section 4 are outside the formal proof.

All programs and the formal proof are in the folder `direct-sum-dimensions` of [11], whose README gives one command per check.

**AI use.** Language models of Anthropic did the mathematical work, wrote the programs and wrote the text. Claude Opus 5.5 surveyed the earlier work and reduced the graph-dimension question to intersections of two set families. Claude Opus 5.6 found the construction of Section 3.2 and its proof, wrote the Lean 4 proof of Theorem 3.5, and found the random construction of Theorem 4.3, a first form of the counting bound of Theorem 4.4 and the identification with Dudley's function. Claude Opus 5.5 improved the constant of Theorem 4.4, completed the proof of Theorem 4.3 and wrote the two programs that compute the constants of Section 4. Claude Opus 5.6 turned notes into first versions of the sections of this paper. Claude Opus 5.5 assembled and revised the text and wrote the Chinese copy. A separate Claude Opus 5.6 agent recomputed the numbers with its own programs and checked the proofs. Claude Opus 5.6 refereed an earlier version of the English and Chinese PDFs by hand, in a separate session that held only these two files, and proposed the explicit parameters of Section 4.2 and the proof that Lemma 3.3 is sharp. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[1] N. Brukhim, D. Carmon, I. Dinur, S. Moran and A. Yehudayoff, *A characterization of multiclass learnability*, in: 63rd IEEE Symposium on Foundations of Computer Science (FOCS 2022), 943–955.

[2] G. Csikós, N. H. Mustafa and A. Kupavskii, *Tight lower bounds on the VC-dimension of geometric set systems*, Journal of Machine Learning Research 20 (2019), paper 81.

[3] A. Daniely, S. Sabato, S. Ben-David and S. Shalev-Shwartz, *Multiclass learnability and the ERM principle*, Journal of Machine Learning Research 16 (2015), 2377–2404.

[4] A. Daniely and S. Shalev-Shwartz, *Optimal learners for multiclass problems*, in: Proceedings of the 27th Conference on Learning Theory (COLT 2014), PMLR 35, 287–316.

[5] P. Dewasurendra, *Collisions govern direct-sum learning*, preprint, 11 August 2026, Zenodo, doi:10.5281/zenodo.21881509.

[6] R. M. Dudley, *A course on empirical processes*, in: École d'Été de Probabilités de Saint-Flour XII–1982, Lecture Notes in Mathematics 1097, Springer, 1984, 1–142.

[7] R. M. Dudley, *Notes on empirical processes*, MaPhySto Lecture Notes 4, Aarhus, 1999.

[8] D. Eisenstat and D. Angluin, *The VC dimension of k-fold union*, Information Processing Letters 101 (2007), 181–184.

[9] S. Hanneke, S. Moran and T. Waknine, *Open problem: direct sums in learning theory*, in: Proceedings of the 37th Conference on Learning Theory (COLT 2024), PMLR 247, 5325–5329.

[10] S. Hanneke, S. Moran and T. Waknine, *List sample compression and uniform convergence*, preprint, arXiv:2403.10889v3, 21 March 2026.

[11] Z. Lin, *math-conjecture-blitz: proofs and counterexamples for open conjectures*, software repository, folder `direct-sum-dimensions`, https://github.com/oscar030406/math-conjecture-blitz, commit 2136bb9, archived on Zenodo, doi:10.5281/zenodo.24593180.

[12] M. More, A. Das and D. Gupta, *A rate separation for agnostic direct sums*, preprint, arXiv:2608.06951v1, 7 August 2026.

[13] B. K. Natarajan, *On learning sets and functions*, Machine Learning 4 (1989), 67–97.

[14] Omar, *Direct sums in learning theory: exact multiplicativity of minimal list size, sharp Daniely–Shwartz bounds, and super-linear graph-dimension and uniform-convergence scaling*, preprint, 7 December 2026, GitHub repository omar7550/ml-optimization-frontiers, commit 7dcb053, folder `hanneke-moran-waknine-colt2024-direct-sums`.

[15] C. Pabbaraju, *The optimal sample complexity of multiclass and list learning*, preprint, arXiv:2604.24749v5, 3 November 2026.

[16] N. Sauer, *On the density of families of sets*, Journal of Combinatorial Theory, Series A 13 (1972), 145–147.

[17] S. Shelah, *A combinatorial problem; stability and order for models and theories in infinitary languages*, Pacific Journal of Mathematics 41 (1972), 247–261.

[18] Y. Shmalo, *Natarajan dimension of products via one-point fibers*, preprint, Zenodo, doi:10.5281/zenodo.24712737, 1 December 2026.

[19] Y. Shmalo, *A sharp lower bound for DS dimension under products and a counterexample to a stated product inequality*, preprint, Zenodo, doi:10.5281/zenodo.24720212, 1 December 2026.

[20] A. van der Vaart and J. A. Wellner, *A note on bounds for VC dimensions*, in: High Dimensional Probability V: The Luminy Volume, IMS Collections 5 (2009), 103–107, doi:10.1214/09-IMSCOLL508.

[21] M. Wang, *When learning tasks meet: direct sums for risk, list width, and dimension*, preprint, 10 December 2026, GitHub repository Lixiaoyiao/learning-theory-lean, commit 24f3934, file `papers/01_direct_sums_learning_theory.pdf`.
