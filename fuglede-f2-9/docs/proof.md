---
title: Spectral sets tile the nine-dimensional binary vector space
author: Zexin Lin
date: "28 November 2026, revised 25 December 2026"
header-includes:
  - \usepackage{needspace}
  - \AddToHook{env/longtable/before}{\needspace{18\baselineskip}}
abstract: |
  Fuglede's conjecture in the group $\mathbb F_2^9$ says that a nonempty subset is spectral if and only if it tiles the group by translation. Ferguson and Iosevich proved that every tile is spectral and that every spectral set tiles unless it has 64 points. We prove that every 64-point spectral set tiles. This completes the proof of the conjecture in $\mathbb F_2^9$. If all linear evaluation words on the set have weights divisible by eight, a three-dimensional subspace is a complement. In general a nonlinear complement can be necessary, by an example of Ferguson and Iosevich. The proof splits by the contraction rank of the cubic moment tensor of the set, which is 0, 3, 5, 6, 7, 8 or 9. Ranks zero and three reduce to a theorem on 64-point sets in eight dimensions. This theorem also settles the case of four equal fibers that Ferguson and Iosevich left open at rank three. The proof of this theorem and the cases of ranks seven, eight and nine use the classification of Boolean cubic forms by Khoruzhii, Gelß and Pokutta. Several steps are exact finite enumerations, which programs in the accompanying repository repeat, and Lean 4 checks three auxiliary lemmas. The proof uses reductions from the preprint arXiv:2610.30712v1 of Ferguson and Iosevich.
---

## 1. Introduction

A nonempty set $E\subset\mathbb F_2^d$ *tiles* if there is a set $T$ such that every point of $\mathbb F_2^d$ has exactly one representation $e+t$ with $e\in E$ and $t\in T$. We write $E\oplus T=\mathbb F_2^d$ and call $T$ a *complement* of $E$. The set $E$ is *spectral* if there is a set $X$ of frequencies whose characters $x\mapsto(-1)^{\lambda\cdot x}$, $\lambda\in X$, form an orthogonal basis of the complex functions on $E$. Then $|X|=|E|$, and $(E,X)$ is a *spectral pair* with *spectrum* $X$. Fuglede's conjecture [5] in this setting says that the nonempty spectral subsets of $\mathbb F_2^d$ are exactly the tiles. See the introduction of [1] for its history.

Ferguson and Iosevich proved the conjecture in $\mathbb F_2^8$ [1, 3]. In $\mathbb F_2^9$ they proved that every tile is spectral, that every spectral set has a power of two as its size, and that every spectral set whose size is not 64 tiles by a linear subspace [1, Thm. 1.2]. For 64 points they proved tiling under further conditions, among them a cubic rank three with unequal fibers [1, §6]. In a later paper they constructed a 64-point spectral tile in $\mathbb F_2^9$ without a subspace complement [2]. Goyal gave a related example [4], which [2, Appendix A] compares with theirs.

**Theorem 1.1.** Every spectral set $E\subset\mathbb F_2^9$ with 64 points tiles $\mathbb F_2^9$. If all linear evaluation words on $E$ have weights divisible by eight, then $E$ has a three-dimensional linear subspace as a complement.

**Corollary 1.2.** A nonempty subset of $\mathbb F_2^9$ is spectral if and only if it tiles $\mathbb F_2^9$.

*Proof.* Combine Theorem 1.1 with [1, Thm. 1.2]. $\square$

A nonlinear complement can be necessary. The example of [2] has 512 complements, eight of them through zero, and none of them is a subspace. Its cubic moment tensor has contraction rank six (Example 2.8).

**The case split.** After translations and the reductions of [1] in Lemma 2.2, the cubic moment tensor $T_E$ of §2.2 is an alternating trilinear form on the frequency space. Its contraction rank $\rho$ is the codimension of its radical. By Lemma 2.7, $\rho$ is one of $0,3,5,6,7,8,9$. Table 1 lists where each value is treated.

| $\rho$ | Proof | Complement |
|---:|---|---|
| 0 | Proposition 3.2, from Theorem 3.1 | three-dimensional subspace |
| 3 | [1, §§6.5–6.11] and Proposition 3.4 | eight points |
| 5 | Theorem 8.1 | eight points |
| 6 | Theorem 9.1 | eight points, a subspace need not exist [2] |
| 7, 8 | Theorem 10.1, with Proposition 8.2 for one type | three-dimensional subspace |
| 9 | Theorem 11.1 | three-dimensional subspace |

Table: The cases of the proof.

Rank zero means that $E$ is triply even (Lemma 2.5). The central step is Theorem 3.1 in eight dimensions: a triply even 64-point set with a missing difference direction and at least 37 mutually orthogonal characters has a plane complement. Its proof in §§4–6 projects the set to seven dimensions, classifies the projection with the classification of cubic forms [6, 7], enumerates all ways to lift the projection back and bounds the orthogonal families on the lifts that remain. Ranks five to nine use the critical map of Lemma 2.6, a quadratic map with known polar form whose zero set contains the spectrum.

**Results used from [1].** The proof uses the following results of the preprint [1], version 1. Lemmas 2.2 and 2.3 and §3.2 state them in the form used here.

- Thm. 1.2: the cardinalities other than 64 and the converse direction.
- Thm. 2.4 with the first paragraph of §6: a 64-point spectral pair in which one member has proper affine span.
- Lem. 6.1 and Thm. 6.3: a period of one member.
- Thm. 6.4 and Cor. 6.5: a four-point hyperplane section, and more generally a section of size $4$ modulo $8$ that a plane of translations preserves.
- Cor. 6.11: the half-density lemma in seven dimensions.
- §§6.5–6.11, with Thm. 6.8: the rank-three label model, and the proof of all its cases except four equal fibers.

**Computations and formal proofs.** Several steps are exact finite computations: the classification in §4, the lift enumeration in §5, the subspace bounds in §6, the finite configurations in §7.1, the arrays in §§8–9, the slice enumeration in §10 and the parity flats and fiber tests in §11. The text describes each computation so that it can be implemented again. Programs that repeat them, with their data, are in the folder `fuglede-f2-9` of the repository [9], whose README gives the command and the expected output for each section. They use the first 348 rows of the catalogue [7], stored in the repository. Lean 4 checks three auxiliary statements: the four-bit code bound in §6, the nonzero corners of Lemma 9.2 and the centered third moment in Lemma 10.2.

**Organization.** Section 2 collects notation and facts about spectral pairs, the cubic moment and the critical map. Section 3 proves the ranks zero and three from Theorem 3.1, which §§4–6 prove. Section 7 proves two tiling criteria and a property of tiles without subspace complements. Sections 8–11 treat the ranks five, six, seven and eight, and nine. Section 12 assembles the proof of Theorem 1.1.

## 2. Preliminaries

This section fixes notation and proves the facts that all later sections use.

### 2.1 Spectral pairs

We write $V$ for the frequency space and $V^*$ for the point space. Both are $\mathbb F_2^9$, paired by the dot product, and a spectral pair $(E,X)$ has $E\subset V^*$ and $X\subset V$. A frequency $a$ acts on points by $a\cdot x$, which we also write $a(x)$. For a set $A$ in either space and a vector $v$ in the other, put
$$
 W_A(v)=\sum_{a\in A}(-1)^{a\cdot v},\qquad \operatorname{wt}_A(v)=|\{a\in A:a\cdot v=1\}|,
$$
so $W_A(v)=|A|-2\operatorname{wt}_A(v)$. The *word* of $v$ on $A$ is the binary vector of its values on $A$, and $\operatorname{wt}_A(v)$ is the weight of this word. The same notation applies in other dimensions. A set is *triply even* if all its linear evaluation words have weights divisible by eight. A *plane* is a two-dimensional linear subspace. A *missing direction* of $A$ is a nonzero vector outside $A+A$. A vector $p\ne0$ is a *period* of $A$ if $A+p=A$. Characters with frequencies $a,b$ are *orthogonal* on $A$ if $W_A(a+b)=0$.

For a 64-point spectral pair the character matrix $((-1)^{x\cdot e})_{e\in E,\,x\in X}$ is a Hadamard matrix of order 64. Its rows are orthogonal as well as its columns. Column orthogonality says that $W_E$ vanishes on $(X+X)\setminus\{0\}$, and row orthogonality says that $W_X$ vanishes on $(E+E)\setminus\{0\}$. In particular $(X,E)$ is again a spectral pair, so every result below also applies to $(X,E)$ when $(X,E)$ satisfies its hypotheses. Translating either member multiplies rows or columns by signs. Hence translates of spectral pairs are spectral pairs, and translation does not change whether a set tiles.

**Lemma 2.1 (support test).** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$, and let $T$ be a set of eight points with $W_X(t+t')\ne0$ for all distinct $t,t'\in T$. Then $E\oplus T=\mathbb F_2^9$. In particular, a three-dimensional subspace complements $E$ when $W_X$ is nonzero at its seven nonzero vectors.

*Proof.* If $e+t=e'+t'$ with $t\ne t'$, then $t+t'=e+e'$ is a nonzero difference of $E$, where $W_X$ vanishes. Hence the eight translates $E+t$ are disjoint, and together they have $8\cdot64=512$ points. $\square$

**Lemma 2.2 (reductions of [1]).** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$.

(a) If $E$ or $X$ lies in an affine hyperplane, both members have three-dimensional subspace complements [1, §6, first paragraph, with Thm. 2.4].

(b) If one member has a period, that member has a three-dimensional subspace complement and the other member tiles [1, Lem. 6.1 and Thm. 6.3].

(c) Suppose both members affinely span. If one member has an affine hyperplane section with four points, or an affine hyperplane section $B$ with $|B|\equiv4\pmod8$ and $B+P=B$ for a plane $P$, then both members have three-dimensional subspace complements [1, Thm. 6.4 and Cor. 6.5].

**Lemma 2.3 (half-density lemma [1, Cor. 6.11]).** Let $B\subset\mathbb F_2^7$ be a triply even set of 64 points. If more than 32 characters are mutually orthogonal on $B$, then $B+t=\mathbb F_2^7\setminus B$ for some $t$, so the line $\{0,t\}$ complements $B$.

We call a 64-point spectral pair $(E,X)$ *normalized* if $0\in X$ and $X$ spans $V$. We call it *reduced* if it is normalized in both directions, so $0\in E$ and $E$ spans $V^*$ as well, and neither member has an affine hyperplane section with four points. By Lemma 2.2 and translation, the tiling statement of Theorem 1.1 follows once it holds for reduced pairs.

**Lemma 2.4.** Let $(E,X)$ be normalized.

(i) For distinct $x,x'\in X$ we have $\operatorname{wt}_E(x+x')=32$. Thus the nonzero members of $X$ have weight 32 on $E$, and the words of two distinct ones meet in 16 positions.

(ii) Every affine evaluation word on $E$ has weight divisible by four, and two affine evaluation words on $E$ meet in an even number of positions.

(iii) If the pair is reduced, every nonconstant affine function on $E$ takes each of its two values at least eight times.

The same holds with $E$ and $X$ exchanged when the exchanged pair is normalized.

*Proof.* Part (i) is column orthogonality together with $0\in X$. Choose a basis $x_1,\dots,x_9$ of $V$ in $X$ and let $c_i$ be the word of $x_i$. By inclusion and exclusion, the weight of $c_{i_1}+\dots+c_{i_k}$ is
$$
 \sum_{\emptyset\ne J\subseteq\{i_1,\dots,i_k\}}(-2)^{|J|-1}\Bigl|\bigcap_{j\in J}c_j\Bigr| .
