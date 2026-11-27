# Verification record, 27 November 2026

The [research notes](large-set-notes.md) give the proofs. The [Chinese notes](large-set-notes.zh-CN.md) use the same numbering. The results in those notes are local research results pending independent reproduction by Claude.

## Literature check

On 27 November the aiXiv public search was queried with `Alspach strong sequenceability`, `sequencing finite abelian groups Alspach Liversidge`, and `ordering subsets distinct partial sums nonzero intervals`. The shorter queries `Alspach`, `sequenceability`, and `distinct partial sums` located Kuang and Wang. The earlier paper in this repository is aiXiv:2611.03107v1, received on 27 November at 05:37:44 UTC. [Earlier paper](https://aixiv.online/abs/2611.03107) · [Kuang and Wang on aiXiv](https://aixiv.online/abs/2610.02848)

The arXiv API search used `all:"Alspach" AND (all:"sequenceability" OR all:"partial sums")`. The two current arXiv versions were 2610.34424v1 (25 October, 16:22:43 UTC) and 2610.40712v1 (29 October, 00:39:29 UTC). Both give distinct nonempty partial sums for sufficiently large sets. Kuang and Wang also give a strong conclusion under their hypothesis on dissociated dimension. We used the NTV case division and the endpoint conclusion in the proof of BBKMM A.2, arXiv:2508.18254v1 (25 August 2025, 17:41:49 UTC). [Kuang and Wang](https://arxiv.org/abs/2610.34424) · [Nguyen, Tran and Vu](https://arxiv.org/abs/2610.40712) · [Bedert et al.](https://arxiv.org/abs/2508.18254)

The three lit-watch queries were `Alspach strong sequenceability finite abelian groups`, `sequencing subsets abelian groups distinct nonzero partial sums`, and `rainbow simple path prescribed differences Alspach conjecture`. Its third ranked result was Kuang and Wang. Google Scholar and alphaXiv had no automated results. The direct arXiv search and the aiXiv record lookup were separate checks. These searches found no earlier statement of the strong conclusion for all sufficiently large subsets.

## Proof and Lean checks

Run the commands in the conjecture folder, except the LeanUnused command, which runs at the Lake project root. The Python checks use the standard library. The full runs used Python 3.13.12, GCC 16.2.0, Lean 4.35.0-rc4 and Mathlib commit `1f414401`.

```sh
python -B scripts/check_proof_examples.py
```

```text
Mod 101: 48/120 orderings can acquire a zero proper prefix.
Mod 6: final vertex 4 repeated in the first extension and new in the second.
q=2: 15 middle-element cases, maximum union bound 1/2
q=3: 30 middle-element cases, maximum union bound 7/10
q=4: 45 middle-element cases, maximum union bound 18/35
q=5: 66 middle-element cases, maximum union bound 1/2
```

```sh
lake env lean --run D:/environment/tools/math-readability/LeanUnused.lean \
  GroupSequencing,GroupSequencing.Weave,GroupSequencing.KernelBlocks GroupSequencing \
  GroupSequencing.deleteAtCut GroupSequencing.cosetSequencing GroupSequencing.cosetShortCheck \
  GroupSequencing.appendDistinctPrefixSums GroupSequencing.card_reachablePrefixes \
  BinaryFive.sequenceableByExtensions
```

Output: `unused 0 of 27 declarations under prefix GroupSequencing`.

```sh
python scripts/verify_lean.py
```

The build reported `Build completed successfully (1173 jobs)`. The verifier checked eight statement files and the six theorem types exported by the kernel. Nanoda reported the following numbers of declarations with no errors.

| Theorem | Declarations | What the theorem proves |
|------------------|-----:|-------------------|
| GroupSequencing.deleteAtCut | 743 | Cut a zero-sum cycle at any colour |
| GroupSequencing.cosetSequencing | 4765 | The earlier coset construction |
| GroupSequencing.cosetShortCheck | 1996 | Only length $q$ needs checking when $m\le2q$ in a single coset |
| GroupSequencing.appendDistinctPrefixSums | 1757 | Append a colour when its endpoint is new |
| GroupSequencing.card_reachablePrefixes | 4747 | At most $2^{2b}$ prefix sets under displacements at most $b$ |
| BinaryFive.sequenceableByExtensions | 4991 | The covering and complement implications for the binary certificate |

The probability argument, the dense-subgroup construction, the fixed-size group bound and the $2q+1$ counting proof are hand proofs. The permitted base axioms were `propext`, `Classical.choice` and `Quot.sound`. Lake warned of a pre-existing file-type change to `docs/README.md` in the shared Batteries checkout.

## Finite search

README command 9 builds and runs the C++ checker and the Python reference. The C++ program checks a witness for each representative. The direct column counts all sets covered by these witnesses and their automorphic images. The rest follow by deleting one colour from a zero-sum cycle. The Python reference independently counts the stabilizer orbits by Burnside's lemma, using unions of cycles of each automorphism. Its small-group mode also checks every subset by the definition, in all 15 groups of rank at most two at orders 2 through 12.

| Group | All subsets | Representatives | Direct |
|---|---:|---:|---:|
| $C_{33}$ | 4,294,967,296 | 110,692,781 | 2,212,557,888 |
| $C_{34}$ | 8,589,934,592 | 276,338,884 | 4,421,289,856 |
| $C_{35}$ | 17,179,869,184 | 368,184,939 | 8,835,361,112 |
| $C_{36}$ | 34,359,738,368 | 1,474,473,801 | 17,657,085,764 |
| $C_2\times C_{18}$ | 34,359,738,368 | 493,473,777 | 17,657,085,758 |
| $C_3\times C_{12}$ | 34,359,738,368 | 184,972,072 | 17,657,079,808 |
| $C_6\times C_6$ | 34,359,738,368 | 61,956,798 | 17,657,079,808 |
| $C_{37}$ | 68,719,476,736 | 980,240,322 | 35,288,379,928 |
| $C_{38}$ | 137,438,953,472 | 3,918,245,613 | 70,527,884,010 |
| $C_{39}$ | 274,877,906,944 | 5,874,264,127 | 140,963,025,176 |
| Total | 648,540,061,696 | 13,742,843,114 | 332,876,829,108 |

The ten searches took 226.31 seconds on 12 CPU threads. Deletion from a zero-sum cycle covers the remaining 315,663,232,588 subsets. The stored output gives each representative total and its counts. [Finite search record](../certificates/group-orbits.txt)

## Earlier results and readability

The [folder README](../README.md#how-to-check-the-results) gives the build flags and command lines for the earlier results. All commands below ran on a CPU. In the table, `$audit` is `D:/environment/tools/math-readability` and `$lint` is `D:/environment/tools/text-check`.

| Check | Recorded output |
|---|---|
| `python scripts/replay.py` | `PASS: universal trees, binary group, coset construction, source-audit examples, audit table, search table.` |
| `python scripts/brute_force_reference.py "$out/brute-force"` | `PASS: group list and sequencing counts agree with the C++ program.` There were 6,528 subsets and 1,642,305 sequencings in the comparison. |
| `"$out/brute-force" --threads 18` and `"$out/brute-force" --threads 24` | Both runs reported `groups=55 subsets=17482648071` and `PASS`. They took 452.6 and 239.8 seconds. All 57 lines agreed with the stored run after omitting time and thread counts. |
| `"$out/orbit-counts"` | `Enumerated 9999360 invertible linear maps.` The middle layers had 145 representatives each. |
| README command 4, regeneration and checks of both certificates | `k=7 states=25961 zero=310986 equal=357008 linear=5` and `PASS: 1372 orderings and 10495 extensions.` Both generated files matched the stored certificates byte for byte. |
| README command 5, exact replay of the published algorithm | All 26 lines matched `certificates/source-audit.txt`. |
| `uv run --with numpy python scripts/replay.py --source "$sourceFile"` after downloading the cited Zenodo file | The witness checks passed and the run ended with the same `PASS` line as the first command. |
| `uvx vulture@2.14 --min-confidence 80 scripts` | No output, exit 0. Each script serves a command in the README. |
| `python "$audit/paper_refs.py"` on the two earlier papers and the two proof notes | `0 item(s)`. Both notes have the same six numbered statements. |
| `python "$lint/textcheck.py"` on both READMEs, and `--paper` on both earlier papers and the new notes | English and Chinese checks exited 0. |

## Contributions and review

The session records identify the lead model as GPT-6.2 Astra. It developed the bounded-exchange argument and the finite group bound, assembled the proofs from the original sources, and ran the final checks. The following entries record the work of the subagents in this round.

| Model | Assignment and contribution |
|--------|--------------------|
| GPT-6.2 Astra, NTV proof | Derived the reserved endpoint in the NTV dense construction and the deletion-of-one-point probability estimate. Independently checked the bounded-exchange argument and traced the almost-full case. |
| GPT-6.2 Astra, Kuang–Wang proof | Checked the large-coset and exchange cases against a second proof, proposed an alternative dense construction, and supplied the example modulo 6. |
| GPT-6.2 Sol, Lean and cosets | Formalized the three new Lean statements and proved the $2q+1$ boundary for a single coset. |
| GPT-6.2 Sol, finite computation | Wrote the automorphism search and its independent Python reference. |
| GPT-6.2 Astra, proof review | Read the proof notes afresh. Checked the probability bounds, endpoint quantifiers, coset counting, integer quotient and the two path counts in BBKMM. |

The review led to the explicit capacity calculation in Section 2.2, the list of path junctions in Section 2.1 and the comparison with the exact earlier coset theorem. Claude's independent reproduction and the paper are the next stage.
