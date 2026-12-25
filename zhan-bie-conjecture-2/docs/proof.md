---
title: "The longest sorted prefix of the consecutive cyclic stack: a proof of Zhan–Bie Conjecture 2"
author: "Zexin Lin"
date: "27 November 2026, revised 25 December 2026"
---

**Abstract.** Zhan and Bie studied a stack that pops its top entry whenever the incoming letter and the two top entries would form one of the consecutive patterns $123$, $231$, $312$. They conjectured that, among all outputs of length $n$, the permutation $1,2,\ldots,m,n,n-1,\ldots,m+1$ with $m=\lfloor n/2\rfloor$ is the unique one that shares the longest prefix with the identity. We prove this conjecture. For $n\ge3$ every output begins with at most $m$ letters of the identity, and only the output above reaches $m$. The proof also describes all inputs that produce this output: there is one for even $n$ and there are $m+1$ for odd $n$. These two counts were Conjectures 3 and 4 of Zhan and Bie, which the Omega Institute had already proved, with a proof formalized in Lean.

## 1 Introduction

Let $p=p_1\cdots p_n$ be a permutation of $[n]=\{1,\ldots,n\}$. The consecutive cyclic stack $\underline{s}_{[123]}$ of Zhan and Bie [ZB, Section 3] reads $p$ from left to right. We write the stack from the top down. When a letter $x$ arrives and the stack has at least two entries, let $a$ be the top entry and $b$ the entry below it. The machine pops $a$ to the output when the word $x\,a\,b$ has one of the patterns $123$, $231$, $312$, that is, when
$$
x<a<b,\qquad b<x<a\qquad\text{or}\qquad a<b<x .
$$
It repeats this test with the new top two entries until the test fails or fewer than two entries remain, and then it pushes $x$. When the input ends, the machine pops the remaining entries from the top down. We write $\underline{s}(p)$ for the output. This rule is the one of [ZB, Figure 3], which gives $\underline{s}(3124)=4213$. Zhan and Bie modelled this stack on the consecutive-pattern-avoiding stacks of Defant and Zheng [DZ].

For a permutation $q$ let $\operatorname{pre}(q)$ be the largest $k$ with $q_1\cdots q_k=1\cdots k$. Zhan and Bie proved that no input of length $n\ge4$ is sorted, that is, $\operatorname{pre}(\underline{s}(p))<n$ [ZB, Theorem 3]. Their Conjecture 2 asks which outputs come closest. Put $m=\lfloor n/2\rfloor$ and
$$
y_n=1,2,\ldots,m,n,n-1,\ldots,m+1 .
$$

**Conjecture** [ZB, Conjecture 2]. *The permutation $y_n$ is the unique permutation in $\{\underline{s}(p): p\in S_n\}$ that shares the longest prefix with the identity.*

**Theorem 1.** *Let $n\ge3$. Every permutation $p$ of $[n]$ satisfies $\operatorname{pre}(\underline{s}(p))\le m$. Equality holds exactly when $\underline{s}(p)=y_n$, and $y_n$ is an output.* For $n\le2$ the permutation $y_n$ is the identity, and it is an output because $\underline{s}(1)=1$ and $\underline{s}(21)=12$. So the conjecture holds for every $n\ge1$.

The second theorem lists the inputs that produce $y_n$. Call the letters $1,\ldots,m$ *low* and the letters $m+1,\ldots,n$ *high*.

**Theorem 2.** *Let $n\ge3$. A permutation $p$ satisfies $\underline{s}(p)=y_n$ if and only if the high letters appear in $p$ in the order $m+1,m+2,\ldots,n$, the low letters appear in the order $1,2,\ldots,m$, and every low letter comes immediately after a high letter. For even $n$ the only such input is $m+1,1,m+2,2,\ldots,2m,m$. For odd $n$ exactly one high letter has no low letter immediately after it, so there are $m+1$ inputs.*

For example, the inputs of $y_5=12543$ are $31425$, $31452$ and $34152$.

For $n\ge4$ the counts in Theorem 2 are Conjectures 3 and 4 of [ZB]. The Omega Institute proved them, with a proof formalized in Lean, in its public repository [Om]. Their argument uses the same barrier as Section 4: a high letter cannot leave the stack while a low letter of the target is still due. Theorem 1 is new. It concerns all outputs, not only the fibre of $y_n$.

## 2 Two facts about the stack

This section proves two facts that Sections 3 and 4 use. Both follow from two features of the rule: the machine removes only the top entry, and while it reads the input it pops the top entry only when another entry lies below it.

**Lemma 2.1.** *The first letter $p_1$ stays at the bottom of the stack until the input ends, and it is the last letter of $\underline{s}(p)$.*

*Proof.* While the input is read, a pop removes the top entry $a$ and needs an entry $b$ below $a$. The bottom entry has nothing below it, so it is never popped while the input is read. It enters first and is flushed last. $\square$

**Lemma 2.2.** *If $y$ lies below $z$ in the stack at some moment, then $z$ comes before $y$ in $\underline{s}(p)$.*

*Proof.* The machine removes entries only from the top. Once $z$ is above $y$, it must remove $z$ before it can remove $y$. $\square$