$$
By (i) the terms with $|J|=1,2$ are $32$ and $-32$, and all other terms are divisible by four. This proves the first claim of (ii) for linear words. An affine word is a linear word or its complement, and $64$ is divisible by four. Two affine words $c,c'$ meet in $(\operatorname{wt}c+\operatorname{wt}c'-\operatorname{wt}(c+c'))/2$ positions, which is even because $c+c'$ is again an affine word. For (iii), the two level sets of a nonconstant affine function are affine hyperplane sections of $E$. Their sizes are nonzero because $E$ spans, divisible by four by (ii) and different from four in a reduced pair. $\square$

### 2.2 The cubic moment

For a set $E\subset V^*$ and frequencies $a,b,c$ put
$$
 T_E(a,b,c)=\sum_{e\in E}(a\cdot e)(b\cdot e)(c\cdot e)\pmod2 .
$$
If $(E,X)$ is normalized, Lemma 2.4(ii) gives $T_E(a,a,b)=0$, so $T_E$ is an alternating trilinear form. Its *radical* is $R=\{a:T_E(a,b,c)=0\text{ for all }b,c\}$, and its *contraction rank* is $\rho=9-\dim R$, the rank of the linear map $a\mapsto T_E(a,\cdot,\cdot)$. In the classification [6] this is the natural dimension of the form.

**Lemma 2.5.** Let $(E,X)$ be normalized.

(i) $T_{E+t}=T_E$ for every point $t$.

(ii) Let $x_1,\dots,x_9$ be a basis of $V$ in $X$, and write a frequency as $s=\sum_is_ix_i$. Then [1, §6.5]
$$
 q_E(s):=\frac{\operatorname{wt}_E(s)}4\bmod2=\sum_{i<j<k}T_E(x_i,x_j,x_k)\,s_is_js_k .
$$

(iii) $E$ is triply even if and only if $T_E=0$.

*Proof.* (i) Expanding $(a\cdot(e+t))(b\cdot(e+t))(c\cdot(e+t))$ and summing over $e$ gives $T_E(a,b,c)$ plus terms that contain a factor $\sum_e(a\cdot e)(b\cdot e)$, $\sum_e a\cdot e$ or $|E|=64$. These factors are even by Lemma 2.4(ii). (ii) Divide the formula in the proof of Lemma 2.4 by four. The terms with $|J|=1,2$ become $\pm8$. The terms with $|J|=3$ become the sizes of triple intersections, which are $T_E(x_i,x_j,x_k)$ modulo two, and the terms with $|J|\ge4$ are even. Part (iii) follows because the squarefree monomials are linearly independent functions. $\square$

**Lemma 2.6 (critical map).** Let $(E,X)$ be normalized. There is a map $G:V\to V^*$ with
$$
 G(0)=0,\qquad G(x)=0\ \ (x\in X),\qquad G(x+y)+G(x)+G(y)=T_E(x,y,\cdot),\qquad q_E(x)=G(x)\cdot x .
$$

(i) $G(x)\cdot r=0$ for all $x\in V$ and $r\in R$.

(ii) Choose linear coordinates on $V$ in which $T_E(e_i,e_j,e_k)$ is the coefficient of $x_ix_jx_k$ in a homogeneous squarefree cubic $p_0$, and let $Q_0=(D_1p_0,\dots,D_9p_0)$ with $D_ip_0(x)=p_0(x+e_i)+p_0(x)$. Then $G(x)=Q_0(x)+Ax$ for a linear map $A:V\to V^*$, and $q_E(x)=p_0(x)+x\cdot Ax$.

*Proof.* In the basis of Lemma 2.5(ii), let $G(x)$ have the coordinates $D_iq_E(x)=q_E(x+x_i)+q_E(x)$. For $x\in X$ the frequencies $x$ and $x+x_i$ are zero or sums of two distinct members of $X$, so their weights on $E$ are 0 or 32 by Lemma 2.4(i). Hence $D_iq_E(x)=0$. For a monomial, $D_i(s_is_js_k)=s_js_k$, and $D_l(s_is_js_k)=0$ when $l\notin\{i,j,k\}$. Thus $G$ is a quadratic map with $G(0)=0$ and polar form $T_E(x,y,\cdot)$, and $G(x)\cdot x$ counts each monomial of $q_E$ three times. For (i), the function $x\mapsto G(x)\cdot r$ with $r\in R$ has zero polar form, so it is linear, and it vanishes on the spanning set $X$. For (ii), $Q_0$ is a quadratic map with the same polar form and $Q_0(0)=0$, so $G-Q_0$ is linear, and $Q_0(x)\cdot x=3p_0(x)=p_0(x)$. $\square$

**Lemma 2.7.** A nonzero alternating trilinear form over $\mathbb F_2$ has contraction rank at least three and different from four. Hence in a normalized pair $\rho\in\{0,3,5,6,7,8,9\}$. In the catalogue [7] the forms of natural dimension $3,5,6,7,8,9$ occupy $1,1,3,6,20,317$ rows.

*Proof.* The form induces a nondegenerate alternating form on $V/R$, which needs three independent vectors. On a four-dimensional space $Y$, fix a nonzero alternating four-form $\Omega$. The map $w\mapsto\Omega(w,\cdot,\cdot,\cdot)$ is injective from $Y$ to the four-dimensional space of alternating three-forms, so every three-form is $\Omega(w,\cdot,\cdot,\cdot)$ for some $w$. Then $w$ lies in its radical. $\square$

Table 2 lists the 31 rows of [7] of natural dimension at most eight, which §§4 and 10 use. Rows and variable indices are counted from one, and 123 means $x_1x_2x_3$.

| Row | Cubic representative |
|---:|---|
| 1 | 123 |
| 2 | 123 + 345 |
| 3 | 123 + 156 + 234 + 246 + 345 |
| 4 | 123 + 456 |
| 5 | 123 + 156 + 345 |
| 6 | 123 + 145 + 167 |
| 7 | 123 + 145 + 167 + 357 |
| 8 | 123 + 156 + 234 + 246 + 345 + 367 |
| 9 | 123 + 345 + 567 |
| 10 | 123 + 145 + 167 + 246 + 357 |
| 11 | 123 + 167 + 246 + 357 |
| 12 | 123 + 145 + 178 + 246 |
| 13 | 123 + 345 + 678 |
| 14 | 123 + 145 + 168 + 246 + 257 + 356 + 456 |
| 15 | 123 + 145 + 168 + 246 + 257 |
| 16 | 123 + 178 + 345 + 567 |
| 17 | 123 + 145 + 257 + 258 + 268 + 348 + 467 |
| 18 | 123 + 145 + 457 + 678 |
| 19 | 123 + 145 + 168 + 267 + 347 |
| 20 | 123 + 145 + 258 + 347 + 368 + 567 |
| 21 | 123 + 145 + 178 + 246 + 258 + 347 |
| 22 | 123 + 145 + 268 + 347 |
| 23 | 123 + 145 + 167 + 178 + 258 + 267 + 347 + 356 |
| 24 | 123 + 145 + 167 + 246 + 257 + 267 + 368 |
| 25 | 123 + 145 + 168 + 256 + 347 |
| 26 | 123 + 145 + 246 + 468 + 578 |
| 27 | 123 + 145 + 278 + 356 + 467 |
| 28 | 123 + 145 + 258 + 356 + 478 + 567 |
| 29 | 123 + 145 + 178 + 246 + 258 + 347 + 356 + 456 |
| 30 | 123 + 145 + 257 + 278 + 368 + 467 |
| 31 | 123 + 145 + 168 + 258 + 267 + 347 |

Table: Rows 1–31 of the catalogue [7].

**Example 2.8.** Ferguson and Iosevich list a 64-point tile $E$ and its spectrum $X$ in [2, ancillary file `example.json`]. Both contain zero, and $X$ spans $V$. In the integer encoding of that file, take the frequencies $1,20,34,11,22,39,64,128,256$ as a basis $e_1,\dots,e_9$ of $V$. Summing the products of the three evaluations over the 64 points of $E$ gives $T_E(e_i,e_j,e_k)=1$ exactly for $\{i,j,k\}=\{1,2,3\}$ and $\{4,5,6\}$. Hence $p_0=x_1x_2x_3+x_4x_5x_6$ in Lemma 2.6(ii), the radical $R$ is spanned by $e_7,e_8,e_9$, and $\rho=6$. Solving $Ax=Q_0(x)$ for $x$ in a basis of $V$ inside $X$ gives the critical map
$$
 G(x)=\bigl(x_2x_3+x_2+x_3+x_5+x_6,\ x_1x_3+x_6,\ x_1x_2+x_2+x_4+x_5,\ x_5x_6,\ x_4x_6,\ x_4x_5+x_4,\ 0,\ 0,\ 0\bigr)
$$
in the dual basis. Its last three entries vanish, as Lemma 2.6(i) requires, and its zero set is exactly $X$. An eight-point set $T$ complements $E$ exactly when $(T+T)\cap(E+E)=\{0\}$, and this criterion gives the eight complements of $E$ that contain zero.

## 3. Ranks zero and three

This section proves Theorem 1.1 at the ranks zero and three. It uses the following theorem, which §§4–6 prove.

**Theorem 3.1.** Let $Q\subset\mathbb F_2^8$ be a triply even set of 64 points with a missing direction. If at least 37 characters are mutually orthogonal on $Q$, then a plane complements $Q$.

### 3.1 Rank zero

**Proposition 3.2.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ such that $E$ is triply even and affinely spans $V^*$. Then a three-dimensional subspace complements $E$.

*Proof.* Translate $E$ to contain zero. By Lemma 2.4 for the exchanged pair, all words on $X$ have weights divisible by four, so all $W_X(l)=64-2\operatorname{wt}_X(l)$ are divisible by eight. Suppose first that $|W_X(l)|\le8$ for all $l\ne0$. Parseval's identity $\sum_lW_X(l)^2=512\cdot64$ then gives at least $(512\cdot64-64^2)/8^2=448$ points $l\ne0$ with $W_X(l)\ne0$. These points are not differences of $E$, so $|E+E|\le512-448=64$. As $0\in E$, we have $E\subseteq E+E$, so $E=E+E$ is a six-dimensional subspace, and any complementary three-dimensional subspace complements $E$.

Otherwise choose $l\ne0$ with $|W_X(l)|\ge16$. Then $l$ is a missing direction of $E$, so the projection $\pi$ along $l$ is injective on $E$. Its image $Q$ is a 64-point set in $V^*/\langle l\rangle\cong\mathbb F_2^8$. The characters of the quotient are the frequencies $a$ with $a\cdot l=0$, and their words on $Q$ are their words on $E$. Hence $Q$ is triply even. At least $(64+|W_X(l)|)/2\ge40$ members of $X$ take the same value at $l$. Translate this family by one of its members. The translated frequencies vanish at $l$ and their differences are unchanged, so they give at least 40 characters orthogonal on $Q$.

The identity
$$
 \sum_kW_X(k)W_X(k+l)=512\,W_X(l)
$$
holds for every set $X$: expand both factors and sum over $k$ first. The terms $k=0$ and $k=l$ contribute $128\,W_X(l)$, so some $k\notin\{0,l\}$ has $W_X(k)W_X(k+l)\ne0$. Then neither $k$ nor $k+l$ is a difference of $E$, and $\pi(k)$ is a missing direction of $Q$. Theorem 3.1 gives a plane $P$ that complements $Q$. Its inverse image $\pi^{-1}(P)$ is a three-dimensional subspace that complements $E$. $\square$

For a reduced pair, $T_E=0$ means that $E$ is triply even (Lemma 2.5), so Proposition 3.2 proves Theorem 1.1 at rank zero.

**Example 3.3.** Ferguson and Iosevich give a 64-point spectral pair in which both members are triply even [1, ancillary file `triply_even_both_fully_filtered_stress.json`]. Write points as binary masks in their coordinate order, so that the sum of two masks is their bitwise exclusive or. The spectrum has $W_X=48,-16,-16$ at the masks $14$, $98$ and $14+98=108$. Along $l=14$ the larger family has $(64+48)/2=56$ characters, and $k=98$ gives the missing direction $\pi(98)$ of $Q$. In the quotient the images of $98$ and $290$ span a plane complement. Its inverse image is $T=\{0,14,98,108,290,300,320,334\}$, and the 512 sums $e+t$ with $e\in E$ and $t\in T$ are distinct.

### 3.2 Rank three

**Proposition 3.4.** Let $(E,X)$ be a reduced pair with $\rho=3$. Then $E$ tiles.

*Proof.* Ferguson and Iosevich treat this case in [1, §§6.5–6.11]. After translations and a change of coordinates they show that $E$ tiles or that the following four-fiber model holds [1, §6.8]. In frequency coordinates $(u,z)\in\mathbb F_2^3\times\mathbb F_2^6$,
$$
 X=\bigcup_{i=0}^3\{a_i\}\times A_i,\qquad (a_0,a_1,a_2,a_3)=(0,e_1,e_2,e_3),\qquad q_E(u,z)=u_1u_2u_3 .
$$
They prove that a three-dimensional subspace complements $E$ unless $|A_0|=|A_1|=|A_2|=|A_3|=16$ [1, Thm. 6.8], and they leave this uniform case open [1, §6.12].

In the uniform case let $l$ be one of the four points $(001,0)$, $(010,0)$, $(100,0)$, $(111,0)$, where the first block pairs with $u$. Then
$$
 W_X(l)=16\sum_{i=0}^3(-1)^{a_i\cdot l}=\pm32 .
$$
As in the proof of Proposition 3.2, $l$ is a missing direction of $E$, and the projection along $l$ maps $E$ to a 64-point set $Q\subset\mathbb F_2^8$. The three fibers $\{a_i\}\times A_i$ on which $a_i\cdot l$ takes the majority value hold 48 members of $X$. Translated by one of them, as in the proof of Proposition 3.2, they vanish at $l$ and give 48 characters orthogonal on $Q$. A frequency $(u,z)$ with $(u,z)\cdot l=0$ has $u\ne111$, because $111$ pairs to one with each of the four choices of $l$. Hence $q_E(u,z)=0$ there, and $Q$ is triply even. The identity in the proof of Proposition 3.2 gives a missing direction of $Q$. Theorem 3.1 gives a plane that complements $Q$, and its inverse image is a three-dimensional subspace that complements $E$. $\square$

Ferguson and Iosevich use the line through $(111,0)$ [1, §6.12].

## 4. The seven-dimensional image

This section and the next two prove Theorem 3.1. Here we project $Q$ along a missing direction and classify the image up to affine equivalence (Proposition 4.1). Section 5 enumerates the ways to lift each image back to eight dimensions, and §6 bounds the orthogonal families on the lifts that remain.

Choose coordinates on $\mathbb F_2^8$ in which the missing direction is the last unit vector. Projection along it is injective on $Q$, so $Q$ is a graph
$$
 Q=\{(y,u(y)): y\in B\},\qquad B\subset\mathbb F_2^7,
$$
for a function $u:B\to\mathbb F_2$. The characters of $\mathbb F_2^7$ are the frequencies of $\mathbb F_2^8$ with last bit zero, and their words on $B$ are their words on $Q$. Hence $B$ is a triply even set of 64 points. If $B+t=\mathbb F_2^7\setminus B$ for some $t$, the inverse image of $\langle t\rangle$ is a plane that complements $Q$. It remains to treat the sets $B$ without such a translation.

**Proposition 4.1.** Let $B\subset\mathbb F_2^7$ be a triply even set of 64 points such that no translate $B+t$ equals $\mathbb F_2^7\setminus B$. Then $B$ is affinely equivalent to $B_0\times\mathbb F_2^{7-d}$ for one of the eight sets $B_0\subset\mathbb F_2^d$ in Table 4.

*Proof.* The Boolean polynomial $f=1_B$ has degree at most three. Indeed, triple evenness makes the pair intersections of evaluation words divisible by four and the triple intersections even, by the weight formula in the proof of Lemma 2.4. Thus every monomial of degree at most three has an even sum over $B$, and so has the constant. By Boolean inversion the coefficient of the squarefree monomial indexed by $I$ in $f$ is $\sum_{y\in B}\prod_{j\notin I}(1+y_j)\bmod2$, which vanishes when $|I|\ge4$. The phase $F=(-1)^f$ is balanced, and its unnormalized Walsh coefficients are divisible by 32: at nonzero frequencies they equal $-2W_B$.

The support of the transform of a phase consists of the frequencies with nonzero coefficients. By Fourier inversion, a translation $t$ interchanges $B$ with $\mathbb F_2^7\setminus B$ exactly when $a(t)=1$ for every frequency $a$ in the support. Equivalently, the affine span of the support omits zero. Every balanced phase of degree at most two has such a translation. For a quadratic $f$, the difference $f(y+t)+f(y)$ is constant when $t$ lies in the polar radical $H$, and it is a nonconstant affine function otherwise. If the constant were zero for all $t\in H$, grouping the products $F(y)F(y')$ by $y+y'$ would give $(\sum_yF(y))^2=128|H|$, contrary to balance.

It remains to treat cubic $f$. Its cubic part corresponds to an alternating three-form. Rows 1–11 of Table 2 give the nonzero types of natural dimension at most seven, extended by zero coordinates. For each row fix the representative cubic $p$ and add every squarefree quadratic correction. There are 21 quadratic coefficients. Translating $p$ by $t$ adds $\sum_it_iq_i$ to their vector, where $q_i$ is the quadratic part of $D_ip$. As $t$ varies, these additions run through the whole span of the $q_i$, so it suffices to enumerate a binary linear complement of that span. An arbitrary affine correction still has to be allowed. Adding a linear function translates the Walsh support, and adding a constant changes all signs. Neither changes divisibility of the Walsh coefficients by 32, so we test divisibility before these changes. Table 3 counts the quadratic representatives that pass, with translations already removed. Rows 3, 4 and 6–11 give none.

The sections $x_i=x_j=1$ give necessary conditions. Divisibility of the phase transform by 32 makes the size of $\{f=1\}\cap\{x_i=x_j=1\}$ divisible by four, as one sees by expanding the two coordinate indicators in characters. On the five free bits, half of this size modulo two is an affine function of the quadratic correction coefficients. Indeed the product of two correction monomials has degree at most four on five bits and so an even sum, and their cross term in the weight formula vanishes modulo four. The program solves these necessary affine equations first and then checks all Walsh coefficients.

| Row of [7] | (support size, affine dimension, number of representatives) |
|---:|---|
| 1 | $(8,3,1)$, $(10,4,105)$, $(16,5,1470)$ |
| 2 | $(13,5,10)$, $(16,5,6)$, $(16,6,30)$ |
| 5 | $(16,6,7)$ |

Table: Cubic phases on $\mathbb F_2^7$ with Walsh coefficients divisible by 32, by the support of the transform.

Let a representative have support $S$. A linear correction $l$ translates the support to $S+l$. The new phase is balanced exactly when $l\notin S$, and it has no translation to its negative exactly when $l\in\operatorname{aff}S$, because then zero lies in the new affine span. For each such $l$ the new support spans a linear space of dimension $d=\dim\operatorname{aff}S$. Hence $B$ is the inverse image of a set $B_0\subset\mathbb F_2^d$ of half size. We enumerate these corrections and both constant signs. Identification up to affine equivalence leaves the eight sets of Table 4. To identify two sets, the program extends a map on a frequency basis of the $d$-space one basis vector at a time, and it tests the signed Walsh values on the current span after each step. Besides the linear change of frequency it allows multiplication by a character, which accounts for translation in point space. Agreement on the full space implies affine equivalence by Fourier inversion. $\square$

In Table 4 a point mask encodes $B_0$ as $\sum_{x\in B_0}2^x$ in hexadecimal, with the first coordinate of $x$ as the low bit. The index counts from zero within each row of [7]. The image is $B=B_0\times\mathbb F_2^{7-d}$.

| Row, index | $d$ | Point mask | Row, index | $d$ | Point mask |
|---|---:|---|---|---:|---|
| 1, 0 | 4 | d878 | 2, 2 | 5 | 9ec4a26e |
| 1, 1 | 5 | edb86530 | 2, 3 | 6 | 5d52ada2ada2ada2 |
| 2, 0 | 5 | 80dadada | 5, 0 | 6 | 8eee9c0c0666be2e |
| 2, 1 | 5 | 8f2ad52a | 5, 1 | 6 | db44c9a653cceb84 |

Table: The eight images $B_0$ of Proposition 4.1.

**Lemma 4.2.** If $B$ comes from row and index $(2,0)$ or $(2,2)$ of Table 4, then at most 32 characters are mutually orthogonal on $Q$.

*Proof.* We first show that at most four characters are mutually orthogonal on $B_0\subset\mathbb F_2^5$. Translate a family so that it contains zero. The other members then lie among the frequencies $a\ne0$ with $W_{B_0}(a)=0$, and their pairwise differences also have this property. There are 18 and 15 such frequencies, respectively, and a direct check finds no four of them whose six pairwise differences are also among them. Families of four exist, for example $\{0,31,22,12\}$ and $\{0,31,27,4\}$. On $B=B_0\times\mathbb F_2^2$ we have $W_B(a,c)=4W_{B_0}(a)$ when $c=0$ and $W_B(a,c)=0$ otherwise. Hence an orthogonal family on $B$ has at most four members with each value of $c$, and at most sixteen in all. For two characters of $Q$ with the same last frequency bit, orthogonality on $Q$ is orthogonality on $B$ of their first seven bits. Hence at most 32 characters are orthogonal on $Q$. $\square$

## 5. Graph lifts

This section treats the six images of Table 4 other than $(2,0)$ and $(2,2)$. For each of them it enumerates the functions $u$ with a triply even graph $Q$ and removes the graphs that two short tests already settle (Proposition 5.2). Section 6 bounds the remaining graphs.

Index the 64 positions by $y\in B$. Let $\mathcal C$ be the binary space of affine evaluation words on $B$, of dimension eight, and let $\mathcal C^{(2)}$ be spanned by all pointwise products of two words of $\mathcal C$. All weights of $\mathcal C$ are divisible by eight, so its triple intersections are even and $\mathcal C\subset(\mathcal C^{(2)})^\perp$. We regard $u$ as a binary word of length 64.

**Lemma 5.1.** The graph $Q$ of $u$ is triply even if and only if
$$
 u\in(\mathcal C^{(2)})^\perp,\qquad \operatorname{wt}(u)\equiv0\pmod8,\qquad
 |\operatorname{supp}u\cap\operatorname{supp}c_i|\equiv0\pmod4
$$
for the seven coordinate words $c_i$.

*Proof.* A frequency $(a,\sigma)$ of $\mathbb F_2^8$ has the word $c_a+\sigma u$ on $Q$, where $c_a$ is the word of $a$ on $B$. If $Q$ is triply even, its words have even triple intersections and pair intersections divisible by four. Applied to the words $u+c_a$, $c_b$, $c_{b'}$ and to $u$, $c_i$, this gives the three conditions. Conversely, expanding $|\operatorname{supp}u\cap\operatorname{supp}c|$ for sums $c$ of the $c_i$ gives the same congruence for every $c\in\mathcal C$, because $u$ meets every product of two words evenly. Then $\operatorname{wt}(u+c)=\operatorname{wt}(u)+\operatorname{wt}(c)-2|\operatorname{supp}u\cap\operatorname{supp}c|$ is divisible by eight. $\square$

Adding an affine word to $u$ shears or translates the last coordinate of the graph. Hence it suffices to enumerate one word in each coset of $\mathcal C$ in $(\mathcal C^{(2)})^\perp$. Binary row reduction gives a basis of $(\mathcal C^{(2)})^\perp/\mathcal C$, and the program applies the two congruence tests of Lemma 5.1 to every binary combination.

Let $D_Q=\{a\ne0:W_Q(a)\ne0\}$. The pair differences of an orthogonal family on $Q$ avoid $D_Q$. At last frequency bit zero, $W_Q$ is the transform of $1_B$, and at bit one it is the transform of $(-1)^u1_B$. The first test looks for a three-dimensional subspace whose seven nonzero vectors lie in $D_Q$. An orthogonal family has at most one member in each coset of such a subspace, hence at most 32 members. The program tests only subspaces that consist of a plane at bit zero and a translate of it at bit one. The second test looks for a plane of missing directions of $Q$, which complements $Q$. For $h\ne0$ in $\mathbb F_2^7$, form the bits $u(y)+u(y+h)$ for all pairs $y,y+h\in B$. This list is nonempty since $B+h\ne\mathbb F_2^7\setminus B$. If the bits are all equal to $c$, then $(h,c+1)$ is a missing direction of $Q$. Three missing directions $a,b,a+b$ give the plane.

| Row, index | $\dim(\mathcal C^{(2)})^\perp/\mathcal C$ | Valid words | Three-space | Missing plane | Remaining | Orbits |
|---|---:|---:|---:|---:|---:|---:|
| 1, 0 | 30 | 7,565,440 | 7,075,354 | 490,086 | 0 | 0 |
| 1, 1 | 28 | 2,190,976 | 1,874,806 | 257,796 | 58,374 | 12 |
| 2, 1 | 28 | 2,431,360 | 2,305,599 | 113,473 | 12,288 | 1 |
| 2, 3 | 27 | 1,188,992 | 1,008,533 | 106,839 | 73,620 | 55 |
| 5, 0 | 27 | 1,187,200 | 1,154,544 | 29,000 | 3,656 | 16 |
| 5, 1 | 27 | 1,120,384 | 985,253 | 63,040 | 72,091 | 73 |

Table: Graph words modulo $\mathcal C$ that pass Lemma 5.1, the words removed by the two tests in the order shown, and the orbits of the rest.

The last column groups the remaining words modulo $\mathcal C$ into the orbits of the group generated by the affine maps of $\mathbb F_2^d$ that preserve $B_0$, applied to the first $d$ coordinates, by the translations in the free coordinates and by the elementary shears into a free coordinate. All these maps preserve $B$. For the six rows of the table the affine maps that preserve $B_0$ form groups of orders 32, 192, 32, 768, 192 and 96. The program applies generators of the group and reduces modulo $\mathcal C$ until each orbit closes. Each image is again among the remaining words, and the orbit sizes sum to the previous column, which verifies coverage. Any subgroup of the affine stabilizer of $B$ would serve for this procedure, possibly with more orbits; the counts in the last column are for this group.

**Proposition 5.2.** Let $Q$ satisfy the hypotheses of Theorem 3.1, and let its image $B$ be one of the six images of Table 4 other than $(2,0)$ and $(2,2)$. Then $Q$ has a plane complement, or at most 32 characters are orthogonal on $Q$, or $Q$ is affinely equivalent to the graph of one of the 157 orbit representatives of Table 5.

*Proof.* This summarizes the enumeration above, by Lemma 5.1 and the two tests. $\square$

## 6. Orthogonality bounds

This section bounds the orthogonal families on the 157 graphs of Proposition 5.2 and completes the proof of Theorem 3.1.

**Lemma 6.1.** If five frequencies of $\mathbb F_2^8$ have all ten pair differences in $D_Q$, then at most 32 characters are mutually orthogonal on $Q$.

*Proof.* Translate one of the five frequencies to zero. If their span has dimension three, their differences cover this three-dimensional space $S$: for $s\in S\setminus\{0\}$ the five-point set and its translate by $s$ meet, since $5+5>8$. An orthogonal family then has at most one member in each coset of $S$, hence at most 32 members. If the span has dimension four, use the four nonzero frequencies as a basis of it. Their differences forbid Hamming distances one and two inside each coset of this four-dimensional space. A binary code of length four and minimum distance three has at most two words. Indeed, appending a parity bit makes all distances even and at least four. After translation every nonzero word then has weight four in five positions, and two such distinct words have distance two. Hence each of the sixteen cosets holds at most two members of the family. $\square$

Lemma 6.1 applies to 144 of the 157 representatives. For each of the remaining 13 the subspace $H$ of Table 6, with its basis in eight-bit masks, gives a bound of at most 36. Table 6 identifies these representatives by their graph words $u$ in hexadecimal. Bit $j$ of a word is the value of $u$ at the $j$th point of $B=B_0\times\mathbb F_2^{7-d}$, where the points are in increasing order of their masks, and $Q$ has $u$ as its eighth coordinate. Each representative is the smallest word of its orbit after reduction modulo $\mathcal C$. The last column bounds an orthogonal family inside one coset of $H$. To check it, form all sums of the listed basis vectors. Keep $N=\{h\in H\setminus\{0\}:h\notin D_Q\}$ and join two vertices of $N$ when their difference lies outside $D_Q$. A family in one coset can be translated to contain zero, and its other members then form a clique in $N$. So the bound $b$ holds when $N$ contains no clique of size $b$. A direct recursion checks this: take one vertex, include it with its neighbors or omit it, and stop a branch when fewer than the required number of vertices remain.

| Row, index | Graph word | Basis of $H$ | Bound $b$ |
|---|---|---|---:|
| 2, 3 | `02010751328c37dc` | $1,130,4,8,16,32$ | 8 |
| 2, 3 | `02010157328cf71c` | $1,130,4,8,16,32$ | 8 |
| 2, 3 | `0009424b0009424b` | $17,2,20,8,128$ | 4 |
| 2, 3 | `00000f7400000f74` | $145,146,148,152,160$ | 4 |
| 2, 3 | `00000fc900000fc9` | $17,20,8,32,128$ | 4 |
| 5, 1 | `0000057b09771799` | $1,130,196,136,208,32$ | 9 |
| 5, 1 | `000011bd77602b99` | $1,2,4,8,144,160$ | 9 |
| 5, 1 | `00090c1b00090c1b` | $1,2,132,8,16,32$ | 9 |
| 5, 1 | `001e11a0001e11a0` | $33,162,164,8,48$ | 4 |
| 5, 1 | `001e1884001e1884` | $1,130,132,8,48$ | 4 |
| 5, 1 | `003603bb003603bb` | $161,2,132,40,16$ | 4 |
| 5, 1 | `0003331400033314` | $161,2,132,40,16$ | 4 |
| 5, 1 | `00307b6900307b69` | $161,2,132,40,16$ | 4 |

Table: Subspace bounds for the 13 representatives that Lemma 6.1 does not cover.

Multiplying $b$ by the number $256/|H|$ of cosets gives a bound of 32 or 36 in every row.

*Proof of Theorem 3.1.* Let $Q$ have no plane complement. By §4 its image is one of the eight sets of Table 4. For $(2,0)$ and $(2,2)$, Lemma 4.2 bounds the orthogonal families by 32. For the other six images, Proposition 5.2, Lemma 6.1 and Table 6 bound them by 36. This contradicts the hypothesis of at least 37 orthogonal characters. $\square$

## 7. Two tiling criteria

This section proves two criteria that §§8–10 use: a spectrum with fifteen members in an affine four-flat (Proposition 7.1), and a spectrum with an eight-point hyperplane section (Proposition 7.5). It also shows that a tile without a subspace complement has cubic contraction rank at most six (Corollary 7.4), which §§8, 10 and 11 use.

### 7.1 An affine four-flat in the spectrum

**Proposition 7.1.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$. If at least fifteen members of $X$ lie in an affine four-flat, then $E$ tiles. If exactly fifteen lie there, both members have three-dimensional subspace complements.

*Proof.* By Lemma 2.2(a) we may assume that both members affinely span.

*Four points in each layer.* First suppose that $X$ contains a whole affine four-flat. Translate frequencies so that it is a linear space $D$, and let $Z=D^\perp$ be its five-dimensional annihilator in the point space. Since $W_E$ vanishes on $D\setminus\{0\}$, Fourier inversion gives four points of $E$ in each of the sixteen cosets of $Z$. We call the intersections of $E$ with these cosets *layers*. For $\lambda\in X\setminus D$ and a layer $L$ put $s_\lambda(L)=\sum_{x\in L}(-1)^{\lambda\cdot x}$. As a function of the layer, $s_\lambda$ has the transform $W_E(\lambda+d)$ at $d\in D$, which vanishes by column orthogonality. Hence $\lambda$ is balanced on every layer. The restrictions of the members of $X\setminus D$ to $Z$ span $Z^*$, because $X$ spans and $D$ restricts to zero. Therefore the four points of a layer sum to zero, and each layer is an affine plane. Denote its direction by $U_L$.

The members of $D$ restrict to zero on $Z$, and the other 48 members of $X$ restrict to nonzero functionals. Let $S\subseteq Z^*\setminus\{0\}$ be the set of these restrictions, each with its mass, the number of members of $X$ over it. A member of $X\setminus D$ is balanced on $L$, so its restriction to $U_L$ is one of the three nonzero functionals on $U_L$. Row orthogonality for the pairs of points of $L$ gives one equation for each nonzero vector of $U_L$. Solving these three equations shows that each of the three nonzero functionals on $U_L$ carries mass 16. Let $G(U_L)=Z^*\setminus U_L^\perp$ be the set of functionals that are nonzero on $U_L$. Then $S\subseteq G(U_L)$ for every layer. Suppose that the intersection of all $G(U_L)$ contains a *triangle* $x,y,x+y$ with $x\ne y$ nonzero. Then $K=\ker x\cap\ker y$ is a three-dimensional subspace of $Z$ that meets every $U_L$ only in zero, so $L+K$ fills the coset of $L$ for every layer, and $K$ complements $E$.

*Which restriction classes can occur together?* We now assume that the intersection contains no triangle and reduce to a configuration on six symbols. Choose five independent elements of $S$ as coordinate units of $Z^*$. The 155 planes of $Z$ are represented by $\{a,b,a+b\}$ with $0<a<b<a+b$ in integer masks, and all five units restrict nontrivially to 40 of them. As $S$ contains no triangle, it omits the ten sums of two units, which leaves sixteen further possible elements. Enumerate their subsets. Keep $S$ only if the intersection of $G(U)$ over the planes $U$ among the 40 on which every element of $S$ restricts nontrivially also contains no triangle. A triangle there would lie in every actual $G(U_L)$ and give a complement. There are 2,259 such supports $S$, or 79 up to permutations of the five coordinates.

For each remaining $S$, a plane with basis $a,b$ partitions $S$ into three classes by the nonzero values of $(a\cdot s,b\cdot s)$. Each class of a layer plane is nonempty and has mass 16. A class of one plane strictly inside a class of another plane therefore excludes these two planes from being layer planes together. Join two planes when this obstruction is absent. The actual layer planes form a clique of this finite graph, which lies in a maximal clique, and the intersection of $G(U)$ over the maximal clique is contained in the actual intersection. Table 7 lists all maximal cliques for which this intersection contains no triangle.

| Elements of $S$ | Planes in the maximal clique | Consequence |
|---|---:|---|
| $1,2,4,8,13,16,19$ | 9 | All pairs from $\{4,8,13\}$ and from $\{2,16,19\}$ are classes |
| $1,2,4,7,8,16,31$ | 9 | All pairs from $\{1,2,4\}$ and from $\{8,16,31\}$ are classes |
| $1,2,4,8,16,31$ | 15 | Each class has two elements |

Table: The maximal families of layer planes without a triangle.

In each of the two seven-element cases, omitting any one of the nine planes creates a triangle. Hence all nine planes are layer planes, and each indicated two-element class has mass 16. In each triple the three equations force all three masses to be eight. The two triples then use all the mass 48, which leaves mass zero for the seventh element, a contradiction.

In the six-element case the functionals $f_1,\dots,f_6$ have exactly one linear dependence, their sum. On each layer plane they fall into three pairs. Every pair $f_i,f_j$ must form a class on some layer plane: otherwise $f_i$, $f_j$ and $f_i+f_j$ are nonzero on every layer plane and form a triangle. Hence every pair has mass 16, and each $f_i$ has mass eight. Each layer now amounts to a perfect matching on six symbols.

*The six halfsets.* Fix members $\lambda_i\in X$ over the six functionals and write the six fibers of $X$ as $\lambda_i+B_i$ with halfsets $B_i\subset D$ of eight elements. Let $I_{ij}$ be the set of layers whose matching pairs $i$ and $j$. On a layer $L$ the sum $\sum_{x\in L}(-1)^{(\lambda_i+\lambda_j)\cdot x}$ is zero when the restrictions of $f_i,f_j$ to $U_L$ differ, and it is $\pm4$ when they agree. Dividing by four gives a function $g_{ij}$ of the layer, supported exactly on $I_{ij}$. Orthogonality between the two fibers forces its Fourier transform to vanish on $B_i+B_j$.

Every $I_{ij}$ is nonempty, so some $d\in D$ lies outside $B_i+B_j$, and then $B_i+d=D\setminus B_j$. Hence $B_i$ and $B_j$ have the same group of periods. Applying this to every pair gives one group $R$ for all six halfsets. The shifts outside $B_i+B_j$ form one coset of $R$. A function whose Fourier support lies in one coset of $R$ has absolute value invariant under translation by $R^\perp$. Hence $|I_{ij}|\ge16/|R|$. The 15 pairs occur 48 times in the sixteen matchings, so $15\cdot16/|R|\le48$ and $|R|\ge8$. Since $|B_i|=8$, each $B_i$ is a coset of the same three-dimensional space $R$.

Every nonzero $r\in R$ is therefore a period of $X$. Indeed $r$ lies in $D$, because $B_i\subseteq D$ and $B_i+r=B_i$. So $r$ preserves $D$ and each fiber $\lambda_i+B_i$. By Lemma 2.2(b), $E$ tiles.

*Fifteen members.* Now suppose that exactly fifteen members of $X$ lie in the four-flat. Translate so that the flat is a linear space $D$, and let $d$ be its element outside $X$. More than half of $D$ lies in $X$, so the differences of these members fill $D$, and as before $E$ has four points in each layer. Put $\sigma_L=\sum_{x\in L}x$ for a layer $L$. Then $|s_\lambda(L)|=2$ exactly when $\lambda\cdot\sigma_L=1$. Let $n_L$ be the number of $\lambda\in X$ with $\lambda\cdot\sigma_L=1$, and let $m_L$ be the number of $\lambda\in X\setminus D$ with $|s_\lambda(L)|=4$. Row orthogonality gives $\sum_{\lambda\in X}s_\lambda(L)^2=64|L|=256$. The fifteen members in $D$ are constant on $L$ and contribute $16$ each, so
$$
 n_L+4m_L=4 .
$$
For $\lambda\in X\setminus D$, orthogonality with the members of $D$ puts the Fourier support of $L\mapsto s_\lambda(L)$ in $\{d\}$, so this function is a constant multiple of $\chi_d$. Magnitude four anywhere would give $\chi_\lambda=\pm\chi_d$ on all of $E$, and $E$ would lie in an affine hyperplane. Hence every $m_L$ is zero and every $n_L$ is four. Thus $X$ has a four-point hyperplane section, and Lemma 2.2(c) gives both members subspace complements. $\square$

### 7.2 Tiles without a subspace complement

**Proposition 7.2.** Let $E\subset\mathbb F_2^9$ be a 64-point tile. Then $E$ has a three-dimensional subspace complement, or a complement that is affinely equivalent to
$$
 C=\{0,e_1,\ldots,e_6,e_1+\cdots+e_6\}\subset Y=\mathbb F_2^6,
$$
where $Y$ is a six-dimensional subspace of $\mathbb F_2^9$.

*Proof.* A set $T$ of eight points complements $E$ if and only if $(T+T)\cap(E+E)=\{0\}$. Start with an eight-point complement $T$. If four distinct members of $T$ sum to zero, they form an affine plane $a+P$. Choose a fifth member $b$. The differences of $T$ contain $P$ and $a+b+P$, hence the three-dimensional subspace $P+\langle a+b\rangle$, and this subspace complements $E$.

Assume now that no four members sum to zero. An affine relation of $T$ is an even subset with sum zero, so all nonempty relations have six or eight members. The symmetric difference of two different nonempty relations is a nonempty relation with at most four members, so there is at most one nonempty relation. If it has six members, translate one of them to zero. These six span a four-dimensional space because they satisfy no smaller relation, and their fifteen pair differences are distinct and fill its nonzero part. Any three-dimensional subspace of it complements $E$. If the relation has eight members, removing one leaves an affine basis, and this gives the configuration $C$.

In the remaining case $T$ is an affine basis of a seven-dimensional space. Take $T=\{0,e_1,\ldots,e_7\}$. Every section $B$ of $E$ in a coset of this seven-dimensional space tiles it with $T$. The Walsh transform $W_T(s)=8-2\operatorname{wt}(s)$ vanishes only at weight four, so the tiling identity $\widehat{1_B}\,W_T=0$ away from zero puts the Fourier support of $1_B$ at zero and at weight four. By Fourier inversion the all-ones vector $j$ is a period of every section. Replacing each $e_i$ in $T$ by $e_i+j$ therefore gives the same translates of $E$. The new eight points lie in the hyperplane of even weight, span it, since $x\mapsto x+\operatorname{wt}(x)j$ is linear with kernel $\langle j\rangle$, and sum to zero. Their unique nonempty relation has eight members, so again they give $C$. The same seven-coordinate argument appears in [2, §7.1]. $\square$

We model $Y$ by the even subsets of eight symbols, identifying a subset with its complement. The classes of $\{i,8\}$ for $1\le i\le6$ give the coordinate units, and the class of $\{7,8\}$ is their sum. The quadratic form $q(A)=|A|/2\bmod2$ is well defined. Its polar form is the parity of the intersection, which is nondegenerate. The 28 classes of pairs are exactly the vectors with $q=1$, and they are exactly the nonzero differences of $C$.

**Proposition 7.3.** Let $E\subset\mathbb F_2^9$ be a 64-point set with the complement $C$ of Proposition 7.2 and no three-dimensional subspace complement. Then each section $E\cap(y+Y)$ is an affine three-space, with a direction $U_y$ on which $q$ vanishes. For every frequency $s$,
$$
 \operatorname{wt}_E(s)\equiv4\,\bigl|\{y\in\mathbb F_2^9/Y:\ s \text{ is not constant on } U_y\}\bigr|\pmod8 .
$$

*Proof.* Each coset of $Y$ contains eight points of $E$, because their translates by $C$ fill the 64 points of that coset. Translate one point of a section $S$ to zero. The differences of $S$ avoid the nonzero differences of $C$, so $q$ vanishes on $S$ and on $S+S$. Hence the polar form vanishes on $S\times S$ and so on the span of $S$, and $q$ is linear on the span and vanishes on it. Nondegeneracy bounds the dimension of a subspace with this property by three. Thus the span of $S$ is a three-dimensional space of eight points, and $S$ is equal to it. A frequency $s$ that is not constant on $U_y$ has weight four on the section, and otherwise it has weight zero or eight there. Summing over the eight sections gives the congruence. $\square$

**Corollary 7.4.** Let $(E,X)$ be a 64-point spectral pair. If $E$ tiles but has no three-dimensional subspace complement, then $X$ affinely spans, and $\rho(T_E)\le6$ when $X$ is translated to contain zero.

*Proof.* By Lemma 2.2(a) the set $X$ spans. By Proposition 7.2 and Proposition 7.3 the function $q_E(s)=\operatorname{wt}_E(s)/4\bmod2$ depends only on the restriction of $s$ to $Y$. Hence it is constant on the cosets of the three-dimensional space $Y^\perp$ of frequencies that vanish on $Y$. By Lemma 2.5, $q_E$ is a cubic polynomial whose third difference in the directions $k,b,c$ is $T_E(k,b,c)$. For $k\in Y^\perp$ this difference vanishes, so $Y^\perp$ lies in the radical of $T_E$. $\square$

### 7.3 An eight-point hyperplane section

**Proposition 7.5.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$. Suppose an affine hyperplane cuts $X$ into 56 and eight points, and let $d$ be the nonzero point that defines it. If every frequency that vanishes at $d$ has weight on $E$ divisible by eight, then $E$ has a three-dimensional subspace complement that contains $d$.

*Proof.* The two sections give $|W_X(d)|=48$. As $W_X$ vanishes on the nonzero differences of $E$, the projection along $d$ is injective on $E$. Call its image $Q$. After a translation of frequencies the large section $A$ lies in $d^\perp$. Identify the small section with a set $B\subset d^\perp$ by adding a fixed frequency outside $d^\perp$. Then $A$ and $B$ are sets of characters of the quotient.

Suppose $|W_A(e)|>8$ for some nonzero point $e$ of the quotient. At the two lifts of $e$ the transform $W_X$ takes the values $W_A(e)\pm W_B(e)$ up to sign, and both are nonzero. Together with $d$ the two lifts form a plane whose nonzero vectors are not differences of $E$. Projecting along this plane maps $E$ injectively to a 64-point set in dimension seven. Exactly $(56+|W_A(e)|)/2>32$ members of $A$ take the majority value at $e$. Translating by one of them makes this family vanish on the plane. The family descends to orthogonal characters on the projection. By hypothesis every linear evaluation word on the projection has weight divisible by eight, since the characters of the quotient vanish at $d$. Lemma 2.3 gives a complementary line there, and its inverse image is the required three-dimensional subspace.

Otherwise every nonconstant coefficient of $A$ has magnitude at most eight. For a nonzero $e\in Q+Q$, one of its lifts is a difference of $E$, so $W_A(e)^2=W_B(e)^2$. Parseval's identity in the quotient, without the term at zero, gives
$$
 \sum_{e\ne0}\bigl(W_A(e)^2-W_B(e)^2\bigr)=256(56-8)-(56^2-8^2)=9216 .
$$
Each positive term is at most 64, so at least 144 points lie outside $Q+Q$. Let $D$ be the set of these missing directions. For $a\in D$ the sets $D$ and $D+a$ meet, because $2|D|>256$. A common element $b$ gives $a,b,a+b\in D$, and these are distinct and nonzero because $0\in Q+Q$. They form a plane that complements $Q$, and its inverse image contains $d$. $\square$

## 8. Contraction rank five

This section proves tiling at contraction rank five and treats the type of rank seven with a linear factor, which §10 uses. Both proofs start from the two-sheet coordinates of §8.1.

**Theorem 8.1.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ with $\rho(T_E)=5$. Then $E$ tiles.

**Proposition 8.2.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ such that $T_E$ has contraction rank seven and a linear factor. Then $E$ has a three-dimensional subspace complement.

### 8.1 Two sheets of labels

By Lemma 2.2 we may assume that $(E,X)$ is reduced. Let $G$ be the critical map of Lemma 2.6, write $q=q_E$, and let $R$ be the radical of $T_E$.

At rank five, pass to the five-dimensional quotient $V/R$. Contraction with a volume form identifies alternating three-forms on a five-dimensional space with bivectors. A bivector of rank two gives a decomposable three-form, of contraction rank three. A bivector of rank four gives
$$
 T_E=t\wedge\omega,\qquad \omega=b_1\wedge b_2+b_3\wedge b_4
$$
for linear forms $t,b_1,\dots,b_4$ on $V$. A three-form of contraction rank seven with a linear factor has the same shape with three symplectic pairs. Let $b:V\to P$ collect the $2r$ forms in $\omega$, where $r=2$ or $3$. Then $(t,b)$ maps $V$ onto $\mathbb F_2\times P$, and $\omega$ is a nondegenerate alternating form on $P$. Put $H=\ker t$. We call the two level sets $X\cap\{t=0\}$ and $X\cap\{t=1\}$ the two *sheets* of $X$, and $b(x)$ the *label* of $x$.

For $u\in H$ the function $x\mapsto G(x)(u)$ has the same polar form as $x\mapsto t(x)\,\omega(b(u),b(x))$, so their difference is linear. As $G$ vanishes on $X$ and $b(H)=P$, every coordinate of $t(x)b(x)$ agrees on $X$ with an affine function on $V$. The same holds for $(1+t(x))b(x)$. Hence every affine function of the labels on one sheet, extended by zero on the other sheet, agrees on $X$ with an affine function on $V$.

Let $d_0,d_1$ be the affine dimensions of the label sets of the two sheets. The differences within the sheets span spaces $U_0,U_1$ with $U_0+U_1=H$, since one more difference between the sheets spans $V$. Hence $d_0+d_1\ge2r$. On each sheet, the constant and $d_i$ affine coordinates of its label set give $1+d_i$ functions that are linearly independent on that sheet. Extended by zero to the other sheet, they agree on $X$ with affine functions on $V$. The two families vanish on different sheets, so all $2+d_0+d_1$ functions are linearly independent on $X$. Since $X$ spans, restriction of affine functions to $X$ is injective, so the corresponding affine functions on $V$ are independent, and their span contains the constant and $t$. We can therefore use $t$, the label coordinates of the two sheets and a constant as part of an affine coordinate system. In these coordinates
$$
 X_0=\{(0,p,0,w)\in X\},\qquad X_1=\{(1,0,z,w)\in X\},
 \qquad w\in\mathbb F_2^{8-d_0-d_1}.
$$
We call the set of points of $X$ with a fixed sheet and label a *cell*. Each cell holds at most $2^{8-d_0-d_1}$ points. For a frequency $h$ dual to $w$, let $F_h$ and $J_h$ be the Walsh transforms on the label spaces of the cell sums $\sum(-1)^{h\cdot w}$ on the two sheets. Then
$$
 W_X(s,u,v,h)=F_h(u)+(-1)^sJ_h(v).                                  \tag{8.1}
$$
An affine change $x\mapsto Lx+v$ of the coordinates of $X$ replaces $W_X(a)$ by $(-1)^{a\cdot v}W_X(L^{\mathsf T}a)$. It moves the support of $W_X$ by an invertible linear map, which carries three-dimensional subspaces to three-dimensional subspaces, so it does not affect the support test. Let $m_0=F_0(0)$ and $m_1=J_0(0)$ be the sizes of the two sheets. On every nonzero frequency $u$ of the first label space $|F_0(u)|<m_0$, since both signs occur. The second sheet satisfies the corresponding strict inequality.

### 8.2 Rank five before the two uniform profiles

Here $r=2$. If $m_0=m_1$ and a label space has dimension at least three, any three-dimensional subspace of its frequencies, with the other coordinates zero, passes the support test by (8.1): the constant from the other sheet strictly dominates at every nonzero point. Thus only $(d_0,d_1)=(2,2)$ remains when $m_0=m_1$. If the sheet sizes differ, translate a member of the smaller sheet to zero, so that it becomes the first sheet and $m_0<m_1$. If $d_0\ge2$, two independent frequencies of the first label space together with the sign coordinate $s$ span a three-dimensional subspace on which the term of magnitude $m_1$ dominates. The remaining pairs are $(0,4)$, $(1,4)$ and $(1,3)$.

For $(1,4)$ the two cells of the first sheet hold at most eight points each. By §8.1 the indicator of each of them, a function of the label extended by zero on the other sheet, agrees on $X$ with an affine function on $V$. So each cell is a nonempty level set of one affine function and has eight points by Lemma 2.4(iii). The two full cells form an affine four-flat in $X$, and Proposition 7.1 shows that $E$ tiles. For $(0,4)$ the first sheet has 8, 12 or 16 points in a four-flat. At 16, Proposition 7.1 applies again. At 12, the points sum to zero, because two affine words on $X$ meet evenly by Lemma 2.4(ii). The four missing points of the flat then also sum to zero and form an affine plane. The other twelve points are three cosets of its direction, so the first sheet is a hyperplane section of size $12\equiv4\pmod8$ that a plane of translations preserves. Lemma 2.2(c) shows that $E$ tiles.

At eight points we use Proposition 7.5 for the hyperplane $t=0$, which cuts $X$ into 8 and 56 points. It requires that every frequency $x\in H$ has weight on $E$ divisible by eight, that is $q(x)=0$. The restriction $L(x)=G(x)|_H$ for $x\in H$ is linear, because $T_E(H,H,H)=0$. For a difference $\delta=x+x'$ of two members of $X$ we have $G(\delta)=T_E(x,\delta,\cdot)$. Hence $L(\delta)=0$ for $\delta\in U_0$, and $L(\delta)=\omega(b(\delta),b(\cdot))$ for $\delta\in U_1$. For $x=y_0+y_1$ with $y_i\in U_i$ it follows that $q(x)=L(x)(x)=\omega(b(y_1),b(y_0))$. Here $d_0=0$ gives $b(y_0)=0$, so $q$ vanishes on $H$, and Proposition 7.5 gives a subspace complement of $E$.

For $(2,2)$ each sheet has four cells of total size 32, at least three of them nonempty, each with at most 16 points. The union of two cells of a sheet is an affine section of $X$, so its size is a multiple of four different from four. The affine group of a binary plane permutes its four points arbitrarily. Sorting the cell sizes of a sheet gives one of ten profiles, so the two sheets give one of 55 unordered pairs of profiles, repetitions allowed.

For $(1,3)$ let $i\le j$ be the sizes of the two cells of the first sheet. They belong to $\{8,12,16\}$, and $m_0=i+j<m_1=64-m_0$. Suppose $|J_0(v)|\notin\{m_0,j-i\}$ for some $v\ne0$. Then the four shifts with all values of $(s,u)$ and $v=0$, together with their four translates by $v$, pass the support test by (8.1). Otherwise enumerate the seven values $J_0(v)\in\{\pm m_0,\pm(j-i)\}$ for $v\ne0$, and invert the transform with $J_0(0)=m_1$. Keep the integer cell sizes between 0 and 16 whose cells span the three label coordinates. Each cut $(m_1\pm J_0(v))/2$ must be a multiple of four different from four. For the five pairs $(i,j)=(8,8),(8,12),(8,16),(12,12),(12,16)$ this gives 1,219, 4,496, 1,576, 43 and 128 labeled arrays, 7,462 in all.

For each array the program tests the 155 three-dimensional subspaces of the five coordinates $(s,u,v)$. A subspace passes if (8.1) at $h=0$ is nonzero at its seven nonzero points. One pair of profiles in $(2,2)$ and 28 arrays in $(1,3)$ fail this test. In the pair all eight cells have eight points. In the 28 arrays the two cells of the first sheet have eight points, and the second sheet has six cells of eight points and two empty cells, at any two of its eight labels. Any two choices of the empty labels are affinely equivalent.

### 8.3 Eight shifts for the uniform profiles

In both remaining profiles the eight occupied cells contain eight points each, in a free space of size sixteen. By Fourier inversion some $h\ne0$ has a nonzero coefficient for at least one cell.

First consider $(2,2)$. At $h=0$, each nonzero frequency of the first label space, with second label frequency zero and either sign $s$, has Walsh magnitude 32. The same holds with the two sheets exchanged. For a level $h$ and a fixed $v$, call four shifts $(s_u,u,v,h)$, one for each $u$ in the first label space and with arbitrary sign bits $s_u$, a *first-axis set*, and define *second-axis sets* $(s_v,u,v,h)$ with fixed $u$ likewise. Their projections to the label space are affine planes. The sets need not be affine planes, and Lemma 2.1 needs only their differences. A first-axis set with $v=0$ at level zero has all its differences in the support of $W_X$, and so has a second-axis set with $u=0$ at level zero. Put $F=F_h$ and $J=J_h$. If both functions are nowhere zero, take the first-axis set with $v=0$ at level zero with the signs $\operatorname{sgn}F(u)$, and the second-axis set with $u=0$ at level $h$ with the signs $\operatorname{sgn}J(v)$. Then the two terms of (8.1) have the same sign at every difference between the two sets.

If $F$ has a zero and $J(v_0)\ne0$, take two first-axis sets, with $v=0$ at level zero and with $v=v_0$ at level $h$. A difference between the sets is nonzero in (8.1) if the sign bit at $u$ equals a prescribed value $\ell(u)$ wherever $|F(u)|=|J(v_0)|$. There are at most three prescribed points, and any bits on three distinct points of a binary plane extend to an affine function $\ell(u)=c+l(u)$. Use the sign bits $l(u)$ on the first set and $c+l(u)$ on the second. At the difference $u+u'$ the sign bit is then $\ell(u+u')$, as required. In the remaining cases $J$ has a zero and $F$ does not vanish identically. Indeed, either $F$ is nowhere zero, or $J$ vanishes identically, and then some cell of the first sheet has a nonzero coefficient at $h$. Since $W_X(s,u,v,h)=(-1)^s\bigl(J_h(v)+(-1)^sF_h(u)\bigr)$, the argument for a zero of $F$ applies with the two sheets exchanged.

For $(1,3)$ the two empty labels of the second sheet differ by a direction, and the six occupied labels form the three other pairs in this direction. The two cells of the first sheet form a pair in an independent direction. Modulo these two directions the four pairs are affinely independent. Label the pairs by $g=0,e_1,e_2,e_3$, and use the first pair bit on pair $0$ and the second on the other pairs. For example, if the two pair bits are the two lowest bits, the eight occupied positions are $0,1,4,6,8,10,16,18$.

Write $\chi_u(g)=(-1)^{u\cdot g}$. At the fixed level $h$, let $x_g,y_g$ be the two cell coefficients of pair $g$. For a frequency $c=(\alpha,\beta)$ on the two pair bits put
$$
 \zeta_c(g)=x_g+(-1)^{\varepsilon_g}y_g,\qquad
 \varepsilon_0=\alpha,\quad \varepsilon_{e_i}=\beta,\qquad \Phi_c(u)=\sum_g\chi_u(g)\zeta_c(g).
$$
Choose a pair $g$ whose coefficients are not both zero. Set its controlling bit so that $\zeta_c(g)\ne0$, and flip the other bit to obtain $c'$. Then $\zeta_c(g)=\zeta_{c'}(g)\ne0$. The four $u$ of even weight give orthogonal rows $(\chi_u(g))_g$, and so do the four $u$ of odd weight. For $d$ of odd weight put
$$
 L_c(d)=\sum_{u\ \text{even}}\Phi_c(u)\Phi_c(u+d)=4\sum_g\chi_d(g)\zeta_c(g)^2 .
$$
Orthogonality of the odd rows gives
$$
 \sum_{d\ \text{odd}}L_c(d)L_{c'}(d)=64\sum_g\zeta_c(g)^2\zeta_{c'}(g)^2>0 .
$$
Thus for some $d$ of odd weight there are nonzero coefficients at a pair $u,u+d$ in the slice $c$ and at a pair $v,v+d$ in the slice $c'$. These four positions form a coset of a plane $P$ generated by $(d,0)$ and $(u+v,c+c')$. At level zero the value at $(d,0)$ is $16(1+\sum_{i=1}^3(-1)^{d_i})$, which is nonzero for $d$ of odd weight. The frequency $c+c'$ has exactly one bit equal to one. If it is the first bit, only the three pairs of the second sheet contribute, and their three signs have an odd sum. If it is the second bit, only the pair of the first sheet contributes. Hence the other two nonzero vectors of $P$ also pass the support test at level zero. The plane $P$ at level zero and the coset found above at level $h$ form a three-dimensional space of shifts that complements $E$. This completes the proof of Theorem 8.1. $\square$

