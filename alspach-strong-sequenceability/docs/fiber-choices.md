# Using the known sums of quotient fibers

[中文版](fiber-choices.zh-CN.md)

This criterion lifts a word in a finite abelian quotient to a strong ordering in the original group. It uses the elements available in each fiber and their total sum. The example proves that ten elements distributed two to each class of a quotient of order five have a strong ordering. The kernel can be any finite abelian group.

## When an interval becomes determined

Let $\pi:G\to Q$ be a homomorphism of finite abelian groups. Fix a set $A$ of distinct nonzero elements and a word $h_1,\ldots,h_k$ that lists its images with multiplicities. For each label $h$ let $A_h=\{a\in A:\pi(a)=h\}$ and $S_h=\sum A_h$. Assign every member of $A_h$ to one of the positions labelled $h$, using each exactly once. Only proper intervals of at least two positions with zero sum of their labels require a test.

Choose an order in which to assign the positions. Write $U_h$ for the positions of label $h$ still free before an assignment. For an interval $I$, its contribution from $h$ is known as soon as $I\cap U_h$ or $U_h\setminus I$ is empty. In the first case all its inside entries are fixed. In the second subtract all its outside entries from $S_h$. Call $I$ determined when this holds for every label.

**Proposition 1.** Suppose none of the intervals that require a test is determined before the first assignment. Suppose that at every assignment to a position of label $h$, fewer than $|U_h|$ such intervals become determined for the first time. Then $A$ has a strong ordering with the prescribed quotient word.

*Proof.* Consider a newly determined interval at a slot of label $h$. Every other fiber's contribution was already determined. Before this assignment there was at least one free position both inside and outside the interval in fiber $h$. After the assignment, one of these sides contains no free position. With the previous assignments fixed, the interval sum is therefore $c+a$ or $c-a$, where $a$ is the element chosen for the slot and $c$ is already known. At most one candidate makes the sum zero. The number of unused elements of $A_h$ is $|U_h|$. The strict inequality leaves a candidate that avoids all the new zeros. Continue in the prescribed order. Previously determined sums keep their values. Every tested interval is determined at the end. Every other proper interval is safe by its quotient sum or by the nonzero singleton hypothesis.

In the abstract Lean statement, the choices at a slot are all of $A_h$. Each already assigned element of that fiber forbids one value. Each newly determined interval forbids at most one further candidate, as proved above. Together they forbid fewer than $|A_h|$ values. The forbidden values at a slot depend only on earlier assignments. The Lean theorem proves the existence of compatible choices under these two hypotheses. The identification of the group constraints uses the written proof. [Lean statement](../lean/GroupSequencing/FiberAssignmentStatement.lean)

## Two elements in every class modulo five

Suppose $Q=C_5$ and each $A_h$ has two elements. Proposition 1 applies to the word
$$
(0,1,1,2,0,4,3,2,4,3).
$$
Its prefix labels, including the initial zero, are $(0,0,1,2,4,4,3,1,3,2,0)$. If the prefixes at $i,j$ agree, the interval consists of positions $i+1$ through $j$. The four pairs requiring a test are $(1,10),(2,7),(3,9),(6,8)$.

Assign positions $1,7,8,6,3$ first, then their five partners $5,10,4,9,2$. The four intervals just listed become determined on assignments $1,5,2,3$, respectively. For example, positions 2 through 10 sum to $\sum A-a_1$ as soon as the first element is chosen. Each of the first five assignments has two candidates, and at most one interval becomes determined there. At each of the last five there is one candidate and every interval is already determined. This proves the stated ten-element result. README check 8 recomputes the interval list and the four assignment times. [Example check](../scripts/check_proof_examples.py)
