---
title: The largest sum-dominant subsets of an interval
author: Zexin Lin
date: "27 December 2026"
abstract: |
  A finite set $A$ of integers is sum-dominant if $|A+A|>|A-A|$. Chu proved that for $n\ge16$ the largest sum-dominant subsets of $\{0,1,\dots,n-1\}$ have between $n-7$ and $n-4$ elements, and conjectured that they have exactly $n-7$. Zhang proved this conjecture in October 2026, both as stated in the journal version and in the arXiv version, which asks in addition that the set contain $0$ and $n-1$. We give a second proof, and we show that for $n\ge19$ there are exactly four sum-dominant subsets with $n-7$ elements. The proof rests on a formula for $|A+A|-|A-A|$ when $A$ misses few elements of $\{0,1,\dots,n-1\}$: the difference then depends only on the missing elements near the two ends. Hence, for $n\ge4r$, the largest difference over the sets that miss at most $r$ elements is a number $G(r)$ that does not depend on $n$. A computation over 848 pairs of subsets of $\{1,\dots,5\}$ gives $G(6)=0$, which settles all $n\ge24$, and an exhaustive search settles $16\le n\le23$. The same formula answers the question for larger differences. Let $r_c$ be the least $r$ with $G(r)\ge c$. For $n\ge4r_c$ the largest subsets $A$ with $|A+A|-|A-A|\ge c$ have $n-r_c$ elements. We show $c\le r_c\le3c+4$ for every integer $c\ge1$, and we compute $r_1,\dots,r_{10}=7,8,13,16,19,22,25,28,31,34$, so the upper bound is attained for every $c\le10$ except $c=2$.
---

## 1. Introduction

For a finite set $A$ of integers write $A+A=\{a+b:a,b\in A\}$ and $A-A=\{a-b:a,b\in A\}$. The set $A$ is *sum-dominant* if $|A+A|>|A-A|$. Such sets are also called MSTD sets, for "more sums than differences". Since $a+b=b+a$ while $a-b\ne b-a$ for $a\ne b$, one expects more differences than sums. Martin and O'Bryant [7] proved nonetheless that a positive proportion of the subsets of $\{0,1,\dots,n-1\}$ is sum-dominant, and Zhao [11] showed that this proportion converges, by studying the sums and differences that are missing near the two ends. Hegarty [4] proved with a computer search that a sum-dominant set has at least 8 elements. Chu [1] gave a proof without computers that a sum-dominant set has at least 7 elements, and Do and Nguyen [3] proved without computers that sets of 7 elements are not sum-dominant.

Chu [2] asked how large a sum-dominant subset of an interval can be. Write $[a,b]$ for the set of integers $x$ with $a\le x\le b$, and $I_n=[0,n-1]$.

**Theorem (Chu [2, Theorem 1.2]).** Let $n\ge16$, and let $N$ be the largest number of elements of a sum-dominant subset of $I_n$. Then $n-7\le N\le n-4$.

**Conjecture (Chu [2, Conjecture 1.3]).** For every $n\ge16$, $N=n-7$.

In the journal version of [2], Theorem 1.2 and Conjecture 1.3 let $N$ be the cardinality of "the largest sum-dominant subset(s) of $\{0, 1, \dots, n-1\}$", as above. In both versions of the arXiv preprint (arXiv:1906.03793), the same sentence continues with "that contain(s) $0$ and $n-1$", so there the theorem and the conjecture concern only the subsets of $I_n$ that contain $0$ and $n-1$. The lower bound comes from an explicit set that contains $0$ and $n-1$, the set $K_n$ of Theorem 1.1 below (see [2, Lemma 4.1] for $n\ge17$ and Section 4 for $n=16$). Since $N\le n-4$, it remains to show in both versions that no sum-dominant subset of $I_n$ misses only four, five or six elements. Chu checked the conjecture by computer for $16\le n\le34$ [2, p. 3], and Table 1 of Mathur and Wong [8] lists the value $n-7$ for $16\le n\le47$. Zhang [10] proved the conjecture in both versions in October 2026.

