# Verification of the structural results

Checks 19–22 in the project README use Python 3.13.12 and its standard library. All four commands use one CPU core. [Commands 19–22](../README.md#how-to-check-the-results)

| Script in `scripts/` | Last line | Seconds |
|---|---|---:|
| `check_zero_lengths.py` | `PASS: 312 distinct masks and the degree bound D <= n/2^100` | 0.54 |
| `check_packing.py` | `PASS 40 margins, minimum 3` | 0.05 |
| `plane_line_orderings.py` | `PASS 22 fields, 742 (q,t) pairs, 160106 gap profiles` | 1.14 |
| `check_weak_lift.py` | `PASS: 9016 lifts over seven cyclic quotients and the C25 example` | 0.03 |

## What each check establishes

The length checker examines 76,450 pairs of equations and 273,003 triples at sizes 6 through 15. It checks the integer minors, the size of the largest membership class, all 312 short masks and the final rational bound. The proofs handle every other size by counting interval cuts or rooted trees. [Cubic bound](zero-block-lengths.md) · [Degree criterion](sparse-length-forest.md)

The packing check gives the probability bound 7619/8008 and 40 positive margins for ranks 4 through 23. The proof extends the table along both parity classes and treats higher ranks by inequalities. [Packing proof](binary-zero-packing.md)

The plane check tests character-sum bounds, then checks the remaining cyclic gap profiles. A separate field implementation reconstructed the vertex projections for all 160,106 profiles. [Plane construction](plane-line-orderings.md)

The weak-order check enumerates every admissible pair of input words in seven cyclic quotients. It also replays both cuts in $C_{25}$ and the periodic eight-step cycle in $C_{12}$. [Lifting proof](weak-kernel.md)

## Scope of the formal proof

Lean checks that two subset sums with three distinct binary membership types uniquely determine the two unknown group elements. Nanoda replayed all 12 exports. The dependency check found that the main results use all 45 declarations. The notes prove the three-equation case and the structural theorems. [Formal statement](../lean/GroupSequencing/TwoSubsetStatement.lean) · [Proof](../lean/GroupSequencing/TwoSubset.lean) · [Checks 1–18](verification-twelve.md)

## Contributions

GPT-6.2 Astra derived the length, gap and packing estimates and ran the checks. Its prefix-constraints agent developed the forest argument and resolved one repeated quotient label. Its independent-blocks agent proved the weak-order lift, constructed the plane ordering and wrote its verifier. Its height-and-torsion agent reviewed the bounds and the plane computations and formalized the two-subset lemma. Claude will reproduce the results independently before preparing the paper.