## 3 At most $m$ letters of the identity

This section proves the bound $\operatorname{pre}(\underline{s}(p))\le m$ of Theorem 1 (Corollary 3.3). Section 4 starts from the form of the input that Corollary 3.3 gives.

Fix $p$ and put $q=\underline{s}(p)$ and $k=\operatorname{pre}(q)$. In this section the letters $1,\ldots,k$ are *low* and the letters $k+1,\ldots,n$ are *high*. Since $q$ begins with $1,\ldots,k$, we have:

(O) *the low letters leave the stack in the order $1,2,\ldots,k$, and before every other letter.*

**Lemma 3.1.** *Let $t\ge2$, and suppose that $i=p_t$ and $j=p_{t+1}$ are both low and that $p_1>j$. This cannot happen.*

*Proof.* When $j$ arrives, $i$ is the top entry, because it was pushed in the previous step. The bottom entry is $p_1$ by Lemma 2.1, and $i\ne p_1$, so there is an entry $b$ below $i$.

*Case 1: $j$ is pushed on top of $i$.* By Lemma 2.2, $j$ leaves before $i$, so $j<i$ by (O). Since $j$ was pushed onto $i$, the word $j\,i\,b$ does not meet the pop condition, so its pattern is $132$, $213$ or $321$. With $j<i$ only $132$ remains, that is, $j<b<i$. Then $b<i$ is low and lies below $i$. By Lemma 2.2, $i$ leaves before $b$, against (O).

*Case 2: $j$ pops $i$.* Then $i$ leaves now and $j$ later, so $i<j$ by (O). With $j>i$ the word $j\,i\,b$ meets the pop condition only for the pattern $312$, that is, $i<b<j$. So $b$ is low and $b<j<p_1$, hence $b$ is not the bottom entry. Now the machine tests $j$ against $b$ and the entry below $b$. If $j$ is pushed on $b$, then $j$ leaves before $b$ by Lemma 2.2, although $b<j$, against (O). So $j$ pops $b$, and the same argument shows that the entry below $b$ lies between $b$ and $j$, so it is low and not the bottom entry. Repeating this argument, every entry that $j$ meets is low and is not the bottom entry, so $j$ pops it and then meets the entry below it. Since the stack is finite, $j$ eventually meets the bottom entry, a contradiction. $\square$

**Lemma 3.2.** *If $n\ge3$, then $k<n$ and $p_1$ is not low.*

*Proof.* If $k=n$, every letter is low and $q_n=n$, so $p_1=n$ by Lemma 2.1. The letters $p_2,p_3$ exist because $n\ge3$, and $p_1=n>p_3$. Lemma 3.1 with $t=2$ gives a contradiction. So $k<n$. By Lemma 2.1 the letter $p_1$ is the last letter of $q$, which is not low because $k<n$. $\square$

**Corollary 3.3.** *If $n\ge3$, then $\operatorname{pre}(\underline{s}(p))\le\lfloor n/2\rfloor$. Moreover, every low letter has a high letter right before it in $p$.*

*Proof.* By Lemma 3.2 the first letter $p_1$ is high, so it is larger than every low letter, and no low letter is first. By Lemma 3.1 no two low letters are adjacent. So every low letter has a high letter right before it, and different low letters have different such high letters. Hence there are at least $k$ high letters, and $n=k+(n-k)\ge 2k$. $\square$

## 4 The inputs of $y_n$

This section proves Theorem 2 and completes the proof of Theorem 1. Let $n\ge3$. Until the end of the proof of Lemma 4.1 we assume $\operatorname{pre}(\underline{s}(p))=k=m=\lfloor n/2\rfloor$, so the low letters are $1,\ldots,m$ and the high letters are $m+1,\ldots,n$. Let $h_1,h_2,\ldots,h_{n-m}$ be the high letters in the order in which they occur in $p$. By Corollary 3.3,
$$
p=h_1\,w_1\,h_2\,w_2\cdots h_{n-m}\,w_{n-m},
$$
where each $w_r$ is either empty or a single low letter. For even $n$ all $w_r$ are low letters. For odd $n$ exactly one $w_r$ is empty. Property (O) says in particular:

(O$'$) *every high letter leaves the stack after every low letter.*

**Lemma 4.1.** *For $r=1,\ldots,n-m$, right after $h_r$ is pushed the stack is $h_r,h_{r-1},\ldots,h_1$ from the top down, and $h_1<h_2<\cdots<h_r$. If $w_r$ is a low letter $l$, it is pushed onto $h_r$. In that case $h_{r+1}$ pops $l$ when it arrives if $r<n-m$, and the flush outputs $l$ first if $r=n-m$.*

*Proof.* We prove the first sentence by induction on $r$ and the other two along the way. For $r=1$ the stack is $h_1=p_1$. Assume the first sentence for $r$. The tests below have the form $x\,a\,b$ with $x$ arriving, $a$ on top and $b$ below $a$.

*Step 1: $w_r=l$ is low.* If $r\ge2$, the word $l\,h_r\,h_{r-1}$ has $l$ smallest and $h_r$ largest, so its pattern is $132$ and $l$ is pushed. If $r=1$, the stack has one entry and $l$ is pushed. If $r<n-m$, the next letter is $h_{r+1}$. If $h_{r+1}<h_r$, the word $h_{r+1}\,l\,h_r$ has pattern $213$, so $h_{r+1}$ is pushed above $l$ and leaves before $l$ by Lemma 2.2, against (O$'$). Hence $h_{r+1}>h_r$, the pattern is $312$, and $l$ is popped. Then $h_{r+1}>h_r>h_{r-1}$ gives the pattern $321$ for $h_{r+1}\,h_r\,h_{r-1}$, so $h_{r+1}$ is pushed onto $h_r$ (when $r=1$ there is no test).

*Step 2: $w_r$ is empty and $r<n-m$.* Then $n$ is odd and $w_r$ is the only empty word, so $w_{r+1}$ is a low letter $l'$. If $h_{r+1}>h_r$, then $h_{r+1}$ is pushed: for $r=1$ there is no test, and for $r\ge2$ the pattern of $h_{r+1}\,h_r\,h_{r-1}$ is $321$. Suppose $h_{r+1}<h_r$. If $r\ge2$ and $h_{r-1}<h_{r+1}$, the pattern is $231$ and $h_r$ is popped before $l'$ is even read, against (O$'$). Otherwise ($r=1$, or $h_{r+1}<h_{r-1}$, which gives the pattern $132$) the letter $h_{r+1}$ is pushed onto $h_r$. Then $l'$ arrives, and $l'<h_{r+1}<h_r$ gives the pattern $123$ for $l'\,h_{r+1}\,h_r$. So $h_{r+1}$ is popped before $l'$ leaves, against (O$'$). Hence $h_{r+1}>h_r$ in every case. $\square$

*Proof of Theorem 2.* Let $\underline{s}(p)=y_n$. Then $\operatorname{pre}(\underline{s}(p))=m$, so the decomposition above and Lemma 4.1 apply. By Lemma 4.1 no high letter leaves the stack while the input is read, a low letter followed by a high letter leaves when this high letter arrives, and a low letter at the end of the input leaves first at the flush. So the low letters leave in the order in which they occur in $p$, and (O) forces this order to be $1,2,\ldots,m$. The high letters increase, so $h_r=m+r$. This proves that $p$ has the stated form. Conversely, let $p$ have the stated form. The proof of Lemma 4.1 applies to $p$ without the appeal to (O$'$), because $h_1<h_2<\cdots$ holds by assumption. So the low letters leave first, in the order $1,\ldots,m$, and the flush then outputs $h_{n-m},\ldots,h_1=n,n-1,\ldots,m+1$. Hence $\underline{s}(p)=y_n$. For even $n$ every high letter is followed by a low letter, which gives one input. For odd $n$ the input is fixed by the choice of the high letter that has no low letter immediately after it, which gives $n-m=m+1$ inputs. $\square$

*Proof of Theorem 1.* Corollary 3.3 gives $\operatorname{pre}(\underline{s}(p))\le m$. Suppose that equality holds. Then Section 4 applies to $p$. By Lemma 4.1, no high letter leaves the stack while the input is read, so after the low letters $1,\ldots,m$ the flush outputs $h_{n-m},\ldots,h_1$. These are the high letters in decreasing order, so $\underline{s}(p)=y_n$. The input $m+1,1,m+2,2,\ldots,2m,m$ of Theorem 2, followed by $2m+1$ when $n$ is odd, produces $y_n$, so $y_n$ is an output, and $\operatorname{pre}(y_n)=m$ because its letter after $1,\ldots,m$ is $n\ne m+1$. $\square$

## 5 Computer check

A program runs the stack on all $n!$ permutations for $3\le n\le10$. For each $n$ it checks that the largest value of $\operatorname{pre}$ is $m$, that $y_n$ is the only output with this value, and that the inputs of $y_n$ are exactly the words of Theorem 2. The program is in the folder `zhan-bie-conjecture-2` of <https://github.com/oscar030406/math-conjecture-blitz>. The README of that folder gives the command.

## AI use

GPT-6.2 Astra (OpenAI) found the argument of Lemma 3.1 and the order argument of Section 4, and checked them by computer for $n\le9$. Claude Opus 5.5 (Anthropic) checked the proof, completed the case analysis of Lemmas 3.1 and 4.1, wrote the program of Section 5, and wrote this paper and its Chinese copy. GPT-6.3 Astra (OpenAI) refereed the paper. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[DZ] C. Defant and K. Zheng, Stack-sorting with consecutive-pattern-avoiding stacks, *Adv. in Appl. Math.* 128 (2021), 102192, doi:10.1016/j.aam.2021.102192.

[Om] The Omega Institute, Zhan–Bie consecutive cyclic-stack fibres, problem file and Lean proof in the repository the-omega-institute/trureturing on GitHub, <https://github.com/the-omega-institute/trureturing>, accessed 27 November 2026.

[ZB] A. Zhan and S. Bie, Cyclic-pattern-avoiding stacks, *Integers* 26 (2026), A15, <https://math.colgate.edu/~integers/aa15/aa15.pdf>.