We give a second proof. It also finds the extremal sets for $n\ge19$, and it leads to the question for larger differences that Theorem 1.2 treats.

**Theorem 1.1.** Let $n\ge16$. No subset of $I_n$ that misses at most six elements is sum-dominant, and the set
$$K_n=I_n\setminus\{3,5,6,n-7,n-6,n-5,n-3\}$$
is sum-dominant. Hence the largest sum-dominant subsets of $I_n$ have $n-7$ elements, and so do the largest sum-dominant subsets that contain $0$ and $n-1$. For $n\ge19$ exactly four subsets of $I_n$ with $n-7$ elements are sum-dominant: $K_n$, the set
$$L_n=I_n\setminus\{3,4,6,n-7,n-6,n-5,n-2\},$$
and the images of $K_n$ and $L_n$ under the reflection $x\mapsto n-1-x$.

That the largest sum-dominant subsets have $n-7$ elements is Zhang's theorem [10]. The list of these subsets is new. The set $K_n$ is the set of [2, Lemma 4.1], which Chu proved sum-dominant for $n\ge17$. The condition $n\ge16$ cannot be dropped: the set $\{0,1,2,4,5,9,12,13,14\}$ of [2] misses six elements of $I_{15}$ and is sum-dominant. For $n=16$, $17$ and $18$ there are $6$, $10$ and $8$ sum-dominant subsets of $I_n$ with $n-7$ elements.

The proof reduces the question to the two ends of the interval. Let $A\subseteq I_n$ miss at most $r$ elements. If $n$ is large compared with $r$, then $A+A$ contains every integer far from the ends of $[0,2n-2]$, and $A-A$ contains every integer of small absolute value. Such an integer has many representations as a sum or a difference of two elements of $I_n$, and each missing element spoils only one or two of them (Lemma 2.1). So $|A+A|-|A-A|$ is decided by the missing elements near $0$, which form a set $P$, and the missing elements near $n-1$, which after the reflection $x\mapsto n-1-x$ form a set $Q$. When $A$ contains $0$ and $n-1$, Proposition 2.3 shows that $|A+A|-|A-A|$ equals the *fringe value* $F(P,Q)$: if $X$ and $Y$ are the complements of $P$ and $Q$ in $\{0,1,2,\dots\}$, it is twice the number of integers missing from $X+Y$ minus the numbers of integers missing from $X+X$ and from $Y+Y$. Theorem 3.1 then shows that for $n\ge4r$ the largest value of $|A+A|-|A-A|$ over all $A$ that miss at most $r$ elements is the maximum $G(r)$ of $F(P,Q)$ over the pairs of subsets of $[1,r-1]$ with $|P|+|Q|\le r$. This maximum does not depend on $n$. For $r=6$ there are 848 such pairs, and none of them has a positive fringe value, which settles all $n\ge24$. For $16\le n\le23$ a computer checks every set $I_n\setminus R$ with $|R|\le6$, which are 509,822 cases.

The same reduction answers the question for a larger difference $|A+A|-|A-A|$.

**Theorem 1.2.** For each integer $c\ge1$ let $r_c$ be the least $r$ with $G(r)\ge c$. Then $c\le r_c\le3c+4$. For $n\ge4r_c$ the largest subsets $A$ of $I_n$ with $|A+A|-|A-A|\ge c$ have $n-r_c$ elements, and some of them contain $0$ and $n-1$. A computation gives $r_1,\dots,r_{10}=7,8,13,16,19,22,25,28,31,34$.

For $c=1$, Theorem 1.1 lowers the condition $n\ge4r_1=28$ to $n\ge16$. Table 1 lists $G(r)$ for $r\le34$. For $10\le r\le34$ it shows $G(r)=\lfloor(r-4)/3\rfloor$, the lower bound that Proposition 5.1 gives, and we ask whether this holds for every $r\ge10$ (Question 5.2). A positive answer would give $r_c=3c+4$ for every $c\ge3$.

Section 2 proves the fringe formula, Section 3 the reduction to $G(r)$, Section 4 Theorem 1.1 and Section 5 Theorem 1.2. Section 6 describes the computations.

### 1.1 Related work

