[简体中文](packing-one-shadows.zh-CN.md)

# Deletion shadows of zero-sum subsets with packing number one

For a finite set $A$ of distinct nonzero group elements, write $\nu(A)$ for the largest number of pairwise disjoint nonempty zero-sum subsets. The result below gives a necessary condition at every size for a counterexample with $\nu(A)\le1$. It also treats the repeated label that can occur in a zero-sum completion.

First let $X$ be any labeled zero-sum list of $n$ nonzero elements with $\nu(X)\le2$. Distinct labels can have the same value. Write $\mathcal F$ for the family of nonempty proper zero-sum subsets of labels. Its members are closed under complements. They form an antichain: if $S\subsetneq R$ belonged to the family, $S,R\setminus S,X\setminus R$ would be three disjoint nonempty zero-sum sets.

Call a pair $(S,a)$ with $S\in\mathcal F$ and $a\in S$ exceptional if some $R\in\mathcal F$ satisfies $S\setminus R=\{a\}$. Define
$$
\delta=\sum_{(S,a)\ \mathrm{exceptional}}\binom{n}{|S|-1}^{-1}.
$$
**Circular ordering criterion.** If $\delta\le2/n$, then $X$ has a strong cyclic ordering.

To prove this, form the single-deletion subsets $S\setminus\{a\}$ for all nonexceptional pairs. They constitute an antichain without repetitions. Indeed, an inclusion $S\setminus\{a\}\subseteq R\setminus\{b\}$ with $S\ne R$ forces $S\setminus R=\{a\}$ by the antichain property of $\mathcal F$. For $S=R$, the two subsets are distinct and incomparable unless $a=b$. A uniform maximal chain in the Boolean lattice contains a given $h$-set with probability $1/\binom nh$. It contains at most one member of this antichain. Restoring the exceptional incidences yields
$$
\sum_{S\in\mathcal F}\frac{n-|S|+1}{\binom n{|S|}}
=\sum_{S\in\mathcal F}\frac{|S|}{\binom n{|S|-1}}\le1+\delta .
$$
In a random cyclic permutation, $S$ is an interval with probability $n/\binom n{|S|}$. Its complement is an interval in precisely the same event. Complement symmetry shows that the expected number of unordered complementary splits appearing as intervals is at most $n(1+\delta)/(n+2)$. A strict bound below one gives a cycle avoiding all of them.

Equality works as well. Any two distinct complementary splits can occur together: place the four cells of their two bipartitions consecutively in the circular order $S\cap R,\ S\setminus R,\ X\setminus(S\cup R),\ R\setminus S$, skipping empty cells. If at least two splits are possible, their count can thus exceed one, so a mean at most one forces it to take value zero somewhere. With one split, both parts have at least two labels and one can interleave the four ends of two labels from each part. With no splits any order works.

The linear analogue needs no zero-total assumption. If all proper nonempty zero subsets form an antichain and there are no exceptional pairs, the same lower-shadow estimate is the expected number of zero intervals in a random linear order. Two specified subsets can be intervals together by placing their intersection between their differences. Thus even equality gives a strong order.

One can compute the exceptions without comparing every pair of zero sets. For each label $a$, list the proper subsets $T\subseteq X\setminus\{a\}$ of sum $-a$. The incidence $(T\cup\{a\},a)$ is exceptional exactly when some other member $U$ of this list is disjoint from $T$. Indeed the required zero set $R$ is the complement of $U\cup\{a\}$.

## Consequence for distinct sets

Take a nonempty $A$ with $\nu(A)\le1$ and nonzero sum $s$. Append one labeled copy of $-s$ to obtain $X$ of size $n=|A|+1$. This gives $\nu(X)\le2$, even when $-s$ already occurs in $A$. A strong order of $A$ closes to a strong cycle of $X$ by adding the new label. Conversely, rotate a strong cycle of $X$ to end with that label and delete it. Hence the circular criterion applies directly to $A$.

Write $k=|A|$. If $A$ has no strong ordering, every member $S$ of $\mathcal F$ and its complement have size at least
$$
h_0=\max\left(4,\left\lceil\frac{\sqrt{8k+9}-3}{4}\right\rceil\right).
$$
Indeed each $S$ gives a set of at most $|S|$ labels in $A$ meeting every zero subset of $A$. When the new label is outside $S$, the complement of $S$ is an atom containing the new label, so every zero subset of $A$ meets $S$. When the new label belongs to $S$, take the other labels of $S$ and one element from its complement, the only zero subset disjoint from $S$. The three-deletion theorem gives the lower bound four. The general deletion bound gives $k-|S|<2|S|^2+2|S|+1$, hence $k\le2|S|^2+3|S|$. [Deletion theorem](forbidden-prefixes.md)

All exceptional incidences now have weight at most $1/\binom n{h_0-1}$. The circular criterion implies that their number must be **strictly greater** than
$$
\frac{2}{n}\binom n{h_0-1}.
$$
The bound counts marked incidences and grows as $\exp(\Omega(\sqrt{k}\log k))$. Each relation has $\sum(R\setminus S)=a$. With distinct values, at least two labels occur on its left. If the completion has two copies of $-s$, the other possibility is to exchange the two equal labels. Such incidences are at most twice the number of subsets of the remaining $n-2$ labels with sum $s$: the shared part $S\cap R$ is one such subset. Thus the necessary count can also be read as a bound on the sum of the genuine replacement incidences and twice the number of midpoint representations. It leaves open whether a bad set can realize that many incidences.

For a small example with two exceptional incidences take $a=e_1$ in $\mathbb F_5^4$ and four blocks $\{a\}$, $D=\{e_2,a-e_2\}$, $K=\{e_3,-a-e_3\}$, $E=\{e_4,-a-e_4\}$. The last three coordinates force every zero subset to use whole blocks. A proper nonempty one takes one of $\{a\},D$ and one of $K,E$. The exceptional incidences delete $a$ from $\{a\}\cup K$ or $\{a\}\cup E$. Here $\delta=2/\binom72=2/21<2/7$.

## An obstruction to inserting the midpoint

Suppose $K$ has nonzero total $2c$ and $-c\notin K$. Inserting $-c$ into some gap of a fixed strong ordering of $K$ works exactly when its prefix path avoids $c$. When the open path avoids $c$, append $-c$. If it meets $c$, the prefix and suffix cut there both sum to $c$. For every insertion gap at least one of these two blocks contains the gap and extends across the inserted element to give a proper zero interval.

In $C_8$ take $K=\{1,3,4,5,7\}$, with total $4$. Every strong ordering visits both midpoints $2,6$. The step $4$ cannot be first or last because the other four sum to zero. If it were second, the word would have the form $a,4,b,-a,-b$: the remaining inverse pair must be separated by $-a$. The two choices $b=-a+4$ and $b=a+4$ give a zero block in positions $1$ through $3$ and $2$ through $4$ respectively. Reversal excludes the fourth position. With $4$ third, the first two odd steps sum to $2$ or $6$, since sums $0,4$ would repeat an endpoint. The next step exchanges $2$ and $6$. Nevertheless $K\cup\{6\}$ has strong order $1,3,7,4,6,5$ with vertices $0,1,4,3,7,5,2$. Its deletion of $6$ is not strong.

Run <code>python -B scripts/check_amplification_descent.py</code> to check the midpoint obstruction and the seven-label shadow calculation.

**AI use.** I set the task. A GPT-6.2 Astra agent derived the construction and checked the examples.
