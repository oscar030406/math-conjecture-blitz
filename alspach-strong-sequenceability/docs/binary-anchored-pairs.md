# Binary lifting with 33 available vertices

[简体中文](binary-anchored-pairs.zh-CN.md)

**Theorem.** Every subset of at most 64 distinct nonzero vectors of a finite binary vector space has a strong sequencing. This extends the [previous bound of 53](binary-lift.md). The proof establishes that any 33 points of $\mathbb F_2^6$ can serve as anchors for any fifteen distinct nonzero differences. An edge of difference $v$ is a pair $\{x,x+v\}$. It is anchored if at least one endpoint belongs to the 33 points.

The last two sections reduce the fifteen-difference matching statement to three finite checks on fifteen differences. Its induction also uses the two checks for thirteen and fourteen differences and the ten-difference case of Lemma 5. The table below records all five checks.

## Matching thirteen and fourteen prescribed differences

Keep exactly 33 anchors $W$ and translate one to zero. They span all six dimensions since a hyperplane contains only 32 points. Write $p_v$ for the number of unordered pairs in $W$ of difference $v$. There are $33-p_v$ edges of difference $v$ meeting $W$. We induct on the number $t$ of prescribed distinct differences $T$, starting with the ten-difference case of [Lemma 5](binary-lift.md). If $33-p_v>2(t-1)$ for some $v\in T$, match the other differences first. Their $2(t-1)$ endpoints block at most that many of the eligible $v$-edges, so $v$ can be added. Otherwise every requested difference satisfies $p_v\ge35-2t$.

Compress the space by a direction $z\notin T\cup\{0\}$. Each difference projects to a nonzero value and each projected value occurs at most twice. The 32-point quotient has $33-p_z$ distinct anchor images, hence $p_z-1$ points outside them, called holes. If quotient edges have disjoint endpoints and each touches an anchor image, choose a preimage in $W$ of that endpoint and add its prescribed original difference. The resulting original edges are disjoint because their quotient edges are disjoint.

For $11\le t\le13$, sum $p_z$ over unrequested nonzero directions. Every unordered pair of $W$ contributes once. The three upper bounds, divided by the corresponding numbers of unrequested directions, are
$$
(528-11\cdot13)/52,\quad (528-12\cdot11)/51,\quad (528-13\cdot9)/50.
$$
All three are less than 9. Thus at most seven holes suffice. If needed, enlarge the holes to seven and pad the requests with unused nonzero differences to reach thirteen. The thirteen-difference check below supplies an anchored matching, and discarding the extra edges gives the one required.

For $t=14$ the analogous average is $(528-14\cdot7)/49<9$. We also need at most ten projected requests, with multiplicity, in each three-dimensional linear subspace. If a four-dimensional subspace $L$ contains eleven or more elements of $T$, it is unique because two such spaces would share eight nonzero vectors, while their intersection has at most seven. Choose $z$ outside $L$. Indeed the four cosets of $L$ contain numbers $w_i$ of anchors with total 33, so
$$
 \sum_{z\notin L}p_z=\sum_{i<j}w_iw_j\le408,
$$
with equality at $8,8,8,9$. At most $j=3$ prescribed differences are outside $L$, and $408-7j<9(48-j)$. Therefore an unrequested outside direction has $p_z\le8$. The inverse image of every quotient three-space contains $z$ and hence differs from $L$. If no such $L$ exists, every eligible direction already satisfies the concentration restriction. The fourteen-difference check now completes the induction.

The restriction rules out a genuine obstruction to compression. If each nonzero difference of a three-space $H$ occurs twice and the seven holes are $H$ minus one point, $H$ can supply at most one anchored edge. Its other three cosets supply at most four each. Fourteen such edges cannot be placed.

## From the matching to a strong sequencing

Take a counterexample minimal first in size $n$ and then in the order of its span. The six-dimensional result and the bound on that order, $N<3n-2$, leave only $N=128$ for $54\le n\le64$. If $\sum A=0$, delete one element, order the remainder by minimality, and restore the deleted element at the end. Assume $s=\sum A\ne0$. [Binary lifting, Proposition 3 and Theorem 4](binary-lift.md)

For $d\ne0$, let $t_d$ count unordered pairs of elements of $A$ with difference $d$, and put $\delta=\mathbf1_{d\in A}$. The quotient by $d$ has $t_d$ double nonzero fibers, $n-2t_d-\delta$ single nonzero fibers, and a kernel singleton when $\delta=1$. For any of the 126 directions $d\notin\{0,s\}$, the singleton labels have nonzero total. Their strong sequencing in the quotient gives an open path with exactly $n-2t_d-\delta+1$ distinct vertices, including both ends. If this is at least 33 and $t_d\le14$, apply the anchored matching to the labels of the double fibers. Extra differences may be added then discarded. An anchor remains unused for the kernel singleton since $33>2t_d$. The insertion lemma now produces a strong sequencing of $A$. [Binary lifting, Lemmas 1 and 2](binary-lift.md)

For odd $n=55,57,59,61$, put $j=(n-33)/2$. We have $\binom n2<126(j+1)$, so some open direction has $t_d\le j$, providing at least 33 anchors. For even $n=54,56,58,60$, put $j=(n-32)/2$. Either an open direction has $t_d\le j-1$, or one outside $A$ has $t_d=j$. Otherwise counting all unordered pairs gives
$$
 \binom n2\ge nj+(127-n)(j+1)-(j+1).