Fixing the elements near the two ends and letting the middle supply all other sums and differences is the usual way to construct sum-dominant sets [7, 9], and Zhao [11] showed that for a random set the elements near the ends matter most. Here the middle is the whole interval minus a few elements. Lemma 2.1 shows that $A+A$ and $A-A$ then contain every sum and difference far from the ends, so the elements near the ends decide $|A+A|-|A-A|$ exactly. Chu [2] proved $N\le n-4$ by cases on the positions of at most three missing elements, and the computations of [2] and [8] cover $n\le34$ and $n\le47$. Zhang [10] was the first to prove $N=n-7$ for every $n\ge16$. That proof uses Zhao's enumeration of the possible ends of a sum-dominant set and minimum vertex covers. Versions 1 and 2 of this paper did not cite this proof. Kumar, Mohan and Pandey [5] recently extended the first main result of [2] to two arithmetic progressions with different common differences. Neither their paper nor [3] treats the conjecture.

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

The proof shows more: $A+A$ misses exactly the integers $s$ with $s\notin X+X$ and the integers $2n-2-t$ with $t\notin Y+Y$, and $A-A$ misses exactly the integers $\pm(n-1-t)$ with $t\notin X+Y$.

**Example 2.4 (Chu's set).** Let $n\ge21$ and $r=7$. Then $6<n-2r$ and $n-7\ge2r$, so for $A=K_n$ the sets of Proposition 2.3 are $P=\{3,5,6\}$ and $Q=\{2,4,5,6\}$, and
$$X=\{0,1,2,4\}\cup[7,\infty),\qquad Y=\{0,1,3\}\cup[7,\infty).$$
By Lemma 2.2(a), only elements of $P$, of $Q$ and of $P\cap Q$ can be missing from $X+X$, $Y+Y$ and $X+Y$. The elements of $P$ are sums $3=1+2$, $5=1+4$ and $6=2+4$, so $X+X=\mathbb N$. In $Q$, the elements $2=1+1$, $4=1+3$ and $6=3+3$ lie in $Y+Y$, but $5$ does not, since $Y\cap[0,5]=\{0,1,3\}$. In $P\cap Q=\{5,6\}$, the element $5=4+1$ lies in $X+Y$, but $6$ does not, since $6-x\notin Y$ for each $x\in X\cap[0,6]=\{0,1,2,4\}$. So $F(P,Q)=2\cdot1-0-1=1$, and $\Delta(K_n)=1$. By the remark after Proposition 2.3, $K_n+K_n$ misses only $2n-2-5=2n-7$, and $K_n-K_n$ misses only $\pm(n-1-6)=\pm(n-7)$. This recovers Chu's description of $K_n+K_n$ and $K_n-K_n$ [2, Lemma 4.1] for $n\ge21$.

## 3. The largest difference for at most $r$ missing elements

This section shows that for $n\ge4r$ the largest value of $\Delta(A)$ over the sets that miss at most $r$ elements is a number $G(r)$ that does not depend on $n$ (Theorem 3.1). Sections 4 and 5 use it with $r=6$, $r=7$ and larger $r$. For $r\ge0$ let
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

*Proof.* The computations of Section 6 give $G(6)=0$ and $G(7)=1$. They also show that the pairs $P,Q\subseteq[1,6]$ with $|P|+|Q|\le7$ and $F(P,Q)=1$ are $(\{3,5,6\},\{2,4,5,6\})$, $(\{3,4,6\},\{1,4,5,6\})$ and the two pairs obtained by swapping $P$ and $Q$. Part (a) follows from Theorem 3.1 with $r=6$.

For (b) let $n\ge28$, and let $A\subseteq I_n$ miss seven elements and satisfy $\Delta(A)\ge1$. If $A$ missed $0$ or $n-1$, the translate $A'$ in the last paragraph of the proof of Theorem 3.1 would miss $r'\le6$ elements, and that paragraph would give $\Delta(A)\le G(r')\le G(6)=0$. So $A$ contains $0$ and $n-1$. Let $\hat P$ and $\hat Q$ be the sets of Proposition 2.3 for $r=7$, and let $P=\hat P\cap[1,6]$ and $Q=\hat Q\cap[1,6]$. By the third paragraph of the proof of Theorem 3.1, $1\le\Delta(A)\le F(P,Q)\le G(7)=1$. Suppose that $|P|+|Q|\le6$. The pair $(P,Q)$ need not be admissible for $G(6)$, since $P$ and $Q$ may contain $6$, but Theorem 3.1 with $r=7$ gives $F(P,Q)=\Delta(A_{P,Q})$, and Theorem 3.1 with $r=6$, applied to the set $A_{P,Q}$, which misses at most six elements, gives $\Delta(A_{P,Q})\le G(6)=0$, a contradiction. So $|P|+|Q|=7$, every missing element of $A$ lies in $P\cup(n-1-Q)$, and $A=A_{P,Q}$ with $F(P,Q)=1$. The pair $(\{3,5,6\},\{2,4,5,6\})$ gives $K_n$ and the pair $(\{3,4,6\},\{1,4,5,6\})$ gives $L_n$. Swapping $P$ and $Q$ corresponds to the reflection $x\mapsto n-1-x$. Conversely, Theorem 3.1 shows that these four sets have $\Delta=1$. $\square$

The condition $n\ge4r$ of Theorem 3.1 cannot be dropped. For $n=15$ the set $\{0,1,2,4,5,9,12,13,14\}$ misses six elements and has $\Delta=1>G(6)$, and for $n=18$ the set $I_{18}\setminus\{2,6,7,9,10,11,14\}$ misses seven elements and has $\Delta=2>G(7)$. In the proof, $n\ge4r$ keeps apart the parts of $R$ near the two ends. For $r=6$, Theorem 1.1 shows that the largest value of $\Delta$ over the subsets of $I_n$ that miss at most six elements is $G(6)=0$ for every $n\ge16$.

A published computation confirms $G(6)=0$. Chu found by computer that the largest sum-dominant subsets of $I_{24}$ have $17$ elements [2, p. 3]. So no subset of $I_{24}$ that misses six elements is sum-dominant, and Theorem 3.1 with $r=6$ and $n=24$ gives $G(6)\le0$.

## 4. Proof of Theorem 1.1

*Upper bound.* For $n\ge24$, Corollary 3.2(a) shows that no subset of $I_n$ that misses at most six elements is sum-dominant. For $16\le n\le23$ the programs of Section 6 compute $\Delta(I_n\setminus R)$ for each $n$ and each $R\subseteq I_n$ with $|R|\le6$, which are 509,822 cases, and find $\Delta\le0$ in each of them. The computations of Chu [2, p. 3] and of Table 1 of [8], mentioned in Section 1, confirm these cases independently of our programs. Both concern all subsets of $I_n$, so they also cover the subsets that contain $0$ and $n-1$.

*Lower bound.* For $n\ge21$, Example 2.4 shows $\Delta(K_n)=1$. For $17\le n\le20$ this is [2, Lemma 4.1], which states it for the interval $[0,m+7]$ with $m=n-8\ge9$. For $n=16$, $K_{16}=\{0,1,2,4,7,8,12,14,15\}$, and one checks that $K_{16}+K_{16}=[0,30]\setminus\{25\}$ and $K_{16}-K_{16}=[-15,15]\setminus\{-9,9\}$, so $\Delta(K_{16})=30-29=1$. Since $K_n$ has $n-7$ elements and contains $0$ and $n-1$, both versions of the conjecture follow.

*The four sets.* For $n\ge28$ this is Corollary 3.2(b). For $19\le n\le30$ the program `fringe_table.cpp` of Section 6 computes $\Delta$ for all subsets of $I_n$ that miss exactly seven elements and finds that $K_n$, $L_n$ and their reflections are the only sum-dominant ones. $\square$

## 5. Larger differences

This section proves Theorem 1.2. The bounds on $r_c$ come from Proposition 5.1, and the values $r_1,\dots,r_{10}$ from Table 1.

**Proposition 5.1.** (a) $F(P,Q)\le|P|+|Q|$ for all finite sets $P,Q$ of positive integers, so $G(r)\le r$.

(b) For $k\ge1$ let
$$P_k=\{1\}\cup\{5j+4,\ 5j+5,\ 5j+6:0\le j<k\},\qquad Q_k=\{5j+3,\ 5j+4,\ 5j+6:0\le j<k\}.$$
Then $P_k,Q_k\subseteq[1,5k+1]$, $|P_k|+|Q_k|=6k+1$ and $F(P_k,Q_k)=2k-1$. Hence $G(6k+1)\ge2k-1$.

(c) For $k\ge1$ let
$$P'_k=\{2,4\}\cup\{5j+7,\ 5j+8,\ 5j+9:0\le j<k\},\qquad Q'_k=\{3,4\}\cup\{5j+6,\ 5j+8,\ 5j+9:0\le j<k\}.$$
Then $P'_k,Q'_k\subseteq[1,5k+4]$, $|P'_k|+|Q'_k|=6k+4$ and $F(P'_k,Q'_k)=2k$. Hence $G(6k+4)\ge2k$.

*Proof.* (a) By Lemma 2.2(a), $|\mathbb N\setminus(X+Y)|\le|P\cap Q|\le(|P|+|Q|)/2$, and the other two terms of $F$ are not positive.

(b) The first two claims are clear. Let $X=\mathbb N\setminus P_k$ and $Y=\mathbb N\setminus Q_k$. Both contain $[5k+2,\infty)$, and
$$X\cap[0,5k+1]=\{0\}\cup\{5j+2,\ 5j+3:0\le j<k\},\qquad Y\cap[0,5k+1]=\{0,1\}\cup\{5j+2,\ 5j+5:0\le j<k\}.$$
By Lemma 2.2(a), only elements of $P_k$, of $Q_k$ and of $P_k\cap Q_k$ can be missing from $X+X$, $Y+Y$ and $X+Y$, and all of them are at most $5k+1$. Let $0\le j<k$.

In $X+X$, the element $1$ is missing, because $1\notin X$. The other elements of $P_k$ are sums: $5j+4=2+(5j+2)$, $5j+5=2+(5j+3)$ and $5j+6=3+(5j+3)$. So $X+X$ misses one element.

In $Y+Y$, every element of $Q_k$ is a sum: $5j+3=1+(5j+2)$, $5j+4=2+(5j+2)$ and $5j+6=1+(5j+5)$. So $Y+Y=\mathbb N$.

In $X+Y$, consider $P_k\cap Q_k=\{5j+4,\ 5j+6:0\le j<k\}$. The element $5j+4=(5j+2)+2$ lies in $X+Y$. The element $s=5j+6$ satisfies $s\equiv1\pmod5$ and $s\le5k+1$, so a representation $s=x+y$ uses $x\in X\cap[0,5k+1]$, which is congruent to $0$, $2$ or $3$ modulo $5$, and $y\in Y\cap[0,5k+1]$, which is congruent to $0$, $1$ or $2$ modulo $5$, with $y\equiv1$ only for $y=1$. A sum congruent to $1$ modulo $5$ needs $x\equiv0$ and $y\equiv1$, that is $x=0$ and $y=1$, because $0$ is the only multiple of $5$ in $X\cap[0,5k+1]$; then $s=1$. So $5j+6\notin X+Y$, and $X+Y$ misses exactly $k$ elements.

Hence $F(P_k,Q_k)=2k-1-0=2k-1$.

(c) Again the first two claims are clear. Let $X=\mathbb N\setminus P'_k$ and $Y=\mathbb N\setminus Q'_k$. Both contain $[5k+5,\infty)$, and
$$X\cap[0,5k+4]=\{0,1,3\}\cup\{5j,\ 5j+1:1\le j\le k\},\qquad Y\cap[0,5k+4]=\{0,1,2\}\cup\{5j,\ 5j+2:1\le j\le k\}.$$
As in (b), only elements of $P'_k$, of $Q'_k$ and of $P'_k\cap Q'_k$ can be missing from $X+X$, $Y+Y$ and $X+Y$. Let $0\le j<k$.

Every element of $P'_k$ lies in $X+X$: $2=1+1$, $4=1+3$, $5j+7=1+(5j+6)$, $5j+8=3+(5j+5)$ and $5j+9=3+(5j+6)$. Every element of $Q'_k$ lies in $Y+Y$: $3=1+2$, $4=2+2$, $5j+6=1+(5j+5)$, $5j+8=1+(5j+7)$ and $5j+9=2+(5j+7)$. So $X+X=Y+Y=\mathbb N$.

In $P'_k\cap Q'_k=\{4\}\cup\{5j+8,\ 5j+9:0\le j<k\}$, the elements $4=3+1$ and $5j+8=1+(5j+7)$ lie in $X+Y$. The element $s=5j+9$ satisfies $s\equiv4\pmod5$ and $s\le5k+4$. In a representation $s=x+y$, the element $x\in X\cap[0,5k+4]$ is congruent to $0$ or $1$ modulo $5$ unless $x=3$, and $y\in Y\cap[0,5k+4]$ is congruent to $0$ or $2$ modulo $5$ unless $y=1$. A sum congruent to $4$ modulo $5$ therefore needs $x=3$ and $y=1$, and then $s=4$. So $5j+9\notin X+Y$, and $X+Y$ misses exactly $k$ elements.

Hence $F(P'_k,Q'_k)=2k-0-0=2k$. $\square$

*Proof of Theorem 1.2.* Let $c\ge1$. By Proposition 5.1(a), $G(r)\ge c$ needs $r\ge c$, so $r_c\ge c$. If $c$ is odd, Proposition 5.1(b) with $k=(c+1)/2$ gives $G(3c+4)\ge c$. If $c$ is even, Proposition 5.1(c) with $k=c/2$ gives $G(3c+4)\ge c$. In both cases $r_c\le3c+4$.

Let $r=r_c$ and $n\ge4r$. By Theorem 3.1 with $r-1$ in place of $r$, every subset of $I_n$ that misses at most $r-1$ elements has $\Delta\le G(r-1)<c$. Choose $P,Q\subseteq[1,r-1]$ with $|P|+|Q|\le r$ and $F(P,Q)=G(r)\ge c$. By Theorem 3.1, the set $A_{P,Q}$ contains $0$ and $n-1$, misses $|P|+|Q|\le r$ elements and has $\Delta(A_{P,Q})\ge c$, so it misses exactly $r$ elements. Hence the largest subsets $A$ of $I_n$ with $\Delta(A)\ge c$ have $n-r$ elements, and $A_{P,Q}$ is one of them. The values of $r_1,\dots,r_{10}$ can be read off Table 1. $\square$

**Table 1.** The largest fringe value $G(r)$ for $r\le34$, and the number of ordered pairs $(P,Q)$ with $P,Q\subseteq[1,r-1]$, $|P|+|Q|\le r$ and $F(P,Q)=G(r)$.

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $G(r)$ | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 2 | 2 | 2 |
| pairs | 1 | 2 | 7 | 15 | 57 | 158 | 4 | 2 | 6 | 24 | 88 |

| $r$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $G(r)$ | 2 | 3 | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 6 |
| pairs | 316 | 2 | 6 | 32 | 12 | 78 | 390 | 2 | 10 | 44 | 2 |

| $r$ | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $G(r)$ | 6 | 6 | 7 | 7 | 7 | 8 | 8 | 8 | 9 | 9 | 9 | 10 |
| pairs | 14 | 92 | 2 | 14 | 74 | 2 | 22 | 172 | 2 | 18 | 112 | 4 |

For $r=7$ the four pairs are those of Corollary 3.2. For $r=8$ the two pairs are $(\{3,4,6,7\},\{2,5,6,7\})$ and its swap; here $X+X=Y+Y=\mathbb N$, and $X+Y$ misses only $7$. For $r=6k+1$ with $2\le k\le5$ the two pairs are $(P_k,Q_k)$ of Proposition 5.1(b) and its swap, and for $r=6k+4$ with $k=3$ and $k=4$ they are $(P'_k,Q'_k)$ of Proposition 5.1(c) and its swap. For $r=34$ the four pairs are $(P'_5,Q'_5)$, the pair $\bigl(\{2,5,6,7,8,11\}\cup[14,25],\ \{3j,3j+1:1\le j\le8\}\bigr)$ and their swaps.

Proposition 5.1 gives $G(3c+4)\ge c$ for every $c\ge1$. Since $G$ is nondecreasing, $G(r)\ge\lfloor(r-4)/3\rfloor$ for every $r\ge4$. Table 1 shows equality for $4\le r\le34$ except at $r=8$ and $r=9$, where $G(r)=2$. By Lemma 2.2(d) with $r=|P|+|Q|$, it follows that $3F(P,Q)\le|P|+|Q|-4$ whenever $10\le|P|+|Q|\le34$.

**Question 5.2.** Is $G(r)=\lfloor(r-4)/3\rfloor$ for every $r\ge10$?

The answer is positive if and only if $3F(P,Q)\le|P|+|Q|-4$ for all finite sets $P$ and $Q$ of positive integers with $|P|+|Q|\ge10$. Indeed, if $t=|P|+|Q|\ge10$, then Lemma 2.2(d) gives $F(P,Q)\le G(t)$. Conversely, let $r\ge10$ and let $P,Q\subseteq[1,r-1]$ with $t=|P|+|Q|\le r$. If $t\ge10$, the inequality gives $3F(P,Q)\le t-4\le r-4$, and if $t\le9$, Lemma 2.2(d) gives $F(P,Q)\le G(9)=2\le(r-4)/3$. A positive answer would give $r_c=3c+4$ for every $c\ge3$.

## 6. Computations

The folder `largest-sum-dominant-subset` of the repository [6] contains two programs that compute the numbers used above. The Python program `scripts/check.py` uses only the standard library and runs in about 10 seconds. The C++20 program `scripts/fringe_table.cpp` computes Table 1 in about two minutes, or the part with $r\le30$ in about 10 seconds. Both compute $G(r)$ for $r\le8$ and search the subsets of $I_n$ for $16\le n\le23$, by different methods, and the rest of Table 1 comes from `fringe_table.cpp` alone.

- *The values $G(r)$.* `check.py` evaluates $F(P,Q)$ from the definition for all admissible pairs with $r\le8$, for instance for the 848 pairs with $r=6$, and finds $G(1),\dots,G(8)=0,0,0,0,0,0,1,2$. `fringe_table.cpp` computes Table 1 by a depth-first search that decides, for $s=1,2,\dots,r-1$ in turn, whether $s$ lies in $P$ and in $Q$. By Lemma 2.2(a) only sums $t\le r-1$ can be missing, and by Lemma 2.2(b) the contribution $2[t\notin X+Y]-[t\notin X+X]-[t\notin Y+Y]$ of the sum $t$ to $F$ is known once the positions up to $t$ are decided. When the positions below $s$ are decided, let $v$ be the total contribution of the sums $t<s$, let $b=r-|P\cap[1,s-1]|-|Q\cap[1,s-1]|$ be the number of elements that $P$ and $Q$ may still receive together, and let $u$ be the number of $t\in[s,r-1]$ that are not of the form $x+y$ with decided elements $x\in X$ and $y\in Y$. A later sum $t$ contributes at most $2$, and more than $0$ only if $t\notin X+Y$, which by Lemma 2.2(a) needs $t\in P\cap Q$ and $t$ among the $u$ sums. Hence every completion has $F(P,Q)\le v+2\min(u,\lfloor b/2\rfloor)$. The search drops a branch only when this bound is smaller than the largest value found so far, which starts at $G(r-1)\le G(r)$, so the bound never drops a pair that attains $G(r)$. Since $F(P,Q)=F(Q,P)$, the search also skips the pairs in which $Q$ contains the least element of the symmetric difference of $P$ and $Q$, and it counts each attaining pair with $P\ne Q$ twice. When $G(r)>0$ and at most four ordered pairs attain it, the program lists them, and the pairs named after Table 1 are taken from these lists.
- *Theorem 3.1 for $r=6$ and $r=7$, without the fringe value.* `check.py` computes $\Delta$ for all 190,051 subsets of $I_{24}$ that miss at most six elements and finds the largest value $0$, and for all 1,683,218 subsets of $I_{28}$ that miss at most seven elements and finds the largest value $1$, attained only by $K_{28}$, $L_{28}$ and their reflections. By Theorem 3.1, and since distinct pairs give distinct sets $A_{P,Q}$, this confirms $G(6)=0$, $G(7)=1$ and the four pairs of Corollary 3.2.
- *Small $n$.* Both programs go through the 509,822 cases of Section 4, the pairs $(n,R)$ with $16\le n\le23$, $R\subseteq I_n$ and $|R|\le6$, and find no sum-dominant set $I_n\setminus R$. `check.py` finds that for $n=15$ the only sum-dominant subsets that miss at most six elements are $\{0,1,2,4,5,9,12,13,14\}$ and its reflection, checks the example with $n=18$ after Corollary 3.2, and checks $\Delta(K_n)=1$ for $16\le n\le60$. `fringe_table.cpp` counts the sum-dominant subsets of $I_n$ with $n-7$ elements for $16\le n\le30$. It finds $6$, $10$ and $8$ for $n=16,17,18$, and for $19\le n\le30$ exactly the four sets of Theorem 1.1.

## AI use

Language models of Anthropic did the mathematical work, wrote the programs and wrote the text. Claude Sonnet 5.6 found Chu's conjecture while screening papers for open problems and suggested that only the missing elements near the two ends of the interval matter. Claude Opus 5.5 sketched this reduction, and two further Claude Opus 5.5 agents checked the sketch and recomputed the small cases. Claude Opus 5.5 then completed the proofs, introduced the fringe value, proved Theorem 3.1 and the results of Section 5, wrote the two programs and wrote this paper and its Chinese copy. Another Claude Opus 5.5 agent recomputed the numbers with its own programs, among them the cases of Section 4, the numbers of sum-dominant subsets with $n-7$ elements for $16\le n\le30$ and every entry of Table 1, by enumerating all pairs for $r\le18$ and by a separately written search for $r\le34$. It also checked the proofs and proposed the bound that lets the search of Section 6 reach $r=34$. GPT-6.3 Astra (OpenAI) refereed the paper. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[1] H. V. Chu, *Sets of cardinality 6 are not sum-dominant*, Integers 20 (2020), #A17.

[2] H. V. Chu, *The union of two arithmetic progressions with the same common difference is not sum-dominant*, Integers 20 (2020), #A87. Preprint: arXiv:1906.03793.

[3] T. D. Do and V. T. Nguyen, *Sets of cardinality seven are not sum-dominant*, arXiv:2609.36415 (2026).

[4] P. V. Hegarty, *Some explicit constructions of sets with more sums than differences*, Acta Arithmetica 130 (2007), 61–77.

[5] M. Kumar, Mohan and R. K. Pandey, *The union of two arithmetic progressions with different common differences is not an MSTD set*, Integers 26 (2026), #A58.

[6] Z. Lin, *math-conjecture-blitz: proofs and counterexamples for open conjectures*, software repository, folder `largest-sum-dominant-subset`, https://github.com/oscar030406/math-conjecture-blitz, archived on Zenodo, doi:10.5281/zenodo.24593180.

[7] G. Martin and K. O'Bryant, *Many sets have more sums than differences*, in: Additive Combinatorics, CRM Proceedings and Lecture Notes 43, American Mathematical Society, Providence, RI, 2007, 287–305.

[8] T. Mathur and T. A. Wong, *On the computational complexity of MSTD sets*, arXiv:1810.07358 (2018).

[9] S. J. Miller, B. Orosz and D. Scheinerman, *Explicit constructions of infinite families of MSTD sets*, Journal of Number Theory 130 (2010), 1221–1233.

[10] Z.-L. Zhang, *Maximum cardinality of MSTD subsets of integer intervals*, Zenodo (2026), doi:10.5281/zenodo.23204248.

[11] Y. Zhao, *Sets characterized by missing sums and differences*, Journal of Number Theory 131 (2011), 2107–2134.
