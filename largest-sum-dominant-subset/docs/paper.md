---
title: The largest sum-dominant subsets of an interval
author: Zexin Lin
date: "28 December 2026"
abstract: |
  A finite set $A$ of integers is sum-dominant if $|A+A|>|A-A|$. Chu conjectured that for $n\ge16$ the largest sum-dominant subsets of $\{0,1,\dots,n-1\}$ have exactly $n-7$ elements, and Zhang proved this in October 2026. We give another proof. We then ask how large a subset with $|A+A|-|A-A|\ge c$ can be. For every integer $c\ge1$ there is an integer $r_c$ such that for all $n\ge4r_c$ the largest of these subsets have $n-r_c$ elements. Results posted on GitHub in December 2026 show that $r_c-c$ has the order $c^{3/4}$ and that the quotient $(r_c-c)/c^{3/4}$ has upper limit at most $2^{9/4}$. We prove that its lower limit is at least $\sqrt{8/3}>1.63$, where the earlier bound was about $0.92$. Small values of $c$ follow a different rule. We have $r_1=7$, $r_2=8$ and, by a computer search, $r_c=3c+4$ for $3\le c\le25$, but $r_c\le3c+3$ for every $c\ge29$. All proofs rest on a formula for $|A+A|-|A-A|$ when $A$ misses few elements of $\{0,1,\dots,n-1\}$: the difference then depends only on the missing elements near the two ends.
---

## 1. Introduction

For a finite set $A$ of integers write $A+A=\{a+b:a,b\in A\}$ and $A-A=\{a-b:a,b\in A\}$. The set $A$ is *sum-dominant* if $|A+A|>|A-A|$. Such sets are also called MSTD sets, for "more sums than differences". Since $a+b=b+a$ while $a-b\ne b-a$ for $a\ne b$, one expects more differences than sums. Martin and O'Bryant [8] proved nonetheless that a positive proportion of the subsets of $\{0,1,\dots,n-1\}$ is sum-dominant, and Zhao [14] showed that this proportion converges, by studying the sums and differences that are missing near the two ends. Hegarty [4] proved with a computer search that a sum-dominant set has at least 8 elements. Chu [1] gave a proof without computers that a sum-dominant set has at least 7 elements, and Do and Nguyen [3] proved without computers that sets of 7 elements are not sum-dominant.

Chu [2] asked how large a sum-dominant subset of an interval can be. Write $[a,b]$ for the set of integers $x$ with $a\le x\le b$, and $I_n=[0,n-1]$.

**Theorem (Chu [2, Theorem 1.2]).** Let $n\ge16$, and let $N$ be the largest number of elements of a sum-dominant subset of $I_n$. Then $n-7\le N\le n-4$.

**Conjecture (Chu [2, Conjecture 1.3]).** For every $n\ge16$, $N=n-7$.

In the journal version of [2], Theorem 1.2 and Conjecture 1.3 let $N$ be the cardinality of "the largest sum-dominant subset(s) of $\{0, 1, \dots, n-1\}$", as above. In both versions of the arXiv preprint (arXiv:1906.03793), the same sentence continues with "that contain(s) $0$ and $n-1$", so there the theorem and the conjecture concern only the subsets of $I_n$ that contain $0$ and $n-1$. The lower bound comes from an explicit set that contains $0$ and $n-1$, the set $K_n$ of Theorem 1.1 below (see [2, Lemma 4.1] for $n\ge17$ and Section 4 for $n=16$). Since $N\le n-4$, it remains to show in both versions that no sum-dominant subset of $I_n$ misses only four, five or six elements. Chu checked the conjecture by computer for $16\le n\le34$ [2, p. 3], and Table 1 of Mathur and Wong [9] lists the value $n-7$ for $16\le n\le47$. Zhang [13] proved the conjecture in both versions in October 2026. Three GitHub repositories contain further work on it that is older than version 1 of this paper: an outline of a complete proof, with a computer check for $n\le40$, of 28 October 2026 [16], a Lean proof of 27 November 2026 [17], and a proof of 15 December 2026 [15].

We give another proof. It also finds the extremal sets for $n\ge19$, and it leads to the larger differences that Theorems 1.2 and 1.3 treat.

**Theorem 1.1.** Let $n\ge16$. No subset of $I_n$ that misses at most six elements is sum-dominant, and the set
$$K_n=I_n\setminus\{3,5,6,n-7,n-6,n-5,n-3\}$$
is sum-dominant. Hence the largest sum-dominant subsets of $I_n$ have $n-7$ elements, and so do the largest sum-dominant subsets that contain $0$ and $n-1$. For $n\ge19$ exactly four subsets of $I_n$ with $n-7$ elements are sum-dominant: $K_n$, the set
$$L_n=I_n\setminus\{3,4,6,n-7,n-6,n-5,n-2\},$$
and the images of $K_n$ and $L_n$ under the reflection $x\mapsto n-1-x$.

That the largest sum-dominant subsets have $n-7$ elements is Zhang's theorem [13]. The list of these subsets for $n\ge19$ is already in [15], and their two ends occur in an enumeration by Zhao [14, Example 2.3] (see Section 3). The set $K_n$ is the set of [2, Lemma 4.1], which Chu proved sum-dominant for $n\ge17$. The condition $n\ge16$ cannot be dropped: the set $\{0,1,2,4,5,9,12,13,14\}$ of [2] misses six elements of $I_{15}$ and is sum-dominant. For $n=16$, $17$ and $18$ there are $6$, $10$ and $8$ sum-dominant subsets of $I_n$ with $n-7$ elements, as [15] also found.

The proof reduces the question to the two ends of the interval. Let $A\subseteq I_n$ miss at most $r$ elements. If $n$ is large compared with $r$, then $A+A$ contains every integer far from the ends of $[0,2n-2]$, and $A-A$ contains every integer of small absolute value. Such an integer has many representations as a sum or a difference of two elements of $I_n$, and each missing element spoils only one or two of them (Lemma 2.1). So $|A+A|-|A-A|$ is decided by the missing elements near $0$, which form a set $P$, and the missing elements near $n-1$, which after the reflection $x\mapsto n-1-x$ form a set $Q$. When $A$ contains $0$ and $n-1$, Proposition 2.3 shows that $|A+A|-|A-A|$ equals the *fringe value* $F(P,Q)$: if $X$ and $Y$ are the complements of $P$ and $Q$ in $\{0,1,2,\dots\}$, it is twice the number of integers missing from $X+Y$ minus the numbers of integers missing from $X+X$ and from $Y+Y$. Theorem 3.1 then shows that for $n\ge4r$ the largest value of $|A+A|-|A-A|$ over all $A$ that miss at most $r$ elements is the maximum $G(r)$ of $F(P,Q)$ over the pairs of subsets of $[1,r-1]$ with $|P|+|Q|\le r$. This maximum does not depend on $n$. For $r=6$ there are 848 such pairs, and none of them has a positive fringe value, which settles all $n\ge24$. For $16\le n\le23$ a computer checks every set $I_n\setminus R$ with $|R|\le6$, which are 509,822 cases.

The same reduction answers the question for larger differences.

**Theorem 1.2.** For every integer $c\ge1$ there is an integer $r_c$ such that for all $n\ge4r_c$ the largest subsets $A$ of $I_n$ with $|A+A|-|A-A|\ge c$ have $n-r_c$ elements, and some of them contain $0$ and $n-1$. These integers satisfy $r_1=7$, $r_2=8$ and
$$r_c=3c+4\ \ (3\le c\le25),\qquad r_c\le3c+4\ \ (26\le c\le28),\qquad r_c\le3c+3\ \ (c\ge29).$$

For $c=1$, Theorem 1.1 lowers the condition $n\ge4r_1=28$ to $n\ge16$. The lower bounds for $3\le c\le25$ come from a computer search (Section 5.2). They suggest the rule $r_c=3c+4$, and version 2 of this paper asked whether it holds for every $c\ge3$. It fails from $c=29$ on. For example, $I_{360}$ has a subset with $270$ elements, $668$ sums and $639$ differences (Section 5.1), so $r_{29}\le90$. For large $c$ the rule is far from the truth.

Parts of Theorem 1.2 are in [15]: the values of $r_c$ for $c\le6$, the bound $r_c\le3c+4$ for every $c$, and the failure of the rule for all large $c$, with the example $r_{147}\le444$. To our knowledge the values for $7\le c\le25$ and the bound for every $c\ge29$ are new.

**Theorem 1.3.** The integers $r_c$ satisfy
$$\sqrt{\frac83}\ \le\ \liminf_{c\to\infty}\frac{r_c-c}{c^{3/4}}\ \le\ \limsup_{c\to\infty}\frac{r_c-c}{c^{3/4}}\ \le\ 2^{9/4}.$$

