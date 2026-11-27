---
title: "Sorting with a cyclic-pattern-avoiding stack and West's stack: a proof of the Zhan–Bie conjecture"
author: "Zexin Lin"
date: "27 November 2026"
---

[Chinese version](proof.zh-CN.md)

**Abstract.** Zhan and Bie conjectured that the permutations of length $n$ sorted in one pass by a stack that avoids the patterns $123$, $231$ and $312$, followed by West's stack, are counted by the large Schröder number $R_{n-1}$. We prove this conjecture with an explicit bijection to unary-binary trees with $n-1$ internal nodes. An intermediate code of the bijection records the first letter $a$ of the permutation, which gives an algebraic equation for the counts refined by $a$, and these counts are symmetric under $a\mapsto n+1-a$. We also prove this symmetry with an explicit involution, which exchanges the two colours of an ordered tree with white and black nodes. On the trees, $n-a$ is the number of unary nodes plus the number of binary nodes that lie on the right branches hanging from them. A Lean 4 formalization checks the total count for every $n$.

## 1 Introduction

Let $\pi=\pi_1\cdots\pi_n$ be a permutation of $[n]=\{1,\ldots,n\}$. In the machine $SC_{[123]}$ of Zhan and Bie [ZB, Sections 1–2], the permutation is sent through two stacks in turn.

- The first stack is the restricted stack $s_{[123]}$. Its entries, read from top to bottom, may never contain three entries, not necessarily adjacent, that form one of the patterns $123$, $231$, $312$. Before each push the machine pops the fewest top entries that make the push legal, as in Berlow's model of restricted stacks [Be], and when the input ends it pops all remaining entries.
- The second stack is West's stack [We]. The next letter is pushed if the stack is empty or if the letter is smaller than the top entry. Otherwise the top entry is popped to the output and the test is repeated. All entries are popped when the input ends.

The permutation $\pi$ is *sortable* when the output is $12\cdots n$. Figure 2 of [ZB] gives $3124\mapsto2143\mapsto1234$, and we follow this example throughout the paper. Zhan and Bie checked the count by computer for $n\le9$ and stated the following conjecture [ZB, Section 4, Conjecture 1].

**Theorem 1.** For every $n\ge1$, the number of sortable permutations of length $n$ is the large Schröder number $R_{n-1}$, where $R_0=1$ and $R_{j+1}=R_j+\sum_{i=0}^{j}R_iR_{j-i}$.

We call *unary-binary tree* an ordered tree in which each internal node is either unary, with one child, or binary, with an ordered pair of children. Its childless nodes are called *tips*. Classifying such a tree by its root shows that the number of unary-binary trees with $j$ internal nodes satisfies the recurrence of $R_j$ [St, Exercise 6.39], [OEIS, A006318]. We prove Theorem 1 with a bijection that sends a sortable permutation of length $n$ to a unary-binary tree with $n-1$ internal nodes. An intermediate step of this bijection records the first letter of $\pi$, which gives a second result.

**Theorem 2.** Let $g_{\ell,h}$ be the number of sortable permutations of length $\ell+h+1$ with first letter $\ell+1$, and let $G(x,z)=\sum_{\ell,h\ge0}g_{\ell,h}x^\ell z^h$. Then
$$
G=\frac{1}{1-xG}+\frac{1}{1-zG}-1,
\qquad\text{equivalently}\qquad
G=1+(x+z-xz)G^2-xzG^3 .
$$
In particular $g_{\ell,h}=g_{h,\ell}$, so that the permutations of length $n$ with first letter $a$ and those with first letter $n+1-a$ are equally numerous.

We give small values of the refined counts in Table 1. The first letters $a=n$ and $a=1$ give the Catalan numbers, because $G(x,0)$ and $G(0,z)$ both satisfy the Catalan equation $C=1+tC^2$.

| $n$ | counts for $a=1,\ldots,n$ | total |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1, 1 | 2 |
| 3 | 2, 2, 2 | 6 |
| 4 | 5, 6, 6, 5 | 22 |
| 5 | 14, 20, 22, 20, 14 | 90 |
| 6 | 42, 70, 85, 85, 70, 42 | 394 |
| 7 | 132, 252, 336, 366, 336, 252, 132 | 1806 |

: Sortable permutations of length $n$ with first letter $a$, obtained by running both stacks on all permutations.

Schröder numbers already appear for other pairs of restricted stacks [BCKV], and restricted stacks in general were introduced by Cerbai, Claesson and Ferrari [CCF]. For background on stack sorting we refer to Bóna's survey [Bó].

**Plan of the proof.** The bijection is built in four steps.

1. Section 2 fixes the first letter $a$ and shows that the first stack outputs the postorder of a labelled binary tree $T$, followed by $a$. By West's criterion, $\pi$ is sortable if and only if this word avoids $231$.
2. In Section 3 the letters larger than $a$ form a binary skeleton at the top of $T$. We show that sortability forces their labels and splits the smaller letters into independent *groups* of consecutive slots of the skeleton.
3. Section 4 proves that a group with $k\ge1$ slots and $m$ letters is equivalent to an unlabelled binary tree with $m$ nodes, together with $k-1$ marks distributed over its $m+1$ empty subtrees. Labels from different subtrees can interleave only at this step, which is why it needs the most care.
4. Sections 5 and 6 turn the skeleton into an ordered tree by a classical correspondence. A recursive encoding then turns this tree, together with the marked binary trees of its groups, into a unary-binary tree.

Section 6 ends with a summary of the whole bijection and of its inverse. In Section 7 we derive Theorem 2 from the same encoding and prove its symmetry with an explicit involution (Proposition 7.1). In Section 8 we describe the Lean formalization and the computer checks.

**Conventions.** A *binary tree* is either empty or a node with an ordered pair of binary subtrees. A binary tree with $m$ nodes has $m+1$ empty subtrees, which we call its *gaps*, and we number them $0,\ldots,m$ from left to right. In inorder the gaps alternate with the nodes. For a labelled binary tree $T$ we write $\operatorname{post}(T)$ for the word of labels in postorder: left subtree, right subtree, node. We write $\operatorname{in}(T)$ for the word in inorder: left subtree, node, right subtree. A word *avoids $231$* if it has no letters $x,y,z$, in this order, with $z<x<y$.

## 2 From two stacks to a labelled tree

Place the numbers $1,\ldots,n$ clockwise on a circle. Three distinct numbers $u,v,w$ are *cyclically increasing* if, going clockwise from $u$, one meets $v$ before $w$, and *cyclically decreasing* otherwise. Of the six orders of three numbers $p<q<r$, the three rotations $pqr$, $qrp$, $rpq$ are cyclically increasing and their reverses are cyclically decreasing. The forbidden patterns $123$, $231$, $312$ are therefore exactly the cyclically increasing triples. Hence the first stack is legal when every triple of entries is cyclically decreasing from top to bottom, that is, cyclically increasing from bottom to top. For $a\in[n]$ we cut the circle just after $a$ and order the other letters as
$$
a+1\prec_a a+2\prec_a\cdots\prec_a n\prec_a 1\prec_a\cdots\prec_a a-1 .
$$

