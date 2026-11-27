# Strong orderings of eleven elements

[中文版](eleven-element-sets.zh-CN.md)

**Theorem.** In any finite abelian group, every set of eleven distinct nonzero elements has a strong ordering. Every set of twelve distinct nonzero elements with sum zero also has a strong ordering. An ordering is strong if each nonempty proper consecutive block has nonzero sum. Its whole sum may be zero.

Costa, Della Fiore, Fontana and Vena report a bound of 20 for general sets. We give an independent proof using the ten-element theorem and 25 quotients. The ten-element proof starts from Alspach and Liversidge's nine-element theorem. [Ten-element proof](ten-element-sets.md) · [Costa et al., results 1.4–1.6](https://arxiv.org/html/2603.20961v1#S1)

## The order and the prime factors of a possible counterexample

We first identify the quotients needed in the computation. Suppose that $A$ is a counterexample of size eleven. Work in $G=\langle A\rangle$. All proper subsets have strong orderings by the ten-element theorem and its base case. The minimal-obstruction theorem therefore gives eleven independent zero-one rows, each recording a proper zero-sum subset of $A$. The subgroup $G$ is a quotient of the integer lattice modulo those rows. Its order divides the absolute determinant of their matrix. Bordering that matrix by ones as in the ten-element proof and applying Hadamard's inequality gives
$$
 |G|\le 12^6/2^{11}=1458 .
$$
The divisibility comes from an integral quotient map. [Minimal-obstruction theorem and determinant bound](minimal-obstructions.md)

Write $C_d$ for a cyclic group of order $d$. The first group of checks works for every kernel of a map onto any of the following eighteen groups.

- $C_p$ for $p=5,7,11,13,17,19,23,29,31$.
- Both groups of order nine, $C_9,C_3^2$, and both of order twelve, $C_{12},C_2\times C_6$.
- The five of order sixteen, $C_{16}$, $C_2\times C_8$, $C_4^2$, $C_2^2\times C_4$ and $C_2^4$.

Suppose $G$ has none of these quotients. Write $G=P\times H$, where $H$ is the product of the Sylow 2- and 3-subgroups. Shortening cyclic factors of an abelian $p$-group gives a quotient of every smaller prime-power order. Hence the Sylow 2-subgroup has order at most eight and the Sylow 3-subgroup at most three. A factor of order four and a factor of order three together would give a quotient of order twelve. Thus $H$ is trivial, $C_2$, or one of the seven groups in the last row of the table below.

The prime factors of $|P|$ are at least 37. Two different ones would give $|G|\ge37\cdot41>1458$. If $H$ is nontrivial, $|P|$ cannot contain the square of such a prime because $2\cdot37^2>1458$. With $P$ trivial there are at most seven nonzero elements. With $H$ trivial use the odd-primary eleven-element theorem. With $H=C_2$ use the theorem for an odd-primary group times $C_2$. Every remaining case thus has $P=C_p$ and $37\le p\le1458/|H|$. [Primary theorem](primary-coefficients.md) · [Index-two theorem](index-two-orders.md)

## Checking an ordering from a quotient

For $G\to Q$, count the elements of $A$ in each fiber. The counts sum to eleven, and the nonempty fibers generate $Q$ through their images. The following tests from the ten-element proof cover all eighteen quotients above and most cases in the last seven.

1. Order the nonzero quotient labels so that their partial sums are distinct, allowing the final vertex to equal the starting vertex. Insert the elements in the zero fiber by the kernel insertion lemma. [Kernel insertion, Lemma 2](independent-blocks.md)
2. Order all labels, then choose the original elements for the slots one at a time. Each interval with zero quotient sum forbids at most one element when its last slot is chosen. There are enough choices whenever the number of newly completed intervals is smaller than the number of unused elements of the chosen fiber.
3. For a stronger test use the known sum of a whole fiber. Its contribution to an interval is determined once all positions inside or all positions outside have been filled. At the deciding step the interval sum is a known constant plus or minus the next element. One forbidden value per newly determined interval again suffices. Test intervals have lengths two through ten. Singletons are nonzero by hypothesis. [Proof and formalized finite choice step](fiber-choices.md)