### 8.4 Rank seven with a linear factor

*Proof of Proposition 8.2.* Here $r=3$. Use the coordinates of §8.1 and put $\delta=\min(d_0,d_1)$ and $\Delta=\max(d_0,d_1)$, so $\delta+\Delta\ge6$ and each cell holds at most $2^{8-\delta-\Delta}\le4$ points. If $\delta\le1$, a cell of the sheet with the smaller label space is a nonempty affine section of at most four points, which Lemma 2.4(iii) excludes. If $\delta=2$, an affine line through an occupied label of that sheet selects at most two cells. This section has at least eight points, so $\Delta=4$ and each cell holds at most four points.

Let $\kappa$ be a quadratic form on $P$ with polar form $\omega$, and choose $v_1\in V$ with $t(v_1)=1$ and $b(v_1)=0$. The functions $x\mapsto G(x)(v_1)$ and $x\mapsto\kappa(b(x))$ have the same polar form. Hence $\kappa(b(x))$ agrees on $X$ with an affine function on $V$. If this function depends on the free coordinates $w$, it halves the capacity of each cell, so the line section above has fewer than eight points, which contradicts Lemma 2.4(iii). Otherwise, on the four-dimensional label flat of the sheet with $\Delta=4$, the form $\kappa$ agrees with a fixed affine function at every occupied label. The restriction of $\omega$ to this flat has rank at least two, since the orthogonal complement of its direction has dimension two. On each coset of a nondegenerate plane, a quadratic form with this polar agrees with an affine function at no more than three points. Hence at most twelve labels of this sheet are occupied. The other sheet has $\delta=2$ and so at most four labels. Hence the total capacity is at most $4(12+4)=64$, and every occupied cell is full.

