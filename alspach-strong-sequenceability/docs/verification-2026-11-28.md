# Verification record, 28 November 2026

These checks cover the binary lifting theorem, the bounds for minimal counterexamples, and the constructions with independent blocks. The notes give the hand proofs and state where each computation enters. The complete conjecture remains open. Independent reproduction by Claude is pending. [Binary lifting](binary-lift.md) · [Subgroup bound](minimal-obstructions.md) · [Independent blocks](independent-blocks.md) · [Interval probabilities](binary-intervals.md)

## Sources and prior work

The search on 28 November used three queries: “Alspach strong sequenceability”, “Alspach Liversidge strongly sequenceable abelian group”, and “distinct nonzero partial sums ordering subsets finite abelian groups”. The additional queries “Alspach”, “strongly sequenceable” and “Graham rearrangement” retrieved the sources under shorter titles. The current tool is `prior_art.py`. It queries the aiXiv paper and problem APIs, arXiv and Zenodo. The old `aixiv_search.py` path is absent. The following commands reproduce the two searches.

```sh
python D:/environment/tools/aixiv-submit/prior_art.py "Alspach strong sequenceability" "Alspach Liversidge strongly sequenceable abelian group" "distinct nonzero partial sums ordering subsets finite abelian groups"
python D:/environment/tools/aixiv-submit/prior_art.py Alspach "strongly sequenceable" "Graham rearrangement"
```

