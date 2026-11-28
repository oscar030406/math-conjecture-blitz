[简体中文](pair-sums-and-rank.zh-CN.md)

# Strong orderings from an elementary quotient

Let $A$ be a finite set of distinct nonzero elements of an abelian group $G$. A strong ordering of $A$ has distinct prefix vertices including the initial zero, with one final return to zero allowed. Let $\pi:G\to V$ be a homomorphism to a vector space in prime characteristic $p$. Write $n=|A|$, $r=\dim_{\mathbb F_p}\langle\pi(A)\rangle$, and $s=\sum A$. All ranks below are over the prime field.

**Theorem.** There is a strong ordering if $n\le 2r$, or if $n=2r+1$ and $\pi(s)=0$. When $\pi(s)\ne0$ and $n\le 2r$, the ordering can avoid the whole kernel of $\pi$ at every nonempty prefix. Repeated projected colors and colors projecting to zero are allowed.

For example, the theorem applies to any six distinct colors that generate $\mathbb F_3^3$. The last section follows one such set through the choice of pairs and their order.

In particular, put $\Gamma=\langle A\rangle$ for finite $G$, and take $\pi$ to be reduction modulo $p\Gamma$. The finite abelian group structure theorem gives
$$
d(\Gamma)=\max_{p\mid|\Gamma|}\dim_{\mathbb F_p}(\Gamma/p\Gamma),
$$
where $d(\Gamma)$ is the minimum number of generators. Every set with $n\le 2d(\Gamma)$ therefore has a strong ordering. The theorem also covers $n=2r+1$ when $r=\dim(\Gamma/p\Gamma)$ and $s\in p\Gamma$ for some prime $p$. The empty set needs no construction.

## An order for independent pair sums

We first prove the ordering assertion when $A$ is partitioned into $m$ pairs $\{x_i,y_i\}$ with independent projected sums $\pi(d_i)$, where $d_i=x_i+y_i$ in $G$. We also allow one pair to consist of zero and an actual color. That pair supplies only its actual color in the final ordering.

For each ordinary pair $i$, seek a nonempty subset $T_i$ of the other labels for which one color is $-\sum_{\ell\in T_i}d_\ell$. At most one such representation exists. Independence determines a subset from its projected sum. Any color with this representation has projected $i$-coordinate zero in the pair-sum basis, whereas its partner has $i$-coordinate one. This also explains why the test uses equality in $G$. If either projected color lies outside the pair-sum span, no representation exists.

Choose a uniform permutation of the $m$ labels. A represented row is bad if the labels of $T_i$ immediately follow $i$, in any order. For $h=|T_i|$, contracting these $h+1$ labels gives probability $h!(m-h)!/m!=1/\binom mh$. Thus the expected number of bad rows is at most one. Unless equality holds, some permutation has no bad row. Equality requires a representation for every row and $h=1$ or $m-1$ for each. At most one row can have $h=m-1$, since its other color equals $\sum_i d_i$ in $G$.

When $m\ge3$, equality therefore gives at least two singleton rules $i\to j$. Two distinct rules have distinct successors because the colors $-d_j$ are distinct across pairs. They cannot form a directed two-cycle because both partner colors would equal $d_i+d_j$. The two rules form either a directed path or two disjoint directed edges. Some permutation realizes both. An integer-valued count of mean one that takes a value of at least two must also take the value zero. For $m=2$, every possible rule uses all other labels, so at most one exists and the mean is less than one. For $m=1$ there are no rules.

Take an order with no bad rows and renumber by position. Set $P_0=0$, $P_j=d_1+\cdots+d_j$. These block endpoints have pairwise distinct projections. For each ordinary pair, draw the edge
$$
E_i=\{P_{i-1}+x_i,\ P_{i-1}+y_i\}
$$
on the actual group as vertex set. Its endpoints are the two possible intermediate prefix vertices. If $E_i$ met $P_j$ for $j\ge i$, one color would equal $\sum_{\ell=i}^j d_\ell$, so the partner would equal $-\sum_{\ell=i+1}^j d_\ell$. For $j=i$ this partner would be zero. For $j>i$ the corresponding rule would occur. Thus $E_i$ misses every $P_j$ with $j\ge i$. A singleton block has no edge.