If $\delta\ge3$, the total capacity is $2^{8-\delta}+2^{8-\Delta}$, which reaches 64 only for $\delta=\Delta=3$. Then again all sixteen cells are full. In both remaining cases a two-dimensional space of translations preserves $X$. By Lemma 2.2(b), $E$ tiles, and by Corollary 7.4 it has a three-dimensional subspace complement. $\square$

## 9. Contraction rank six

This section proves tiling at contraction rank six. Section 9.1 chooses coordinates in which the critical map is explicit, §9.2 enumerates the arrays of labels and cell sizes that pass necessary conditions, and §9.3 settles the one product that remains. A three-dimensional subspace complement need not exist at this rank, by the example of [2] (Example 2.8).

**Theorem 9.1.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ with $\rho(T_E)=6$. Then $E$ tiles.

### 9.1 A choice of six spectrum elements

By Lemma 2.2 we may assume that $(E,X)$ is reduced. Write $T=T_E$ and let $R$ be its radical, so $\dim R=3$. Let $G$ be the critical map of Lemma 2.6. By Lemma 2.6(i), $G$ takes values in the dual of $U=V/R$. Pick six elements of $X$ that project to a basis of $U$. Their span is a complement of $R$, and we use it to split $V=U\oplus R$ with coordinates $(z,w)$. In this basis a three-form on $U$ has twenty binary coefficients $t_{ijk}$. Let $Q(z)$ be the vector of the six Boolean derivatives of the cubic $\sum_{i<j<k}t_{ijk}z_iz_jz_k$. By Lemma 2.6(ii), $G-Q$ is linear. Both $G$ and $Q$ vanish at zero and at the six chosen elements, so
$$
 G(z,w)=Q(z)+Bw
