# Verification for abelian groups of orders 40 through 43

[简体中文](orders40-43.zh-CN.md)

Every subset of the nonzero elements of each finite abelian group of order at most 43 has a strong ordering. The earlier checks cover orders through 39. The four new orders give six group types. The table counts the empty set in each group. [Earlier verification](large-set-notes.md#6-computation-in-orders-33-through-39)

| Group | All subsets | Representatives checked | Subsets covered by these orbits | Subsets covered by deleting one step |
|---|---:|---:|---:|---:|
| C40 | 549,755,813,888 | 17,628,630,763 | 281,749,854,376 | 268,005,959,512 |
| C2xC20 | 549,755,813,888 | 8,849,097,889 | 281,749,854,368 | 268,005,959,520 |
| C2xC2xC10 | 549,755,813,888 | 428,170,957 | 281,749,854,368 | 268,005,959,520 |
| C41 | 1,099,511,627,776 | 14,079,138,604 | 563,164,492,256 | 536,347,135,520 |
| C42 | 2,199,023,255,552 | 93,814,125,536 | 1,125,690,467,960 | 1,073,332,787,592 |
| C43 | 4,398,046,511,104 | 53,575,368,141 | 2,250,163,331,242 | 2,147,883,179,862 |

## Why the counts establish the result

For a subset of nonzero elements let $s$ be its sum. When $s=0$, its strong ordering is a simple cycle of prefix sums. When $s\ne0$ and $-s$ is absent, adjoin $-s$. Cut a strong cycle of this larger set just after the new step and delete that step. This gives the original set an open path. It therefore suffices to check all zero-sum sets and all sets of nonzero sum that contain its negative. Automorphisms preserve these two classes and transport each witnessing order. [Proof of deletion](large-set-notes.md#6-computation-in-orders-33-through-39)

To construct all automorphisms of $C_{d_1}\times\cdots\times C_{d_r}$, choose the image $x_i$ of each coordinate generator in turn. Its order must divide $d_i$. Require that the first $i$ images give $d_1\cdots d_i$ distinct elements. A failed partial map cannot extend to an injection. Each successful complete tuple gives a bijective homomorphism, and every automorphism has exactly one such tuple.

For example, in $C_2\times C_2\times C_{10}$ the element $(1,0,0)$ may be the first generator image. After this choice, $(0,1,0)$ works as the second image and $(1,0,0)$ fails the distinctness test. Taking $(0,0,1)$ last gives the identity. The search handles every generator choice that passes the same test.

The program first chooses a representative $s$ for each orbit of group elements. At each $s$, it divides the elements into two halves, matches subset sums, and retains the least binary mask in each orbit under the stabilizer of $s$. An element-by-element check verifies both the membership and the partial sums of every ordering found. Independent counts by size and sum check the orbit weights. A separate Python implementation counts the orbits by Burnside's lemma. A fixed subset is a union of cycles of a stabilizing automorphism. Including or omitting each such cycle gives its count at any target sum. The Python implementation also checked all sixteen abelian groups of orders 2 through 12 against permutations of every subset. [Search and independent count](../README.md#how-to-check-the-results) · [Output at each total](../certificates/group-orbits-40-43.txt)

Jared Wilder's public record of 11 September 2026 includes sizes 21 through 40 in $C_{41}$ and sizes 30 through 42 in $C_{43}$. The present calculation includes all sizes in these two groups. [Wilder's original table](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md)

**AI use.** I set the task. GPT-6.2 Astra and its agents extended the automorphism enumeration, checked the rank-three case against coordinate arithmetic, and ran both implementations. These results await independent reproduction by Claude.