## Selecting the intermediate vertices

We show that each tree component contains at most one forbidden vertex, and each component with a cycle contains none. Forbid every $P_j$ and all of $\ker\pi$. The projected sums of the endpoints of the candidate edges are
$$
M_i=\pi(P_{i-1}+P_i)=2\pi(P_{i-1})+\pi(d_i).
$$
The $M_i$, including the vector belonging to a possible singleton, form a triangular basis of the pair-sum span. In each connected component the edge vectors are independent and lie in the span of its projected vertices. Hence the component has at most as many edges as vertices and has at most one cycle. Parallel edges count as a cycle of length two.

On a simple path $v_0,\ldots,v_\ell$ with edge labels $i_1,\ldots,i_\ell$, alternating the edge vectors gives
$$
\pi(v_\ell)-(-1)^\ell\pi(v_0)
 =\sum_{a=1}^{\ell}(-1)^{\ell-a}M_{i_a}.
$$
Two distinct kernel vertices cannot be connected since all coefficients on this path are nonzero. Suppose a path ends at $P_k$ and starts at a kernel vertex or at $P_j$ with $j<k$. Its left side lies in $\langle M_1,\ldots,M_k\rangle$, forcing every path label to be at most $k$. Its last edge would meet the forbidden late endpoint $P_k$. This proves the required assertion for trees, including $P_0=0$ as a kernel vertex.

A cycle of even length would have alternating sum zero, which independence excludes. In characteristic two the same holds for every cycle. In odd characteristic, suppose a forbidden vertex lies in a component with an odd cycle. Take the simple path from the vertex to the cycle, traverse the cycle once, and return on the same path. The alternating sum of the edge vectors is twice the projected starting vertex. Its coefficients are $\pm1$ on the cycle and $\pm2$ on the approach path. They are all nonzero. A kernel starting vertex would give zero. For a starting vertex $P_j$, every edge of the walk must have label at most $j$, again contradicting the incidence at $P_j$.

Root each tree at its forbidden vertex if present, or at any vertex otherwise, and orient its edges away from the root. Orient each cycle consistently and its attached trees away from the cycle. The heads give one distinct permitted intermediate vertex per ordinary pair. The nonempty block endpoints also avoid $\ker\pi$. This constructs the required ordering with every nonempty prefix outside the kernel.

## Finding the pairs

Suppose first that $\pi(s)\ne0$. Use $m=\lceil n/2\rceil$ pairs, adding a virtual zero if $n$ is odd. Choose a pairing of maximum projected pair-sum rank. Write $D=\langle\pi(d_i)\rangle$.

In odd characteristic its maximum rank on any multiset of $2m$ projected vectors is $\min(r,m-\mathbf1_{\pi(s)=0})$. These are upper bounds. If $D$ has rank less than $r$, choose a pair $i$ with endpoint $u\ne0$ modulo $D$. Given another pair $j$, the two pairs have endpoints $\{u,-u\}$, $\{v,-v\}$ modulo $D$. At least one of $u+v,u-v$ is nonzero. If some linear relation on the old pair sums had unequal coefficients at $i,j$, the other sums together with $\pi(d_i+d_j)$ would span $D$. One sees this by substituting $d_j=(d_i+d_j)-d_i$ in the projected relation. The cross pairing with a nonzero sum modulo $D$ preserves $d_i+d_j$ and increases the rank. Hence every relation is constant on the labels. The constant vector supplies a relation exactly when $\pi(s)=0$. This proves the formula. For $m\le r$ and $\pi(s)\ne0$, we can now use independent sums.

In characteristic two the corresponding formula is $\min(f,m-\mathbf1_{\pi(s)=0})$, with $f$ the affine dimension of the projected colors, including any virtual zero. Indeed each pair lies in a single coset of $D$. If $D$ has dimension less than $f$, at least two cosets occur. Two pairs from different cosets have a cross sum outside $D$. The same exchange forces every relation to have equal coefficients at any labels from different cosets, hence at all labels. This proves the formula even when projections repeat.