$$
for a linear map $B:R\to U^*$. Write $D=\operatorname{im}B$ and $s=\dim D$. A label $z$ can occur in $X$ only if $Q(z)\in D$, and it then has capacity $c=2^{3-s}$, since $w$ lies in a coset of $\ker B$. The *augmented label* $(z,Q(z))$ of a point of $X$ is the value of the linear map $(z,w)\mapsto(z,Bw)$. The seven labels at zero and at the six units occur, and the occupied augmented labels span $U\oplus D$.

For $s=3$ all 64 labels $z$ would have to occur. But $Q(e_i+e_j)=T(e_i,e_j,\cdot)$, and these covectors span $U^*$, because a vector that annihilates all of them lies in the radical of the tensor on $U$. Hence they cannot all lie in the three-dimensional space $D$. It remains to check $s=0,1,2$.

### 9.2 A finite enumeration of labels and cell sizes

The enumeration runs over all twenty-bit forms, so this step needs no catalogue. Coordinate permutations preserve the normalization above. For each unvisited nonzero form, the program generates its permutation orbit with the five adjacent transpositions. For a representative it computes the six rows $Q(h+e_i)+Q(h)$ of each contraction $T(h,\cdot,\cdot)$, and it keeps the form when the contraction is zero only at $h=0$. The kept representatives of permutation orbits with 0, 7 and 14 contractions of rank two number 268, 874 and 750, and no other count occurs. The forms with these three counts are the three orbits of $GL(6,2)$ on nondegenerate forms, and they number 166,656, 468,720 and 357,120.

For each kept form, take $D$ in turn equal to zero, to each line and to each plane of the six-dimensional space $U^*$. The coordinates on a plane can be taken in the order $0,a,b,a+b$ with $a<b<a+b$ in binary notation. List all possible augmented labels. An affine function cuts this list into two parts. If the total capacity of a part, $c$ times its number of labels, lies strictly between zero and eight, the part must be empty in $X$ by Lemma 2.4(iii). Remove it and repeat. Discard lists of total capacity below 64, lists that lose a required label and lists that no longer span. Every surviving list has at most twenty labels and $s=0$ or $1$.

Let $m_j$ be the number of points of $X$ at label $j$. The affine coordinate functions and the constant give binary rows $r$ indexed by the labels. Write
$$
 m_j=a_j+2b_j+4d_j,\qquad a_j,b_j\in\{0,1\}.
$$
Two affine evaluation words on $X$ meet in an even number of positions by Lemma 2.4(ii). Thus $\sum_jr_jr'_ja_j\equiv0\pmod2$ for every pair of rows. For every solution $a$, the divisibility of each row weight by four then requires
$$
 \sum_jr_jb_j\equiv\tfrac12\sum_jr_ja_j\pmod2 .
$$
The program solves these two binary systems in this order. For each pair of solutions it adds multiples of four to reach the total 64, within the capacity and with the seven required labels nonempty. At capacity eight, two full cells form an affine four-flat in $X$, and Proposition 7.1 already gives the conclusion. It therefore suffices to enumerate zero or one full cell, and all other additions are zero or four. These conditions can keep arrays that no spectrum realizes, and the following tests cover those too.

Table 8 counts the arrays of this enumeration over all kept representatives and all spaces $D$, in the coordinates above. At capacity eight it therefore contains only arrays with at most one full cell, and an array can occur for more than one choice of basis.

| First test that applies | Arrays |
|---|---:|
| At least 15 members of $X$ in an affine four-flat | 12,110,281 |
| Proper affine span or a four-point hyperplane section | 7,043,081 |
| A three-dimensional space in the support of the transform | 159,922,164 |
| Uniform product of two four-point affine bases | 39 |
| Total | 179,075,565 |

Table: The weight arrays at contraction rank six, by the first test that settles them.

The tests are as follows. At capacity eight, a full cell and a cell with seven points lie in one affine four-flat. At capacity four, the program searches for four augmented labels forming a plane with total mass at least fifteen, whose inverse image is a four-flat. In both cases Proposition 7.1 shows that $E$ tiles. Otherwise take the Walsh transform of the array on $U\oplus D$, with zero at the missing labels. A nonzero frequency with a coefficient of absolute value above 48 gives a hyperplane section with fewer than eight points, which Lemma 2.4(iii) excludes. For the third test the program lists the 1,395 three-dimensional subspaces of six bits or the 11,811 of seven bits, and it looks for one on whose seven nonzero members the transform is nonzero. These frequencies correspond to points of $V^*$ under the dual of the quotient map, at which $W_X$ equals the transform of the array, so Lemma 2.1 gives a complement.

In each of the remaining 39 arrays, $s=0$ and sixteen labels carry four points each. The program finds two four-point subsets containing zero, each spanning a three-dimensional space, whose sums are exactly the sixteen labels. To reproduce this step, take all triples of distinct nonzero labels with nonzero sum, adjoin zero, and test each pair of the resulting four-point sets by its sixteen sums. The labels span six dimensions, so the two spans are complementary. After a change of coordinates all 39 arrays are the same product, which §9.3 settles.

### 9.3 Four nonzero corners in two character bases

Change coordinates in $U$ so that each four-point set becomes $A=\{0,e_1,e_2,e_3\}$. The spectrum then has four points over every label of $A\times A$, in a free three-dimensional space of size eight. By Fourier inversion some nonzero free frequency $h$ gives a nonzero sum $\sum(-1)^{h\cdot w}$ over at least one cell. Let $M$ be the four-by-four matrix of these cell sums. The character vectors of the rows and of the columns are $(1,(-1)^{u_1},(-1)^{u_2},(-1)^{u_3})$. The four vectors with $u$ of even weight form an orthogonal basis with squared length four, and so do the four with $u$ of odd weight. Taking the even or the odd basis on either side gives four blocks of the transform of $M$,
$$
 C,\qquad UC,\qquad CV,\qquad UCV ,
$$
where $C$ uses the two even bases and $U,V$ are orthogonal rational matrices. In particular $C\ne0$.

**Lemma 9.2.** Let $C,U,V$ be rational four-by-four matrices with $C\ne0$ and $U,V$ orthogonal. Then there are indices $i,j,k,l$ for which $C_{ij}$, $(UC)_{kj}$, $(CV)_{il}$ and $(UCV)_{kl}$ are all nonzero.

*Proof.* The sum of the product of the four entries over all indices is
$$
 \sum_{i,k}\Bigl(\sum_jC_{ij}(UC)_{kj}\Bigr)\Bigl(\sum_l(CV)_{il}(UCV)_{kl}\Bigr)=\sum_{i,k}\bigl((CC^{\mathsf T}U^{\mathsf T})_{ik}\bigr)^2 ,