$$
The subtracted term allows for the excluded $s$. In increasing order of $n$, the four right sides are 1458, 1582, 1706 and 1830, each exceeding $\binom n2$. Both kinds of direction supply at least 33 anchors. Finally, at $n=62$ an open direction with $t_d\le14$ suffices. If none exists, then $t_s\le1891-126\cdot15=1$. The closed-quotient lifting inequality $n\ge6t_s$ applies.

## The extra test for fifteen differences

For $t=15$, the induction leaves $p_v\ge5$ on $T$. Every compression of the 33 original anchors to 32 points has at least one quotient point whose two preimages are both anchors. Translate it to 0. We permit two quotient edges to use 0 if every other vertex has degree at most one. Both edges at 0 then lift by anchoring them at its two different preimages. This matters because fifteen disjoint edges on 32 points cannot have difference sum zero because their two omitted vertices would have equal values.

If $T$ has rank at most five, compress outside a hyperplane containing $T$. Between its two cosets there are at most $16\cdot17=272$ anchor pairs in 32 directions, so some outside direction has $p_z\le8$. All fifteen requests remain distinct, and at most seven holes remain.

If $T$ has rank six, a four-space containing at least eleven prescribed differences is still unique. Two such spaces would intersect in exactly the seven nonzero points of a three-space. Each would contain exactly eleven requests and together they would contain all fifteen in dimension at most five. Take $z$ outside the unique space, if it exists. There are at most four outside requests, so $408-5j<9(48-j)$ again supplies $p_z\le8$. No quotient three-space then contains more than ten requests, and the projected rank is five.

If there is no such four-space, take $z$ minimizing $p_z$ among all unrequested nonzero directions. Its average is at most $(528-15\cdot5)/48<10$. When $p_z\le8$, the preceding seven-hole test applies. When $p_z=9$, every unrequested direction has $p\ge9$. For any original four-space with $h$ requests, its 48 outside directions contribute at least $9(48-15+h)+5(15-h)=372+4h$ unordered anchor pairs. Since their total is at most 408, $h\le9$. If one quotient affine three-space contains $r$ holes, its original coset has at most $2(8-r)$ anchors. Equalizing the other three coset sizes gives the following bounds on the number of outside pairs.

| $r$ at least | Maximizing coset sizes | Upper bound | Impossible if the direction space contains |
|---:|---|---:|---|
| 8 | $0,11,11,11$ | 363 | any number of requests |
| 7 | $2,10,10,11$ | 382 | at least 3 requests |
| 6 | $4,9,10,10$ | 396 | at least 7 requests |
| 5 | $6,9,9,9$ | 405 | at least 9 requests |

Consequently the extra tests need the following three cases. The first has distinct differences with seven holes. The second has rank five with at most ten requests per three-space and seven holes. The third has rank five with at most nine requests per three-space and eight holes satisfying the table. In a seven-hole test fewer actual holes may be enlarged without using 0. All three checks pass. They give fifteen anchored edges for any 33 points in six dimensions. Size 63 then follows from $\binom{63}2<126\cdot16$. At size 64, if every open direction has $t_d\ge16$, then $t_s\le2016-126\cdot16=0$, and the closed quotient suffices.

## Reproducing the finite proof

The Python driver reads the verified five-dimensional orbits of supports of sizes up to fifteen. On each support of size $k$, every allowed $t$-term multiset doubles exactly $t-k$ support points. The driver considers each such subset, skipping images of already considered ones under invertible linear maps preserving the support. It constructs these maps by sending an ordered basis of the support span to independent images and checking that the resulting linear map permutes the support. Each such map extends to the ambient space. The cap of 128 maps merely limits redundant work. The driver tests concentration against all 155 three-dimensional linear subspaces. [Orbit data](../certificates/binary_five.json) · [Orbit verifier](../scripts/binary_five_verify.py)

For a fixed request list, the C++ program verifies every possible hole set by induction on the number of remaining holes. Given a partial hole set $U$, it constructs a matching with no edge wholly inside $U$, or reuses a stored one. For a larger hole set to invalidate this witness, it must contain both endpoints of one of the witness edges. The program branches by adjoining those endpoints and drops a branch that exceeds the hole allowance. Each remaining branch strictly increases $U$. Edges at the double anchor are always safe, since 0 cannot be a hole. With one available hole left, each surviving witness can be broken only by adding a partner of a current hole. Intersecting these partner sets is the same branch test. In the ordinary case, translation lets the program put one hole at 0. In the doubled case it fixes the double anchor at 0 and starts from the empty hole set.

For every new matching it checks the actual degrees of its endpoints, every prescribed multiplicity and the anchor of every edge. In the eight-hole case a failed construction can be discarded when a table bound already rules out the partial hole set. Otherwise the program reports the partial hole set and exits unsuccessfully. See the [verification commands](../README.md).

| Requests | Holes | Profiles | Hole sets examined | Matchings constructed |
|---|---:|---:|---:|---:|
| 13 | 7 | 3,842 | 10,466,001 | 4,372 |
| 14 | 7 | 7,912 | 29,017,771 | 10,515 |
| 15 distinct | 7 | 145 | 1,208,079 | 6,055 |
| 15 of rank five | 7 | 15,865 | 127,811,368 | 809,976 |
| 15 of rank five | 8 | 15,236 | 686,366,650 | 1,322,111 |

**AI use.** I set the task. A GPT-6.2 Astra agent derived the projections and wrote the matching verifier. GPT-6.2 Astra reran the finite checks.