If there is a virtual zero then $f=r$. Otherwise $f\ge r-1$. The only case $\pi(s)\ne0,\ m\le r$ still requiring a construction is $n=2m=2r$ with $f=m-1$. All projected colors then lie in the same nonzero coset $c+D$ of the $(m-1)$-dimensional difference span $D$. There is a unique nonempty relation on the projected pair sums. Denote its label set by $R$. Since $\pi(s)\ne0$, $R$ is proper.

If $R$ has two or more labels, put an outside label between two of them in the block order. No consecutive interval can then have support $R$, so the projected block endpoints are all distinct. Each projected middle vertex lies in $c+D$, disjoint from the block endpoints and the kernel.

If $R=\{i\}$, the two colors in that pair both project to some $c_0$. We may arrange that their actual sum is nonzero or return to the previous case. Indeed, if another pair has both projections different from $c_0$, cross the two pairs. The two new projected sums are nonzero and add to the old nonzero sum of the second pair. All old sums remain in the new span, so the rank stays $m-1$, and the new relation has at least two labels. Otherwise at least $m+1$ actual colors project to $c_0$. Here $m\ge2$ because $R$ is proper. Among three distinct such colors some two have nonzero actual sum. Put them in pair $i$ by permuting only slots with projection $c_0$. Now put $i$ after the first block. Only the endpoints immediately before and after $i$ have the same projection, and their actual difference is nonzero. All nonempty block endpoints have nonzero projection.

In both cases the candidate edges still admit distinct heads. Each binary graph cycle gives a relation on the projected pair sums: sum the differences of the projected vertices around the cycle. The graph cycle space therefore embeds, by its edge-label indicators, in a one-dimensional relation space. Every component has at most one cycle. Orient as before. This finishes the nonzero-projection case with kernel avoidance.

## Closing at a prescribed kernel element

Suppose $\pi(s)=0$ and $n\le2r+1$. For $r=0$ the assertion only concerns sets of at most one element. Otherwise remove any $a\in A$ with $\pi(a)\ne0$. Its projected value is minus the sum of the other projections, so the remaining rank is still $r$. The remaining set has at most $2r$ elements and its total has nonzero projection. The preceding construction gives an ordering whose nonempty prefixes all avoid $\ker\pi$. Append $a$. Its endpoint $s$ lies in the kernel and hence is new, except for the allowed return to the initial vertex when $s=0$. This proves the theorem.

## Examples and direct checks

Write triples as strings in $\mathbb F_3^3$ and use the coordinate basis $e_1,e_2,e_3$ as pair sums. For $i=1,2,3$ cyclically, pair $-e_{i+1}$ with $e_i+e_{i+1}$. The three singleton rules are $1\to2$, $2\to3$, $3\to1$. The block order $1,3,2$ avoids all three. One choice of the actual steps is
$$
020,\ 110,\ 101,\ 200,\ 011,\ 002.
$$
Its prefix vertices are $000,020,100,201,101,112,111$. The characteristic is three and the set size is six.

In $C_4^2$, project both coordinates modulo two and start with pairs $\{(1,0),(3,0)\}$ and $\{(1,2),(1,1)\}$. The first pair sums to zero in the actual group. Three colors project to $(1,0)$. Exchanging $(3,0)$ and $(1,2)$ gives a pair in that fiber with actual sum $(2,2)$. Put it last. The order $(3,0),(1,1),(1,0),(1,2)$ gives nonempty prefix vertices $(3,0),(0,1),(1,1),(2,3)$. The last two block endpoints project to $(0,1)$ and are distinct in $C_4^2$.

For the extra step at $n=2r+1$, take $G=C_3^2\times C_2$ with projection onto the first two coordinates. Let $u=(1,0,0)$, $v=(0,1,0)$, and $k=(0,0,1)$. The five colors $\{u,-u,v,-v,k\}$ sum to $k$. Start with $v,k,-u,-v$, whose prefixes have nonzero projections, and append $u$. The endpoint is the nonzero kernel element $k$.

Run <code>python -B scripts/check_pair_sums.py</code> from the conjecture directory. It verifies the three orders and reconstructs orders for the same pairs. The proof covers every size and characteristic under the stated rank assumptions.

**AI use.** I set the task. The coordinating GPT-6.2 Astra session derived the one-sided ordering rule and the binary affine boundary construction. Its independent-blocks agent independently checked the argument, developed the lift to actual group elements, and wrote the examples and checker.