$$
because $VV^{\mathsf T}=I$ makes the two inner sums equal. This is $\|CC^{\mathsf T}U^{\mathsf T}\|_{\rm F}^2>0$, since $CC^{\mathsf T}\ne0$ and $U$ is invertible. $\square$

*Proof of Theorem 9.1.* Lemma 9.2 gives four nonzero coefficients at level $h$. Their positions form a coset of a plane $P$ in the six base frequency bits, whose two generators change a row index and a column index from even to odd weight. At free frequency zero the transform factors as $4W_A(u)W_A(v)$. On three bits $W_A(u)=4-2\operatorname{wt}(u)$, which is nonzero at zero and at every $u$ of odd weight. Hence the nonzero vectors of $P$ pass the support test at level zero, and the coset passes at level $h$. Together they form a three-dimensional space of shifts that complements $E$ by Lemma 2.1. $\square$

## 10. Contraction ranks seven and eight

This section proves the following theorem. It writes the critical map in coordinates adapted to the radical (§10.1), proves two lemmas on large fibers (§10.2), bounds the number of possible labels by character sums (§10.3) and enumerates the labels that remain (§§10.4–10.5).

**Theorem 10.1.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ with $\rho(T_E)\in\{7,8\}$. Then $E$ has a three-dimensional subspace complement.

### 10.1 Labels of the spectrum

By Lemma 2.2 we may assume that $(E,X)$ is reduced, and by Corollary 7.4 it suffices to prove that $E$ tiles. Write $T=T_E$, let $R$ be its radical and put $d=9-\dim R$. Let $G$ be the critical map of Lemma 2.6, and put $U=V/R$, so $G$ takes values in $U^*$. Split $V=U\oplus R$ and use coordinates on $U$ in which $T$ is a representative $p_0$ of the catalogue [7], with gradient $Q=(D_ip_0)_i$ on $U$. Lemma 2.6(ii) gives
$$
 G(z,w)=Q(z)+Az+Bw,\qquad G|_X=0,
$$
with linear maps $A:U\to U^*$ and $B:R\to U^*$.

Put $D=\operatorname{im}B$, $s=\dim D$ and $c=2^{9-d-s}$. We call $z$ *eligible* if $Q(z)+Az\in D$. Each eligible $z$ has capacity $c$. On $X$ the map $(z,w)\mapsto(z,Bw)$ takes the augmented value $(z,Q(z)+Az)$. It is the quotient map from $V$ onto $U\oplus D$ with kernel $\ker B\subseteq R$. Thus the number of occupied eligible labels is the size of the projection of $X$ along this kernel. This matters at $(d,s)=(7,1)$, where the projection along a line has eight coordinates, although $z$ has seven.

### 10.2 Two lemmas on large fibers

**Lemma 10.2.** Let $(E,X)$ be reduced and let $r\ne0$ be a frequency. If the projection of $X$ along $r$ has at most 37 points, then $r$ is a period of $X$ or $E$ has a three-dimensional subspace complement.

*Proof.* Let $m$ fibers of the projection have one point, and the others two points or none. Then $m=2|\operatorname{proj}X|-64\le10$. Choose a complement of $\langle r\rangle$. For a point $u$ with $u\cdot r=1$, the two members of a fiber with two points cancel in $W_X(u)$. Hence $W_X$ at these points is the Walsh transform of a signed indicator $g$ on the eight-dimensional quotient, supported on the set $S$ of positions with one point. Every coefficient is divisible by eight since $W_X=64-2\operatorname{wt}_X$ and Lemma 2.4(ii).

The sum of $g$ over an intersection of at most two affine hyperplanes is even, since the character expansion of its indicator has denominator at most four. Hence the products of any two affine evaluations on $S$ have even sums. For $m>0$ the affine evaluation code on $S$ is therefore self-orthogonal, and its dimension $1+\dim\operatorname{aff}S$ is at most $m/2$. This excludes $m=2,4,6$. At $m=10$ the affine span of $S$ has dimension four. On the sixteen points of this four-flat, the eleven monomials of degree at most two in four affine coordinates are linearly independent functions. Their orthogonal complement in the functions on the flat is the five-dimensional space of affine functions, since the product of an affine function with such a monomial has degree below four and so an even sum. Then the indicator of $S$ would be an affine function of weight ten, which does not exist. If $m=0$, the vector $r$ is a period of $X$.

For $m=8$, each nonzero coefficient of $g$ is $\pm8$, and Parseval's identity gives 32 of them. One coefficient of magnitude eight determines the signs on $S$ up to an overall sign. All coefficients of magnitude eight then form a coset of the annihilator of the direction space $J$ of $S$. Thus $S$ is an affine three-flat with direction $J$, and the points $u$ with $u\cdot r=1$ and $W_X(u)\ne0$ form a coset of $J^\perp$. On each of the 32 cosets of $J$, sum the masses of the fibers of $X$ and divide by two. The resulting integer function $f$ has mean one and value four on the coset $S$. For $F=f-1$ we have $F\ge-1$, so $F^3-F\ge0$, with strict inequality at $S$. Summation gives $\sum F^3>0$. As $\widehat F(0)=0$, Fourier inversion of $\sum F^3$ gives three distinct nonzero frequencies $a,b,a+b\in J^\perp$ with nonzero coefficients of $F$. At these points $W_X=2W_f\ne0$, where $W_f(a)=\sum_Cf(C)(-1)^{a\cdot c}$ sums over the cosets $C$ of $J$, with any $c\in C$. Their plane and its translate into the coset found above form a three-dimensional space that complements $E$ by Lemma 2.1. $\square$

**Lemma 10.3.** Let $(E,X)$ be reduced and let $H\subset V$ be a subspace of codimension two with $T(H,H,H)=0$. If a coset of $H$ contains more than 32 members of $X$, then $E$ has a three-dimensional subspace complement.

*Proof.* At each nonzero point of the plane $K=H^\perp$, the members of $X$ in the coset contribute the same sign, so $W_X$ is nonzero there. Hence the projection along $K$ maps $E$ injectively to a 64-point set $P\subset H^*$. Translate the family of more than 32 members into $H$ and then within $H$, so that it contains zero. This gives a set $C$ of more than 32 characters mutually orthogonal on $P$. The polynomial $q_E|_H$ has degree at most two, because $T$ vanishes on $H$. It vanishes on $C+C$, because a difference of two members of $X$ has weight 0 or 32 on $E$. If $C$ spans $H$, the polar form of $q_E|_H$ vanishes on $C\times C$ and hence on $H\times H$. Then $q_E|_H$ is linear and vanishes on $C$, so $P$ is triply even, and Lemma 2.3 gives a complementary line in $H^*$. If the span of $C$ is proper, it has dimension six and $C+C$ fills it, since $|C|>32$. The transform of $P$ vanishes at its 63 nonzero elements. By Fourier inversion $P$ has one point over each point of the corresponding six-dimensional quotient, and the kernel of this projection is a complementary line. In both cases the inverse image of the line is a three-dimensional subspace that complements $E$. $\square$

### 10.3 A character bound on the number of labels

Let $L$ be the number of eligible $z$. For $h\in U$ put $r_h=\operatorname{rank}T(h,\cdot,\cdot)$, $w_h=16\cdot2^{-r_h/2}$ and $q(h)=p_0(h)+h\cdot Ah$. The quadratic function $z\mapsto h\cdot(Q(z)+Az)$ has polar form $T(h,\cdot,\cdot)$. Its character sum has absolute value at most $2^dw_h/16$, since only differences in the polar radical contribute to the squared sum. The vector $h$ lies in this radical and $h\cdot Q(h)=p_0(h)$, so translation by $h$ cancels the sum when $q(h)=1$. Averaging the conditions $Q(z)+Az\in D$ over the characters of $U^*/D$ gives
$$
 L\le\frac{|D|}{16}\sum_{\substack{h\in D^\perp\\ q(h)=0}}w_h .                 \tag{10.1}
$$

Put $J=D^\perp$, $f(h)=w_h(-1)^{p_0(h)}$ on $J$ and $S=\sum_{h\in J}w_h(-1)^{q(h)}$. For any quadratic function $a(h)=h\cdot Ah$ the difference $a(h)+a(h+k)$ is affine in $h$. Squaring the signed sum, grouping pairs by their difference and taking for each difference the largest absolute Walsh coefficient gives
$$
 S^2\le\sum_{k\in J}\max_{\xi\in J^*}\Bigl|\sum_{h\in J}f(h)f(h+k)(-1)^{\xi(h)}\Bigr| .
$$
The sum in (10.1) equals $(\sum_Jw_h+S)/2$. Thus one integer square root bounds $L$ for every $A$.

Table 2 gives the six types of natural dimension seven (rows 6–11) and the twenty of natural dimension eight (rows 12–31). Row 6 has the cubic $x_1(x_2x_3+x_4x_5+x_6x_7)$, so Proposition 8.2 covers it. For every other row, check $D=0$ and every possible image line. At $c=1$ we need $L\ge64$. At $c=2$, Lemma 10.2 settles $L\le37$, applied to the projection along $\ker B$. At $c=4$, $L\le16$ leaves too little capacity or forces sixteen full fibers, which give a period. Thus at least 64, 38 or 17 labels must be occupied when each label has capacity $c=1$, 2 or 4. We call these numbers the thresholds. Only $d=7$ permits $s=2$. For each image plane $\{0,a,b,a+b\}$, the program computes $\sum_{h\in D^\perp}w_h$ from the sums over the three hyperplanes $a^\perp,b^\perp,(a+b)^\perp$, which add up to the total plus twice the desired sum. In every type still under consideration this sum is less than 256, and (10.1) gives $L<64$.

For example, row 13 restricts to $p_0=x_1x_2x_3+x_3x_4x_5+x_6x_7x_8$. At $D=0$ the total is $\sum_hw_h=900$, and the bound gives $L\le45$, above the threshold 38. For the line generated by the first unit it gives $L\le49$, below 64. For the third unit it gives $L\le69$. Table 9 lists the ten pairs of row and image that survive these bounds. A line is encoded by the binary mask of its generator, with the first coordinate as the low bit.

### 10.4 Enumerating the affine equations on each slice

For a row and image in Table 9 let $\pi:U^*\to U^*/D$ be the quotient map. Choose a largest coordinate subspace $I\subset U$ of dimension $k$ on which $\pi Q=0$, taking the one with the smallest binary mask when there are several, and let $Y$ be spanned by the other coordinates. Table 9 lists the coordinates that span $I$. For $y\in Y$ put $\delta_y(i)=\pi T(y,i,\cdot)$ and $A_I=(\pi A)|_I$. Given the value $(\pi A)(y)$, the eligible points of the slice $y+I$ satisfy an affine equation with linear part $\delta_y+A_I$. A nonempty solution set has exactly $n_y=|\ker(\delta_y+A_I)|$ elements.

Among the slices that meet $X$ choose one with the largest $n_y$, and translate a member of $X$ in it to zero. Replacing $G(v)$ by $G(v+t)$ for this member $t$ keeps the constant term zero and adds $T(t,v,\cdot)$ to the linear part. It preserves $T$ and $D$ and permutes the slices with their capacities. With $\rho_I=\operatorname{rank}A_I$ in the new coordinates, $n_0=2^{k-\rho_I}$. All slices with larger $n_y$ contain no point of $X$, and the enumeration omits them. Thus at most $2^{d-\rho_I}$ positions remain. Each threshold exceeds $2^{d-3}$, so it suffices to enumerate $\rho_I=0,1,2$. List each possible image subspace of that dimension, and map the $k$ units to its members in all ways that span it.

It remains to choose the outer map $\alpha=(\pi A)|_Y$, a linear map $Y\to U^*/D$. In each slice $y$ that is not omitted, group the points $y+i$ by $v=\pi Q(y+i)+A_Ii$. A group has $n_y$ points, and they are eligible exactly when $\alpha(y)=v$. Thus the pair $(A_I,\alpha)$ retains the labels
$$
 Z=\bigl\{y+i:\ n_y\le2^{k-\rho_I},\ \pi Q(y+i)+A_Ii=\alpha(y)\bigr\},
$$
and $Z$ contains the labels of $X$ for every realization in this normalization. We call $(A_I,\alpha)$ a *full assignment* if $|Z|$ reaches the threshold of §10.3, which applies to $|Z|$ because its arguments use only the occupied labels. To find all full assignments, suppose that $\alpha$ is fixed on a subspace $J_0\subseteq Y$, starting with $J_0=0$. On an unassigned coset $t+J_0$, each trial value $\alpha(t)$ fixes $\alpha$ on $t+J_0$ by linearity. A slice $y$ of $t+J_0$ then contributes the $n_y$ points of its group with $v=\alpha(y)$, or nothing if it is omitted or has no such group. For each unassigned coset take the largest total contribution over all trial values. Adding these maxima to $|Z\cap(J_0+I)|$ bounds $|Z|$ under any extension, so a branch below the threshold can be discarded. Otherwise the program tries on one unassigned coset all values that can still reach the threshold, which doubles $J_0$. If one side of a nonconstant cut on the $z$ coordinates has capacity below eight, Lemma 2.4(iii) excludes the realization.

For $D=0$ the program tests all subspaces of codimension two in $U$ and keeps those on which the tensor vanishes, by evaluating it on all triples of basis vectors. Their inverse images in $V$ satisfy the hypothesis of Lemma 10.3. If the capacity outside one coset is less than 32, that coset contains more than 32 members of $X$, and Lemma 10.3 applies. For both surviving image lines all assignments already fail the cut test.

| Row of [7] | Generator | $I$ | Full assignments | Pass cuts | Majority | 18 labels | 26 labels |
|----------:|---------:|-----:|-----------:|-------:|--------:|-------:|-------:|
| 7 | 0 | 246 | 645,120 | 0 | 0 | 0 | 0 |
| 9 | 0 | 146 | 809,728 | 56,320 | 56,064 | 0 | 256 |
| 10 | 0 | 34 | 288 | 288 | 0 | 288 | 0 |
| 11 | 0 | 145 | 76,800 | 28,416 | 28,416 | 0 | 0 |
| 12 | 0 | 3567 | 43,008 | 0 | 0 | 0 | 0 |
| 13 | 0 | 146 | 23,296 | 1,024 | 1,024 | 0 | 0 |
| 16 | 0 | 2468 | 256 | 256 | 256 | 0 | 0 |
| 18 | 0 | 246 | 0 | 0 | 0 | 0 | 0 |
| 12 | 1 | 23578 | 2,048 | 0 | 0 | 0 | 0 |
| 13 | 4 | 12456 | 2,048 | 0 | 0 | 0 | 0 |
| Total | | | 1,602,592 | 86,304 | 85,760 | 288 | 256 |

Table: The slice enumeration at ranks seven and eight. The column $I$ lists the coordinates that span $I$, and the column "Majority" counts the assignments that Lemma 10.3 settles.

Each column counts full assignments $(A_I,\alpha)$, and different assignments may give the same set $Z$. The last two columns count the assignments that pass the cut test, are not settled by Lemma 10.3 and have a set $Z$ of 18 or 26 labels. In the example of row 13, every one of the 1,024 assignments with $D=0$ that pass the cut test has a strict majority. The line with generator 4 gives no assignment that passes the cuts.

### 10.5 The two families of rank seven

*Eighteen labels.* For each of the 288 assignments in row 10 the set $Z$ has eighteen labels, each of capacity four. Use the weight test of §9.2 with seven quotient bits and no required nonempty cell. Write $m_j=a_j+2b_j+4d_j$ for the cell sizes with binary digits. The rows $r$ that evaluate the seven coordinates and the constant on the labels satisfy
$$
 \sum_jr_jr'_ja_j\equiv0\pmod2,\qquad
 \sum_jr_jb_j\equiv\tfrac12\sum_jr_ja_j\pmod2 .
