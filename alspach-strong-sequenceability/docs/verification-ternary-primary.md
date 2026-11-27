# Ternary sets and primary groups, verification on 28 November 2026

This record gives the checks for the ternary and primary-group results. All commands run from the conjecture folder on a normal CPU. The two proofs cover nonzero elements and allow a zero sum only for the whole order. [Reproduction commands 1–13](../README.md#how-to-check-the-results) · [Previous verification](verification-2026-11-28.md)

## Orders in the ternary quotient

README check 12 builds the C++ verifier and runs its full range. The output below counts distinct projected multisets up to a linear change of coordinates. A path can serve several kernel sizes. Low-rank supports lift to an ambient space already covered by check 2. [Ternary proof](ternary-orders.md)

```text
PASS n=10..22 support_orbits=7806 profile_orbits_with_delta=24268261 distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1
```

The verifier compares the orbit counts with a generating function in every row. Summed over the range, a fixed kernel line accounts for 269,547,090,020 labelled multiplicity profiles and 20,270,374,546,818,393,738 original sets satisfying the direction bound and the nonzero projected sum condition. An original set can satisfy these tests for several choices of line. The code checks every witness by recomputing its multiplicities and successive additions in three base-three coordinates.

For a numerical check of one row, take ten distinct nonzero quotient elements and no kernel element. At a nontrivial additive character the subset generating polynomial is $(1+X^3)^9/(1+X)$. Its coefficient of $X^{10}$ is $-56$. Character orthogonality gives $26(\binom{26}{10}+56)/27=5,115,058$ labelled supports of nonzero sum. Each support has $3^{10}$ lifts. The verifier prints `n=10 t=0 delta=0 profiles=5115058 subsets=302039059842`.

Two earlier implementations gave the same counts. One expanded repeated fibers locally and verified 2,682,570 requests for quotient paths. The other used projected paths for 24,268,259 cases and checked 4,783,698 normalized original sets for its last two cases. Check 12 incorporates the lower-rank reduction, so its verification needs only quotient arithmetic and the existing order-27 result.

## Coefficients in primary groups

README check 13 uses integer arithmetic. It prints all entries in the table of the coefficient proof, including those recovered there by reflection. The last line is `PASS: coefficient gcds 1, 4, 8`. Hicks, Ollis and Schmitt's ten-element row agrees entry by entry. The first two published twelve-element coefficients have greatest common divisor 24. The complete row has greatest common divisor 8. [Full table and proof of the transfer](primary-coefficients.md) · [Hicks, Ollis and Schmitt, Table 1](https://community.middlebury.edu/~jschmitt/papers/HicksOllisSchmitt2018.pdf) · [Costa et al., §3, result 3.1](https://arxiv.org/html/2203.16658#S3)

## Replaying the folder

Checks 1–11 use the commands in the README. The [previous verification](verification-2026-11-28.md) lists the individual certificates, timings and earlier outputs. The Lean library covers the nine named theorem exports listed there. The formal-group argument uses Lubin and Tate's torsion theorem. The ternary result uses the checked finite paths and the lifting proof in the notes.

Each entry below links a README check to its observed output. Compilation commands and both byte comparisons exited 0 without output. The runs used Python 3.13, C++17 and Lean 4.35.0-rc4 on a CPU.

| README check | Output from this replay |
|---|---|
| 1, stored certificates and tables | `PASS: universal trees, binary group, coset construction, source-audit examples, audit table, search table.` |
| 2, Python reference and direct search | The lists of 55 groups agreed. All 1,642,305 sequencing counts over 6,528 subsets agreed in the reference run. The full search printed `groups=55 subsets=17482648071 seconds=335.9 threads=18` and a pass line for all 55 groups. |
| 3, Burnside count | `Enumerated 9999360 invertible linear maps.` The two middle layers had 145 orbits each. |
| 4, regenerated certificates | `k=7 states=25961 zero=310986 equal=357008 linear=5`. The binary certificate checked 1,372 orderings and 10,495 extensions. Both regenerated files matched the stored files. |
| 5, exact public algorithm audit | Its 26 data lines matched `certificates/source-audit.txt`. |
| 6, original Zenodo file | The download gave 12,868 bytes. Running the witnesses against it gave the same pass line as check 1. |
| 7, Lean and Nanoda | All nine exports passed. The numbers of checked declarations were 4,599, 1,273, 1,043, 743, 4,765, 1,996, 1,757, 4,747 and 4,991. Each export printed `with no errors`. |
| 8, proof examples | Modulo 101 the count was 48/120. The four coset runs gave 15, 30, 45 and 66 cases. The three-block probability bound was 39511/39585. |
| 9, groups of orders 33–39 | The reference comparison passed. The ten Burnside counts agreed with direct orbit enumeration. The seven cyclic groups took 162.86 seconds together on 18 threads. The other three groups took 12.36, 6.08 and 4.21 seconds. [The ten counts](../certificates/group-orbits.txt) |
| 10, binary probabilities | `PASS: all five binary interval bounds`. |
| 11, sparse binary lifting | `PASS: 22413388 cases, 20166553 explicit matchings, 2246835 covered by the greedy bound.` |
| 11, dense binary layers | The six-dimensional run ended with `PASS: all complements for missing sizes 0..19`. Burnside agreed on all 20 layers and on all 16 layers in the five-dimensional comparison. |
| 12, ternary sets | The full pass line above followed 147 count rows. The run took 29.3 seconds. |
| 13, integer coefficient rows | All entries reproduced the table. The three gcds were 1, 4 and 8. The run took 62.4 seconds. |

For the final readability pass, the LeanUnused run printed `unused 0 of 38 declarations under prefix GroupSequencing`. The same nine theorem names appear in the [previous command record](verification-2026-11-28.md). Vulture 2.14 at confidence 80 printed nothing. All Markdown proofs and both versions of the earlier paper gave `0 item(s)` in the reference checker. The text checker passed both READMEs, the proofs and the verification notes. All changed reader documents were checked in rendered form. The local commit gives the before and after measurements from `size.py`.

## Contributions

GPT-6.2 Astra developed the ternary quotient reduction, the generating function count and the alternating coefficient sum. Its quotient-path subagent wrote the ternary enumerator and explored an independent expansion by fibers. Its independent-blocks subagent checked the local ternary lifts and wrote the two versions of that proof. Its height and torsion subagent developed the formal group argument, checked the published coefficients and wrote the primary-group notes. The subagents exchanged proofs for a separate mathematical reading. Claude will independently reproduce the results before a paper is prepared.