**Lemma 2.1.** *Let $y_0y_1\cdots y_j$ be distinct numbers. Every triple $y_i,y_{i'},y_{i''}$ with $i<i'<i''$ is cyclically increasing if and only if $y_1\prec_{y_0}y_2\prec_{y_0}\cdots\prec_{y_0}y_j$.*

*Proof.* The triple $y_0,y_{i'},y_{i''}$ is cyclically increasing exactly when $y_{i'}\prec_{y_0}y_{i''}$, which gives necessity. Conversely, three letters that increase for $\prec_{y_0}$ appear clockwise in this order, so they are cyclically increasing. $\square$

**Lemma 2.2.** *While the first stack reads $\pi=aw$, its content from the bottom up is $a$ followed by letters that increase for $\prec_a$. A letter $x$ can be pushed exactly when the top entry is $a$ or precedes $x$ for $\prec_a$. Consequently the machine pops, before pushing $x$, the entries above $a$ that follow $x$ for $\prec_a$, and $a$ is popped only after the input ends.*

*Proof.* We argue by induction on the number of steps. After the first push the stack is $a$. Suppose the stack is $a,y_1,\ldots,y_j$ with $y_1\prec_a\cdots\prec_a y_j$, and let $x$ arrive. By Lemma 2.1 with $y_0=a$, pushing $x$ on top of $a,y_1,\ldots,y_i$ is legal exactly when $i=0$ or $y_i\prec_a x$. The fewest pops therefore pop $y_j,y_{j-1},\ldots$ down to the last entry that is $a$ or precedes $x$, which always leaves $a$ in place, and the new content again increases above $a$. $\square$

The *Cartesian tree* $T_a(w)$ of a word $w$ on $[n]\setminus\{a\}$ is empty if $w$ is empty. Otherwise write $w=urv$ with $r$ the $\prec_a$-least letter of $w$. The root of $T_a(w)$ is $r$, and its left and right subtrees are $T_a(u)$ and $T_a(v)$ [Vu]. Every node of $T_a(w)$ precedes its descendants for $\prec_a$, and $\operatorname{in}(T_a(w))=w$. Conversely, a labelled binary tree with this heap property is the Cartesian tree of its inorder word.

**Lemma 2.3.** *The first stack sends $\pi=aw$ to $\operatorname{post}(T_a(w))\,a$.*

*Proof.* We prove the following claim by induction on the length of a word $u$. Suppose that the stack contains $a$ and possibly further letters, each preceding every letter of $u$ for $\prec_a$, and that the machine reads $u$. Then no entry present before $u$ is popped, and the letters output while $u$ is read, followed by the letters of $u$ that remain on the stack read from top to bottom, form the word $\operatorname{post}(T_a(u))$.

The claim is clear for the empty word. Otherwise write $u=u'ru''$ with $r$ the $\prec_a$-least letter of $u$. By Lemma 2.2, letters of $u$ pop only entries that follow them for $\prec_a$, so the earlier entries stay. By induction, reading $u'$ outputs a prefix of $\operatorname{post}(T_a(u'))$ and leaves the rest of this word on the stack, from top to bottom. When $r$ arrives, it follows the earlier entries and precedes every letter of $u'$, so it pops exactly the remaining letters of $u'$, and the output so far is $\operatorname{post}(T_a(u'))$. Then $r$ is pushed. Every letter of $u''$ follows $r$, so the induction hypothesis applies to $u''$ above $r$, and $r$ stays on the stack below the letters of $u''$. Hence the letters output while $u''$ is read, followed by the remaining letters of $u''$ and then $r$, form $\operatorname{post}(T_a(u''))\,r$. Altogether we obtain $\operatorname{post}(T_a(u'))\operatorname{post}(T_a(u''))\,r=\operatorname{post}(T_a(u))$.

The lemma is the case $u=w$, because at the end of the input the machine pops the remaining letters of $w$ from top to bottom and then $a$. $\square$

In Example 3124 we have $a=3$ and $4\prec_31\prec_32$. The tree $T_3(124)$ has root $4$, whose left child $1$ has the right child $2$. The first stack outputs $\operatorname{post}(T)\,3=2143$, as in [ZB, Figure 2].

**Lemma 2.4 (West).** *West's stack sorts a permutation if and only if the permutation avoids $231$* [We], [Bó, Section 2]. Knuth proved the corresponding statement for permutations that a stack can sort with free choices [Kn, Section 2.2.1].

**Corollary 2.5.** *The permutation $\pi=aw$ is sortable if and only if $\operatorname{post}(T_a(w))\,a$ avoids $231$ in the ordinary order on $[n]$. The map $\pi\mapsto T_a(w)$ is a bijection between the permutations of $[n]$ with first letter $a$ and the labelled binary trees on $[n]\setminus\{a\}$ in which every node precedes its descendants for $\prec_a$. Its inverse is $T\mapsto a\cdot\operatorname{in}(T)$.*

*Proof.* By Lemma 2.3, West's stack receives $\operatorname{post}(T_a(w))\,a$, and by Lemma 2.4 it sorts this word exactly when the word avoids $231$. The pattern $231$ refers to the ordinary order of the values, while the tree uses $\prec_a$. The bijection is the correspondence between words and Cartesian trees described before Lemma 2.3. $\square$

## 3 High letters, slots and groups

Fix $a$ and a tree $T=T_a(w)$. Call the letters larger than $a$ *high* and those smaller than $a$ *low*, and let $h=n-a$ and $\ell=a-1$ be their numbers. Every high letter precedes every low letter for $\prec_a$, so the parent of a high node is high. The high nodes therefore form a binary tree $K$ with $h$ nodes, the *skeleton*. Each of the $h+1$ gaps of $K$ is a *slot*, and it holds a binary tree of low nodes, possibly empty. Inside a slot $\prec_a$ is the natural order, so each low subtree is *increasing*: every node is smaller than its descendants.

The *extended postorder* of $K$ is the word in two symbols that lists the gaps and the nodes of $K$ in postorder, with $\mathsf s$ for a slot and $\mathsf h$ for a high node. The slots appear in it from left to right. If $h>0$, this word has the form
$$
\mathsf s^{k_1}\mathsf h\,\mathsf s^{k_2}\mathsf h\cdots \mathsf s^{k_h}\mathsf h,\qquad k_1+\cdots+k_h=h+1,
$$
because the root of $K$ comes last, and $k_1\ge2$ because the first node in postorder has two empty subtrees. The $k_i$ slots before the $i$-th high node form the $i$-th *group*. If $h=0$ there is one group, with one slot. The word $\operatorname{post}(T)$ is obtained from the extended postorder by replacing each $\mathsf h$ by its label and each $\mathsf s$ by the postorder of the low subtree in that slot. The low letters between two consecutive high letters of $\operatorname{post}(T)$ are therefore exactly the letters of one group.

**Proposition 3.1.** *The word $\operatorname{post}(T)\,a$ avoids $231$ if and only if the following three conditions hold.*

- *(C1) The high letters decrease along $\operatorname{post}(T)$.*
- *(C2) Every low letter of a group is smaller than every low letter of a later group.*
- *(C3) The low letters of each group, read in postorder, avoid $231$.*

*Proof.* Each condition is necessary. Two increasing high letters $y<y'$ form $231$ with the final letter $a<y$. If a low letter $x$ of a group is larger than a low letter $x'$ of a later group, then a high letter $y$ lies between them and $x,y,x'$ is a $231$. Finally, $231$ inside one group is a $231$ of the whole word.

Conversely, let $x,y,z$ be a $231$ with $z<x<y$. If $z=a$, then $x$ and $y$ are high letters in increasing order, which (C1) excludes. Otherwise all three letters lie in $\operatorname{post}(T)$. Since $z<x<y$ and every low letter is smaller than every high letter, the possible types of $(x,y,z)$ are low–low–low, low–high–low, high–high–low and high–high–high. In the last two types $x<y$ are two increasing high letters, against (C1). The type low–high–low violates (C2), because a high letter separates $x$ from the smaller later letter $z$, so they are in different groups. In the type low–low–low, the letter $z$ comes after $x$ and is smaller, so by (C2) all three letters lie in one group, against (C3). $\square$

**Definition.** For $k,m\ge0$, a *filling* of $k$ slots with $m$ letters is a sequence $(T_1,\ldots,T_k)$ of increasing binary trees, some possibly empty, whose labels are exactly $1,\ldots,m$ and whose word $\operatorname{post}(T_1)\cdots\operatorname{post}(T_k)$ avoids $231$. Let $\mathcal F(k,m)$ be the set of fillings. Thus $\mathcal F(0,0)$ contains only the empty sequence, and $\mathcal F(0,m)=\varnothing$ for $m\ge1$.

**Corollary 3.2.** *Fix a skeleton $K$ with $h$ nodes, and let group $i$ have $k_i$ slots. Sending $T$ to its skeleton and to the fillings of its groups, with values renamed in increasing order, is a bijection from the trees $T$ of sortable permutations with first letter $a$ onto the pairs consisting of a skeleton $K$ with $h$ nodes and a sequence of fillings in $\mathcal F(k_1,m_1)\times\cdots\times\mathcal F(k_h,m_h)$ with $m_1+\cdots+m_h=\ell$. For $h=0$ the second component is one element of $\mathcal F(1,\ell)$.*

*Proof.* By (C1), the high labels must be $n,n-1,\ldots,a+1$ in postorder. By (C2), group $1$ uses the values $1,\ldots,m_1$, group $2$ uses the next $m_2$ values, and so on. So $T$ is determined by $K$ and by the fillings. Conversely, given $K$ and fillings, label $K$ and the groups in this way. The resulting tree has the heap property for $\prec_a$. Between high nodes this holds because a descendant precedes its ancestors in postorder and so receives a larger label. Between a high node and a low node it holds because high letters precede low letters. Between low nodes it holds because the trees of a filling are increasing. Conditions (C1) and (C2) hold by construction, and (C3) holds because avoiding $231$ does not change under an order-preserving renaming of values. By Proposition 3.1 and Corollary 2.5, the tree comes from a sortable permutation. $\square$

In Example 3124 the skeleton is the single high node $4$, so $h=1$ and the extended postorder is $\mathsf{ssh}$. The only group has two slots. The left slot holds the tree with root $1$ and right child $2$, the right slot is empty, and the filling has postorder words $21$ and $\varnothing$.

A second example, $\pi=31524$, has two groups. Here $4\prec_35\prec_31\prec_32$, so $T$ has root $4$, whose left child $5$ has the children $1$ and $2$. The extended postorder is $\mathsf{sshsh}$, so $k_1=2$ and $k_2=1$. The first group holds the single nodes $1$ and $2$, and the second group is empty.

Two trees of the same group may interleave their labels, and this is the main difficulty. For instance, the filling with $T_1$ equal to the root $1$ with left child $3$ and $T_2$ equal to the single node $2$ is valid, because $\operatorname{post}(T_1)\operatorname{post}(T_2)=312$ avoids $231$. The label of $T_2$ lies between the two labels of $T_1$. This filling is the first group of $\pi=43152$. The next section deals with this interleaving.

## 4 The fillings of one group

A *weak composition* of $k-1$ into $m+1$ parts is a sequence $c=(c_0,\ldots,c_m)$ of nonnegative integers with sum $k-1$. Let $\mathcal M(k,m)$ be the set of pairs $(P,c)$ where $P$ is an unlabelled binary tree with $m$ nodes and $c$ is such a weak composition. We think of $c_j$ as a number of *marks* on gap $j$ of $P$. In this section the shape of $P$ and the marks are independent. Section 5 uses the shape to decide where the marks, and hence the children of a node, are placed.

**Proposition 4.1.** *For $k\ge1$ and $m\ge0$, Algorithm 4.6 below gives a bijection $\mathcal F(k,m)\to\mathcal M(k,m)$. Consequently $|\mathcal F(k,m)|=C_m\binom{m+k-1}{k-1}$, where $C_m$ is the $m$-th Catalan number.*

The proof has four steps. Lemma 4.2 reduces a filling to a permutation cut into decreasing blocks, Lemma 4.3 describes how the first block constrains the others, Lemma 4.4 glues the blocks into one tree, and Lemma 4.5 restores the empty slots.

**Lemma 4.2.** *In a filling, each word $\operatorname{post}(T_i)$ decreases. Conversely, if $Q$ is a binary tree with $d$ nodes and $X$ is a set of $d$ numbers, then labelling $Q$ with $X$ in decreasing order along its postorder gives an increasing tree, and this is the only labelling of $Q$ with $X$ whose postorder decreases.*

*Proof.* The root of a nonempty $T_i$ is its smallest label and comes last in $\operatorname{post}(T_i)$. Two letters $x<y$ that occur in this order before the root $r$ would give the $231$ formed by $x,y,r$. Conversely, every node comes after its descendants in postorder, so a decreasing postorder gives each node a label smaller than its descendants. $\square$

So a filling is the same thing as a permutation $\sigma$ of $[m]$ that avoids $231$, cut into $k$ factors $\sigma=\sigma_1\cdots\sigma_k$ that are decreasing and possibly empty, together with a binary tree with $|\sigma_i|$ nodes for each nonempty factor. We call the nonempty factors *blocks* and let $q$ be their number. Deleting the empty factors leaves a *block sequence*: a $231$-avoiding permutation cut into $q$ nonempty decreasing blocks, each with a shape.

**Lemma 4.3 (first block).** *Let $\sigma=\beta\tau$ be a permutation of $[m]$ cut into decreasing blocks, with first block $\beta$, and let $b_1<\cdots<b_d$ be the values of $\beta$. These values cut the other values into the integer intervals $I_0=(0,b_1)$, $I_j=(b_j,b_{j+1})$ for $0<j<d$, and $I_d=(b_d,m+1)$. Then $\sigma$ avoids $231$ if and only if $\tau=\tau_0\tau_1\cdots\tau_d$, where each $\tau_j$ is a word on the integers in $I_j$ that avoids $231$. In that case each later block lies inside a single $\tau_j$.*

*Proof.* Suppose $\sigma$ avoids $231$. If a letter $y\in I_j$ of $\tau$ came before a letter $z\in I_i$ with $i<j$, then some $b$ with $z<b<y$ belongs to $\beta$, and $b,y,z$ would be a $231$. Hence the letters of $\tau$ appear interval by interval, and each $\tau_j$ avoids $231$ because $\sigma$ does. A later block decreases while the interval index never decreases, so the block stays inside one interval.

Conversely, let $x,y,z$ be a $231$ of $\sigma$ with $z<x<y$. Two letters of the decreasing word $\beta$ cannot be $x<y$ in this order. If $x$ is in $\beta$ and $y,z$ are in $\tau$, then $z<x<y$ puts $z$ in a lower interval than $y$, although $z$ comes later. If all three letters are in $\tau$, then $z$ comes after $x$ and $y$, so its interval index is at least theirs, while $z<x$ forces it to be at most that of $x$. Hence the three letters lie in one interval, which contradicts the assumption that each $\tau_j$ avoids $231$. $\square$

A *marked tree* is an unlabelled binary tree in which some edges are marked. Cutting the marked edges splits it into *pieces*, and the piece that contains the root is the *root piece*. Every marked tree is obtained in a unique way from its root piece $P_0$, with $d$ nodes, and from marked trees $A_0,\ldots,A_d$, by attaching each nonempty $A_j$ at gap $j$ of $P_0$ with a marked edge.

**Lemma 4.4 (gluing).** *Block sequences with $m$ letters and $q$ blocks are in bijection with marked trees with $m$ nodes and $q-1$ marked edges, by the following two maps.*

- *Gluing. The empty sequence gives the empty tree. Otherwise let $P_\beta$ be the shape of the first block, and let $\tau_0,\ldots,\tau_d$ be as in Lemma 4.3. Each nonempty $\tau_j$ is a block sequence after its values are renamed in increasing order, so it glues recursively to a marked tree $A_j$. Attach each nonempty $A_j$ at gap $j$ of $P_\beta$ with a marked edge.*
- *Reading. Number the nodes $1,\ldots,m$ in inorder. Order the pieces by the preorder of their roots. In each piece, write its inorder numbers in decreasing order along its postorder.*

*Proof.* We prove that the two maps are inverse by induction on $m$. Let $P_0$ be the root piece, with nodes $v_1,\ldots,v_d$ in inorder, and let $A_0,\ldots,A_d$ be the trees attached at its gaps. Since the gaps of $P_0$ alternate with its nodes in inorder, the inorder of the whole tree is
$$
\operatorname{in}(A_0)\quad v_1\quad \operatorname{in}(A_1)\quad v_2\quad \cdots\quad v_d\quad \operatorname{in}(A_d).
$$
So $v_j$ receives the inorder number $b_j=|A_0|+\cdots+|A_{j-1}|+j$, and $A_j$ receives exactly the numbers strictly between $b_j$ and $b_{j+1}$, in increasing order. Preorder visits the root of $P_0$ first and then the trees $A_0,\ldots,A_d$ from left to right. Reading therefore produces the block on $P_0$ with values $b_1<\cdots<b_d$, followed by the readings of $A_0,\ldots,A_d$ shifted into $I_0,\ldots,I_d$. By induction these readings are block sequences, so by Lemma 4.3 the result is a block sequence. The inorder numbers become labels only through this redistribution: in the example below, the node labelled $3$ receives the inorder number $1$.

Reading after gluing gives back the block sequence, because the computation above, applied to the glued tree with $P_0=P_\beta$, recovers the values of $\beta$ and, by induction, the blocks of each $\tau_j$, and Lemma 4.2 places the values of each block. Gluing after reading gives back the marked tree, because reading a tree with root piece $P_0$ and attached trees $A_j$ yields a first block of shape $P_0$ whose intervals $I_j$ contain the readings of $A_j$, and by induction these glue back to $A_j$. Each block except the first contributes one marked edge. $\square$

**Lemma 4.5 (empty slots).** *For $m\ge1$, the words of length $k+m-1$ in two letters, a star $\star$ and a bar $\mid$, with exactly $m$ bars, are in bijection with the pairs consisting of*

- *a word of length $k$ that records which slots are empty ($\star$) or occupied ($\mid$), with $q\ge1$ bars, and*
- *a set of $q-1$ marked edges among the $m-1$ edges of a fixed binary tree with $m$ nodes.*

*Proof.* Write the slot word, followed by one letter for each edge, taken in the preorder of the lower endpoint: a star for a marked edge and a bar otherwise. The result has $(k-q)+(q-1)=k-1$ stars and $q+(m-q)=m$ bars. Conversely, cut a word with $m$ bars and $k-1$ stars after its $k$-th letter. The first part has at most $k-1$ stars, hence $q\ge1$ bars, and then the second part has exactly $(k-1)-(k-q)=q-1$ stars and $m-q$ bars, so $q\le m$. $\square$

**Algorithm 4.6.** *Let $k\ge1$.*

- *Forward. Given a filling in $\mathcal F(k,m)$ with $m\ge1$, record its slot word, delete the empty slots, glue the block sequence into a marked tree $P$ (Lemma 4.4), and append the edge word to the slot word (Lemma 4.5). Let $c_0,\ldots,c_m$ be the numbers of stars before the first bar, between consecutive bars and after the last bar. Return $(P,c)$, forgetting the marks on the edges of $P$. If $m=0$, return the empty tree with $c_0=k-1$.*
- *Backward. If $m=0$, return $k$ empty slots. Otherwise, given $(P,c)$, write $\star^{c_0}\mid\star^{c_1}\mid\cdots\mid\star^{c_m}$, cut it after the $k$-th letter, mark the edges of $P$ according to the second part, read the labels (Lemma 4.4), and put the blocks into the occupied slots given by the first part.*

*Proof of Proposition 4.1.* Each step of Algorithm 4.6 is a bijection by Lemmas 4.2, 4.4 and 4.5, and a word of length $k+m-1$ with $m$ bars is the same as a weak composition of $k-1$ into $m+1$ parts. There are $C_m$ binary trees with $m$ nodes and $\binom{m+k-1}{m}$ weak compositions. $\square$

**Example.** Take $k=2$ slots, where $T_1$ is the root $1$ with left child $3$ and $T_2$ is the single node $2$. Then $\sigma=312$, the first block is $\beta=31$, and $I_0=\varnothing$, $I_1=\{2\}$, $I_2=\varnothing$. The tree of $T_2$ is attached at gap $1$ of $P_\beta$, which is the right gap of the node labelled $3$. The glued tree has the inorder numbers $1,2,3$ on the nodes that carried $3,2,1$. Its root piece has the numbers $\{1,3\}$, read in postorder as $3,1$, which recovers $\beta$. Both slots are occupied, so the slot word is $\mid\mid$. The edge from the root to its child is unmarked and the edge to the new node is marked, so the full word is $\mid\mid\mid\star$, and $c=(0,0,0,1)$.

In Example 3124 the single group has $k=2$ and $m=2$. Its only block is $21$, of shape "root with a right child", and there is no marked edge. The slot word $\mid\star$ and the edge word $\mid$ give $\mid\star\mid$ and $c=(0,1,0)$. In Example 31524 the first group has the blocks $1$ and $2$. The first block is a single node, the second is attached at its gap $1$ with a marked edge, and the word $\mid\mid\star$ gives $c=(0,0,1)$ on the gaps of the tree "root with a right child".

## 5 Assembling the groups

**Lemma 5.1 (Łukasiewicz).** *For $h\ge1$, sending the extended postorder $\mathsf s^{k_1}\mathsf h\cdots\mathsf s^{k_h}\mathsf h$ of a skeleton to the sequence $(k_1-1,k_2,\ldots,k_h,0)$ gives a bijection between binary trees with $h$ nodes and ordered trees with $h+1$ nodes, each ordered tree being described by the numbers of children of its nodes in preorder.*

*Proof.* Read a word in $\mathsf s$ and $\mathsf h$ from left to right with a stack of subtrees, where $\mathsf s$ pushes an empty tree and $\mathsf h$ replaces the top two trees by one tree. The word is the extended postorder of a binary tree exactly when the stack never runs short and ends with one tree. For our words this says that $\sum_{j\le i}(k_j-1)\ge1$ for $i<h$ and that the full sum is $1$. A sequence $(d_0,\ldots,d_h)$ lists the numbers of children of an ordered tree in preorder exactly when $\sum_{j\le i}(d_j-1)\ge0$ for $i<h$ and the full sum is $-1$. In particular the last node in preorder has no children, so $d_h=0$. The map between the two conditions subtracts one from the first entry and appends a zero, and its inverse deletes the final zero and adds one to the first entry. The condition $k_1\ge2$ corresponds to $d_0\ge1$. $\square$

For $h=0$ we use the one-node tree. Let $\nu_0,\ldots,\nu_h$ be the nodes of the ordered tree in preorder. We attach group $1$ to the root $\nu_0$ and group $i+1$ to $\nu_i$ for $1\le i<h$. For $h>0$ the node $\nu_h$ has no group. By Lemma 5.1, the root with $e$ children has a group with $e+1$ slots, and a non-root node with $e$ children has a group with $e$ slots. For $\nu_h$, which has no children, this is consistent with an empty group.

We now encode an ordered tree whose groups are filled. There are two kinds of codes, defined together:

- a *root code* is either a *low node* $N(p,q)$ with two root codes $p,q$, or a *list node* $L(D)$ carrying a finite list $D$ of branch codes.
- a *branch code* is either $\varepsilon$ or $\mu(u,g)$, with a branch code $u$ and a root code $g$.

A root code is thus a binary tree of low nodes whose gaps carry lists of branch codes. Its *weight* counts the symbols $N$, $\varepsilon$ and $\mu$:
$$
|N(p,q)|=1+|p|+|q|,\qquad |L(D)|=\|D\|,\qquad |\varepsilon|=1,\qquad |\mu(u,g)|=1+|u|+|g|,
$$
where $\|D\|=\sum_{u\in D}|u|$ is the total weight of a list. The only root code of weight $0$ is $L()$, so there are finitely many codes of each weight.

**Encoding.** Let $\nu$ be a node with children $\nu^{(1)},\ldots,\nu^{(e)}$, and assume that the children are already encoded as branch codes.

- *The root.* Its group has $e+1$ slots, so Proposition 4.1 turns it into $(P,c)$ with $c_0+\cdots+c_m=e$. Put the codes of the first $c_0$ children, in order, on gap $0$ of $P$, the next $c_1$ on gap $1$, and so on. The result is a root code.
- *A non-root node with $e=0$.* Its code is $\varepsilon$.
- *A non-root node with $e\ge1$.* Its group has only $e$ slots, so Proposition 4.1 gives only $e-1$ marks. The first child is therefore set aside: the code is $\mu(u,g)$, where $u$ encodes $\nu^{(1)}$ and $g$ is the root code obtained from the group, with the codes of $\nu^{(2)},\ldots,\nu^{(e)}$ placed on its marks as for the root.

**Proposition 5.2.** *This encoding is a bijection between the sortable permutations of length $n$ with first letter $a$ and the root codes with $a-1$ low nodes and $n-a$ branch symbols $\varepsilon$ or $\mu$. In particular it preserves the weight $n-1$.*

*Proof.* We define the decoding by induction on the weight. Given a root code, take its binary tree of low nodes as $P$ and the lengths of the lists on its gaps as $c$. The concatenated lists give the children in order, and each child is decoded recursively. The root then has $e=\sum c_j$ children and a group of $k=e+1\ge1$ slots, which Proposition 4.1 restores from $(P,c)$. A branch code $\varepsilon$ gives a childless node with the empty group, the only element of $\mathcal F(0,0)$ (Section 3). A branch code $\mu(u,g)$ gives a node whose first child is decoded from $u$ and whose other children and group are decoded from $g$ as above, with $k=1+\sum c_j\ge1$ slots. The encoding and the decoding are inverse at each node, so by induction they are inverse bijections between root codes and ordered trees with filled groups. Lemma 5.1 and Corollary 3.2 then give the sortable permutations. Each low node is a node of the tree $P$ of some group, hence a low letter, and each $\varepsilon$ or $\mu$ is a non-root node of the ordered tree, hence a high letter. $\square$

In Example 3124 the ordered tree has a root with one childless child. The root's group gives the tree "root with a right child" with $c=(0,1,0)$, so the root code is $N(L(),N(L(\varepsilon),L()))$. It has two low nodes for the low letters $1,2$ and one $\varepsilon$ for the high letter $4$.

In Example 31524 Lemma 5.1 gives the sequence $(1,1,0)$, so $\nu_0$ has the child $\nu_1$, which has the child $\nu_2$. The node $\nu_2$ has code $\varepsilon$. The node $\nu_1$ has one child and an empty group of one slot, which gives $(P,c)=(\varnothing,(0))$, so its code is $\mu(\varepsilon,L())$. The root's group gives the tree "root with a right child" with $c=(0,0,1)$, and the root code is
$$
N\bigl(L(),N(L(),L(\mu(\varepsilon,L())))\bigr).
$$

## 6 From codes to unary-binary trees

Codes still distinguish low and high letters, whereas a unary-binary tree does not. We merge the two kinds of letters in two steps. For a branch code $u$ and a list $D$ of branch codes, define a root code by
$$
J(\varepsilon,D)=L(D),\qquad J(\mu(u,g),D)=N\bigl(g,J(u,D)\bigr).
$$

**Lemma 6.1.** *The map $(u,D)\mapsto J(u,D)$ is a bijection from pairs of a branch code and a list of branch codes onto root codes, and $|J(u,D)|=|u|+\|D\|-1$.*

*Proof.* A root code has the form $N(g_1,N(g_2,\ldots N(g_j,L(D))\ldots))$ along its right branch, and it equals $J(u,D)$ exactly for $u=\mu(\mu(\cdots\mu(\varepsilon,g_j)\cdots,g_2),g_1)$. The weight formula follows by induction on $u$. $\square$

Let $\bullet$, $V(t)$ and $W(t_1,t_2)$ denote a tip, a unary node and a binary node. For a branch code $u$ and a list $D$, write $L(u\cdot D)$ for the list node whose list starts with $u$ and continues with $D$. Define $\Phi$ on root codes by
$$
\Phi(L())=\bullet,\qquad
\Phi\bigl(N(p,q)\bigr)=W\bigl(\Phi(p),\Phi(q)\bigr),\qquad
\Phi\bigl(L(u\cdot D)\bigr)=V\bigl(\Phi(J(u,D))\bigr).
$$
The recursion terminates because $|J(u,D)|=|L(u\cdot D)|-1$.

**Proposition 6.2.** *$\Phi$ is a bijection from root codes of weight $j$ onto unary-binary trees with $j$ internal nodes.*

*Proof.* The weight statement follows by induction from Lemma 6.1. The inverse $\Phi^{-1}$ sends $\bullet$ to $L()$ and $W(t_1,t_2)$ to $N(\Phi^{-1}(t_1),\Phi^{-1}(t_2))$. It sends $V(t)$ to $L(u\cdot D)$, where $(u,D)$ is the preimage under $J$ of $\Phi^{-1}(t)$, as given by Lemma 6.1. Induction on the weight shows that the two maps are inverse. $\square$

*Proof of Theorem 1.* Corollary 2.5, Corollary 3.2, Proposition 5.2 and Proposition 6.2 compose to a bijection from the sortable permutations of length $n$ to the unary-binary trees with $n-1$ internal nodes. $\square$

In Example 3124, $\Phi(L(\varepsilon))=V(\Phi(J(\varepsilon,())))=V(\bullet)$, and therefore
$$
\Phi\bigl(N(L(),N(L(\varepsilon),L()))\bigr)=W\bigl(\bullet,W(V(\bullet),\bullet)\bigr).
$$
In Example 31524, $J(\mu(\varepsilon,L()),())=N(L(),L())$, so $\Phi(L(\mu(\varepsilon,L())))=V(W(\bullet,\bullet))$ and the image is $W(\bullet,W(\bullet,V(W(\bullet,\bullet))))$. The permutation $43152$ is sent to $W(W(\bullet,W(\bullet,\bullet)),V(\bullet))$.

**Corollary 6.3.** *Let $\pi$ have first letter $a$ and image $t$. For each unary node of $t$, let $\rho$ be the number of binary nodes met from its child by going to right children until reaching a tip or a unary node. Then $n-a$ is the number of unary nodes of $t$ plus the sum of these numbers $\rho$.*

*Proof.* By Proposition 5.2, $n-a$ is the number of symbols $\varepsilon$ and $\mu$ in the root code. Each branch code $u$ in a list is used by exactly one unary node, through $\Phi(L(u\cdot D))=V(\Phi(J(u,D)))$. Write $u=\mu(\mu(\cdots\mu(\varepsilon,g_j)\cdots,g_2),g_1)$. Then $J(u,D)$ consists of $j$ low nodes on its right branch, which come from the $j$ symbols $\mu$, followed by $L(D)$, which $\Phi$ sends to a tip or a unary node. So this unary node accounts for $1+j=1+\rho$ branch symbols, and the branch symbols inside $g_1,\ldots,g_j$ and $D$ are accounted for by other unary nodes. $\square$

**The whole bijection.** For the reader's convenience we summarize the map and its inverse.

1. Forward: $\pi=aw\mapsto T=T_a(w)\mapsto$ (skeleton $K$, fillings of the groups) $\mapsto$ (ordered tree, a pair $(P,c)$ at each node) $\mapsto$ root code $\mapsto$ unary-binary tree.
2. Backward: apply $\Phi^{-1}$ to obtain a root code. Decode it into an ordered tree with a pair $(P,c)$ at each node (Proposition 5.2). Restore each group by the backward part of Algorithm 4.6, and the skeleton by Lemma 5.1. Label $K$ and the groups as in Corollary 3.2, and return $\pi=a\cdot\operatorname{in}(T)$ with $a=\ell+1$, where $\ell$ is the number of low nodes.

For instance, $\Phi^{-1}(W(\bullet,W(V(\bullet),\bullet)))=N(L(),N(L(\varepsilon),L()))$. Its tree of low nodes is "root with a right child", and the lists on its gaps have lengths $c=(0,1,0)$, so the root has one childless child. Lemma 5.1 turns the sequence $(1,0)$ into $k_1=2$, that is, one high node with two slots. Algorithm 4.6 writes $\mid\star\mid$ and cuts it into the slot word $\mid\star$ and the edge word $\mid$. The single piece receives the inorder numbers $1$ (root) and $2$ (right child), read in postorder as $2,1$. So the left slot holds the root $1$ with right child $2$, the high node receives the label $4$, and $\pi=3\cdot124=3124$.

## 7 The count refined by the first letter

This section derives Theorem 2 from the codes of Section 5. Proposition 7.1 then proves the symmetry $g_{\ell,h}=g_{h,\ell}$ with an explicit involution on the sortable permutations.

*Proof of Theorem 2.* By Proposition 5.2, $G(x,z)$ is the generating function of root codes, where $x$ marks low nodes and $z$ marks the branch symbols $\varepsilon$ and $\mu$. Let $U(x,z)$ be the generating function of branch codes. The definitions of the two codes give
$$
G=\frac{1}{1-U}+xG^2,\qquad U=z+zUG .
$$
The second equation gives $U=z/(1-zG)$, hence $1/(1-U)=(1-zG)/(1-z-zG)$. Substituting this into the first equation and multiplying by $1-z-zG$, we obtain
$$
G=1+(x+z-xz)G^2-xzG^3 .
$$
Multiplying the equation $G=1/(1-xG)+1/(1-zG)-1$ by $(1-xG)(1-zG)$ gives the same cubic, and both factors have constant term $1$, so the two forms are equivalent. The cubic is invariant under $x\leftrightarrow z$, and its constant term $1$ determines all other coefficients recursively, so $G(x,z)=G(z,x)$. $\square$

Setting $x=z=t$ in the symmetric form gives a second derivation of Theorem 1: the series $Y=G(t,t)$ satisfies $(Y+1)(1-tY)=2$, that is, $Y=1+tY+tY^2$, which is the equation of the large Schröder numbers.

The cubic proves the symmetry but gives no map between the two sets of permutations. We now construct such a map. A *coloured tree* is an ordered tree whose internal nodes are coloured white or black. We write $\mathsf o$ for the tree with one node, and $\mathsf w(t_1,\ldots,t_j)$ or $\mathsf b(t_1,\ldots,t_j)$, with $j\ge1$, for a white or black root whose subtrees are $t_1,\ldots,t_j$ from left to right. An edge is *white* or *black* when its upper endpoint is. The symmetric form $G=1+\sum_{k\ge1}(xG)^k+\sum_{k\ge1}(zG)^k$ of Theorem 2 shows that $g_{\ell,h}$ is the number of coloured trees with $\ell$ white edges and $h$ black edges. Proposition 7.1 matches the two sets directly.

We use two decompositions of codes. If we follow right children from the top, every root code can be written in exactly one way as
$$
R_D(g_1,\ldots,g_j)=N\bigl(g_1,N(g_2,\ldots N(g_j,L(D))\ldots)\bigr),\qquad j\ge0,
$$
as in the proof of Lemma 6.1. We call $g_1,\ldots,g_j$ its *left codes* and $D$ its *terminal list*. If we follow the first arguments of $\mu$, every branch code can be written in exactly one way as
$$
M(s_1,\ldots,s_r)=\mu\bigl(\mu(\cdots\mu(\varepsilon,s_r)\cdots,s_2),s_1\bigr),\qquad r\ge0,
$$
and we call the root codes $s_1,\ldots,s_r$ its *side codes*. Thus $M()=\varepsilon$, and $M(s_1,\ldots,s_r)$ has $r+1$ branch symbols outside its side codes. We define a map $\Psi$ from root codes to coloured trees by $\Psi(L())=\mathsf o$ and
$$
\Psi\bigl(R_{()}(g_1,\ldots,g_j)\bigr)=\mathsf w\bigl(\Psi(g_1),\ldots,\Psi(g_j)\bigr)\quad(j\ge1),
$$
$$
\Psi\bigl(R_{u\cdot D}(g_1,\ldots,g_j)\bigr)=\mathsf b\bigl(\Psi(R_D(g_1,\ldots,g_j)),\Psi(s_1),\ldots,\Psi(s_r)\bigr)\quad\text{for }u=M(s_1,\ldots,s_r).
$$
In words, $\Psi$ walks down the right branch of the code. The code $L()$ gives the one-node tree $\mathsf o$. If the terminal list is empty and $j\ge1$, the left codes give the subtrees of a white root. Otherwise $\Psi$ deletes the first branch code $u$ from the terminal list. The code that remains gives the first subtree of a black root, and the side codes of $u$ give the other subtrees in order. The recursion terminates, because $|R_D(g_1,\ldots,g_j)|=|R_{u\cdot D}(g_1,\ldots,g_j)|-|u|$ and $|s_i|<|u|$.

**Proposition 7.1.** *The map $\Psi$ is a bijection from the root codes with $\ell$ low nodes and $h$ branch symbols onto the coloured trees with $\ell$ white edges and $h$ black edges. Let $E$ be the encoding of Proposition 5.2, and let $\sigma$ exchange the two colours on every internal node of a coloured tree. Then $\iota=E^{-1}\circ\Psi^{-1}\circ\sigma\circ\Psi\circ E$ is an involution on the sortable permutations of length $n$, and it sends each permutation with first letter $a$ to a permutation with first letter $n+1-a$.*

*Proof.* We first count the edges by induction on the weight, in three cases. The code $L()$ has no symbols, and $\mathsf o$ has no edges. If the terminal list is empty and $j\ge1$, the white root has $j$ edges, one for each low node $N$ on the right branch, and all other symbols lie inside the left codes. If the terminal list starts with $u=M(s_1,\ldots,s_r)$, the black root has $r+1$ edges, one for each of the $r$ symbols $\mu$ and the final $\varepsilon$ of $u$. For $r=0$ the black root has one child. All other symbols lie inside $R_D(g_1,\ldots,g_j)$ or inside the side codes. By induction, each subtree has as many white edges as its code has low nodes, and as many black edges as its code has branch symbols.

Next we define the inverse map $\Psi'$ by induction on the number of edges. Let $\Psi'(\mathsf o)=L()$ and $\Psi'(\mathsf w(t_1,\ldots,t_j))=R_{()}(\Psi'(t_1),\ldots,\Psi'(t_j))$. For a black root, write $\Psi'(t_0)=R_D(g_1,\ldots,g_j)$ and let
$$
\Psi'\bigl(\mathsf b(t_0,t_1,\ldots,t_r)\bigr)=R_{u\cdot D}(g_1,\ldots,g_j),\qquad u=M\bigl(\Psi'(t_1),\ldots,\Psi'(t_r)\bigr).
$$
So $\Psi'$ puts a new branch code at the front of the terminal list of $\Psi'(t_0)$. The tree $\Psi(c)$ is $\mathsf o$ or has a white root exactly when the terminal list of $c$ is empty, and the code $\Psi'(t)$ has an empty terminal list exactly when $t$ is $\mathsf o$ or has a white root. We prove $\Psi'(\Psi(c))=c$ by induction on the weight of $c$. For $c=L()$ this is the first rule. If the terminal list of $c$ is empty and $j\ge1$, the white rules recover each left code $g_i$ by induction. Otherwise $c=R_{u\cdot D}(g_1,\ldots,g_j)$ with $u=M(s_1,\ldots,s_r)$. The first subtree of $\Psi(c)$ encodes the whole remaining code $R_D(g_1,\ldots,g_j)$, with its left codes and the rest of its terminal list, and the other subtrees encode $s_1,\ldots,s_r$ in order. By induction $\Psi'$ recovers $R_D(g_1,\ldots,g_j)$ and each $s_i$, and it puts $M(s_1,\ldots,s_r)$ back at the front of $D$, which restores $c$. We prove $\Psi(\Psi'(t))=t$ by induction on the number of edges of $t$. Every subtree of $t$ has fewer edges than $t$. Because the two decompositions are unique, the rule of $\Psi$ for the colour of the root of $t$ finds the codes $\Psi'(t_0),\Psi'(t_1),\ldots$, and by induction it returns the subtrees of $t$ in their original order.

Finally, $\sigma$ is an involution that exchanges the numbers of white and black edges, so $\iota\circ\iota=\mathrm{id}$. Let $\pi$ be sortable, with length $n$ and first letter $a$. By Proposition 5.2, $E(\pi)$ has $a-1$ low nodes and $n-a$ branch symbols. So $\sigma(\Psi(E(\pi)))$ has $n-a$ white edges and $a-1$ black edges, and $\Psi^{-1}$ sends it to a root code with $n-a$ low nodes and $a-1$ branch symbols. By Proposition 5.2 again, this code is $E(\pi')$ for a sortable permutation $\pi'$ of length $(n-a)+(a-1)+1=n$ with first letter $(n-a)+1$. $\square$

In Example 3124 the root code $E(3124)=N(L(),N(L(\varepsilon),L()))$ is $R_{()}(L(),L(\varepsilon))$, with an empty terminal list. The code $L(\varepsilon)=R_{(\varepsilon)}()$ has the terminal list $(\varepsilon)$, and $\varepsilon=M()$ has no side codes, so $\Psi(L(\varepsilon))=\mathsf b(\mathsf o)$. Hence
$$
\Psi(E(3124))=\mathsf w\bigl(\mathsf o,\mathsf b(\mathsf o)\bigr),
$$
with two white edges for the low letters $1,2$ and one black edge for the high letter $4$. The colour swap gives $\mathsf b(\mathsf o,\mathsf w(\mathsf o))$. Here $\Psi'(\mathsf o)=L()$ and $\Psi'(\mathsf w(\mathsf o))=N(L(),L())$, so the new root code is $L(\mu(\varepsilon,N(L(),L())))$, with one low node and two branch symbols. We decode it by Proposition 5.2. The root has one child and a group of two empty slots. The child $\mu(\varepsilon,N(L(),L()))$ has one childless child, and its group has one slot, which holds one letter. Lemma 5.1 turns the numbers of children $(1,1,0)$ into $k_1=2$ and $k_2=1$, that is, the extended postorder $\mathsf{sshsh}$. So the skeleton is a root with a left child. The two slots of the left child are empty, and the right slot of the root holds the low letter $1$. By Corollary 3.2 the left child receives the label $4$ and the root the label $3$. With $a=2$ we obtain $\pi'=2\cdot431=2431$. Thus $\iota$ exchanges $3124$ and $2431$. As a check on the machine itself, the first stack sends $2431$ to $4132$, which avoids $231$, and West's stack sorts it.

**Remarks.** (1) For $4\le n\le7$, no symmetry of the square other than the identity and no nonzero cyclic shift of values maps the sortable permutations to themselves. The sortable permutations do not form a permutation class: $25314$ is sortable, its first stack gives $51432$, but its pattern $4213$ is not sortable, because the first stack gives $2314$, which contains $231$. So for $4\le n\le7$ the involution $\iota$ is neither a symmetry of the square nor a cyclic shift of values. (2) For $a=2$ the counts are the central binomial coefficients $\binom{2n-4}{n-2}$. Indeed, write $G=C+xG_1+O(x^2)$ with $C=G(0,z)=1+zC^2$. The coefficient of $x$ in the cubic gives $G_1(1-2zC)=C^2(1-z)-zC^3=1$, and $1-2zC=\sqrt{1-4z}$, so $G_1=1/\sqrt{1-4z}$.

## 8 Formal and computer verification

The Lean 4 project in `../lean` uses Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4` (commit `1f414401`). It states Theorem 1 for the literal machines. The file `StackStatement.lean` defines both stacks exactly as in Section 1, the count `literalCount n` of the permutations of $1,\ldots,n$ that the two machines sort, and the statement
`conjectureOne`: $\forall n,\ \texttt{literalCount}\,(n+1)=\texttt{Nat.largeSchroder}\,n$.
Mathlib defines `Nat.largeSchroder` by the recurrence in Theorem 1. The same file checks three examples of [ZB]: West's stack sends $3124$ to $1234$ (Figure 1), the first stack sends $3124$ to $2143$ (Figure 2), and $SC_{[123]}(1324)=3124$. The theorem `CyclicStack.ConjectureOne.zhan_bie_conjecture_one` proves `conjectureOne` by the bijection of Sections 2–6. The script `scripts/verify_lean.py` checks that the statement file is unchanged, builds the proof, checks that the main theorem has the type `conjectureOne`, and replays the theorem and all its dependencies in the independent kernel Nanoda. The only axioms are `propext`, `Classical.choice` and `Quot.sound`. Theorem 2, Corollary 6.3 and Proposition 7.1 are not formalized.

Three Python programs, which use only the standard library, check the results independently of Lean. `scripts/check_stacks.py` runs both stacks literally on every permutation of length at most 10, and 206,098 of the $10!$ permutations of length 10 are sortable. It also counts by dynamic programming over the first letter, the content of both stacks and the set of unread letters, and compares all 78 refined counts for $n\le12$ with the coefficients of the cubic in Theorem 2. The total for $n=12$ is 5,293,446. `scripts/stack_bijection.py` runs the bijection of Sections 2–6 forwards on every sortable permutation of length at most 8 and backwards from every unary-binary tree, and `scripts/stack_slots.py` implements Proposition 4.1. Corollary 6.3 was checked on all 10,879 sortable permutations of length at most 8. With the option `--symmetry`, `scripts/stack_bijection.py` checks Proposition 7.1 on all 258,563 sortable permutations of length at most 10, which it finds by running both stacks literally. For each length it checks that $\Psi$ is a bijection onto independently generated coloured trees with the stated numbers of edges, and that $\iota$ sends each permutation to a sortable permutation with first letter $n+1-a$. The code and the proofs are available at <https://github.com/oscar030406/math-conjecture-blitz>.

**AI use.** GPT-6.2 Astra (OpenAI) found the proof and wrote the Lean 4 formalization and the Python checks. Astra also found the bijection of Proposition 7.1, and Claude Opus 5.5 (Anthropic) checked it by computer for $n\le10$ and wrote its proof. Two GPT-6.2 Sol (OpenAI) sub-agents under Astra checked the counting argument independently, and a third one checked that the Lean statement matches the conjecture. Claude Opus 5.5 also checked the whole proof, ran every check again, and wrote this paper and its Chinese copy. A GPT-6.2 Sol session then shortened the Lean files. I set the task, coordinated the models and checked the results, and I am responsible for the paper.

## References

[BCKV] J.-L. Baril, G. Cerbai, C. Khalil and V. Vajnovszki, Catalan and Schröder permutations sortable by two restricted stacks, *Inform. Process. Lett.* 171 (2021), 106138, doi:10.1016/j.ipl.2021.106138.

[Be] K. Berlow, Restricted stacks as functions, *Discrete Math.* 344 (2021), 112571, doi:10.1016/j.disc.2021.112571.

[Bó] M. Bóna, A survey of stack-sorting disciplines, *Electron. J. Combin.* 9(2) (2003), #A1, doi:10.37236/1693.

[CCF] G. Cerbai, A. Claesson and L. Ferrari, Stack sorting with restricted stacks, *J. Combin. Theory Ser. A* 173 (2020), 105230, doi:10.1016/j.jcta.2020.105230.

[Kn] D. E. Knuth, *The Art of Computer Programming*, Vol. 1: Fundamental Algorithms, Addison-Wesley, 1968, Section 2.2.1.

[OEIS] The On-Line Encyclopedia of Integer Sequences, sequence A006318, <https://oeis.org/A006318>.

[St] R. P. Stanley, *Enumerative Combinatorics*, Vol. 2, Cambridge University Press, 1999, Exercise 6.39.

[Vu] J. Vuillemin, A unifying look at data structures, *Comm. ACM* 23 (1980), 229–239, doi:10.1145/358841.358852.

[We] J. West, *Permutations with forbidden subsequences and stack-sortable permutations*, PhD thesis, Massachusetts Institute of Technology, 1990.

[ZB] A. Zhan and S. Bie, Cyclic-pattern-avoiding stacks, *Integers* 26 (2026), Paper A15, doi:10.5281/zenodo.18154216, <https://math.colgate.edu/~integers/aa15/aa15.pdf>.