$$
The first relation says that affine evaluation words meet evenly, and the second that a word has weight divisible by four. The program solves these binary systems in turn and then chooses the fours with $0\le m_j\le4$ and $\sum_jm_j=64$. This gives 51,840 arrays over the 288 assignments, and each of them passes one of the following tests. A label plane with mass at least fifteen lifts to fifteen members of $X$ in an affine four-flat, and Proposition 7.1 applies. An affine cut with fewer than eight points is excluded by Lemma 2.4(iii). Otherwise the program finds a three-dimensional space of points on whose seven nonzero elements the transform of the array is nonzero, and Lemma 2.1 applies, since at these points $W_X$ equals the transform of the array.

*Twenty-six labels.* For each of the 256 assignments in row 9, the program finds a subspace of codimension two as in §10.4 whose four cosets $C_0,C_1,C_2,C_3$ contain $18,4,4,0$ labels of $Z$. Call $S_0=Z\cap C_0$ the central sheet and $S_1=Z\cap C_1$, $S_2=Z\cap C_2$ the outer sheets. The program checks the following facts for every assignment, since the counts alone do not imply them. In the seven-dimensional label space it finds a direction such that the quotient by this line maps $S_0$ to a nine-point set. The images of $S_1$ and $S_2$ are affine planes with independent direction spaces $I_1,I_2$, and the image of $S_0$ is a translate of $(I_1\setminus\{0\})+(I_2\setminus\{0\})$. After subtracting this translation, one point from each outer plane extends $I_1+I_2$ by two independent directions. These tests give two independent sheet bits and a two-bit row coordinate $i\in I_1$. The center has the rows $i=1,2,3$, with six labels in each row. Sheet $S_1$ meets each of the four rows once, and $i$ is constant on $S_2$. An affine change by the sheet bit of $S_2$ makes this constant zero. Every coordinate used on the collapsed labels pulls back to an affine evaluation on $X$.

If one of the outer sheets has fewer than sixteen points of $X$, the central coset has more than 32, and Lemma 10.3 applies. Otherwise both outer sheets have sixteen points, four per cell. Let $r_i$ be the numbers of points in the central rows, with total 32, and put $\Gamma(u)=\sum_{i\ne0}r_i(-1)^{u\cdot i}$ for $u\in I_1^*$. For $u\ne0$ the contribution of $S_1$ cancels. At the point with row frequency $u$, sheet bits $t_1,t_2$ and all other coordinates zero, the transform equals, up to one overall sign,
$$
 \Gamma(u)+16(-1)^{t_2} .
$$
Since $\sum_{u\ne0}\Gamma(u)=-32$, at most two of the three values $\Gamma(u)$ have magnitude sixteen: three numbers of magnitude sixteen sum to an odd multiple of sixteen. Only those $u$ constrain the sign $(-1)^{t_2}$. Two distinct nonzero $u$ are linearly independent, so the required signs extend to $t_2=\ell(u)$ for a linear functional $\ell$. The map $(u,t_1)\mapsto(u,t_1,\ell(u))$ is linear and injective, so its image is a three-dimensional space of points. At $u=0$ and $t_1=1$ the transform is $32-16+16=32$ up to sign. Thus $W_X$ is nonzero at all seven nonzero points of this space, and it complements $E$ by Lemma 2.1.

This settles every row of Table 9 and proves Theorem 10.1. $\square$

## 11. Contraction rank nine

This section proves the following theorem. A character bound reduces the 317 types of nondegenerate forms in nine variables to ten and excludes three of them (§11.2), and §§11.3–11.6 exclude the other seven or show that they give a tiling.

**Theorem 11.1.** Let $(E,X)$ be a 64-point spectral pair in $\mathbb F_2^9$ with $\rho(T_E)=9$. Then $E$ has a three-dimensional subspace complement, and $X$ tiles.

### 11.1 The critical equations

By Lemma 2.2 we may assume that $(E,X)$ is reduced. At any later step, a four-point hyperplane section or a period of $X$ also proves the theorem: Lemma 2.2 shows that both members tile, and Corollary 7.4 gives $E$ a subspace complement because $\rho=9$. Write $T=T_E$ and $q=q_E$, and let $G$ be the critical map of Lemma 2.6. Use coordinates for a representative of the catalogue [7], with squarefree cubic $p_0$ and gradient $Q_0=(D_ip_0)_i$. By Lemma 2.6(ii) there is a matrix $A$ with
$$
 G(x)=Q_0(x)+Ax,\qquad G|_X=0,\qquad q(x)=x\cdot G(x)=p_0(x)+x\cdot Ax .       \tag{11.1}
$$
The matrix $A$ records all lower terms and need not be symmetric.

### 11.2 From 317 types to ten

Let $r_h$ be the rank of $T(h,\cdot,\cdot)$, and put $w_h=16\cdot2^{-r_h/2}$ and $\Omega=\sum_hw_h$. The quadratic function $x\mapsto h\cdot G(x)$ has a character sum of magnitude at most $512w_h/16$. Indeed its squared magnitude is a sum over differences, and translations outside the polar radical contribute zero. If the quadratic function takes the value one at a vector of the radical, translation by that vector cancels its sum. In particular $h$ lies in its own radical, with value $q(h)$. Averaging the equations $G(x)=0$ over characters and counting the 64 points of $X$ gives
$$
 1024\le\sum_{q(h)=0}w_h .                                                     \tag{11.2}
$$
The same bound for the quadratic function $q(x+h)+q(x)$ gives $(512-2\operatorname{wt}(q))^2\le32\,\Omega$. A cubic Boolean function in nine variables without constant term has weight divisible by four: in the integer expansion of an exclusive or of monomials, a product of $j$ monomials contributes a multiple of $2^{j-1+9-\min(9,3j)}$, and these exponents are at least two. Thus $\operatorname{wt}(q)$ is at least the first multiple of four at or above $(512-\lfloor\sqrt{32\,\Omega}\rfloor)/2$. Call it $m$. Since $q(0)=0$, we may subtract the $m$ smallest weights $w_h$ with $h\ne0$ from $\Omega$ in (11.2).

The catalogue [7] gives representatives in ten coordinates. A nondegenerate form in nine variables acquires a one-dimensional radical when one adds a zero coordinate, and conversely it descends to the quotient by that radical. This identifies the types we need with the 317 rows of natural dimension nine, rows 32–348 of [7]. The nine-variable classification [8] has 349 classes, which matches the zero form and the 348 rows of [7] of natural dimension at most nine. The program reads these 348 rows, chooses coordinate vectors with independent contractions and restricts the form to their span, which represents the quotient. On the 317 rows of natural dimension nine it computes all 512 ranks $r_h$. For 268 rows $\Omega<1024$. For another 39 rows the subtraction above violates (11.2). Table 10 lists the remaining ten rows in the notation of Table\ 2.

| Row | Cubic representative | Argument |
|---:|---|---|
| 32 | 123 + 145 + 167 + 189 | Two layers (§11.3) |
| 33 | 123 + 145 + 168 + 179 + 469 | Four layers (§11.4) |
| 34 | 123 + 145 + 167 + 789 | Four layers (§11.4) |
| 37 | 123 + 178 + 345 + 379 + 567 | Critical fibers (§11.5) |
| 38 | 123 + 456 + 789 | Product (§11.3) |
| 41 | 134 + 247 + 356 + 389 + 456 | Critical fibers (§11.5) |
| 46 | 158 + 246 + 368 + 567 + 789 | Parity flats (§11.2) |
| 52 | 123 + 178 + 345 + 379 + 568 | Parity flats (§11.2) |
| 55 | 123 + 345 + 567 + 789 | Eight layers (§11.6) |
| 64 | 123 + 145 + 168 + 279 + 357 | Parity flats (§11.2) |

Table: The ten types of rank nine that survive the bound (11.2).

For rows 46, 52 and 64 let $k=2$, and put $b_h=1$ if $w_h<k$ and $b_h=0$ otherwise. Replacing the bit $b_h$ by $q(h)$ costs $|w_h-k|$ when the two differ. Consequently
$$
 \sum_{q(h)=0}w_h
 =\Omega-k\operatorname{wt}(q)+\sum_{w_h<k}(k-w_h)-\sum_{q(h)\ne b_h}|w_h-k| .
$$
For each row we collect affine three-flats of nonzero vectors on which $q$ and $b$ must disagree somewhere. Every monomial of degree one or two sums to zero over an affine three-flat, so by (11.1) the sum of $q(h)+p_0(h)$ over such a flat is zero. Hence, if the sum of $p_0(h)+b_h$ over a flat is odd, then $q$ and $b$ disagree somewhere on the flat. Encode vectors as integers with the first coordinate as the low bit, and give each nonzero $h$ an allowance equal to its cost $|w_h-k|$. Run through the quadruples $x<y<z<h$ of nonzero vectors in lexicographic order and form
$$
 F=(x,\ y,\ z,\ x+y+z,\ h,\ x+y+h,\ x+z+h,\ y+z+h).
$$
Keep $F$ when its entries increase strictly, all of them have positive allowance and the sum of $p_0+b$ over them is odd, and then lower the allowance of each entry by one. This keeps 32, 30 and 38 flats for the three rows. Each kept flat contains a point with $q(h)\ne b_h$, and each $h$ lies in at most $|w_h-k|$ kept flats, so the last sum in the identity is at least the number of kept flats. Here $m=160$, and $\Omega$ is 1216, 1232 and 1232. Substituting $\operatorname{wt}(q)\ge m$ bounds the first three terms on the right by 1024, 1040 and 1040. Subtracting the numbers of flats leaves at most 992, 1010 and 1002, which contradicts (11.2).

### 11.3 Two layers and a product

In row 32 put $t=x_1$. The cubic is $t$ times a quadratic on the eight horizontal coordinates whose polar map $B_1$ has rank eight. On $t=0$ and $t=1$ the eight horizontal equations in (11.1) have the matrices $M$ and $M+B_1$. Both layers occur, and each has at least eight points by Lemma 2.4(iii). Their matrix ranks are therefore at most five, and they sum to at least eight. If the smaller rank is three, the other is at least five, and the total capacity is at most $32+8=40$. If both ranks are at least four, the capacity is at most 32. A smaller rank below three would force the other above five. Hence row 32 does not occur in a reduced pair.

Row 38 needs a different count. In each of the three blocks of three variables, append the three gradient coordinates to the original coordinates. The possible values of a block are
$$
 \mathcal K=\{(a,b,c,bc,ac,ab): a,b,c\in\mathbb F_2\}.
$$
The seven functions $1,a,b,c,bc,ac,ab$ are linearly independent on the cube, so the only affine dependence among the eight points of $\mathcal K$ is the sum of all eight. Hence an affine flat of dimension $d$ in the six-dimensional space contains at most $m(d)=1,2,3,4,5,6,8$ points of $\mathcal K$ for $d=0,\ldots,6$.

By (11.1), $X$ with its gradient coordinates lies in the intersection of $\mathcal K^3$ with the nine-dimensional graph $L$ of a linear map. Project $L$ to one block, its kernel to the next block, and the remaining kernel to the last block. The three image dimensions $a,b,c$ sum to nine, and successive fibers bound the intersection by $m(a)m(b)m(c)$. For the sorted possibilities $(0,3,6)$, $(0,4,5)$, $(1,2,6)$, $(1,3,5)$, $(1,4,4)$, $(2,2,5)$, $(2,3,4)$, $(3,3,3)$ the bounds are $32,30,48,48,50,54,60,64$. Putting each block first shows that all three block projections have dimension three. Thus $L$ is their product, and equality makes $X$ a product of three four-point sets. Projection to the nine original coordinates is injective on $L$, because $L$ is a graph, and it acts blockwise. So $X$ is a product of three four-point sets in the three blocks of original coordinates. Each factor misses a nonzero difference, since it has at most six. The three corresponding lines span a subspace that complements $X$. For each factor choose a nonzero frequency at which its Walsh coefficient is nonzero, which exists by Fourier inversion. The span of the three frequencies has nonzero values of $W_X$ at all its points, so it complements $E$ by Lemma 2.1.

### 11.4 Four layers for rows 33 and 34

Write both cubics as $aq_1(h)+bq_2(h)+abc$ on a seven-dimensional space of horizontal variables $h$ that includes the coordinate $c$. Let $B_1,B_2$ be the polar maps of the horizontal quadratics $q_1,q_2$. Both vanish on the vector along $c$. At fixed $(a,b)$ the seven horizontal equations have the linear matrix $M_{ab}=M+aB_1+bB_2$, and their solutions lie in an affine coset of its kernel. The two remaining equations, which we call vertical, have the polar maps $B_1,B_2$ on that coset. The equation indexed by $c$ expresses $ab$ as an affine evaluation on $X$. Hence each of the four label indicators is an affine evaluation, and each occupied layer has a size divisible by four and at least eight. Full span requires at least three occupied labels. Translate a layer of least horizontal rank to $00$ and absorb the translation in the affine terms. Call its rank $r$.

On a horizontal kernel of dimension $n$, the common zeros of the two vertical equations number at most
$$
 \frac14\sum_{B\in\{0,B_1,B_2,B_1+B_2\}}2^{\,n-\operatorname{rank}(B|_{\ker M_{ab}})/2} .        \tag{11.3}
$$
This is the character average of the two equations, with each quadratic sum bounded separately. Restricting an alternating form to a subspace of codimension $j$ lowers its rank by at most $2j$.

*Row 33.* Take $(a,b,c)=(x_1,x_4,x_5)$. Then $q_1=x_2x_3+x_6x_8+x_7x_9$ and $q_2=x_6x_9$. Both $B_1$ and $B_1+B_2$ have rank six and kernel $\langle c\rangle$. A layer with the other value of $a$ than the least-rank layer has rank at least $6-r$. If $r\le1$, those two layers have capacity at most four, so both are empty. If $r\ge3$, every layer has capacity at most 16, so all four layers fill four-dimensional affine cosets of their kernels. Matrices with different $a$ and equal $b$ then have ranks summing to six, and their sum has rank six. Hence their images meet only in zero. They agree on $c$, since their sum vanishes at $c$, so both vanish at $c$. The full layers therefore have the common period $c$.

If $r=2$, the two layers with the other value of $a$ have capacity at most eight each. In the other layer with the same value of $a$, a kernel of dimension at most four has at most 16 points. On a kernel of dimension five, both $B_1$ and $B_1+B_2$ have rank at least two, and (11.3) is at most $(32+16+32+16)/4=24$. The total of 64 forces the sizes $24,24,8,8$ and the ranks $2,2,4,4$. Equality of the rank sums for both pairs of matrices with different $a$ puts $c$ in all four kernels. Adding $c$ changes the two vertical equations by $(b+s,a+t)$, with $s,t$ fixed by the linear terms. This vanishes at only one label. At the other three labels at most half of the kernel coset can be used. Both 24-point layers would need more than half of 32 points, a contradiction.

*Row 34.* Take $(a,b,c)=(x_1,x_7,x_6)$. The horizontal space splits as $Z_4\oplus Z_2\oplus\langle c\rangle$. The polar maps $B_1,B_2$ are nondegenerate on $Z_4$ and $Z_2$, respectively, and zero on the other summands. Diagonally opposite layers have the matrix difference $B_1+B_2$ of rank six. For $r\ge3$ the argument for full layers again gives the period $c$.

For $r=2$, suppose all four layers occur. Then the layer $11$ has rank exactly four. Equality of ranks also holds for the transposes, so the transposes of the matrices at $00$ and $11$ both vanish at $c$. Then the equation indexed by $c$ has no horizontal term and expresses $ab$ as an affine function of $a,b$ at all four labels, which is impossible. Hence exactly three layers occur. On a layer of rank two the kernel has dimension five. The restriction of $B_1+B_2$ to it has rank at least two, so at least two of $B_1,B_2,B_1+B_2$ restrict nontrivially, and by (11.3) the capacity is at most 24. With at most one layer of rank two the total is at most $24+16+16$. Two layers of rank two must be adjacent, and the remaining layer is opposite one of them and has rank at least four. The total is then at most $24+24+8$.

For $r=0$, the layer $11$ has capacity two. The kernel at $10$ is $Z_2+\langle c\rangle$, on which the second vertical equation has at most $(8+4)/2=6$ solutions. Both layers are empty. For $r=1$ write $M=p\ell^{\mathsf T}$ with nonzero covectors $p,\ell$. The layer $11$ has rank at least five and is empty, so the other three occur. In particular $M+B_1$ has rank three or four.

