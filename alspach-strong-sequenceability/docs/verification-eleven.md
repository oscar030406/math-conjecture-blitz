# Eleven-element orderings, verification on 28 November 2026

The eleven-element proof covers every finite abelian group. The same argument gives a strong ordering for every zero-sum set of twelve. A separate construction covers all sizes when deleting three elements suffices to remove every nonempty zero-sum subset. All computations use a CPU. [Eleven-element proof](eleven-element-sets.md) · [Deletion theorem](forbidden-prefixes.md)

## Counts for eleven elements

README check 16 builds the C++17 quotient enumerator and runs the Python 3.13 checker. The first full run took 1.51 seconds to compile and 691.61 seconds to check on one core. The C++ program checked each path or assignment and counted the orbits at each zero-label multiplicity. The Python checker counted generating distributions independently by subtracting proper subgroups. The total was 178,763,288 representatives for 5,117,787,240 labelled distributions.

The coefficient calculation covers 70 residual distributions and 4,634 pairs of a distribution and a prime. A separate Python implementation checked each of the 72 integer coefficients against the residuals of the first quotient scan. The final command reported `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients`. [Reproduction commands](../README.md#how-to-check-the-results) · [Coefficient records](../certificates/eleven-fiber-coefficients.txt)

## Checks for the conjecture folder

The table gives the observed outputs of the numbered README commands. A build or file comparison with empty output returned exit code zero. The older record gives the individual group counts and the examples used in the source audit. [Commands and expected output](../README.md#how-to-check-the-results) · [Ten-element verification](verification-subgroup-extensions.md)

| Check | Observed output |
|---|---|
| 1. Certificates and tables | `PASS: universal trees, binary group, coset construction, source-audit examples, audit table, search table.` |
| 2. Direct search and reference | Both programs found 1,642,305 sequencings on 6,528 comparison subsets. The exhaustive run covered 55 groups and 17,482,648,071 subsets. |
| 3. Burnside count | `Enumerated 9999360 invertible linear maps.` The middle layers had 145 orbits each. |
| 4. Certificate regeneration | `k=7 states=25961 zero=310986 equal=357008 linear=5`. The binary check covered 1,372 orders and 10,495 extensions. Both regenerated files matched their originals byte for byte. |
| 5. Public search audit | The 26 data lines for sizes 3 through 15 agreed with the stored audit. |
| 6. Witnesses on the original code | The downloaded Zenodo file had 12,868 bytes. The replay returned the pass line in check 1. |
| 7. Lean and Nanoda | All eleven exports passed their statement and kernel checks. The adjacent-swap theorem gave `Checked 1786 declarations with no errors`. |
| 8. Proof examples | The modulo 101 count was 48/120. The coset examples gave 15, 30, 45 and 66 cases. Four intervals became determined at times 1, 5, 2 and 3. The three-block bound was 39511/39585. |
| 9. Orders 33 through 39 | The Python reference agreed with all ten searches and all ten Burnside counts. For example $C_{39}$ gave 5,874,264,127 representatives across 274,877,906,944 subsets. |
| 10. Binary intervals | `PASS: all five binary interval bounds`. |
| 11. Binary lifting | The sparse check counted 22,413,388 cases. The Burnside counts agreed on all 20 six-dimensional layers and on all 16 five-dimensional comparison layers. |
| 12. Ternary orders | `distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1`. |
| 13. Primary coefficients | `PASS: coefficient gcds 1, 4, 8`. |
| 14. Index two | `Direct product coefficient = -263` and `PASS: 54 coefficients in 27 profiles`. |
| 15. Ten elements | `PASS: 18 quotients, 43 residual profiles, 51 integer coefficients`. |
| 16. Eleven elements | `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients`. |

The eleven Nanoda exports checked 1,786, 4,257, 4,599, 1,273, 1,043, 743, 4,765, 1,996, 1,757, 4,747 and 4,991 declarations in verifier order. LeanUnused reported `unused 0 of 42 declarations under prefix GroupSequencing`. The new Lean theorem covers the single swap used to avoid a prescribed vertex. The bounds for several forbidden vertices and the eleven-element classification have written proofs. Vulture 2.14 at confidence 80 reported no unused Python code. The final pass checked both languages and examined the rendered notes. [Adjacent-swap statement](../lean/GroupSequencing/AvoidVertexStatement.lean) · [Lean checker](../scripts/verify_lean.py)

## Contributions

GPT-6.2 Astra chose the quotients, bounded the prime factors, assembled the integer certificates and ran the full checks. Its independent-blocks agent extended the C++ orbit enumerator. Its prefix-constraints agent checked the coefficient argument. Its height-and-torsion agent developed the deletion theorem and wrote the adjacent-swap formalization. A second GPT-6.2 Astra agent checked the forbidden-vertex argument. Claude's independent reproduction and paper preparation remain pending.