Lit-watch was run in `D:/environment/tools/lit-watch`. It returned Kuang and Wang. Its alphaXiv and Google Scholar queries required browser access. General web searches and the GitHub repository and code searches supplied further sources. The GitHub searches used `"strong sequenceability" Alspach`, `"Alspach" "Liversidge" sequencing`, and `"distinct partial sums" "abelian"`. Shorter searches used `Alspach`, `sequenceability` and `partial sums`. [Searchable paper record](https://aixiv.online/abs/2611.03107)

```sh
uv run lit_watch.py search "Alspach strong sequenceability finite abelian groups" "Alspach Liversidge simple orderings abelian groups" "arranging distinct group elements avoiding consecutive zero sum intervals" --describe "Complete proofs, counterexamples and reductions for all subsets of finite abelian groups."
gh search repos Alspach --limit 8
gh search code Alspach --limit 8
```

The search returned aiXiv:2611.03107v1 and the large-set preprints arXiv:2610.34424v1 and arXiv:2610.40712v1. The two preprints guarantee distinct nonempty partial sums for large sets. Strong sequencing also protects the starting vertex. Kuang and Wang prove the strong conclusion with an additional dimension hypothesis. The earlier local notes treat the missing endpoint in the general large-set case. [Kuang and Wang](https://arxiv.org/abs/2610.34424) · [Nguyen, Tran and Vu](https://arxiv.org/abs/2610.40712) · [Local large-set proof](large-set-notes.md)

Wilder reported computational coverage for sizes 21–28 in $C_{29}$, 21–30 in $C_{31}$, 21–36 in $C_{37}$ and 21–40 in $C_{41}$. His record combines the computations with the published bound of 20. The dated commit is 11 September 2026, 18:47:28 UTC. It overlaps our direct computations for three prime orders. The searches found no earlier general proof or counterexample. [Wilder's record](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md) · [Costa, Della Fiore, Fontana and Vena](https://arxiv.org/abs/2603.20961)

## Binary sets in six dimensions

The commands below run in the conjecture folder. At this site the CPU jobs run serially through `python D:/environment/tools/heavy-slot/heavy.py --mem-gb 2 -- <command>`. Temporary executables and logs stay outside the worktree. Versions were Python 3.13, GCC 16.2.0 and Lean 4.35.0-rc4.

```sh
out=$(mktemp -d)
g++ -std=c++17 -O3 -march=native scripts/check_binary_lifts.cpp -o "$out/lifts"
python -B scripts/check_binary_lifts.py --exe "$out/lifts"
g++ -std=c++17 -O3 -march=native scripts/binary_six_orbits.cpp -o "$out/dense"
"$out/dense" 6 19 > "$out/dense6.txt"
python -B scripts/binary_six_burnside.py "$out/dense6.txt"
"$out/dense" 5 15 > "$out/dense5.txt"
python -B scripts/binary_six_burnside.py "$out/dense5.txt"
```

The pair search first verified the five-dimensional certificate. It reported `1372 orderings and 10495 extensions`. For sizes 26 through 43 its last line read `PASS: 22413388 cases, 20166553 explicit matchings, 2246835 covered by the greedy bound.` It took 5.3 seconds. The dense search in dimension six took 10.6 seconds. It reported `PASS: all complements for missing sizes 0..19`. Every retained complement has an ordering checked against every proper interval. Each merge of representatives supplies a verified invertible linear map. The decomposition by number of missing points follows.

| Missing | Representatives | Single-point extensions | Verified maps | Inherited orders | Search orders |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 63 | 62 | 1 | 0 |
| 2 | 1 | 62 | 61 | 1 | 0 |
| 3 | 2 | 61 | 59 | 1 | 1 |
| 4 | 3 | 120 | 117 | 2 | 1 |
| 5 | 5 | 177 | 172 | 2 | 3 |
| 6 | 10 | 290 | 280 | 2 | 8 |
| 7 | 19 | 570 | 551 | 2 | 17 |
| 8 | 35 | 1064 | 1029 | 4 | 31 |
| 9 | 72 | 1925 | 1853 | 11 | 61 |
| 10 | 155 | 3888 | 3733 | 12 | 143 |
| 11 | 340 | 8215 | 7875 | 36 | 304 |
| 12 | 791 | 17680 | 16889 | 65 | 726 |
| 13 | 1907 | 40341 | 38434 | 135 | 1772 |
| 14 | 4708 | 95350 | 90642 | 309 | 4399 |
| 15 | 11780 | 230692 | 218912 | 861 | 10919 |
| 16 | 29236 | 565440 | 536204 | 2336 | 26900 |
| 17 | 70729 | 1374092 | 1303363 | 5165 | 65564 |
| 18 | 164818 | 3253534 | 3088716 | 12172 | 152646 |
| 19 | 366180 | 7416810 | 7050630 | 29535 | 336645 |

The full set has its own checked ordering on the first line. In total the verifier retained 650,793 representatives and checked 13,010,374 extensions and 12,359,582 maps. It inherited 50,652 orders and found another 600,140 by search. The five-dimensional run agreed with all 16 layers of the older independent certificate.

The second count uses Burnside's lemma. For a primary block with irreducible polynomial $f$ and length $a$, the fixed space of its $\ell$th power has dimension $\deg\gcd(f^a,x^\ell-1)$. These dimensions give the number of nonzero fixed points for each power. Subtracting contributions from shorter cycles gives its cycle counts $c_\ell$. A fixed subset contributes a coefficient of $\prod_\ell(1+z^\ell)^{c_\ell}$. To average, the program uses the class size from the centralizer. If $Q=2^{\deg f}$, the lengths form a partition $\lambda$ and $m_j$ is the number of parts of length $j$, the primary centralizer has order
$$
Q^{\sum_{a,b\in\lambda}\min(a,b)-\sum_j m_j^2}\prod_j|\mathrm{GL}(m_j,Q)|.
$$
Here the sum over $a,b$ counts repeated parts with their multiplicities. The script also enumerates all 168 invertible three-dimensional matrices and compares their whole distribution of point cycles with the formula. [Fulman and Guralnick, Section 2.1](https://dornsife.usc.edu/jason-fulman/wp-content/uploads/sites/224/2023/06/subspace04_13_2015v2.pdf)

| Dimension | Conjugacy classes | Matrices | Last line |
|---:|---:|---:|---|
| 5 | 27 | 9,999,360 | `PASS: Burnside agrees with all 16 orbit counts` |
| 6 | 60 | 20,158,709,760 | `PASS: Burnside agrees with all 20 orbit counts` |

## Exact arithmetic and formal checks

`python -B scripts/check_binary_intervals.py` checks each weight used by the four polynomials. In order, the five upper bounds were $2706563/2730000$, $610223/625000$, $1137493/2500000$, $522591089/525000000$ and $14864191/26250000$. Its last line was `PASS: all five binary interval bounds`. The separate three-block calculation in `python -B scripts/check_proof_examples.py` gives $39511/39585$. The proof of each bound is in its linked note.

Run the unused declaration check at the worktree root. The Lean verifier runs from the conjecture folder. Use a 16 GiB heavy slot for these two commands on the shared machine.

```sh
lake env lean --run D:/environment/tools/math-readability/LeanUnused.lean \
  GroupSequencing,GroupSequencing.Weave,GroupSequencing.KernelBlocks GroupSequencing \
  GroupSequencing.deleteAtCut GroupSequencing.cosetSequencing GroupSequencing.cosetShortCheck \
  GroupSequencing.appendDistinctPrefixSums GroupSequencing.card_reachablePrefixes \
  BinaryFive.sequenceableByExtensions GroupSequencing.BinaryIntervalBound.binaryIntervalBound \
  GroupSequencing.BinaryLift.disjointEdges GroupSequencing.BinaryLift.fiberPair
python -B scripts/verify_lean.py
```

The dependency check reported `unused 0 of 38 declarations under prefix GroupSequencing`. The build reported `Build completed successfully (1190 jobs)`. The verifier checked the hashes of ten statement files and their exported theorem types. Nanoda replayed the following nine proofs without errors. The warning from the shared Batteries checkout also appeared in the previous run. [Previous check](verification-2026-11-27.md)

| Export | Declarations |
|---|---:|
| `GroupSequencing.BinaryLift.disjointEdges` | 4599 |
| `GroupSequencing.BinaryLift.fiberPair` | 1273 |
| `GroupSequencing.BinaryIntervalBound.binaryIntervalBound` | 1043 |
| `GroupSequencing.deleteAtCut` | 743 |
| `GroupSequencing.cosetSequencing` | 4765 |
| `GroupSequencing.cosetShortCheck` | 1996 |
| `GroupSequencing.appendDistinctPrefixSums` | 1757 |
| `GroupSequencing.card_reachablePrefixes` | 4747 |
| `BinaryFive.sequenceableByExtensions` | 4991 |

The three new exports prove the greedy matching bound, the choice of one of two lifts and the arithmetic for the first interval polynomial. The final bounds of 53 vectors and of all six-dimensional subsets combine written proofs with the finite verification above.

## Replay of the earlier computations

The folder README gives the commands, flags and expected final lines. Its numbered checks below also serve the scripts that generate the old paper's tables. [Full instructions](../README.md#how-to-check-the-results)

| README check | Output |
|---|---|
| 1. Certificates, examples and tables | `PASS: universal trees, binary group, coset construction, source-audit examples, audit table, search table.` |
| 2. Python reference against C++ | The group list and the counts of 1,642,305 sequencings in 6,528 small subsets agreed. |
| 2. Full direct search, eight threads | `groups=55 subsets=17482648071 seconds=619.6 threads=8`. The final line reported that all 55 groups pass. |
| 3. Five-dimensional Burnside count | `Enumerated 9999360 invertible linear maps.` Both middle layers had 145 orbits. |
| 4. Generate and check both stored certificates | `k=7 states=25961 zero=310986 equal=357008 linear=5`. Both regenerated files matched the originals byte for byte. |
| 5. Exact source replay through size 15 | All 26 output lines matched `certificates/source-audit.txt`. |
| 6. Original Zenodo implementation, with NumPy | The published 12,868-byte file ran against the witnesses. The last line equalled the pass line for check 1. |
| 8. Proof examples | Modulo 101 gave 48/120. For $q=2,3,4,5$ there were 15, 30, 45, 66 cases. The largest estimates were $1/2,7/10,18/35,1/2$. |
| 9. All groups of orders 33 through 39, eight threads | All ten groups and their independent Burnside counts passed. The seven cyclic runs took 306.1 seconds together. The other three runs took 22.7, 11.0 and 6.0 seconds. The previous record gives all ten counts. |

The original search paper lists only its March 2026 version. Its theorems state bounds of 20 for general sets, 22 for zero-sum sets, and 23 for zero-sum sets without inverse pairs. The source replay checks the gaps described in the earlier paper. [Version history](https://arxiv.org/abs/2603.20961) · [Original code](https://zenodo.org/records/18997905) · [Earlier paper and its audit](strong-sequencings.pdf)

For the readability pass, `uvx vulture@2.14 --min-confidence 80 scripts` exited 0 with empty output. The reference checker on both versions of the five proof notes and both versions of the earlier paper printed `0 item(s)`. The text checker passed both READMEs, all ten proof notes, the earlier papers and this record. The new proofs and READMEs were also read in rendered form. The commit message records the before and after figures from `size.py`.

## Contributors and review

The lead GPT-6.2 Astra model derived the subgroup determinant bound and the binary lifting construction, integrated the code and ran the checks. It applied the lifting and kernel lemmas to the filtration of finite abelian 2-groups. The following division of work comes from the session records.

| Model and assignment | Contribution |
|---|---|
| GPT-6.2 Astra, independent blocks and binary matchings | Proved the block constructions, refined the binary pair bounds, and proved the nine- and ten-colour matching lemmas. |
| GPT-6.2 Astra, height, interval probabilities and dense orbits | Checked the integer-height proof, developed the probability certificates and wrote the linear-map orbit enumerator. |
| GPT-6.2 Astra, quotient paths and orbit counts | Developed the pair-matching verification and the independent rational-canonical-form Burnside count. |
| GPT-6.2 Astra, fresh mathematical reading | Checked the boundary cases at 51 vectors, the ten-colour argument, kernel insertion, and the three-block fraction. The notes now state the nonzero hypothesis in the filtration and identify the exact unit of the finite count. |

Claude will reproduce the results independently before the coordinator writes a paper.