If its rank is three, both $p$ and $\ell$ lie in $Z_4^*$, because a rank-one perturbation can lower the rank only when its output and input covectors lie in the image and the row space. At $00$, $10$, $01$ the kernels are $Z_3+Z_2+\langle c\rangle$, $Z_1+Z_2+\langle c\rangle$ and $Z_3+\langle c\rangle$ for a hyperplane $Z_3$ and a line $Z_1$ in $Z_4$. The restricted ranks of $(B_1,B_2,B_1+B_2)$ are $(2,2,4)$, $(0,2,2)$ and $(2,0,2)$. Bound (11.3) gives $36+12+12=60$.

If $M+B_1$ has rank four, its eight-point kernel coset is full, and the restriction of $B_2$ to the kernel is zero. Hence $\ell\notin Z_4^*$, since otherwise $Z_2$ would lie in this kernel. If $p$ were also outside $Z_4^*$, the rank would rise to five. Thus $p\in Z_4^*$, and $M+B_2$ has rank at least two. If $\ell(c)=0$, all horizontal kernels contain $c$. The full layer $10$ must sit at the unique label at which both vertical equations are invariant under adding $c$. The other two layers use at most half of their kernel cosets, which gives at most $8+32+16=56$ points. If $\ell(c)=1$, the kernel at $00$ projects bijectively onto $Z_4+Z_2$. Its three restricted ranks are $4,2,6$, and (11.3) gives 30. Now neither $p$ nor $\ell$ lies in $Z_2^*$, so $M+B_2$ has rank three, and the total is at most $30+8+16=54$. This completes rows 33 and 34.

### 11.5 The critical fibers of rows 37 and 41

For each of these tensors the ranks $0,2,4,6$ occur $1,19,108,384$ times. Thus $\Omega=1368$ and $m=152$. Let $L$ be the set of the 127 nonzero vectors of rank at most four. For a possible $q$ put
$$
 e=|\{h\in L:q(h)=1\}|+2|\{h:r_h=2,\ q(h)=1\}| .
$$
Inequality (11.2) gives $\operatorname{wt}(q)+e\le172$, hence $e\le20$. The correction $q+p_0$ in (11.1) has 45 coefficients, one for each monomial of degree one or two. Evaluate these monomials on $L$. The resulting matrix has rank 28, and its rows contain four disjoint bases of its row space; the program finds them by a greedy choice from the rows in random order. Some basis has at most five rows with $q=1$. For each basis and each pattern of values of $q$ on its rows with at most five ones, the values of the correction $q+p_0$ on these rows determine its values on $L$ by linearity, and the program computes $e$. Only the zero pattern on $L$ has $e\le20$. Solving $q|_L=0$ leaves 17 free bits. Of the $2^{17}$ resulting truth tables exactly 1,536 have weight at most 172, and each of them has weight 160.

For each table the margin $\sum_{q(h)=0}w_h-1024$ in (11.2) is 24. Call $h$ *live* if the character sum of $x\mapsto h\cdot G(x)$ is nonzero. Suppose $q(h)=q(d)=0$, $T(h,d,\cdot)=0$ and $q(h+d)=1$. Then (11.1) gives $h\cdot G(d)+d\cdot G(h)=1$. If both $h$ and $d$ were live, both terms would vanish by the radical condition of §11.2. For each $h$, sum the weights $w_d$ of all such conflicting $d$. A sum greater than 24 forces $h$ to be inactive. For each of the 1,536 tables exactly three directions fail in this way, all of rank two. Their weights use up the margin of 24. Since an inactive direction contributes nothing to the average that gives (11.2), every other zero direction is live.

Choose the upper triangular matrix $A_0$ with $q+p_0=x\cdot A_0x$. Every other matrix with this property is $A_0+N$ with $N$ alternating. For every live zero direction $h$ and every $d$ in its polar radical we obtain the linear equation
$$
 h\cdot Nd=h\cdot\bigl(Q_0(d)+A_0d\bigr).
$$
The system for the 36 entries of $N$ is consistent and has rank 27 in every case. The nine matrices $T(z,\cdot,\cdot)$, for $z$ in a basis, satisfy all homogeneous equations and are independent, so they span the homogeneous solutions. Thus, for one solution with map $G_0$, the possible maps are $x\mapsto G_0(x+z)+G_0(z)$. Their zero sets are translates of fibers of $G_0$. In each table exactly one fiber has at least 64 points. It has exactly 64, and in every case some linear evaluation word on it has weight not divisible by four. Translation preserves this, so by Lemma 2.4(ii) no such fiber can be $X$.

### 11.6 Eight layers for row 55

Write the last cubic as
$$
 aq_1(u)+bq_2(v)+t(aw_1+bw_2).
$$
Here $(a,t,b)=(x_3,x_5,x_7)$, and the six horizontal coordinates fall into three planes $U_1,W,U_2$ on $(x_1,x_2)$, $(x_4,x_6)$, $(x_8,x_9)$. The quadratics on the outer planes are the products of their two coordinates, with polar maps $B_1,B_2$. At fixed $z=(a,b)$ the horizontal matrices are $M_z=M+aB_1+bB_2$, independent of $t$. Write $K_z=\ker M_z$. Translate a label of least rank to $00$ and absorb the translation in the affine terms, so that $G(0)$ may be nonzero.

If all ranks are at least three, all eight layers must fill affine three-dimensional spaces. Each kernel projects to a space of dimension at most one in both $U_1$ and $U_2$, because the two outer quadratic equations are constant on the full coset. Thus each kernel meets $W$ in a nonzero vector. These intersections with $W$ coincide, since $B_1,B_2$ vanish on $W$. This gives a common period. It remains to treat $r=\operatorname{rank}M\le2$.

First let $H$ be a four-dimensional subspace with $T(H,H,\cdot)=0$. Then $\psi(d)=(G(d)+G(0))|_H$ is a linear map $H\to H^*$, and we show that it has rank at most one. Let $x$ and $x+d$ be two members of $X$ in one coset $c+H$. Then $G(d)+G(0)=T(c,d,\cdot)$, and $\psi(d)=0$ because $T(d,H,\cdot)=0$. In each occupied coset fix one member of $X$. Its differences with the other members of $X$ in that coset are distinct nonzero vectors $d\in\ker\psi$. For each such $d$, the equation $T(c,d,\cdot)=G(d)+G(0)$ has at most $2^{5-r_d}$ solutions $c$ in $V/H$, because $T(\cdot,d,\cdot)$ descends to $V/H$ with rank $r_d$. Counting the fixed members and then the other members gives $|X|\le32+\sum_{0\ne d\in\ker\psi}2^{5-r_d}$. All $r_d\ge2$ by full contraction rank, so a map $\psi$ of rank at least two would give at most $32+3\cdot8=56$ points.

Apply this to the nine four-dimensional spaces $H=W+N_1+N_2$ with lines $N_i\subset U_i$. On these spaces $\psi$ is the restriction of the bilinear form of $M$. Enumerate the 651 planes in the six-dimensional dual. A matrix of rank two has an image plane and a row plane. Fix a basis of the first, and take the six ordered bases of the second to obtain the six matrices for this pair of planes. On $H$ the restriction has rank two exactly when both planes restrict with rank two to $H$. Discarding such pairs leaves 15,600 matrices of rank two. The ranks zero and one give one and 3,969 matrices. Of these matrices of ranks zero, one and two, 1, 3,969 and 14,872 have the least rank among the four $M_z$, as the translation above requires.

Write $S_t\subseteq\mathbb F_2^2$ for the occupied labels with a given $t$, and $L_t$ for the direction of their affine span. Both sets are nonempty, and $L_0+L_1=\mathbb F_2^2$ because $X$ spans. Identify $W$ with the two label coordinates by their dot product. The equations in the $W$ coordinates give $ta$ and $tb$ as affine evaluations on $X$, and they imply
$$
 \ker(M^{\mathsf T}|_W)=(L_0\cap L_1)^\perp .
$$
Indeed $t(d\cdot z)$ agrees on the occupied labels with an affine function of $z,t$ exactly when some slope $k$ annihilates $L_0$ and $k+d$ annihilates $L_1$, which is equivalent to $d\in(L_0\cap L_1)^\perp$. Since $X$ spans, the horizontal equation identifies this with the vanishing of the horizontal linear term $M^{\mathsf T}d$.

By the same equations, each line section of $S_t$, with the other value of $t$ suppressed, is an affine evaluation on $X$. With fewer than four occupied labels each nonempty layer therefore has a size divisible by four and at least eight. With four occupied labels the size of every pair of layers is divisible by four and at least eight, so the four sizes have the same residue, zero or two, modulo four. If both values of $t$ occur at $z$, subtracting their horizontal equations requires a common covector $\tau$ with $\tau+z_W\in\operatorname{im}M_z$, where $z_W$ evaluates $w$ as $aw_1+bw_2$.

Before the two outer quadratic equations are applied, the equation indexed by $t$ restricts each layer to a coset with direction $K'_z=K_z\cap\ker(\ell+z_W)$ for a single covector $\ell$. Use (11.3) on that kernel. For $v\in K'_z\cap W$, the two outer equations change by $(S+tI)v$ for a common two-by-two matrix $S$ of linear terms. Hence a character term in (11.3) is zero if its linear combination has nonzero slope there. The program tries the 64 possible $\ell$, the 16 matrices $S$ and all ordered pairs $(S_0,S_1)$ of nonempty sets of occupied labels, with the same $\ell$ and $S$ for all layers. For each value of $t$ and each admissible residue, zero or two with four occupied labels and zero otherwise, it lowers every bound from (11.3) to the largest number not above it with that residue modulo four. It rejects the residue if some size is not positive, if two sizes sum to less than eight with four labels, or if some size is below eight with fewer labels, and it keeps the largest total over the remaining residues. A choice passes when the totals for $t=0$ and $t=1$ add up to at least 64. The first test uses these rounded bounds from (11.3) on the kernels $K_z$, together with the label conditions above and a common $\tau$. The second uses $K'_z$ for a common $\ell$, and the third adds the cancellations from a common $S$. Table 11 gives the numbers of matrices that survive each test.

| Rank of $M$ | Matrices | Least rank | Label and common $\tau$ tests | Common $\ell$ | Common $S$ |
|----------:|--------:|---------:|--------------------:|---------:|----------:|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 3,969 | 3,969 | 396 | 12 | 0 |
| 2 | 15,600 | 14,872 | 36 | 0 | 0 |

Table: The matrices $M$ for row 55 that survive each test. The column "Least rank" counts those of least rank among the four $M_z$.

Only the zero matrix survives, with two choices of $(\ell,S,S_0,S_1)$. They differ by exchanging $t=0$ and $t=1$, which replaces $S$ by $S+I$. Choose $t$ so that $M=0$, $\ell=0$, $S=0$, all four labels occur at $t=0$, and only $z=00$ occurs at $t=1$. At $t=0$ the bounds in the order $00,10,01,11$ are $36,6,6,2$, and the remaining layer has capacity 16. A nonempty layer $11$ forces the residue two, so the sizes are $34,6,6,2,16$.

On $t=0$, $z=00$, the solutions of all critical equations are invariant under $W$. Their number is a multiple of four between 34 and 36, so adding the two missing points gives 36 points. These form a union of cosets of the plane $W$, so their sum is zero. In the other three layers at $t=0$ all solutions occur, by equality with the bounds. In each of them, adding a vector of $W$ annihilated by $z_W$ preserves every equation. These three layers split into $3,3,1$ pairs along the three different lines of $W$, and their three sums add to zero. In the last layer $t=1$, $z=00$, the two outer equations give the two $W$ coordinates as quadratic functions of the four outer coordinates, since their slope on $W$ is the identity. This graph has all 16 inputs. Every polynomial of degree at most two on four bits has even weight, so this layer also has sum zero. The enlarged 66-point set therefore has sum zero. Removing two different points gives a nonzero sum for $X$, which contradicts Lemma 2.4(ii). This excludes the last configuration and completes the proof of Theorem 11.1. $\square$

## 12. Proof of Theorem 1.1

Let $E$ be a 64-point spectral set with spectrum $X$. If $E$ or $X$ lies in an affine hyperplane, has a period or has a four-point hyperplane section, then $E$ tiles by Lemma 2.2. Otherwise, after translation, $(E,X)$ is reduced, and $\rho=\rho(T_E)$ is one of $0,3,5,6,7,8,9$ by Lemma 2.7. Then $E$ tiles by Proposition 3.2 and Lemma 2.5 for $\rho=0$, by Proposition 3.4 for $\rho=3$, by Theorem 8.1 for $\rho=5$, by Theorem 9.1 for $\rho=6$, by Theorem 10.1 for $\rho=7,8$ and by Theorem 11.1 for $\rho=9$.

If $E$ is triply even, it has a three-dimensional subspace complement: by Lemma 2.2(a) when it lies in an affine hyperplane, and by Proposition 3.2 otherwise. With [1, Thm. 1.2] this also proves Corollary 1.2. $\square$

## AI use

GPT-6.2 Astra (OpenAI) found the proofs in this paper, wrote the programs that check the finite steps and the Lean 4 proofs of the auxiliary lemmas, and wrote first versions of the text. Instances of GPT-6.2 Sol (OpenAI) started by Astra repeated the computations with separate programs: the eight images, the graph orbits and the thirteen subspace bounds of §§4–6, the configurations of §7.1, the profiles and arrays of §8, the example of [2], the case $m=8$ of Lemma 10.2, the ten rows of Table 9 and the screen of the 317 types. They also checked the arguments of §7. Claude Opus 5.5 (Anthropic) refereed the proof. With its own programs it recomputed the classification of §4 and the enumeration of §5, computed the largest orthogonal families on the 13 remaining graphs of §6 and compared the catalogue with [7]. Other instances of Claude Opus 5.5 rechecked §§7–11. Claude Opus 5.5 assembled and revised this paper and wrote the Chinese copy. GPT-6.2 Astra refereed an earlier version of the paper. GPT-6.3 Astra (OpenAI) refereed this revision and proposed the construction of the flats in §11.2. Claude Opus 5.5 wrote the programs for this construction and for the count of matrices of least rank in §11.6. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[1] S. J. Ferguson and J. Iosevich, *Fuglede's conjecture holds in $\mathbb F_p^d$ for $p=2$, $d=8$ and $p=11$, $d=3$*, preprint, arXiv:2610.30712v1, 22 October 2026. Section and statement numbers refer to version 1.

[2] S. J. Ferguson and J. Iosevich, *Tiling without a subspace complement: a sharp counterexample in dimension nine over the field with two elements*, preprint, arXiv:2610.42005v1, 30 October 2026.

[3] S. J. Ferguson and J. Iosevich, *Fuglede's conjecture holds in eight dimensions over the field with two elements*, preprint, arXiv:2610.36417v1, 26 October 2026.

[4] D. D. Goyal, *A 64-point spectral tile in $\mathbb F_2^9$ with no periodic complement*, preprint with a Lean formalization, 30 October 2026, https://github.com/dvgyl/math-and-theory (snapshot 0df6158e3818).

[5] B. Fuglede, *Commuting self-adjoint partial differential operators and a group theoretic problem*, Journal of Functional Analysis 16 (1974), 101–121.

[6] K. Khoruzhii, P. Gelß and S. Pokutta, *Classification of Boolean cubic forms in ten variables*, preprint, arXiv:2606.28473, 26 June 2026.

[7] K. Khoruzhii, P. Gelß and S. Pokutta, *BCF10: Boolean cubic forms in ten variables*, data set, version 1.0, Zenodo, 20 June 2026, doi:10.5281/zenodo.20773273.

[8] P. Langevin and E. Brier, *Boolean cubic forms in 9 variables*, web page, https://langevin.univ-tln.fr/project/cubics/, accessed 28 November 2026.

[9] Z. Lin, *math-conjecture-blitz: proofs and counterexamples for open conjectures*, software repository, folder `fuglede-f2-9`, https://github.com/oscar030406/math-conjecture-blitz, archived on Zenodo, doi:10.5281/zenodo.24593180.