The order $c^{3/4}$ and the upper bound $2^{9/4}$ were first proved in [15], where the lower bound is $2^{1/4}\sqrt{0.593}$, which is about $0.92$. To our knowledge the lower bound $\sqrt{8/3}$ is new. The two constants of Theorem 1.3 are about $1.63$ and $4.76$. For $n\ge4r$, a set that misses $r$ elements has $|A+A|-|A-A|\le r$ (Proposition 5.1(a)), so $r_c\ge c$. Theorem 1.3 says that this simple bound is asymptotically correct, and it gives the order of the error.

The idea of the proof is as follows. An integer missing from $X+Y$ lies in $P$ and in $Q$, so $F(P,Q)$ is at most twice the number of these integers, and hence at most $|P|+|Q|$. To come close to $|P|+|Q|$, the sets $X+X$ and $Y+Y$ must contain almost all nonnegative integers, while $X+Y$ has only few elements outside $X$ or outside $Y$. These demands work against each other: Lemma 6.1 bounds how many sums $y+x+x'$ can be reached through a small set of sums $y+x$, and this gives the lower bound of Theorem 1.3. For the upper bound we write integers with four digits in a base $b$. We let $X$ consist of the numbers that use only the first two or only the last two digits, and we let $Y$ consist of those that use only the first and the last or only the two middle digits. Then $X+X$ and $Y+Y$ contain every number with four digits, while every such number in $X+Y$ has a digit equal to $0$.

Section 2 proves the fringe formula, Section 3 the reduction to $G(r)$, Section 4 Theorem 1.1, Section 5 Theorem 1.2 and Section 6 Theorem 1.3. Section 7 describes the computations.

### 1.1 Related work

Fixing the elements near the two ends and letting the middle supply all other sums and differences is the usual way to construct sum-dominant sets [8, 10]. Zhao [14] used this idea for random sets. If $A+A$ and $A-A$ contain every sum and difference far from the ends, then the elements near the ends determine how many sums and how many differences are missing. The formula for these numbers in [14, Section 4] is the formula of Proposition 2.3. Zhao also listed the shortest pairs of ends that give more sums than differences [14, Example 2.3]. Our starting point is Lemma 2.1: if $A$ misses only a few elements of $I_n$, then $A+A$ and $A-A$ always contain every sum and difference far from the ends, so the formula holds for every such set. Chu [2] proved $N\le n-4$ by cases on the positions of at most three missing elements. The computation of [2] and Table 1 of [9] give $N=n-7$ for $16\le n\le34$ and for $16\le n\le47$. Zhang [13] was the first to prove $N=n-7$ for every $n\ge16$. That proof uses Zhao's list and minimum vertex covers. The repository [15] uses the same reduction to the two ends as this paper. It proves that for $n\ge4r$ the largest difference for exactly $r$ missing elements does not depend on $n$, and it contains the pairs of Propositions 5.1 and 6.3. Our proofs were found without knowledge of [15], [16] and [17], and versions 1 and 2 of this paper cited neither these repositories nor [13]. Kumar, Mohan and Pandey [6] extended the first main result of [2] to two arithmetic progressions with different common differences, except for two cases that they leave open. Neither their paper nor [3] treats the conjecture.

The exponent $3/4$ of Theorem 1.3 also occurs in the inequality $|A-A|\ge|A+A|^{3/4}$ of Freiman and Pigarev for finite sets $A$ (see [12, Section 1]). Our setting is different: two sets $X$ and $Y$ take the places of $A$ and $-A$, and we count only the sums less than a bound $W$. In the construction of Proposition 6.3 with $W=b^4$, both $X+X$ and $Y+Y$ contain all $W$ nonnegative integers less than $W$, while $X+Y$ contains fewer than $4b^3=4W^{3/4}$ of them. So here the exponent is attained. Lemma 6.1 is related to Plünnecke's inequality [11].

## 2. The fringe formula

Throughout, $\mathbb N=\{0,1,2,\dots\}$. For a subset $A$ of $I_n$ we write $R=I_n\setminus A$ for the set of missing elements and
$$\Delta(A)=|A+A|-|A-A|.$$
Translations $A\mapsto A+t$ and the reflection $A\mapsto n-1-A=\{n-1-a:a\in A\}$ do not change $|A+A|$ or $|A-A|$, so they do not change $\Delta(A)$. This section shows that $\Delta(A)$ depends only on the missing elements in $[0,2r-1]$ and in $[n-2r,n-1]$ when $r\ge1$, $n\ge2r+1$, and $A$ contains $0$ and $n-1$ and misses at most $r$ elements (Proposition 2.3). Section 3 uses this to find the largest value of $\Delta(A)$.

**Lemma 2.1.** Let $r\ge0$, and let $A\subseteq I_n$ miss at most $r$ elements. Then $A+A$ contains $[2r,2n-2-2r]$ and $A-A$ contains $[-(n-1-2r),n-1-2r]$.

*Proof.* Let $2r\le s\le2n-2-2r$. The sets $\{a,s-a\}$ with $\max(0,s-n+1)\le a\le\lfloor s/2\rfloor$ are pairwise disjoint subsets of $I_n$. There are $\lfloor s/2\rfloor+1\ge r+1$ of them if $s\le n-1$, and $n-\lceil s/2\rceil\ge r+1$ of them if $s\ge n-1$. Each missing element lies in at most one of them, so one of them lies in $A$, and $s\in A+A$. Now let $0\le d\le n-1-2r$. The $n-d\ge2r+1$ sets $\{b,b+d\}$ with $0\le b\le n-1-d$ are subsets of $I_n$, and a missing element $x$ lies only in those with $b=x$ or $b=x-d$. So one of them lies in $A$, and $d$ and $-d$ lie in $A-A$. $\square$

**Definition.** For finite sets $P$ and $Q$ of positive integers let $X=\mathbb N\setminus P$ and $Y=\mathbb N\setminus Q$, and define the *fringe value*
$$F(P,Q)=2\,|\mathbb N\setminus(X+Y)|-|\mathbb N\setminus(X+X)|-|\mathbb N\setminus(Y+Y)|.$$

The three sets in this definition are finite by Lemma 2.2(a), and $F(P,Q)=F(Q,P)$.

**Lemma 2.2.** Let $P$ and $Q$ be finite sets of positive integers, let $X=\mathbb N\setminus P$ and $Y=\mathbb N\setminus Q$, and let $s\in\mathbb N$.

(a) If $s\notin X+X$, then $s\in P$. If $s\notin Y+Y$, then $s\in Q$. If $s\notin X+Y$, then $s\in P\cap Q$.

(b) Whether $s$ lies in $X+X$, in $Y+Y$ or in $X+Y$ depends only on $P\cap[1,s]$ and $Q\cap[1,s]$.

(c) If $s\notin X+Y$, then $|P\cap[1,s]|+|Q\cap[1,s]|\ge s+1$.

(d) If $|P|+|Q|\le r$, then $F(P,Q)\le F(P\cap[1,r-1],Q\cap[1,r-1])$.

*Proof.* (a) Since $0\in X\cap Y$, every $s\in X$ satisfies $s=s+0\in X+X$ and $s\in X+Y$, and every $s\in Y$ satisfies $s=0+s\in Y+Y$ and $s\in X+Y$.

(b) A representation $s=x+y$ with $x,y\in\mathbb N$ has $x,y\le s$.

(c) For every $a\in[0,s]$ we have $a\notin X$ or $s-a\notin Y$, that is, $a\in P$ or $s-a\in Q$. So the $s+1$ elements of $[0,s]$ are covered by $P\cap[0,s]$ and $\{s-q:q\in Q\cap[0,s]\}$, which have $|P\cap[1,s]|$ and $|Q\cap[1,s]|$ elements.

(d) Let $\bar P=P\cap[1,r-1]$ and $\bar Q=Q\cap[1,r-1]$, with complements $\bar X$ and $\bar Y$ in $\mathbb N$. By (c), every $s\notin X+Y$ satisfies $s+1\le|P|+|Q|\le r$, and the same holds for $\bar X+\bar Y$. For $s\le r-1$ the sets $P,\bar P$ agree on $[1,s]$, and so do $Q,\bar Q$, so by (b) $s\in X+Y$ if and only if $s\in\bar X+\bar Y$. Hence $X+Y$ and $\bar X+\bar Y$ miss the same elements. Since $X\subseteq\bar X$, we have $X+X\subseteq\bar X+\bar X$, so $\bar X+\bar X$ misses at most as many elements as $X+X$. The same holds for $Y$ and $\bar Y$. $\square$

**Proposition 2.3 (fringe formula).** Let $r\ge1$ and $n\ge2r+1$, and let $A\subseteq I_n$ contain $0$ and $n-1$ and miss at most $r$ elements. Let
$$P=R\cap[0,2r-1],\qquad Q=\{n-1-x:x\in R,\ x\ge n-2r\}.$$
Then $\Delta(A)=F(P,Q)$.

*Proof.* Put $w=2r$, $X=\mathbb N\setminus P$ and $Y=\mathbb N\setminus Q$. Since $0$ and $n-1$ lie in $A$, the sets $P$ and $Q$ consist of positive integers. Moreover $A\cap[0,w-1]=X\cap[0,w-1]$, and the reflection $a\mapsto n-1-a$ maps $A\cap[n-w,n-1]$ onto $Y\cap[0,w-1]$.

