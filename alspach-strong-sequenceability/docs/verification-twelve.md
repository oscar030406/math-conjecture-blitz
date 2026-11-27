# Verification of the twelve-element theorem

The two checks below certify twelve-element sets in every finite abelian group. Deleting one element also gives the thirteen-element zero-sum result. Both checks use one ordinary CPU core. The mathematical proof states what each certificate implies for the original group. [Proof and worked example](twelve-element-sets.md) · [Reproduction commands 17 and 18](../README.md#how-to-check-the-results)

## The two new checks

Check 17 compiles the quotient enumerator at length twelve and runs the Python 3.13 verifier. It compares the orbit weights against counts obtained by subtracting proper subgroups. The 25 groups give 604,224,852 representatives and 17,402,190,661 labelled profiles. Independently of the search that found the certificates, the verifier extracts 117 integer coefficients for 110 residual profiles. It checks all 16,328 pairs with a prime in the range specified by the proof. The final line is

```
PASS: 25 quotients, 110 residual profiles, 117 integer coefficients
```

Check 18 compiles the C++17 prime-quotient verifier. Each prime gives 271 multiplicity patterns. The program checks all orbit counts with Burnside's lemma. It also compares the total weight with the number of generating multisets. The columns below give the populations certified at the successive tests. Each row sums to its scalar orbit count. [Prime-quotient verifier](../scripts/twelve_large_quotients.cpp)

| Prime | Distinct labels | Path | Singleton insertion | Integer height | Open |
|---:|---:|---:|---:|---:|---:|
| 37 | 62,273,493 | 213,473,181 | 1,658,371,970 | 1,122,279 | 0 |
| 41 | 227,999,051 | 462,019,024 | 4,467,685,361 | 1,787,511 | 0 |
| 43 | 414,460,179 | 665,591,593 | 7,083,682,872 | 3,103,237 | 0 |

The combined orbit count is 15,261,569,751. The orbit weights add up to 619,054,830,105. The larger-prime calculation works for every kernel of a map onto one of these three cyclic groups. On the final run checks 17 and 18 took 368 and 435 seconds, respectively.

## The folder checks and formal coverage

The sixteen preceding README checks cover the older finite searches, the integer coefficients for prime-power groups, and eleven Lean exports. Their outputs and the scopes of the statements are recorded individually in the eleven-element verification. The twelve-element proof additionally uses the published determinant spectrum, the written height and interpolation arguments, and checks 17 and 18. The verifier for Lean compares the formal statement files and asks Nanoda to check each export. [Outputs of checks 1–16](verification-eleven.md) · [Lean verifier](../scripts/verify_lean.py)

All 18 README checks passed on 28 November. LeanUnused reported zero unused declarations among 42. The reference checker found no unreferenced lemma or missing reference in 36 files. The text checker passed on 38 files, and Vulture at confidence 80 had empty output.

## Contributions

GPT-6.2 Astra derived the group reduction, generated the coefficient tables and ran the computations. Its independent-blocks agent extended the quotient scanner and wrote the three-prime verifier. Its prefix-constraints agent examined the integer-height and fiber arguments. Claude will independently reproduce the results and prepare the paper.