For example, one profile in $C_{11}$ contains every nonzero label once and a second copy of 1. Use the quotient word
$$
 (1,1,2,4,8,5,10,9,7,3,6).
$$
Starting at zero it visits $0,1,2,4,8,5,10,9,7,3,6,1$. Only the suffix of length ten needs a test. Of the two original elements above 1, choose a first element $b$ different from $\sum A$. The suffix then sums to $\sum A-b\ne0$. This assignment works for every kernel. The example also shows why the test must include proper blocks of length ten.

Quotient automorphisms preserve all three tests. The program checks a word for each orbit or passes it to the next step. For $J\le Q$ there are $\binom{|J|+10}{11}$ multisets of size eleven supported in $J$. Subtract the counts generating each proper subgroup, starting with the smallest. The result at $Q$ checks the orbit weights. The enumerator also compares the weights at each zero-label multiplicity. [Coverage proof](ten-element-sets.md) · [C++ verifier](../scripts/ten_quotient_profiles.cpp)

| Quotients $Q$ | Representatives | Labelled distributions | Require coefficients |
|---|---:|---:|---:|
| Nine prime orders listed above | 176,860,409 | 5,078,408,443 | 0 |
| Both groups of order nine | 14,465 | 150,777 | 0 |
| Both groups of order twelve | 241,736 | 1,392,866 | 0 |
| All five groups of order sixteen | 1,631,052 | 37,738,464 | 0 |
| $C_3,C_4,C_2^2,C_6,C_8,C_2\times C_4,C_2^3$ | 15,626 | 96,690 | 70 |
| **Total** | **178,763,288** | **5,117,787,240** | **70** |

## The remaining prime cyclic factors

This step proves the theorem for the final 70 profiles in $C_p\times H$. In the order of the seven groups on the last line before the total, the profile counts are $28,17,17,4,1,2,1$. Their admissible prime ranges start at 37 and finish at $1458/|H|$. Over all profiles there are 4,634 pairs of a profile and a prime to check.

Fix a quotient word. In each fiber one may first assign some slots to distinct actual elements. If $b$ elements remain in that fiber, its remaining $b$ slots have the same grid of $b$ distinct first coordinates in $\mathbb F_p$. Form the Vandermonde product in those slots within each fiber. Multiply by a factor for every proper interval of length at least two and zero label sum. The factor is the sum of its first coordinates. It includes the actual coordinates at the assigned slots. A nonzero evaluation gives the required ordering.

For each recorded monomial multiplier, the product has degree at most $\sum b(b-1)$, summed over the fibers. Its coefficient at exponent $b-1$ in every free slot depends only on the highest-degree terms. The assigned constants can therefore be set to zero when computing it. On each coordinate grid the univariate interpolation functional kills lower powers and takes the value one at exponent $b-1$. The product functional extracts the recorded coefficient. If it is nonzero modulo $p$, there is a nonzero evaluation on the actual grids. The certificate verifier computes the same coefficient over the integers using consecutive integer grids and exact division. [Interpolation proof](ten-element-sets.md) · [Coefficient table](../certificates/eleven-fiber-coefficients.txt)

The table gives 70 such coefficients. Two further rows handle sets above a single label, in $C_3$ and $C_4$. In either case impose all proper interval factors on the distinct first coordinates. The required coefficient of the uncolored polynomial is $-18128730243333160$. For each of the 4,634 pairs at least one of the applicable coefficients is a unit modulo its prime. This concludes the eleven-element case. [Uncolored coefficient formula](primary-coefficients.md) · [Python verifier](../scripts/check_ten_sets.py)

For a twelve-element zero-sum set, delete any element $a$. The strong ordering just proved for the other eleven has total $-a\ne0$. Its twelve vertices, including the starting vertex zero, are distinct. Appending $a$ returns to zero at the last step, so only the two endpoints coincide. [Commands and outputs](verification-eleven.md)

**AI use.** I set the task. GPT-6.2 Astra developed the quotient reduction and ran the calculations. Its agents extended the orbit enumerator and checked the coefficient method.