*Sums.* The set $A+A$ lies in $[0,2n-2]$, which is the disjoint union of $[0,w-1]$, $[w,2n-2-w]$ and $[2n-1-w,2n-2]$ because $n\ge w+1$. The middle part lies in $A+A$ by Lemma 2.1. A sum $s\le w-1$ of two elements of $A$ uses only elements at most $s$, so $s\in A+A$ if and only if $s\in X+X$. Since $X+X$ misses only elements of $P\subseteq[0,w-1]$ (Lemma 2.2(a)), $A+A$ misses exactly $|\mathbb N\setminus(X+X)|$ elements of $[0,w-1]$. Applying the same argument to $n-1-A$, an integer $s\ge2n-1-w$ lies in $A+A$ if and only if $2n-2-s\in Y+Y$, so $A+A$ misses exactly $|\mathbb N\setminus(Y+Y)|$ elements of $[2n-1-w,2n-2]$. Hence
$$|A+A|=2n-1-|\mathbb N\setminus(X+X)|-|\mathbb N\setminus(Y+Y)|.$$

*Differences.* The set $A-A$ is symmetric, contains $0$ and lies in $[-(n-1),n-1]$. Its positive part contains $[1,n-1-w]$ by Lemma 2.1. Let $d\in[n-w,n-1]$ and $t=n-1-d$, so that $t\in[0,w-1]$. If $d=a'-a$ with $a,a'\in A$, then $a\le n-1-d=t$ and $a'\ge d\ge n-w$, so $a\in X$, $y=n-1-a'\in Y$ and $a+y=t$. Conversely, if $t=x+y$ with $x\in X$ and $y\in Y$, then $x,y\le t\le w-1$, so $x$ and $n-1-y$ lie in $A$, and $(n-1-y)-x=n-1-t=d$. Thus $d\in A-A$ if and only if $t\in X+Y$. Since $X+Y$ misses only elements of $P\cap Q\subseteq[0,w-1]$ (Lemma 2.2(a)),
$$|A-A|=2n-1-2\,|\mathbb N\setminus(X+Y)|.$$
Subtracting the two counts gives $\Delta(A)=F(P,Q)$. $\square$

The proof shows more. The integers in $[0,2n-2]$ missing from $A+A$ are the $s\in\mathbb N\setminus(X+X)$ and the $2n-2-t$ with $t\in\mathbb N\setminus(Y+Y)$. The integers in $[-(n-1),n-1]$ missing from $A-A$ are the $\pm(n-1-t)$ with $t\in\mathbb N\setminus(X+Y)$.

