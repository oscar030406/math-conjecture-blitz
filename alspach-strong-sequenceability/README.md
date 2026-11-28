[中文版](README.zh-CN.md)

# Alspach's conjecture: strong sequencings in finite abelian groups

Author: Zexin Lin. Version 2, 28 November 2026. Version 1 is [aiXiv:2611.03107v1](https://aixiv.online/abs/2611.03107) of 27 November 2026.

Ollis records Alspach's conjecture as follows ([Electron. J. Combin. 32(1) (2025), #DS10v3, Conjecture 38, p. 31](https://doi.org/10.37236/30)): "Every finite abelian group is strongly sequenceable."
A finite abelian group G is strongly sequenceable if every subset A of $G\setminus\{0\}$ has a sequencing.
A sequencing is an ordering of A in which no block of consecutive terms sums to 0, except possibly the whole ordering.

The proofs are in [docs/strong-sequencings.pdf](docs/strong-sequencings.pdf).
The Chinese copy [docs/strong-sequencings-zh.pdf](docs/strong-sequencings-zh.pdf) has the same content.
The general conjecture stays open.

## Results

- **Theorem A.** Every abelian group of order at most 43 is strongly sequenceable. The survey of Ollis lists complete checks only for abelian groups of order at most 21. A direct search treats all subsets in the 55 groups of order at most 32. An orbit search treats the 16 groups of order 33 to 43. For F₂⁵, a second proof uses 686 representatives under GL(5,2) and a certificate that Lean checks.
- **Theorem G.** Every set of at most 12 nonzero elements of an abelian group is sequenceable. Every set of 13 nonzero elements with sum 0 is sequenceable. The proof uses the result of Alspach and Liversidge for 8 and 9 elements. For 12 elements it also uses the determinants of ±1 matrices of order 13 that Brent, Orrick, Osborn and Zimmermann list ([arXiv:1112.4160](https://arxiv.org/abs/1112.4160), Theorem 5).
- **Theorem H.** The group F₂⁶ is strongly sequenceable, and in every dimension each set of at most 53 nonzero binary vectors is sequenceable. A note in the list of further results extends the second statement to 64 vectors. The paper does not include that proof.
- **Theorem I.** Every set of at most 22 nonzero vectors in a vector space over F₃ is sequenceable.
- **Theorem D.** There is an absolute constant N₀ such that every subset of $G\setminus\{0\}$ with at least N₀ elements is sequenceable. This includes the sets with s ≠ 0 and −s in A. The proof is complete modulo one cited lemma. This lemma is Lemma A.1 of [Bedert, Bucić, Kravitz, Montgomery and Müyesser](https://arxiv.org/abs/2508.18254), and it is part of Lemma 6.22 of Müyesser and Pokrovskiy (Invent. Math. 240 (2025)). We use it in the form in which the proof of Theorem A.2 of Bedert et al. uses it.
- **Theorem B.** Let H be a subgroup of G, and let the coset c + H have order q in G/H. Suppose that $A\subseteq (H\setminus\{0\})\cup(c+H)$ and that A has m elements in c + H, with 1 ≤ m < q. Suppose also that A has fewer than 15·2^(m−1) elements in H. Then A has an ordering in which every block, including the whole ordering, has a nonzero sum. The m coset elements can appear in any prescribed order.
- **Theorem C.** Let an ordering with sum 0 have pairwise distinct nonempty partial sums. Delete any one term, and rotate the rest so that the term after the deleted one comes first. Then no block of the result sums to 0. So a set with sum s ≠ 0 and $-s\notin A$ reduces to the zero-sum set $A\cup\{-s\}$.
- **Theorem E.** Let a homomorphism map every element of A to the same element of order q ≥ 2. If A has at most 2q + 1 elements, then A is sequenceable.
- **Proposition F.** Let a set A of k nonzero elements have no sequencing. Then some subset of A without a sequencing generates a subgroup of order at most (k+1)^((k+1)/2)/2^k.
- **The audit section of the PDF.** The public search code of Costa, Della Fiore, Fontana and Vena ([arXiv:2603.20961](https://arxiv.org/abs/2603.20961), Zenodo record 18997905) has four gaps. Each gap has an explicit witness. We did not check their bounds 20, 22 and 23 a second time.

Earlier work covers parts of these results.
Alspach and Liversidge prove the conjecture for sets of at most 9 elements ([Art Discrete Appl. Math. 3 (2020), #P1.02](https://doi.org/10.26493/2590-9770.1291.c54), Corollary 5.2).
Their tables cover 7 and 8 elements, and for 9 elements they report a computer check without the table.
Costa, Della Fiore, Ollis and Rovner-Frydman treat the sets of at most 12 elements in some cyclic groups ([Electron. J. Combin. 29(3) (2022), #P3.33](https://doi.org/10.37236/11160)).
Costa et al. state the bounds 20 for all sets and 22 for zero-sum sets ([arXiv:2603.20961](https://arxiv.org/abs/2603.20961)).
Theorems G and I prove parts of their statements independently.
Corollary 6.1 of the PDF extends their statements to more sets with a nonzero sum s.
These are the sets of 21 vectors with −s not in the set, and some sets of 22 vectors.
For the other sets of 21 or 22 vectors with a nonzero sum, Theorem I goes beyond their statements.
[Rao's record](https://github.com/keshav55/erdos-lab/tree/87c2dc3d8c72dcb52f325a714cc0d419afda55a3/p475) of 8 September 2026 checks the cyclic groups of order at most 31.
[Simnitt's record](https://github.com/star7js/erdos475/blob/6dea4d75b9b8cd6f6841a0f3843664b2c6d7c878/README.md) of 22 November 2026 checks the cyclic groups of order at most 41.
[Wilder's record](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md) of 11 September 2026 covers the sets of 21 to 40 elements in Z₄₁ and of 30 to 42 elements in Z₄₃.
So no earlier record checks all subsets of the 17 noncyclic groups of order 22 to 43.
The same holds for the cyclic groups of order 42 and 43.
Theorem A checks all of them.
Version 1 of the paper did not cite the records of Rao and Simnitt.
[Nguyen, Tran and Vu](https://arxiv.org/abs/2610.40712), and independently [Kuang and Wang](https://arxiv.org/abs/2610.34424), prove that every large set has an ordering with distinct nonempty partial sums.
Such an ordering need not be a sequencing, and Theorem D closes this gap.

On 28 November 2026 we searched aiXiv, arXiv and Zenodo for the phrases "strongly sequenceable", "Alspach Liversidge" and "sequenceable abelian group".
We also ran a web search, the literature search tool lit-watch and a GitHub search.
On GitHub we used `gh search repos` for "strongly sequenceable" and "Alspach conjecture", and `gh search code` for "strongly sequenceable".
The GitHub search found the records of Rao and Simnitt.
Apart from the work cited above, the searches found no source for these results.

| Result | Proof | Lean theorem | Other check |
|---|---|---|---|
| Theorem A, orders ≤ 32 | direct search of all subsets | — | `scripts/brute_force_abelian.cpp`, checked by `scripts/brute_force_reference.py` |
| Theorem A, orders 33–43 | orbit search and Corollary 6.1 | — | `scripts/check_group_orbits.cpp`, checked by `scripts/check_group_orbits_reference.py` |
| Theorem A for F₂⁵ | covering lemma and certificate | `BinaryFive.sequenceableByExtensions` (Lemmas 3.1 and 3.2), `BinaryFive.binaryFiveGroup` | `scripts/binary_five_verify.py` |
| Lemma 4.1 (sets of at most 7 elements) | certificate | `GroupSequencing.smallSequenceable` | `scripts/check_tree.py` |
| Theorem B | greedy and weaving lemmas with Lemma 4.1 | `GroupSequencing.cosetSequencing` | examples in `scripts/coset_paths.py` |
| Theorem B with t < 19·2^(m−1) | the same, with Corollary 5.2 of Alspach and Liversidge | `GroupSequencing.cosetSequencingNine`, which assumes their result | — |
| Theorem B with t < 25·2^(m−1) | the same, with Theorem G (Remark 5.4) | — | — |
| Theorem C | cycle and cut | `GroupSequencing.deleteAtCut` | — |
| Theorem D | changes to two constructions of Nguyen, Tran and Vu, modulo Lemma A.1 of Bedert et al. | `GroupSequencing.card_reachablePrefixes` (the count in Lemma 7.1), `GroupSequencing.appendDistinctPrefixSums` (Lemma 7.3) | examples in `scripts/check_proof_examples.py` |
| Theorem E | count of bad windows | `GroupSequencing.cosetShortCheck` (the reduction to windows of length q) | case 2q + 1 for q ≤ 5 in `scripts/check_proof_examples.py` |
| Proposition F | minimal counterexamples and Hadamard's inequality | — | — |
| Theorem G | the group generated by a minimal counterexample, quotient profiles and integer coefficients | `GroupSequencing.fiberAssignment` (the choice step of Lemma 10.4) | `scripts/ten_quotient_profiles.cpp`, `scripts/check_ten_sets.py`, `scripts/twelve_large_quotients.cpp`, `scripts/primary_coefficients.py`, `scripts/index_two_coefficients.py` |
| Theorem H | binary lifting from the F₂⁵ certificate | `GroupSequencing.BinaryLift.disjointEdges` (Lemma 12.3), `GroupSequencing.BinaryLift.fiberPair` (the order of a pair in Lemma 12.1) | `scripts/check_binary_lifts.cpp`, `scripts/check_binary_lifts.py`, `scripts/binary_six_orbits.cpp`, `scripts/binary_six_burnside.py` |
| Theorem I | ternary quotients, a direction count and a search in dimension four | — | `scripts/ternary_orders.cpp` |
| Audit section | witnesses and a replay | — | `scripts/audit_source.py`, log `certificates/source-audit.txt` |

### What Lean covers

Lean 4.35.0-rc4 with Mathlib `v4.35.0-rc4` proves Lemma 4.1, Theorem B, Theorem C and Theorem A for F₂⁵. It also proves the bound 19·2^(m−1) in Theorem B under the result of Alspach and Liversidge. For Theorem D it proves the count in Lemma 7.1 and Lemma 7.3, and for Theorem E the reduction to windows of length q. For Theorem G it proves the choice step of Lemma 10.4. For Theorem H it proves Lemma 12.3 and the choice of the order of a pair in Lemma 12.1. The independent checker Nanoda replays all twelve main theorems.

Lean does not cover the following statements:

- Theorem A for the groups other than F₂⁵. The searches treat about 1.7·10^10 sets for orders at most 32 and 2.0·10^11 representatives for orders 33 to 43.
- Theorem D. Its proof depends on the long probabilistic proofs of Nguyen, Tran and Vu and of Bedert et al.
- The quotient searches and the integer coefficients of Theorem G, the orbit searches of Theorem H and the search of Theorem I.
- Theorem E, Proposition F, Corollaries 3.4, 3.5 and 6.1 and Lemma 6.3. Their hand proofs use finite counting and linear algebra, so a Lean proof is possible.
- The cited results: Alspach–Liversidge, Bedert et al., Brent et al., Costa et al., Kuang–Wang, Lubin–Tate, Müyesser–Pokrovskiy and Nguyen–Tran–Vu.
- The audit section, which states facts about a Python program.

## Further results

The notes below prove results that the theorems of the paper do not use. They are not part of the paper, and they keep the wording of the repository at commit [acd18fd](https://github.com/oscar030406/math-conjecture-blitz/tree/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs). The note on binary lifting with 33 available vertices extends the second statement of Theorem H from 53 to 64 vectors. Four notes whose main results the paper proves also contain results that the paper does not use:

- [Kernel insertion](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/independent-blocks.md): two dissociated blocks, the excess of a minimal counterexample, and three independent blocks.
- [Minimal counterexamples](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/minimal-obstructions.md): the relation code of a binary minimal counterexample.
- [Binary lifting](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-lift.md): sets in abelian 2-groups.
- [Ternary orders](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-orders.md): the dimension of a smallest ternary counterexample.

The other notes prove results of their own:

- [Binary lifting with 33 available vertices](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-anchored-pairs.md)
- [Deleting binary vectors with at most one independent relation](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-circuit-complements.md)
- [Adding an ordered subset to a binary hyperplane coset](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-hyperplane-coset.md)
- [A binary hyperplane with at most two exceptions](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-hyperplane-slice.md)
- [Strong orderings of 21 binary vectors](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-intervals.md)
- [The odd boundary in a binary affine coset](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rank-pairs.md)
- [Extra elements after an independent binary pairing](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rank-tails.md)
- [Adding two ordered axes to a binary rectangle](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rectangle-margins.md)
- [A bound of optimal order for anchored Sidon differences](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-sidon-near-linear.md)
- [Ordering the complement of a binary subspace](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-subspace-complements.md)
- [At most ten missing binary vectors](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-ten-holes.md)
- [Deleting binary vectors with at most two independent relations](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-two-relations.md)
- [Strong orderings and disjoint zero-sum subsets](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-zero-packing.md)
- [Which projected walks lift to a strong Cartesian cycle?](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cartesian-amplification.md)
- [Strong orderings from multiplicative cosets](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/coset-polygons.md)
- [Ordering inverse pairs in several fibers of a cyclic kernel](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cyclic-kernel-fibers.md)
- [Two criteria for strong orderings in a cyclic group](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cyclic-two-turns.md)
- [Strong orderings with three or four elements outside a subgroup](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/few-outside.md)
- [Strong orderings after three deletions](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/forbidden-prefixes.md)
- [Lifting a simple zero-sum cycle through any odd kernel](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/full-fiber-cycles.md)
- [A sufficient rank for a strong ordering](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/high-rank-block-review.md)
- [Inverse pairs in two cosets of a cyclic subgroup](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/inverse-coset-lifts.md)
- [Ordering opposite pairs in cyclic groups](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/inverse-pairs.md)
- [A logarithmic test for a minimal obstruction](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/logarithmic-obstruction.md)
- [Many zero subsets through every color of a minimal obstruction](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/marked-zero-subsets.md)
- [Cutting a circle when only one positive sum is forbidden](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/one-target-circle.md)
- [A path of nonzero total and its complete fibers](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/open-full-fibers.md)
- [Deletion shadows of zero-sum subsets with packing number one](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/packing-one-shadows.md)
- [Two zero-sum-free blocks and a bound of two on disjoint zero sums](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/packing-two-swaps.md)
- [Strong orderings from an elementary quotient](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/pair-sums-and-rank.md)
- [Strong orderings of unions of lines in a finite plane](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/plane-line-orderings.md)
- [Strong orderings of multiplicative cosets in a prime field](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/prime-multiplicative-cosets.md)
- [Expanding one step of a quotient ordering](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/quotient-edge-expansions.md)
- [Appending a tail to an independent pairing](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/quotient-rank-tails.md)
- [Ordering a union of lines in a finite vector space](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/space-line-orderings.md)
- [Strong orders from the sizes of zero-sum subsets](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/sparse-length-forest.md)
- [Sets close to the ternary bound for dissociated dimension](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-extremal-dimension.md)
- [Complements whose omitted ternary vectors have at most two independent relations](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-nullity-two.md)
- [Lifting a fixed quotient word through a kernel of order three](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-translated-cycles.md)
- [Three turns and the steps below the residue of the total](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-turn-minimum.md)
- [Three unpaired elements in a cyclic group](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-unpaired.md)
- [Joining a cycle to a path](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/two-block-fiber-cycles.md)
- [Two new steps with opposite quotient images](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/two-opposite-steps.md)
- [Lifting weak orderings in a kernel and a quotient](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/weak-kernel.md)
- [Strong orderings when few lengths can sum to zero](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/zero-block-lengths.md)

## How to check the results

Run each command in this directory.
Python 3.10 or later suffices for the Python checks, and they use only the standard library.
The C++ programs need a C++17 compiler.
The C++ programs and the rebuilt certificates go to a new temporary directory, so the commands write nothing into the repository.

1. Check all certificates, the 2,016 sets in F₂⁶, the Lean certificate modules, the coset examples and the audit witnesses (about 10 seconds). The command also checks Tables 1 and 9 of the PDF against their logs. The last line starts with `PASS`.

   ```sh
   python scripts/replay.py
   ```

2. Prove Theorem A for the orders at most 32. The search treats every subset of $G\setminus\{0\}$ in each of the 55 abelian groups of order at most 32. The search takes about 5 minutes with 24 hardware threads. First, the script compares the program with a Python reference (about 25 seconds). It compares the list of groups, and the number of sequencings of every subset in the 9 groups of order 8 to 12. Each command ends with a line that starts with `PASS`. Apart from the seconds, the output of the search equals `certificates/brute-force.txt`.

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 -march=native scripts/brute_force_abelian.cpp -o "$out/brute-force"
   python scripts/brute_force_reference.py "$out/brute-force"
   "$out/brute-force"
   ```

3. Count the GL(5,2)-orbits by Burnside's lemma. The counts equal Table 2 of the PDF.

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 scripts/binary_five_orbit_counts.cpp -o "$out/orbit-counts"
   "$out/orbit-counts"
   ```

4. Build the certificates again from scratch. The generators are deterministic, and their output equals the files in `certificates/` byte for byte.

   ```sh
   out=$(mktemp -d)
   python -B scripts/build_tree.py 7 "$out/universal-7.json"
   python -B scripts/check_tree.py "$out/universal-7.json"
   python -B scripts/binary_five_generate.py "$out/binary-five.json"
   python -B scripts/binary_five_verify.py "$out/binary-five.json"
   cmp "$out/universal-7.json" certificates/universal-7.json
   cmp "$out/binary-five.json" certificates/binary_five.json
   ```

5. Replay the public search algorithm for k = 3, …, 15 with exact arithmetic (less than one minute). The output equals `certificates/source-audit.txt`.

   ```sh
   python -B -u scripts/audit_source.py --from-size 3 --through-size 15 --depth 7 --nodes 220000
   ```

6. Run the audit witnesses on the original Zenodo file. This step downloads `treeSearch.py` (12,868 bytes) and needs NumPy.

   ```powershell
   $sourceFile = Join-Path $env:TEMP 'group-sequencing-zenodo-18997905.py'
   curl.exe -fLsS 'https://zenodo.org/api/records/18997905/files/treeSearch.py/content' -o $sourceFile
   uv run --with numpy python scripts/replay.py --source $sourceFile
   ```

7. Build the Lean library in the Lake project at the repository root, and replay the twelve main theorems in the independent checker Nanoda. The script first checks that the twelve statement files match their recorded hashes and that each theorem proves exactly its statement. It accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`. The build takes about 25 minutes and up to 9 GB of memory, and the replay in Nanoda takes about 15 minutes more. On a fresh clone, add `--cache` to download the compiled Mathlib files first.

   ```sh
   python scripts/verify_lean.py
   ```

8. Check the proof examples of Theorems D, E and G in less than one second. The local exchanges give 48/120. The coset check gives 66 cases for $q=5$. In the fibre example of Theorem G, four intervals become determined at the times 1, 5, 2 and 3.

   ```sh
   python -B scripts/check_proof_examples.py
   ```

9. Check the ten abelian groups of order 33 to 39. The Python reference counts the orbits by Burnside's lemma. Every group gives a `PASS` line. The ten searches take about six minutes with 8 threads. For a quick check of the stored counts, run `python -B scripts/check_group_orbits_reference.py --log certificates/group-orbits.txt`.

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
   python -B scripts/check_group_orbits_reference.py --binary "$out/groups"
   "$out/groups" 33 39 8 > "$out/groups.txt"
   for factors in 2,18 3,12 6,6; do
     "$out/groups" --group "$factors" 8 >> "$out/groups.txt" || exit 1
   done
   python -B scripts/check_group_orbits_reference.py --log "$out/groups.txt"
   ```

10. Check the six abelian groups of order 40 to 43. Each checked representative has an ordering, and the program tests its partial sums directly. The Python command prints six matching Burnside counts. The run takes about 95 minutes with 8 threads. Apart from the seconds, the output lines equal `certificates/group-orbits-40-43.txt`, and the last command can check that file alone.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
    "$out/groups" 40 43 8 > "$out/orders.txt" || exit 1
    for factors in 2,20 2,2,10; do
      "$out/groups" --group "$factors" 8 >> "$out/orders.txt" || exit 1
    done
    python -B scripts/check_group_orbits_reference.py --log "$out/orders.txt" --min-order 40 --max-order 43
    ```

11. Reproduce the two computations of Theorem H for the six-dimensional binary space. The Python driver uses the certified five-dimensional paths. Each finite search checks the witnesses it produces. The two searches take less than 30 seconds in total. The final dense layer has 366,180 representatives, and the Burnside check counts the orbits independently. Lean covers the greedy choice of edges and the two orders of a pair.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/check_binary_lifts.cpp -o "$out/lifts"
    python -B scripts/check_binary_lifts.py --exe "$out/lifts"
    g++ -std=c++17 -O3 -march=native scripts/binary_six_orbits.cpp -o "$out/dense"
    "$out/dense" 6 19 > "$out/dense.txt"
    python -B scripts/binary_six_burnside.py "$out/dense.txt"
    ```

12. Check the rank-four ternary calculation of Theorem I with a C++17 compiler that supports 128-bit unsigned integers. The run takes about 30 seconds. The final line reports `distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1`. The program checks both independent counts for every size, pair count and kernel size.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ternary_orders.cpp -o "$out/ternary"
    "$out/ternary" 10 22
    ```

13. Recompute the integer coefficients of the p-group step of Theorem G on one CPU core. The calculation takes about one minute. It prints each coefficient and ends with `PASS: coefficient gcds 1, 4, 8`.

    ```sh
    python -B scripts/primary_coefficients.py
    ```

14. Recompute the 54 index-two coefficients of Theorem G. The script also multiplies one polynomial directly and gives $-263$. It takes about two seconds. Its last line reads `PASS: 54 coefficients in 27 profiles`.

    ```sh
    python -B scripts/index_two_coefficients.py
    ```

15. Check the ten-element case of Theorem G. The C++17 program counts generating multisets in eighteen quotient groups and checks each ordering or assignment it finds. The Python driver recomputes the integer coefficients for the remaining 43 distributions. The orbit weights add up to 20,114,359 labelled distributions. The check takes less than ten seconds after compilation and ends with `PASS: 18 quotients, 43 residual profiles, 51 integer coefficients`.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ten_quotient_profiles.cpp -o "$out/ten"
    python -B scripts/check_ten_sets.py --binary "$out/ten"
    ```

16. Check the eleven-element case of Theorem G on one CPU core. The same two programs now cover 5,117,787,240 labelled distributions. The check takes about 12 minutes and ends with `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients`.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=11 scripts/ten_quotient_profiles.cpp -o "$out/eleven"
    python -B scripts/check_ten_sets.py --size 11 --binary "$out/eleven"
    ```

17. Check the first 25 quotients and the integer certificates of the twelve-element case of Theorem G. The orbit weights sum to 17,402,190,661. The last line reads `PASS: 25 quotients, 110 residual profiles, 117 integer coefficients`. On one CPU core the quotient scan takes about seven minutes.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=12 scripts/ten_quotient_profiles.cpp -o "$out/twelve"
    python -B scripts/check_ten_sets.py --size 12 --binary "$out/twelve"
    ```

18. Check the remaining prime quotients 37, 41 and 43 of the twelve-element case. Each of the three output lines ends in `open=0`. The 271 multiplicity patterns at each prime account for 619,054,830,105 labelled profiles in total. The run takes about eight minutes on one core.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/twelve_large_quotients.cpp -o "$out/large"
    "$out/large"
    ```

## Files

- `docs/strong-sequencings.tex` and `docs/strong-sequencings.pdf`: the proofs (English), with the preamble `docs/preamble-en.tex`.
- `docs/strong-sequencings-zh.tex` and `docs/strong-sequencings-zh.pdf`: the Chinese copy, with the preamble `docs/preamble-zh.tex`.
- `docs/brute-force-table.tex` and `docs/brute-force-table-zh.tex`: Table 1. The command `python scripts/brute_force_table.py` writes them from `certificates/brute-force.txt`, and `python scripts/replay.py` checks that they match.
- `docs/audit-table.tex` and `docs/audit-table-zh.tex`: the table of the audit section. The command `python scripts/audit_table.py` writes them from `certificates/source-audit.txt`, and `python scripts/replay.py` checks that they match.
- `lean/GroupSequencing/Certificates/`: Lean modules that `python scripts/lean_certificates.py` writes from `certificates/universal-7.json` and `certificates/binary_five.json`. Command 1 checks that they match.
- `certificates/`: the certificate for F₂⁵ and the certificates for sets of at most 7 elements. It also holds the logs of the direct and the orbit searches, the integer coefficients for Theorem G and the audit log.
- `scripts/`: the checkers, the generators, the searches with their Python references, the audit scripts and the Lean check.
- `lean/GroupSequencing/`: the Lean files. Each `*Statement.lean` file holds a statement, and the file with the same name without `Statement` holds its proof. The library root is `lean/GroupSequencing.lean`.
