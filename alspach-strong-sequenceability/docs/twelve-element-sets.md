# Strong orderings of twelve elements

[中文版](twelve-element-sets.zh-CN.md)

**Theorem.** Every set of twelve distinct nonzero elements of a finite abelian group has a strong ordering. The same holds for any thirteen-element set of distinct nonzero elements with sum zero. An ordering is strong if every nonempty proper consecutive block has nonzero sum.

Costa, Della Fiore, Fontana and Vena report the general bound of 20 and the zero-sum bound of 22, or 23 when there is no inverse pair. This proof uses the independent eleven-element theorem, the published determinant spectrum in order 13 and two finite computations. [Eleven-element proof](eleven-element-sets.md) · [Costa et al., results 1.4–1.6](https://arxiv.org/html/2603.20961v1#S1)

## Bounding the order of the group

We reduce a possible counterexample to groups with a short list of quotients. Suppose $A$ is a twelve-element counterexample and set $G=\langle A\rangle$. By the eleven-element theorem every proper subset has a strong ordering. The minimal-obstruction theorem gives a nonsingular matrix $B$ of twelve zero-one rows, each the indicator of a proper zero-sum subset of $A$. The integer row lattice lies in the kernel of the map $\mathbb Z^{12}\to G$ sending the coordinate vectors to the elements of $A$. Hence $|G|$ divides $|\det B|$. [Minimal-obstruction theorem](minimal-obstructions.md)

Replace the entries $b$ of $B$ by $1-2b$ and border the result by a row and a column of ones. Subtracting its first row from each later row shows that the absolute determinant of the resulting sign matrix is $2^{12}|\det B|$. Brent, Orrick, Osborn and Zimmermann determined all its possible values after division by $2^{12}$. The maximum is 3645. Every value at least $47\cdot53=2491$ is divisible by 2 or 3. The values in that range are
$$
2496,2511,2520,2538,2560,2583,2592,2619,2646,2673,2835,2916,3159,3645 .
$$
[Brent et al., Theorem 5, p. 20](https://arxiv.org/pdf/1112.4160#page=20)

Write $C_d$ for a cyclic group of order $d$. The next two sections exclude a counterexample whenever $G$ has a quotient of prime order from 5 through 43, or any quotient of order 9, 12 or 16. Suppose $G$ has none of them. Write $G=H\times P$, where $H$ consists of its 2- and 3-primary factors. Shortening cyclic factors gives a quotient of each smaller prime-power order. Thus the 2-part of $H$ has order at most eight and the 3-part at most three. Together a factor of order four and one of order three would give a quotient of order twelve. The possibilities for $H$ are therefore
$$
1,\ C_2,\ C_3,\ C_4,\ C_2^2,\ C_6,\ C_8,\ C_2\times C_4,\ C_2^3 .
$$

Every prime divisor of $|P|$ is at least 47. If $H$ is nontrivial, $2\cdot47^2>3645$ forces $P$ to be trivial or cyclic of prime order. If $H$ is trivial and $P$ has two different prime divisors, $|G|\ge2491$. Its only positive multiple through 3645 is $|G|$ itself. That multiple is coprime to 6, contrary to the determinant spectrum. With $H$ trivial, the odd-primary theorem now suffices. With $P$ trivial, $G$ contains at most seven nonzero elements. For $H=C_2$ apply the index-two theorem. The seven remaining possibilities are $G=C_\ell\times H$ with $\ell$ prime and $47\le\ell\le3645/|H|$. The last section treats these groups. [Odd-primary theorem](primary-coefficients.md) · [Index-two theorem](index-two-orders.md)

## Paths and assignments in 25 quotients

This check excludes eighteen quotients for every possible kernel. It also cuts the seven cases $C_\ell\times H$ down to 110 distributions of quotient images. For a quotient $G\to Q$, the *profile* records the number of elements of $A$ above each label in $Q$. Its entries sum to twelve and its support generates $Q$.

First seek a strong ordering of the nonzero labels, with repetitions retained. The kernel elements form a proper subset of $A$, so they have a strong ordering too. The kernel insertion lemma combines these two orders. A second test fixes a word of all twelve labels and assigns actual elements to slots within each fiber. Test each proper interval of lengths two through eleven that sums to zero in $Q$. When all slots contributing to that sum have been decided, the last choice enters with coefficient $1$ or $-1$. Knowing the total of a fiber allows the positions outside an interval to determine its inside sum. Thus each newly determined interval forbids at most one choice. The verifier replays the assignment order and checks that more choices remain than are forbidden at each step. A word that passes either test certifies every lift of that profile. Search time limits pass a profile on to the next test. [Kernel insertion](independent-blocks.md) · [Fiber assignment proof](fiber-choices.md) · [Quotient verifier](../scripts/ten_quotient_profiles.cpp)

| Quotients | Profiles up to automorphisms | Labelled profiles | Still open at this step |
|---|---:|---:|---:|
| $C_p$ for $5\le p\le31$, $p$ prime | 600,064,161 | 17,313,610,565 | 0 |
| Both groups of order nine | 24,038 | 251,488 | 0 |
| Both groups of order twelve | 462,039 | 2,678,726 | 0 |
| All five groups of order sixteen | 3,650,449 | 85,496,488 | 0 |
| $C_3,C_4,C_2^2,C_6,C_8,C_2\times C_4,C_2^3$ | 24,165 | 153,394 | 110 |
| **Total** | **604,224,852** | **17,402,190,661** | **110** |

Here “up to automorphisms” uses the subgroup of automorphisms chosen by the enumerator. For a subgroup $J\le Q$ the number of twelve-element multisets supported in $J$ is $\binom{|J|+11}{12}$. Subtracting the counts for the proper subgroups of $J$, from smallest to largest, gives the number generating $J$. The resulting value at $Q$ checks the sum of orbit sizes independently. The individual residual counts in table order for the last seven groups are $36,31,31,1,2,6,3$. [Coverage argument](ten-element-sets.md) · [Independent count and coefficient check](../scripts/check_ten_sets.py)

## Prime quotients of orders 37, 41 and 43

We exclude these three quotients for an arbitrary kernel. Let $p$ be one of 37, 41 and 43. Denote the different nonzero labels in $C_p$ by $x_1,\ldots,x_r$ and their multiplicities by $d_1,\ldots,d_r$. If all $d_i=1$, the nonzero labels have a strong order by the eleven-element theorem or the odd-primary twelve-element theorem. Apply kernel insertion. For other profiles we seek either a quotient path as above or an integer height, as follows. [Eleven-element proof](eleven-element-sets.md) · [Odd-primary proof](primary-coefficients.md)

A proper zero-sum subset of $A$ gives counts $0\le u_i\le d_i$, with $\sum u_i<12$, satisfying $\sum u_i x_i=0$ in $C_p$. Suppose there is a nonzero integer vector $h=(h_i)$ such that $\sum u_i h_i=0$ as an integer for all these quotient count vectors. Assign height $h_i$ to each element over $x_i$ and height zero to each element over zero. This nonzero vector of twelve heights annihilates every proper zero-sum row of $A$, contradicting the full-rank conclusion in the first section. The program finds an independent row set by elimination modulo a prime. It forms signed integer minors to get a candidate height, then checks every required dot product in the integers. [Full-rank argument](minimal-obstructions.md)

Sometimes one inequality proves this for the whole multiplicity pattern. Any nonsingular $r$ by $r$ matrix of the relevant counts would have determinant divisible by $p$, since its reduction modulo $p$ kills the nonzero label vector. Its absolute determinant is at most $D_r\prod_i d_i$, where $D_r$ is the maximum absolute determinant of a zero-one matrix of order $r$. Indeed the maximum over all entries in the respective intervals $[0,d_i]$ is attained at endpoints by multilinearity. Bordering a binary matrix and applying Hadamard gives $D_r\le (r+1)^{(r+1)/2}/2^r$. If this bound, rounded down before multiplying by $\prod_i d_i$, gives a value below $p$, a nonzero integer height exists for every choice of labels.

One quotient path can also check several profiles. Delete a singleton and find a strong path with vertices $v_0,\ldots,v_n$. Inserting a new label $y$ at the gap after $v_t$ keeps the left vertices and translates the right vertices by $y$, with $v_t$ on both lists. It works exactly when $y\ne v_i-v_j$ for $i\le t\le j$, apart from $(i,j)=(0,n)$. For a closed base path use only interior gaps, so each of the two lists contains distinct vertices. The program checks the forbidden differences by both endpoints before counting all successful insertions. [Prime-quotient verifier](../scripts/twelve_large_quotients.cpp)

The enumeration scales all nonzero labels by one common nonzero scalar, sets a label of largest multiplicity to 1 and sorts labels of equal multiplicity. It keeps the least normalized representative. To check the count, let $f_j$ be the number of labels of multiplicity $j$. A scalar of order $a$ fixes a profile only if $a$ divides every $f_j$. In that case one assigns disjoint groups of $f_j/a$ cycles from the $(p-1)/a$ cycles on nonzero labels. Burnside's lemma gives the orbit count by averaging these fixed-profile counts. The code checks this equality in each multiplicity pattern, the weight at each number of zeros and the total $\binom{p+11}{12}-1$. The subtracted profile has twelve zeros. [Commands and verification outputs](verification-twelve.md)

| $p$ | Scalar orbits | Labelled profiles | Open |
|---:|---:|---:|---:|
| 37 | 1,935,240,923 | 69,668,534,467 | 0 |
| 41 | 5,159,490,947 | 206,379,406,869 | 0 |
| 43 | 8,166,837,881 | 343,006,888,769 | 0 |

## The remaining seven groups and a worked assignment

We finish the proof in $C_\ell\times H$. For each of the 110 remaining profiles choose a quotient word. After fixing some slots to actual elements of their fibers, each group of $b$ unassigned slots in one fiber uses the same grid of $b$ distinct first coordinates in $\mathbb F_\ell$. Use one variable per slot. Multiply the Vandermonde factors within each free fiber by the sums on all proper intervals of length at least two whose quotient sum is zero. A nonzero evaluation gives distinct coordinates within each fiber and a nonzero sum on every required interval.

The certificate specifies a monomial multiplier so that the total degree is $\sum b(b-1)$ over the fibers. The coefficient of the monomial having exponent $b-1$ in every free slot is independent of the lower-degree terms introduced by the fixed slots. It can be computed on consecutive integer grids. On any actual fiber grids, the product of the one-variable interpolation functionals extracts that coefficient. A nonzero coefficient modulo $\ell$ forces a nonzero evaluation. Two profiles supported on a single label use the uncolored twelve-element polynomial, with coefficient $18030683474081274074352$. The verifier recomputes all 117 recorded integers and tests all 16,328 allowed pairs of a profile and a prime. [Interpolation argument](ten-element-sets.md) · [Uncolored polynomial](primary-coefficients.md) · [Coefficient table](../certificates/twelve-fiber-coefficients.txt)

For example, represent $C_2\times C_4$ by the labels $h=0,\ldots,7$ standing for $(h\bmod2,\lfloor h/2\rfloor)$. For the word
$$
(2,3,4,6,7,2,5,7,3,6,4,1)
$$
the vertices are $(0,2,5,1,7,4,6,3,0,3,1,5,4)$. The repeated vertices require the intervals $[1,8],[3,11],[4,10],[6,12],[8,9]$, counting positions from one. The five double fibers have labels $2,3,4,6,7$, in that order. For each interval and each fiber record its indicator at the first occurrence minus its indicator at the second. The five rows are
$$
\begin{pmatrix}
0&1&1&1&0\\-1&-1&0&0&0\\-1&-1&0&0&0\\-1&-1&-1&-1&-1\\0&-1&0&0&-1
\end{pmatrix}.
$$
In a double fiber with variables $X,Y$, the Vandermonde is $Y-X$. To get $XY$, a linear factor contributes $+1$ when it supplies $X$ and $-1$ when it supplies $Y$. Every contributing term selects exactly one fiber for each interval and uses each fiber once. The coefficient is therefore the permanent of this matrix, the sum over permutations of products with one entry from each row and column. There are four nonzero products, all $+1$. The coefficient 4 works at every odd prime.

The 28 quotients and the coefficient table exhaust the groups in the first section. For a zero-sum set of thirteen distinct nonzero elements, delete an element $a$ and strongly order the other twelve. Their total $-a$ is nonzero, so all vertices including zero are distinct. Appending $a$ returns to zero for the first time at the last step.

**AI use.** I set the task. GPT-6.2 Astra developed the reduction, found the integer coefficients and ran the computations. Its agents checked the projection arguments and developed the prime-quotient verifier.