**Example 2.4 (Chu's set).** Let $n\ge21$ and $r=7$. Then $6<n-2r$ and $n-7\ge2r$, so for $A=K_n$ the sets of Proposition 2.3 are $P=\{3,5,6\}$ and $Q=\{2,4,5,6\}$, and
$$X=\{0,1,2,4\}\cup[7,\infty),\qquad Y=\{0,1,3\}\cup[7,\infty).$$
By Lemma 2.2(a), only elements of $P$, of $Q$ and of $P\cap Q$ can be missing from $X+X$, $Y+Y$ and $X+Y$. The elements of $P$ are sums $3=1+2$, $5=1+4$ and $6=2+4$, so $X+X=\mathbb N$. In $Q$, the elements $2=1+1$, $4=1+3$ and $6=3+3$ lie in $Y+Y$, but $5$ does not, since $Y\cap[0,5]=\{0,1,3\}$. In $P\cap Q=\{5,6\}$, the element $5=4+1$ lies in $X+Y$, but $6$ does not, since $6-x\notin Y$ for each $x\in X\cap[0,6]=\{0,1,2,4\}$. So $F(P,Q)=2\cdot1-0-1=1$, and $\Delta(K_n)=1$. By the remark after Proposition 2.3, $K_n+K_n$ misses only $2n-2-5=2n-7$, and $K_n-K_n$ misses only $\pm(n-1-6)=\pm(n-7)$. This recovers Chu's description of $K_n+K_n$ and $K_n-K_n$ [2, Lemma 4.1] for $n\ge21$.

## 3. The largest difference for at most $r$ missing elements

This section shows that for $n\ge4r$ the largest value of $\Delta(A)$ over the sets that miss at most $r$ elements is a number $G(r)$ that does not depend on $n$ (Theorem 3.1). Section 4 uses this for $r=6$ and $r=7$, and Sections 5 and 6 use it for larger $r$. For $r\ge0$ let
$$G(r)=\max\{F(P,Q):P,Q\subseteq[1,r-1],\ |P|+|Q|\le r\}.$$
The empty pair has $F(\emptyset,\emptyset)=0$, so $G(r)\ge0$, and $G(0)=G(1)=0$. Since $F$ does not depend on $r$ and the set of admissible pairs grows with $r$, $G$ is nondecreasing. For $P,Q\subseteq[1,r-1]$ and a given $n$ write
$$A_{P,Q}=I_n\setminus\bigl(P\cup(n-1-Q)\bigr),\qquad n-1-Q=\{n-1-q:q\in Q\}.$$

**Theorem 3.1.** Let $r\ge0$ and $n\ge\max(4r,1)$. The largest value of $\Delta(A)$ over the subsets $A$ of $I_n$ that miss at most $r$ elements is $G(r)$. For $P,Q\subseteq[1,r-1]$ with $|P|+|Q|\le r$, the set $A_{P,Q}$ contains $0$ and $n-1$, misses $|P|+|Q|$ elements, and satisfies $\Delta(A_{P,Q})=F(P,Q)$.

*Proof.* For $r=0$ the only such set is $I_n$, and $\Delta(I_n)=(2n-1)-(2n-1)=0=G(0)$. Let $r\ge1$, so that $n\ge4r\ge2r+1$ and Proposition 2.3 applies to the sets that contain $0$ and $n-1$.

First let $P,Q\subseteq[1,r-1]$ with $|P|+|Q|\le r$. The set $n-1-Q$ lies in $[n-r,n-2]$, which does not meet $[0,2r-1]$ because $n\ge3r$, and $P$ does not meet $[n-2r,n-1]$. So $P$ and $n-1-Q$ are disjoint, $A_{P,Q}$ misses $|P|+|Q|$ elements and contains $0$ and $n-1$, and the sets that Proposition 2.3 attaches to $A_{P,Q}$ are $P$ and $Q$. Hence $\Delta(A_{P,Q})=F(P,Q)$, and the largest value is at least $G(r)$.

Next let $A$ contain $0$ and $n-1$ and miss at most $r$ elements, and let $\hat P$ and $\hat Q$ be the sets of Proposition 2.3. They come from the parts of $R$ in $[0,2r-1]$ and in $[n-2r,n-1]$, which are disjoint because $n\ge4r$, so $|\hat P|+|\hat Q|\le r$. By Proposition 2.3 and Lemma 2.2(d),
$$\Delta(A)=F(\hat P,\hat Q)\le F\bigl(\hat P\cap[1,r-1],\hat Q\cap[1,r-1]\bigr)\le G(r).$$

Finally let $A$ be any subset of $I_n$ that misses at most $r$ elements. Let $a=\min A$, $b=\max A$, $n'=b-a+1$ and $A'=A-a$. Then $A'\subseteq I_{n'}$ contains $0$ and $n'-1$ and misses $r'=n'-|A|\le r-(n-n')$ elements of $I_{n'}$. Hence $n'-4r'\ge n'-4r+4(n-n')=n-4r+3(n-n')\ge0$. If $r'=0$, then $A'=I_{n'}$ and $\Delta(A)=0\le G(r)$. Otherwise the previous paragraph, applied to $A'$ in $I_{n'}$, gives $\Delta(A)=\Delta(A')\le G(r')\le G(r)$. $\square$

**Corollary 3.2.** (a) For $n\ge24$, no subset of $I_n$ that misses at most six elements is sum-dominant. (b) For $n\ge28$, the sum-dominant subsets of $I_n$ with $n-7$ elements are exactly $K_n$, $L_n$ and their reflections, and each of them has $\Delta=1$.

*Proof.* The computations of Section 7 give $G(6)=0$ and $G(7)=1$. They also show that the pairs $P,Q\subseteq[1,6]$ with $|P|+|Q|\le7$ and $F(P,Q)=1$ are $(\{3,5,6\},\{2,4,5,6\})$, $(\{3,4,6\},\{1,4,5,6\})$ and the two pairs obtained by swapping $P$ and $Q$. Part (a) follows from Theorem 3.1 with $r=6$.

For (b) let $n\ge28$, and let $A\subseteq I_n$ miss seven elements and satisfy $\Delta(A)\ge1$. If $A$ missed $0$ or $n-1$, the translate $A'$ in the last paragraph of the proof of Theorem 3.1 would miss $r'\le6$ elements, and that paragraph would give $\Delta(A)\le G(r')\le G(6)=0$. So $A$ contains $0$ and $n-1$. Let $\hat P$ and $\hat Q$ be the sets of Proposition 2.3 for $r=7$, and let $P=\hat P\cap[1,6]$ and $Q=\hat Q\cap[1,6]$. By the third paragraph of the proof of Theorem 3.1, $1\le\Delta(A)\le F(P,Q)\le G(7)=1$. Suppose that $|P|+|Q|\le6$. The pair $(P,Q)$ need not be admissible for $G(6)$, since $P$ and $Q$ may contain $6$, but Theorem 3.1 with $r=7$ gives $F(P,Q)=\Delta(A_{P,Q})$, and Theorem 3.1 with $r=6$, applied to the set $A_{P,Q}$, which misses at most six elements, gives $\Delta(A_{P,Q})\le G(6)=0$, a contradiction. So $|P|+|Q|=7$, every missing element of $A$ lies in $P\cup(n-1-Q)$, and $A=A_{P,Q}$ with $F(P,Q)=1$. The pair $(\{3,5,6\},\{2,4,5,6\})$ gives $K_n$ and the pair $(\{3,4,6\},\{1,4,5,6\})$ gives $L_n$. Swapping $P$ and $Q$ corresponds to the reflection $x\mapsto n-1-x$. Conversely, Theorem 3.1 shows that these four sets have $\Delta=1$. $\square$

The condition $n\ge4r$ of Theorem 3.1 cannot be dropped. For $n=15$, six elements are missing from the set $\{0,1,2,4,5,9,12,13,14\}$, which has $\Delta=1>G(6)$. For $n=18$, seven elements are missing from the set $I_{18}\setminus\{2,6,7,9,10,11,14\}$, which has $\Delta=2>G(7)$. In the proof, $n\ge4r$ keeps apart the parts of $R$ near the two ends. For $r=6$, Theorem 1.1 shows that the largest value of $\Delta$ over the subsets of $I_n$ that miss at most six elements is $G(6)=0$ for every $n\ge16$.

Published computations confirm $G(6)=0$ and the four pairs in the proof of Corollary 3.2. Chu found by computer that the largest sum-dominant subsets of $I_{24}$ have $17$ elements [2, p. 3]. So no subset of $I_{24}$ that misses six elements is sum-dominant, and Theorem 3.1 with $r=6$ and $n=24$ gives $G(6)\le0$.

Zhao's enumeration gives both the value and the pairs. For $P,Q\subseteq[1,k]$ let $X_0=[0,k]\setminus P$ and $Y_0=[0,k]\setminus Q$. By Lemma 2.2(a) and (b),
$$F(P,Q)=|(X_0+X_0)\cap[0,k]|+|(Y_0+Y_0)\cap[0,k]|-2\,|(X_0+Y_0)\cap[0,k]|.$$
So $F(P,Q)>0$ if and only if $(X_0,Y_0)$ is an *MSTD fringe pair of order $k$* in the sense of [14, Definition 2.1]. By [14, Example 2.3] there is no such pair of order $5$, so $G(6)=0$, and those of order $6$ are, up to a swap,
$$(\{0\},\{0,1,3\}),\quad(\{0\},\{0,2,3\}),\quad(\{0,1,3\},\{0,1,2,4\}),\quad(\{0,2,3\},\{0,1,2,5\}).$$
The first two have $|P|+|Q|=10$. The last two have $|P|+|Q|=7$ and give $K_n$, $L_n$ and their reflections.

The last statement of this section defines the integers $r_c$ of Theorem 1.2. For $c\ge1$ let $r_c$ be the least $r$ with $G(r)\ge c$. It exists because $G$ is not bounded (Proposition 5.1).

**Corollary 3.3.** Let $c\ge1$ and $n\ge4r_c$. The largest subsets $A$ of $I_n$ with $\Delta(A)\ge c$ have $n-r_c$ elements, and some of them contain $0$ and $n-1$.

*Proof.* Let $r=r_c$. By Theorem 3.1 with $r-1$ in place of $r$, every subset of $I_n$ that misses at most $r-1$ elements has $\Delta\le G(r-1)<c$. Choose $P,Q\subseteq[1,r-1]$ with $|P|+|Q|\le r$ and $F(P,Q)=G(r)\ge c$. By Theorem 3.1, the set $A_{P,Q}$ contains $0$ and $n-1$, misses $|P|+|Q|\le r$ elements and has $\Delta(A_{P,Q})\ge c$, so it misses exactly $r$ elements. $\square$

## 4. Proof of Theorem 1.1

*Upper bound.* For $n\ge24$, Corollary 3.2(a) shows that no subset of $I_n$ that misses at most six elements is sum-dominant. For $16\le n\le23$ the program `check.py` of Section 7 computes $\Delta(I_n\setminus R)$ for each $n$ and each $R\subseteq I_n$ with $|R|\le6$, which are 509,822 cases, and finds $\Delta\le0$ in each of them. The computations of Chu [2, p. 3] and of Table 1 of [9], mentioned in Section 1, confirm these cases independently of our program. Both concern all subsets of $I_n$, so they also cover the subsets that contain $0$ and $n-1$.

*Lower bound.* For $n\ge21$, Example 2.4 shows $\Delta(K_n)=1$. For $17\le n\le20$ this is [2, Lemma 4.1], which states it for the interval $[0,m+7]$ with $m=n-8\ge9$. For $n=16$, $K_{16}=\{0,1,2,4,7,8,12,14,15\}$, and one checks that $K_{16}+K_{16}=[0,30]\setminus\{25\}$ and $K_{16}-K_{16}=[-15,15]\setminus\{-9,9\}$, so $\Delta(K_{16})=30-29=1$. Since $K_n$ has $n-7$ elements and contains $0$ and $n-1$, both versions of the conjecture follow.

*The four sets.* For $n\ge28$ this is Corollary 3.2(b). For $19\le n\le27$ the program `check.py` computes $\Delta$ for all subsets of $I_n$ that miss exactly seven elements and finds that $K_n$, $L_n$ and their reflections are the only sum-dominant ones. $\square$

## 5. The numbers $r_c$ for small $c$

This section proves Theorem 1.2. Its first statement is Corollary 3.3. Section 5.1 gives the upper bounds for $r_c$, and Section 5.2 the lower bounds for $3\le c\le25$.

### 5.1 Upper bounds

The pairs in parts (b) and (c) of the first proposition are also in [15].

**Proposition 5.1.** (a) $F(P,Q)\le|P|+|Q|$ for all finite sets $P,Q$ of positive integers, so $G(r)\le r$ and $r_c\ge c$.

(b) For $k\ge1$ let
$$P_k=\{1\}\cup\{5j+4,\ 5j+5,\ 5j+6:0\le j<k\},\qquad Q_k=\{5j+3,\ 5j+4,\ 5j+6:0\le j<k\}.$$
Then $P_k,Q_k\subseteq[1,5k+1]$, $|P_k|+|Q_k|=6k+1$ and $F(P_k,Q_k)=2k-1$. Hence $G(6k+1)\ge2k-1$.

(c) For $k\ge1$ let
$$P'_k=\{2,4\}\cup\{5j+7,\ 5j+8,\ 5j+9:0\le j<k\},\qquad Q'_k=\{3,4\}\cup\{5j+6,\ 5j+8,\ 5j+9:0\le j<k\}.$$
Then $P'_k,Q'_k\subseteq[1,5k+4]$, $|P'_k|+|Q'_k|=6k+4$ and $F(P'_k,Q'_k)=2k$. Hence $G(6k+4)\ge2k$.

(d) $r_c\le3c+4$ for every $c\ge1$.

*Proof.* (a) By Lemma 2.2(a), $|\mathbb N\setminus(X+Y)|\le|P\cap Q|\le(|P|+|Q|)/2$, and the other two terms of $F$ are not positive.

(b) The first two claims are clear. Let $X=\mathbb N\setminus P_k$ and $Y=\mathbb N\setminus Q_k$. Both contain $[5k+2,\infty)$, and
$$\begin{aligned}X\cap[0,5k+1]&=\{0\}\cup\{5j+2,\ 5j+3:0\le j<k\},\\ Y\cap[0,5k+1]&=\{0,1\}\cup\{5j+2,\ 5j+5:0\le j<k\}.\end{aligned}$$
By Lemma 2.2(a), only elements of $P_k$, of $Q_k$ and of $P_k\cap Q_k$ can be missing from $X+X$, $Y+Y$ and $X+Y$, and all of them are at most $5k+1$. Let $0\le j<k$.

In $X+X$, the element $1$ is missing, because $1\notin X$. The other elements of $P_k$ are sums: $5j+4=2+(5j+2)$, $5j+5=2+(5j+3)$ and $5j+6=3+(5j+3)$. So $X+X$ misses one element.

In $Y+Y$, every element of $Q_k$ is a sum: $5j+3=1+(5j+2)$, $5j+4=2+(5j+2)$ and $5j+6=1+(5j+5)$. So $Y+Y=\mathbb N$.

In $X+Y$, consider $P_k\cap Q_k=\{5j+4,\ 5j+6:0\le j<k\}$. The element $5j+4=(5j+2)+2$ lies in $X+Y$. The element $s=5j+6$ satisfies $s\equiv1\pmod5$ and $s\le5k+1$, so a representation $s=x+y$ uses $x\in X\cap[0,5k+1]$, which is congruent to $0$, $2$ or $3$ modulo $5$, and $y\in Y\cap[0,5k+1]$, which is congruent to $0$, $1$ or $2$ modulo $5$, with $y\equiv1$ only for $y=1$. A sum congruent to $1$ modulo $5$ needs $x\equiv0$ and $y\equiv1$, that is $x=0$ and $y=1$, because $0$ is the only multiple of $5$ in $X\cap[0,5k+1]$; then $s=1$. So $5j+6\notin X+Y$, and $X+Y$ misses exactly $k$ elements.

Hence $F(P_k,Q_k)=2k-1-0=2k-1$.

(c) Again the first two claims are clear. Let $X=\mathbb N\setminus P'_k$ and $Y=\mathbb N\setminus Q'_k$. Both contain $[5k+5,\infty)$, and
$$\begin{aligned}X\cap[0,5k+4]&=\{0,1,3\}\cup\{5j,\ 5j+1:1\le j\le k\},\\ Y\cap[0,5k+4]&=\{0,1,2\}\cup\{5j,\ 5j+2:1\le j\le k\}.\end{aligned}$$
As in (b), only elements of $P'_k$, of $Q'_k$ and of $P'_k\cap Q'_k$ can be missing from $X+X$, $Y+Y$ and $X+Y$. Let $0\le j<k$.

Every element of $P'_k$ lies in $X+X$: $2=1+1$, $4=1+3$, $5j+7=1+(5j+6)$, $5j+8=3+(5j+5)$ and $5j+9=3+(5j+6)$. Every element of $Q'_k$ lies in $Y+Y$: $3=1+2$, $4=2+2$, $5j+6=1+(5j+5)$, $5j+8=1+(5j+7)$ and $5j+9=2+(5j+7)$. So $X+X=Y+Y=\mathbb N$.

In $P'_k\cap Q'_k=\{4\}\cup\{5j+8,\ 5j+9:0\le j<k\}$, the elements $4=3+1$ and $5j+8=1+(5j+7)$ lie in $X+Y$. The element $s=5j+9$ satisfies $s\equiv4\pmod5$ and $s\le5k+4$. In a representation $s=x+y$, the element $x\in X\cap[0,5k+4]$ is congruent to $0$ or $1$ modulo $5$ unless $x=3$, and $y\in Y\cap[0,5k+4]$ is congruent to $0$ or $2$ modulo $5$ unless $y=1$. A sum congruent to $4$ modulo $5$ therefore needs $x=3$ and $y=1$, and then $s=4$. So $5j+9\notin X+Y$, and $X+Y$ misses exactly $k$ elements.

Hence $F(P'_k,Q'_k)=2k-0-0=2k$.

(d) If $c$ is odd, (b) with $k=(c+1)/2$ gives $G(3c+4)\ge c$. If $c$ is even, (c) with $k=c/2$ gives the same. $\square$

From $c=29$ on, pairs of a simpler kind do better. In them $0$ is the only element of $X$ below some bound $\ell$, and a few elements of $Y$ already give almost all sums below $\ell$.

**Lemma 5.2.** Let $B\subseteq[0,\ell-1]$ be a set of $s$ integers with $0\in B$, and let $u$ be the number of integers in $[0,\ell-1]$ that do not lie in $B+B$. Then the sets $P=[1,\ell-1]$ and $Q=[0,\ell-1]\setminus B$ satisfy
$$|P|+|Q|=2\ell-1-s,\qquad F(P,Q)=\ell+1-2s-u.$$

*Proof.* Here $X=\{0\}\cup[\ell,\infty)$ and $Y=B\cup[\ell,\infty)$. So $X+X$ misses the $\ell-1$ elements of $P$, $X+Y=Y$ misses the $\ell-s$ elements of $Q$, and $Y+Y$ misses $u$ elements. $\square$

If $B+B\supseteq[0,m]$, then $B$ is called an additive 2-basis for $[0,m]$, and the postage stamp problem asks for the largest $m$ that a given number of elements allows. The sets $B$ with $12$ and $13$ elements in the next proof are known solutions of this problem. They are listed in [5, Table 4], where the element $0$ is omitted.

**Proposition 5.3.** $r_c\le3c+3$ for every $c\ge29$.

*Proof.* We give a set $B$ as in Lemma 5.2 with $\ell=c+2s+u-1$. Then $F(P,Q)=c$ and $|P|+|Q|=2c+3s+2u-3$, which is at most $3c+3$ if $3s+2u\le c+6$. In this case Lemma 2.2(d) gives $G(3c+3)\ge c$.

- Let $c=29$ and $B=\{0,1,3,4,9,14,16,21,22,24,25\}$. Then $s=11$, and $11$ is the only integer in $[0,50]$ outside $B+B$. So $\ell=51$, $u=1$ and $3s+2u=35=c+6$.
- Let $30\le c\le32$ and $B=\{0,1,3,4,9,11,16,18,23,24,26,27\}$. Then $s=12$ and $B+B=[0,54]$. So $\ell=c+23\le55$, $u=0$ and $3s=36\le c+6$.
- Let $33\le c\le38$ and $B=\{0,1,3,4,9,11,16,21,23,28,29,31,32\}$. Then $s=13$ and $B+B=[0,64]$. So $\ell=c+25\le63$, $u=0$ and $3s=39\le c+6$.
- Let $c\ge39$, $s=\lfloor c/3\rfloor+2$ and $h=s-7$, so that $3s\le c+6$ and $h\ge8$. Let $B$ consist of $0,1,2,3$, of the multiples $4,8,\dots,4h$ of $4$, and of $4h+1,4h+2,4h+3$. These are $4+h+3=s$ integers. We claim $B+B\supseteq[0,8h+6]$. Let $z=4q+\rho$ with $0\le\rho\le3$. If $q\le h$, then $z=4q+\rho$ is a sum of two elements of $B$. If $h<q\le2h$, then so is $z=4(q-h)+(4h+\rho)$. The remaining integers $8h+4$, $8h+5$ and $8h+6$ are sums of two elements of $[4h+1,4h+3]$. So $u=0$ if $\ell-1=c+2s-2$ is at most $8h+6=8s-50$, that is, if $c+36\le6\lfloor c/3\rfloor$. This holds for $c=39$, and for $c\ge40$ it follows from $6\lfloor c/3\rfloor\ge2c-4$. Also $4h+3=4s-25\le c+2s-2$, so $B\subseteq[0,\ell-1]$. $\square$

For $c=29$ the sets are $P=[1,50]$ and $Q=[0,50]\setminus B$, with $|P|+|Q|=50+40=90$. By Theorem 3.1 with $r=90$ and $n=360$, the set $A_{P,Q}$ is a subset of $I_{360}$ with $270$ elements and $\Delta(A_{P,Q})=29$. By the remark after Proposition 2.3, it has $719-50-1=668$ sums and $719-2\cdot40=639$ differences.

### 5.2 Lower bounds by a computer search

**Proposition 5.4.** $r_c\ge3c+4$ for $3\le c\le25$.

*Proof.* The program `threshold.cpp` of Section 7 treats one $c$ after the other. We describe its search and show that it misses no pair.

Let $3\le c\le25$, and suppose that $r_l\ge3l+4$ is known for $3\le l<c$. Let $\kappa(1)=7$, $\kappa(2)=8$, $\kappa(l)=3l+4$ for $3\le l<c$, and $\kappa(l)=0$ for $l\le0$. Then $\kappa$ is nondecreasing, and $r_l\ge\kappa(l)$ for $1\le l<c$. Suppose that $r_c\le K$, where $K=3c+3$. Then some pair $(P,Q)$ has $F(P,Q)\ge c$ and $|P|+|Q|\le K$. Choose such a pair for which $|P|+|Q|$ is least. For $j\ge0$ let
$$C_j=|P\cap[1,j]|+|Q\cap[1,j]|,\qquad F_j=F(P\cap[1,j],Q\cap[1,j]).$$
Write $w(z)=2[z\notin X+Y]-[z\notin X+X]-[z\notin Y+Y]$, where a bracket is $1$ if the statement in it is true and $0$ otherwise. By Lemma 2.2(a) and (b), $F_j=\sum_{z\le j}w(z)$. Let $D=\mathbb N\setminus(X+Y)$. It is not empty because $F(P,Q)>0$. Let $t=\max D$. By Lemma 2.2(c), $t<K$. The following two statements hold.

(i) $F_t\ge c$ and $C_t\le K$, because $w(z)\le0$ for $z>t$.

(ii) $F_j<c$ and $C_j\ge\kappa(F_j)$ for every $j<t$. Indeed, $t\in P\cap Q$ by Lemma 2.2(a), so $C_j<|P|+|Q|$, and the choice of $(P,Q)$ gives $F_j<c$. If $l=F_j\ge1$, then $G(C_j)\ge l$ by Lemma 2.2(d), so $C_j\ge r_l\ge\kappa(l)$.

*The search.* For $i=1,2,\dots$ in turn the program decides whether $i\in P$ and whether $i\in Q$. Suppose that the integers below $i$ are decided. Then $C_{i-1}$ and $F_{i-1}$ are known. If $F_{i-1}\ge c$, the program reports a pair and turns to the next branch. Otherwise let $X_i=X\cap[0,i-1]$ and $Y_i=Y\cap[0,i-1]$, and let $O$ be the set of the integers $z$ with $i\le z<K$ that do not lie in $X_i+Y_i$. It contains every element of $D$ that is at least $i$. By (i), the $w(z)$ with $i\le z\le t$ have a sum of at least $c-F_{i-1}$. So $D$ has at least $h=\lceil(c-F_{i-1})/2\rceil$ elements in $O$, and since they lie in $P\cap Q$, $C_t\ge C_{i-1}+2h$. The program drops the branch if $|O|<h$ or $C_{i-1}+2h>K$. From $i=8$ on it also tests whether the largest element of $O$ can be $t$. If the test excludes this, then $t$ is smaller and the element does not lie in $D$. So the program removes it from $O$, also for all extensions of the branch, and tests the next one.

*The test.* Let $t\in O$, and let $s>F_{i-1}$ and $b$ be integers. The test $T(t,s,b)$ looks for a contradiction from the assumption that a pair with the given decided integers satisfies $t\in D$, $F_t\ge s$, $C_t\le b$ and (ii). If $t=\max D$, then (i) allows $s=c$ and $b=K$. The test determines the elements of $D\cap[i,t]$ in decreasing order. Let $Z$ be the set of the $k$ largest of them. At the start $k=1$ and $Z=\{t\}$.

(1) *Forced elements.* If $z\in Z$, then $z-y\in P$ for all $y\in Y_i$, and $z-x\in Q$ for all $x\in X_i$. Let $P^*$ and $Q^*$ be the sets of the integers in $[1,t]$ that lie in $P$ and in $Q$ for this reason or because they are decided. Let $X^*=[0,t]\setminus P^*$ and $Y^*=[0,t]\setminus Q^*$, so that $X\cap[0,t]\subseteq X^*$ and $Y\cap[0,t]\subseteq Y^*$.

(2) *Cost.* Let $M$ be a set of pairs $(x,y)$ with $x\in X^*$, $y\in Y^*$ and $x+y\in Z$ such that no two of them have the same $x$ or the same $y$. Since $x+y\notin X+Y$, each pair satisfies $x\in P$ or $y\in Q$. So $P\setminus P^*$ and $Q\setminus Q^*$ together have at least $|M|$ elements in $[1,t]$, and
$$C_t\ge|P^*|+|Q^*|+|M|.$$
The program takes a set $M$ with as many pairs as possible, that is, a maximum matching in a bipartite graph. If the right side exceeds $b$, this is a contradiction.

(3) *The number of elements of $D$.* The integers in $[i,t]\setminus(X^*+X^*)$ are missing from $X+X$, and those in $[i,t]\setminus(Y^*+Y^*)$ are missing from $Y+Y$. An element $z\in Z$ that lies in both $X^*+X^*$ and $Y^*+Y^*$ is still missing from $X+X$ or from $Y+Y$, unless there are $x,x'\in X^*$ and $y,y'\in Y^*$ with $x+x'=y+y'=z$ such that none of $x+y$, $x+y'$, $x'+y$ and $x'+y'$ lies in $Z$. For $i-1\le j\le t$ let $\lambda_j$ be the number of integers in $[j+1,t]$ outside $X^*+X^*$, plus the number of integers in $[j+1,t]$ outside $Y^*+Y^*$, plus the number of elements of $Z\cap[j+1,t]$ that lie in both sums but have no such $x,x',y,y'$. Then
$$\sum_{z=j+1}^t\bigl([z\notin X+X]+[z\notin Y+Y]\bigr)\ge\lambda_j,\qquad s\le F_t\le F_{i-1}+2\,|D\cap[i,t]|-\lambda_{i-1}.$$
So $D\cap[i,t]$ has at least $k'=\lceil(s-F_{i-1}+\lambda_{i-1})/2\rceil$ elements. If $k\ge k'$, the test ends without a contradiction. If $k<k'$ and $O$ has fewer than $k'-k$ elements below $\min Z$, this is a contradiction.

(4) *The next element.* If $k<k'$, then $D$ has a next element $j\in O$ below $\min Z$. Since $D\cap[j+1,t]=Z$, we have
$$F_j\ge s':=s-2k+\lambda_j,\qquad C_j\le b':=b-|P^*\cap[j+1,t]|-|Q^*\cap[j+1,t]|.$$
By (ii), $s'<c$ and $\kappa(s')\le\kappa(F_j)\le C_j\le b'$. If $s'>F_{i-1}$, then moreover the test $T(j,s',b')$ must not find a contradiction. The program uses this for $s'\ge0$. For each $j$ that passes these conditions, the program returns to (1) with $Z\cup\{j\}$ in place of $Z$. If every $j$ leads to a contradiction, then so does the assumption of the test.

The program saves time in three ways, and none of them can exclude a pair.

- It adds the last number in the definition of $\lambda_j$ only if $k\ge2$ and the value of $k'$ without this number is at most $k+2$.
- It ends a test without a contradiction if the test reaches (4) more than 10,000 times, or more than 100 times if the test was called in (4) of another test. Each test has its own count.
- It stores the results of the tests called in (4). A contradiction for $T(j,s',b')$ excludes the assumption of this test also for every smaller $b'$ and after more integers are decided. So for each branch and each pair $(j,s')$ the program keeps the largest $b'$ for which it has found a contradiction, and it hands these numbers on when it extends the branch. In (4) it skips $j$ if $b'$ is at most the number kept for $(j,s')$. A test that ended without a contradiction is not repeated for the same decided integers, the same $(j,s')$ and an equal or larger $b'$.

Since $F(P,Q)=F(Q,P)$, the program assumes that the least integer that lies in exactly one of the sets $P$ and $Q$ lies in $P$. For $3\le c\le25$ the search reports no pair (Table 1), so $r_c\ge3c+4$ by induction on $c$. $\square$

**Table 1.** The number of triples $(i,X_i,Y_i)$ with $F_{i-1}<c$, $|O|\ge h$ and $C_{i-1}+2h\le K$ that the search for $c$ reaches, counted before the test of the largest element of $O$. For $c\ge21$ the program makes two runs, and the table gives the sum. The first run treats $t\le62$, and $O$ contains no integer above $62$. The second run treats $t\ge63$ and drops a branch if $O$ has no element above $62$.

| $c$ | triples | $c$ | triples | $c$ | triples |
|--:|--:|--:|--:|--:|--:|
| 3 | 1,057 | 11 | 11,561 | 19 | 234,759 |
| 4 | 4,365 | 12 | 12,895 | 20 | 481,364 |
| 5 | 9,614 | 13 | 15,125 | 21 | 1,064,804 |
| 6 | 10,946 | 14 | 21,169 | 22 | 2,595,923 |
| 7 | 11,043 | 15 | 29,802 | 23 | 6,715,915 |
| 8 | 11,053 | 16 | 47,889 | 24 | 18,051,889 |
| 9 | 11,069 | 17 | 74,822 | 25 | 49,486,001 |
| 10 | 11,187 | 18 | 134,257 |  |  |

*Proof of Theorem 1.2.* The first statement is Corollary 3.3. By Section 7, $G(6)=0$, $G(7)=1$ and $G(8)=2$, so $r_1=7$ and $r_2=8$. The other statements are Proposition 5.1(d), Proposition 5.3 and Proposition 5.4. $\square$

With $K=3c+4$ in place of $3c+3$, the same search finds for $3\le c\le16$ all ordered pairs $(P,Q)$ with $|P|+|Q|=r_c$ and $F(P,Q)=c$. No pair with a smaller $|P|+|Q|$ has $F(P,Q)\ge c$, so (i) and (ii) hold for each of these pairs. Since $F_t\ge c$ implies $C_t\ge r_c$, all elements of $P$ and $Q$ are at most $t$, and the program reports the pair when it has decided the integers up to $t$. Conversely, a reported pair has $F(P,Q)\ge c$ and $|P|+|Q|\le r_c<r_{c+1}$, so $|P|+|Q|=r_c$ and $F(P,Q)=c$. If each reported pair is counted together with its swap, there are $12$ ordered pairs for $c=4$, $4$ for $c=10$ and $c=16$, and $2$ for each other $c$. In the last case they are the pair of Proposition 5.1 and its swap.

## 6. The order of $r_c-c$

This section proves Theorem 1.3. For finite sets $P,Q$ of positive integers and $r\ge|P|+|Q|$ we call $\delta=r-F(P,Q)$ the *loss* of the pair with respect to $r$. By Proposition 5.1(a), $\delta\ge0$. Proposition 6.2 bounds the loss from below, and Proposition 6.3 gives pairs with a small loss.

### 6.1 A lower bound for the loss

The lower bound uses the following lemma on finite subsets of an abelian group.

**Lemma 6.1.** Let $A$, $B$, $M$, $T$ be finite subsets of an abelian group such that $x+y\in M$ whenever $x\in A$, $y,z\in B$ and $x+y+z\in T$. Then
$$2\sum_{x\in A}\bigl|(x+B+B)\cap T\bigr|\le|M|\,\bigl(|M|+|A|\bigr).$$

For example, let $A$ be nonempty, $M=A+B$ and $T=A+B+B$. With $m=|A|$ and $p=|A+B|$ the lemma gives $|B+B|\le p(p+m)/(2m)$, while Plünnecke's inequality gives $|B+B|\le p^2/m$ [11, Corollary 2.2].

*Proof.* We use induction on $|M|$. Let $A_0$ be the set of all $x\in A$ for which $(x+B+B)\cap T$ is not empty. If $A_0$ is empty, the left side is $0$. This includes the case that $M$ is empty. Suppose that $A_0$ is not empty, and for $U\subseteq A_0$ let $N(U)=(U+B)\cap M$. If $U$ is not empty, then neither is $N(U)$, by the hypothesis on $M$. Choose a nonempty $U\subseteq A_0$ for which $\lambda=|N(U)|/|U|$ is least. Then $\lambda\le|N(A_0)|/|A_0|\le|M|/|A_0|$. Choose $b\in B$ such that $R=(U+b)\cap M$ is not empty, and let
$$E=\{x\in U:x+b\in M\},\qquad d=|E|=|R|,\qquad V=(R+B)\cap T.$$

We claim that $|V|\le\lambda d$. Let $v\in V$, say $v=x+b+y$ with $x\in E$ and $y\in B$. Since $x+y+b\in T$, the hypothesis gives $v-b=x+y\in M$, so $v-b\in N(U)$. On the other hand, $v-b\notin N(U\setminus E)$. Indeed, if $v-b=x'+y'$ with $x'\in U$ and $y'\in B$, then $x'+b+y'=v\in T$, so $x'+b\in M$ and $x'\in E$. Since $N(U\setminus E)\subseteq N(U)$, it follows that $|V|\le|N(U)|-|N(U\setminus E)|$. Here $|N(U)|=\lambda|U|$, and $|N(U\setminus E)|\ge\lambda(|U|-d)$ by the choice of $U$. This proves the claim.

Replace $M$ by $M\setminus R$ and $T$ by $T\setminus V$. The hypothesis still holds, because $x+y\in R$ and $x+y+z\in T$ imply $x+y+z\in V$. In the sum on the left side, only the terms with $x\in A_0$ change, and each of them decreases by at most $|V|$. So the sum decreases by at most $|A_0|\lambda d\le|M|d$. Put $p=|M|$ and $m=|A|$. By the induction hypothesis, twice the original sum is at most
$$(p-d)(p-d+m)+2pd=p(p+m)-d(m-d)\le p(p+m),$$
because $d\le|U|\le m$. $\square$

**Proposition 6.2.** Let $P$ and $Q$ be finite sets of positive integers, let $r\ge|P|+|Q|$, and let $\delta=r-F(P,Q)$. Then
$$r\le2\delta+\Bigl(\frac{3\delta^2}8\Bigr)^{2/3}.$$

*Proof.* Let $X=\mathbb N\setminus P$, $Y=\mathbb N\setminus Q$, $S=X+Y$ and $D=\mathbb N\setminus S$, and let $u$ and $v$ be the numbers of integers missing from $X+X$ and from $Y+Y$. Since $0\in X\cap Y$, both $X$ and $Y$ are contained in $S$. So $|P|=|D|+|S\setminus X|$ and $|Q|=|D|+|S\setminus Y|$. Together with $r\ge|P|+|Q|$ and $F(P,Q)=2|D|-u-v$ this gives
$$|S\setminus X|+|S\setminus Y|+u+v\le\delta,\qquad 2|D|=r-\delta+u+v.\tag{6.1}$$
Since $F(P,Q)=F(Q,P)$, we may assume that $p=|S\setminus Y|$ is at most $|S\setminus X|$. Then $2p+u+v\le\delta$.

If $D$ is empty, then $r\le\delta$ by (6.1), and the claim holds. Let $D$ be nonempty, let $m\ge1$, and let $y_0<y_1<\dots<y_{m-1}$ be the $m$ least elements of $Y$, so that $y_0=0$. We apply Lemma 6.1 to
$$A=\{y_0,\dots,y_{m-1}\},\qquad B=X\cap[0,\max D],\qquad M=S\setminus Y,\qquad T=D.$$
The hypothesis of the lemma holds: if $y\in Y$ and $x,x'\in X$ satisfy $y+x+x'\in D$, then $y+x$ lies in $S$, but not in $Y$, since otherwise $y+x+x'\in Y+X=S$.

We count the elements $t$ of $D$ that do not lie in $y_j+B+B$. If $t\ge y_j$, then $t-y_j\notin X+X$, because two elements of $X$ with sum $t-y_j$ would lie in $B$. So there are at most $u$ of them. Let $t<y_j$. Then $t\notin Y$, because $Y\subseteq S$. At most $v$ of these $t$ lie outside $Y+Y$. Every other one is a sum of two elements of $Y$ that are positive and less than $y_j$. So it is a sum of two of the $j-1$ integers $y_1,\dots,y_{j-1}$, possibly equal, and there are at most $j(j-1)/2$ such sums. Hence $y_j+B+B$ contains at least $|D|-u-v-j(j-1)/2$ elements of $D$. The sum of $j(j-1)/2$ over $0\le j<m$ is $m(m-1)(m-2)/6$, so Lemma 6.1 gives
$$2m\bigl(|D|-u-v\bigr)-\frac{m(m-1)(m-2)}3\le p(p+m).$$
Divide by $m$, insert $2|D|=r-\delta+u+v$, and use first $u+v\le\delta-2p$ and then $p\le\delta/2$:
$$r\le\delta+(u+v)+p+\frac{p^2}m+\frac{(m-1)(m-2)}3\le2\delta+\frac{\delta^2}{4m}+\frac{(m-1)(m-2)}3.\tag{6.2}$$
Let $q=r-2\delta$. If $q\le0$, the claim holds. If $q>0$, choose $m$ such that $(m-1)^2\le q<m^2$. Since $(m-1)(m-2)\le(m-1)^2\le q$, (6.2) gives $q\le\delta^2/(4m)+q/3$, that is, $8mq\le3\delta^2$. With $q<m^2$ we get $64q^3<(8mq)^2\le9\delta^4$, so $q<(3\delta^2/8)^{2/3}$. $\square$

### 6.2 Pairs with a small loss

The following construction is also in [15], where the four digits may have different bases.

**Proposition 6.3.** Let $b\ge1$ and $1\le r\le2b^4$ be integers. Then $G(r)\ge r-8b^3$.

*Proof.* Write each integer $t\in[0,b^4-1]$ as $t=t_0+t_1b+t_2b^2+t_3b^3$ with digits $t_i\in[0,b-1]$. Let $W=\lfloor r/2\rfloor$, so that $W\le b^4$. Let $X$ consist of all integers $t\ge W$ and of those $t<W$ with $t_2=t_3=0$ or $t_0=t_1=0$. Let $Y$ consist of all integers $t\ge W$ and of those $t<W$ with $t_1=t_2=0$ or $t_0=t_3=0$. The complements $P=\mathbb N\setminus X$ and $Q=\mathbb N\setminus Y$ consist of positive integers less than $W$, so $|P|+|Q|\le2W\le r$. For $t<W$ the identities
$$t=(t_0+t_1b)+(t_2b^2+t_3b^3)=(t_0+t_3b^3)+(t_1b+t_2b^2)$$
show that $t\in X+X$ and $t\in Y+Y$. Every $t\ge W$ is the sum $t+0$. So $X+X=Y+Y=\mathbb N$.

We claim that every integer $z<W$ of the form $z=x+y$ with $x\in X$ and $y\in Y$ has a digit equal to $0$. Since $x$ and $y$ are less than $W$, there are four cases.

- $x=x_0+x_1b$ and $y=y_0+y_3b^3$. Then $z=(x_0+y_0+x_1b)+y_3b^3$, and the bracket is at most $b^2+b-2$. If it is less than $b^2$, then $z_2=0$. Otherwise it is $b^2$ plus an integer less than $b$, and $z_1=0$.
- $x=x_0+x_1b$ and $y=y_1b+y_2b^2$. Then $z\le(b-1)+2(b-1)b+(b-1)b^2<b^3+b^2$. If $z<b^3$, then $z_3=0$. Otherwise $z$ is $b^3$ plus an integer less than $b^2$, and $z_2=0$.
- $x=x_2b^2+x_3b^3$ and $y=y_0+y_3b^3$. Then $z_1=0$.
- $x=x_2b^2+x_3b^3$ and $y=y_1b+y_2b^2$. Then $z$ is a multiple of $b$, and $z_0=0$.

For each $i$ there are $b^3$ integers in $[0,b^4-1]$ whose digit with index $i$ is $0$, and the integer $0$ is counted for all four $i$. So $X+Y$ contains at most $4b^3-3$ integers less than $W$. Hence $G(r)\ge F(P,Q)\ge2\bigl(W-(4b^3-3)\bigr)>r-8b^3$, because $2W\ge r-1$. $\square$

For example, let $b=4$ and $W=256$. Then $X$ and $Y$ have $31$ elements below $256$, so $|P|+|Q|=450$. Every integer below $256$ with a digit $0$ lies in $X+Y$, because the positions of its other three digits are the union of one of the two pairs of positions allowed in $X$ and one of the two allowed in $Y$. So exactly the $3^4=81$ integers below $256$ without a digit $0$ are missing from $X+Y$, and $F(P,Q)=162$. The set $A_{P,Q}\subseteq I_{1800}$ of Theorem 3.1 has $3599$ sums and $3599-2\cdot81=3437$ differences. Hence $r_{162}\le450$, while $3\cdot162+4=490$.

*Proof of Theorem 1.3.* Let $e_c=r_c-c$. There is a pair $(P,Q)$ with $|P|+|Q|\le r_c$ and $F(P,Q)\ge c$. Its loss $\delta=r_c-F(P,Q)$ is at most $e_c$, so Proposition 6.2 with $r=r_c$ gives
$$c\le r_c\le2e_c+\Bigl(\frac{3e_c^2}8\Bigr)^{2/3}.$$
Hence $e_c\to\infty$ as $c\to\infty$, and $2e_c$ is small compared with $e_c^{4/3}$. So $c\le(1+o(1))(3e_c^2/8)^{2/3}$, that is, $e_c\ge(1-o(1))\sqrt{8/3}\,c^{3/4}$.

For the upper bound let $\varepsilon>0$, $r=\lceil c+(2^{9/4}+\varepsilon)c^{3/4}\rceil$ and $b=\lceil(r/2)^{1/4}\rceil$. Then $r\le2b^4$, and $8b^3=(8+o(1))(r/2)^{3/4}=(2^{9/4}+o(1))c^{3/4}$ as $c\to\infty$. By Proposition 6.3, $G(r)\ge r-8b^3\ge c$ for all sufficiently large $c$, so $r_c\le r$. $\square$

We do not know whether $(r_c-c)/c^{3/4}$ converges. The values of $r_{26}$, $r_{27}$ and $r_{28}$ are also open.

## 7. Computations

The folder `largest-sum-dominant-subset` of the repository [7] contains two programs that compute the numbers used above, and Lean proofs of four statements.

- `scripts/check.py` uses only the Python standard library and runs in about 15 seconds. It evaluates $F(P,Q)$ from the definition for all $P,Q\subseteq[1,r-1]$ with $|P|+|Q|\le r\le8$, for instance for the 848 pairs with $r=6$. It finds $G(1),\dots,G(8)=0,0,0,0,0,0,1,2$ and the four pairs of Corollary 3.2. For $15\le n\le27$ it computes $\Delta$ for all subsets of $I_n$ that miss at most seven elements. For $16\le n\le27$ no sum-dominant subset misses at most six elements, which includes the 509,822 cases of Section 4. The numbers of sum-dominant subsets with $n-7$ elements are $6$, $10$ and $8$ for $n=16,17,18$, and for $19\le n\le27$ the program finds exactly the four sets of Theorem 1.1. For $n=15$ the only sum-dominant subsets that miss at most six elements are $\{0,1,2,4,5,9,12,13,14\}$ and its reflection. The program also checks the three sets $B$ listed in the proof of Proposition 5.3 and the examples for $n=18$, $360$ and $1800$ from their sums and differences.
- `scripts/threshold.cpp` is a C++20 program for the search of Section 5.2. On 24 threads of a desktop computer it takes about 20 seconds for $3\le c\le18$ and about 6 hours for $3\le c\le25$. An option replaces $3c+3$ by $3c+4$ and gives the numbers of pairs stated after the proof of Theorem 1.2.
- `lean/SumDominant` contains Lean 4 proofs of Lemma 6.1 and of Propositions 5.3, 6.2 and 6.3. The three propositions are stated there for subsets of $I_n$ with $n\ge4r$ in place of pairs $(P,Q)$. By Theorem 3.1 and Lemma 2.2(d), both forms are equivalent to the same statement about $G(r)$. For Proposition 6.2 this uses that the right side increases with $\delta$. The script `scripts/verify_lean.py` builds the proofs and checks them again with Nanoda, a second type checker. The other results have no Lean proof.

## AI use

Language models did the mathematical work, wrote the programs and the Lean proofs, and wrote the text. Claude Sonnet 5.6 (Anthropic) found Chu's conjecture while screening papers for open problems and suggested that only the missing elements near the two ends of the interval matter. Claude Opus 5.5 sketched this reduction, completed the proofs of Sections 2 to 4 and of Proposition 5.1, and wrote the first two versions of this paper. Three further Claude Opus 5.5 agents checked them and recomputed the numbers. GPT-6.3 Astra (OpenAI) reviewed them. For this version GPT-6.3 Astra found that $r_c=3c+4$ fails for all large $c$ and that $r_c-c$ has the order $c^{3/4}$, with Lemma 6.1 and Proposition 6.2. It also proved these results in Lean, and it found $r_c=3c+4$ for $3\le c\le25$ with a search program of its own. Claude Opus 5.6 found Zhang's earlier proof and the repositories [15], [16] and [17], and checked the new results. It simplified the constructions in Propositions 5.3 and 6.3 and the Lean proofs, wrote the two programs of Section 7, of which `threshold.cpp` confirms the values for $3\le c\le25$ with fewer exclusion rules, and wrote this version and its Chinese copy. GPT-6.3 Astra reviewed this version and recomputed its numbers with programs of its own, the values of $r_c$ up to $c=16$. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[1] H. V. Chu, *Sets of cardinality 6 are not sum-dominant*, Integers 20 (2020), #A17.

[2] H. V. Chu, *The union of two arithmetic progressions with the same common difference is not sum-dominant*, Integers 20 (2020), #A87. Preprint: arXiv:1906.03793.

[3] T. D. Do and V. T. Nguyen, *Sets of cardinality seven are not sum-dominant*, arXiv:2609.36415 (2026).

[4] P. V. Hegarty, *Some explicit constructions of sets with more sums than differences*, Acta Arithmetica 130 (2007), 61–77.

[5] J. Kohonen and J. Corander, *Addition chains meet postage stamps: reducing the number of multiplications*, Journal of Integer Sequences 17 (2014), Article 14.3.4.

[6] M. Kumar, Mohan and R. K. Pandey, *The union of two arithmetic progressions with different common differences is not an MSTD set*, Integers 26 (2026), #A58.

[7] Z. Lin, *math-conjecture-blitz: proofs and counterexamples for open conjectures*, software repository, folder `largest-sum-dominant-subset`, https://github.com/oscar030406/math-conjecture-blitz, archived on Zenodo, doi:10.5281/zenodo.24593180.

[8] G. Martin and K. O'Bryant, *Many sets have more sums than differences*, in: Additive Combinatorics, CRM Proceedings and Lecture Notes 43, American Mathematical Society, Providence, RI, 2007, 287–305.

[9] T. Mathur and T. A. Wong, *On the computational complexity of MSTD sets*, arXiv:1810.07358 (2018).

[10] S. J. Miller, B. Orosz and D. Scheinerman, *Explicit constructions of infinite families of MSTD sets*, Journal of Number Theory 130 (2010), 1221–1233.

[11] G. Petridis, *Upper bounds on the cardinality of higher sumsets*, Acta Arithmetica 158 (2013), 299–319.

[12] I. Z. Ruzsa, *More differences than multiple sums*, arXiv:1601.04146 (2016).

[13] Z.-L. Zhang, *Maximum cardinality of MSTD subsets of integer intervals*, Zenodo (2026), doi:10.5281/zenodo.23204248.

[14] Y. Zhao, *Sets characterized by missing sums and differences*, Journal of Number Theory 131 (2011), 2107–2134.

[15] FlareZ123, *sniper*, software repository, folder `problems/chu-largest-mstd-subset`, results of 15 December 2026, https://github.com/FlareZ123/sniper, accessed 28 December 2026.

[16] The Omega Institute, outline of a proof of Chu's Conjecture 1.3, issue 22984 of the software repository *trureturing*, 28 October 2026, https://github.com/the-omega-institute/trureturing/issues/22984.

[17] *open-math-agents*, software repository, file `proofs/oeis-a305503.lean`, first version of 27 November 2026, https://github.com/lefttosolve2/open-math-agents, accessed 28 December 2026.
