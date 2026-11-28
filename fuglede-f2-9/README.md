# Fuglede's conjecture in the nine-dimensional binary vector space

[中文](README.zh-CN.md)

A nonempty set $E\subset\mathbb F_2^9$ *tiles* if some set $T$ gives every point of $\mathbb F_2^9$ exactly once as a sum $e+t$. Here $e$ runs over $E$ and $t$ over $T$. The set $E$ is *spectral* if some set of characters $x\mapsto(-1)^{\lambda\cdot x}$ forms an orthogonal basis of the complex functions on $E$. Fuglede's conjecture in this group says that the spectral sets are exactly the tiles. Ferguson and Iosevich ([arXiv:2610.30712](https://arxiv.org/abs/2610.30712), Theorem 1.2) proved that every tile is spectral and that every spectral set tiles unless it has 64 points.

**Result.** Every 64-point spectral set in $\mathbb F_2^9$ tiles. With the theorem of Ferguson and Iosevich, a nonempty subset of $\mathbb F_2^9$ is spectral if and only if it tiles. So Fuglede's conjecture holds in $\mathbb F_2^9$. If all linear evaluation words on $E$ have weights divisible by eight, a three-dimensional subspace is a complement. The example of Ferguson and Iosevich in [arXiv:2610.42005](https://arxiv.org/abs/2610.42005) shows that a nonlinear complement can be necessary.

The proof splits by the contraction rank of the cubic moment tensor of $E$, which is 0, 3, 5, 6, 7, 8 or 9. Ranks zero and three reduce to a theorem on 64-point sets in eight dimensions (Theorem 3.1 of the paper). The other ranks use the classification of Boolean cubic forms by Khoruzhii, Gelß and Pokutta ([arXiv:2606.28473](https://arxiv.org/abs/2606.28473), data set [BCF10](https://doi.org/10.5281/zenodo.20773273)). Several steps are exact finite enumerations. The scripts below replay each of them on a CPU, and Lean 4 checks three auxiliary lemmas.

Status check on 28 November 2026: we searched aiXiv, arXiv, Zenodo, lit-watch, GitHub and the web with three phrasings each. There is no other proof of the 64-point case. The three preprints of Ferguson and Iosevich that the proof uses are at version 1.

## Files

| Path | Content |
|---|---|
| [`docs/proof.pdf`](docs/proof.pdf) ([source](docs/proof.md)) | The proof, written for mathematicians (32 pages) |
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf) ([source](docs/proof.zh-CN.md)) | Chinese copy of the proof |
| [aiXiv:2611.03171](https://aixiv.online/abs/2611.03171) | The proof on aiXiv, with its timestamp and hash |
| [`scripts/general.py`](scripts/general.py), [`scripts/quotient_cubics.py`](scripts/quotient_cubics.py) | §§4–6: the eight images, the graph lifts and the orthogonality bounds for Theorem 3.1 |
| [`scripts/affine_flat.py`](scripts/affine_flat.py) | §7.1: the planes and the maximal cliques for Proposition 7.1 |
| [`scripts/rank_five.py`](scripts/rank_five.py) | §8: the profiles and arrays at contraction rank five |
| [`scripts/cubic_orbits.py`](scripts/cubic_orbits.py) | §11: the screen of the 317 types and the certificates at contraction rank nine. With `--rank-six` it runs §9.2 |
| [`scripts/high_radical.py`](scripts/high_radical.py) | §10: the slice enumeration at contraction ranks seven and eight |
| `scripts/verify.py` | Shared bit helpers, and checks of the two published examples, Examples 2.8 and 3.3 |
| `scripts/*.cpp`, [`scripts/critical_weights.hpp`](scripts/critical_weights.hpp) | The inner loops in C++, which the Python scripts compile and run |
| [`scripts/cubic_catalogue.txt`](scripts/cubic_catalogue.txt) | Rows 1–348 of BCF10: the cubic forms of natural dimension at most nine |
| [`scripts/quotient_models.json`](scripts/quotient_models.json) | The eight images of Table 3 with their counts and the bounds of Table 5 |
| [`scripts/cubic_parity.json`](scripts/cubic_parity.json) | The parity certificates for rows 46, 52 and 64 in §11.2 |
| [`lean/`](lean/) | Lean 4 proofs of three lemmas. Each `*Statement.lean` file holds one frozen statement |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | Builds the Lean proofs and replays them in an independent kernel |
| [`docs/render.py`](docs/render.py) | Rebuilds both PDFs |

## Check

Run each command from the repository root. The scripts need Python 3.10 or later with the standard library only, and a C++20 compiler (`g++` or `clang++`, or set `CXX`). We used Python 3.13.12 and GCC 16.2.0 on Windows 11. Each script uses less than 1 GB of memory, and each stops with an error at the first count that differs from the paper.

Theorem 3.1, §§4–6, about 30 seconds:

```sh
python fuglede-f2-9/scripts/general.py
```

```text
Table 2: 1576, 46 and 7 cubic phases in rows 1, 2 and 5. Table 3: eight images B_0.
Image d878: 7,565,440 valid words, 0 remaining, 0 orbits, 0 bounds from Table 5.
Image edb86530: 2,190,976 valid words, 58,374 remaining, 12 orbits, 0 bounds from Table 5.
Image 80dadada: at most four orthogonal characters on B_0 (Lemma 4.2).
Image 8f2ad52a: 2,431,360 valid words, 12,288 remaining, 1 orbits, 0 bounds from Table 5.
Image 9ec4a26e: at most four orthogonal characters on B_0 (Lemma 4.2).
Image 5d52ada2ada2ada2: 1,188,992 valid words, 73,620 remaining, 55 orbits, 5 bounds from Table 5.
Image 8eee9c0c0666be2e: 1,187,200 valid words, 3,656 remaining, 16 orbits, 0 bounds from Table 5.
Image db44c9a653cceb84: 1,120,384 valid words, 72,091 remaining, 73 orbits, 8 bounds from Table 5.
157 orbits of 220,029 words: Lemma 6.1 settles 144 and Table 5 settles 13. No graph admits more than 36 mutually orthogonal characters.
```

Proposition 7.1, §7.1, under a second:

```sh
python fuglede-f2-9/scripts/affine_flat.py
```

```text
Four-flat: 40 planes, 2259 supports S, 79 up to permutations of the five coordinates.
Table 6: maximal cliques of 9, 9 and 15 planes. The masses exclude both seven-element cases.
```

Theorem 8.1, §8, under a second:

```sh
python fuglede-f2-9/scripts/rank_five.py
```

```text
Equal sheets (2,2): 10 profiles, 55 pairs, only the uniform pair remains.
Unequal sheets (1,3): 7462 arrays, only six cells of mass eight remain.
```

Theorem 9.1, §9.2, about 40 seconds:

```sh
python fuglede-f2-9/scripts/cubic_orbits.py --rank-six
```

```text
Forms with 0, 7 and 14 contractions of rank two: 268, 874, 750.
Table 7. At least 15 members of X in an affine four-flat: 12110281.
Proper affine span or a four-point hyperplane section: 7043081.
A three-dimensional space in the support of the transform: 159922164.
Uniform product of two four-point affine bases: 39.
Total: 179075565.
```

Theorem 10.1, §10, about one minute:

```sh
python fuglede-f2-9/scripts/high_radical.py
```

The output has two lines for each of the ten rows of Table 8 and ends with:

```text
Table 8, row 18, generator 0:
Full assignments 0, pass cuts 0, majority 0, 18 labels 0, 26 labels 0, 18-label arrays 0.
All critical models covered for contraction ranks seven and eight.
```

Theorem 11.1, §11, about 5 seconds:

```sh
python fuglede-f2-9/scripts/cubic_orbits.py
```

```text
317 types of natural dimension nine: 268 have Omega < 1024, 39 fail the weight subtraction, and the 10 rows of Table 9 remain.
Row 46: loss 30 exceeds margin 0.
Row 52: loss 28 exceeds margin 16.
Row 64: loss 30 exceeds margin 16.
Row 37: four disjoint bases of a row space of rank 28, 1536 truth tables.
1536 corrections, each with one 64-point fiber violating divisibility.
Row 41: four disjoint bases of a row space of rank 28, 1536 truth tables.
1536 corrections, each with one 64-point fiber violating divisibility.
Horizontal rank 0: 1 matrices, 1, 1, 1 survive.
Horizontal rank 1: 3969 matrices, 396, 12, 0 survive.
Horizontal rank 2: 15600 matrices, 36, 0, 0 survive.
Both terminal configurations use the zero matrix and exchange the two slices.
```

The two published examples, Examples 2.8 and 3.3, about a second. Download the authors' files [example.json](https://arxiv.org/src/2610.42005v1/anc/example.json) and [triply_even_both_fully_filtered_stress.json](https://arxiv.org/src/2610.30712v1/anc/code/binary/support/d9_size64_reductions/switching/triply_even_both_fully_filtered_stress.json) first. Without `--example-json` the script builds the first example from Table 1 of arXiv:2610.42005, and without `--pair-json` it skips Example 3.3.

```sh
python fuglede-f2-9/scripts/verify.py --example-json example.json --pair-json triply_even_both_fully_filtered_stress.json
```

```text
Example 2.8: all 2016 pairs of the spectrum are orthogonal, 512 complements, 0 of them subspaces.
Example 2.8: cubic 123 + 456, contraction rank six, G vanishes exactly on X.
Example 3.3: the span of 14, 98 and 290 gives all 512 points by unique sums.
```

The scripts read the stored rows of BCF10. To compare them with the original data, download `forms.npy` from [BCF10](https://doi.org/10.5281/zenodo.20773273) and add `--forms forms.npy` to `general.py`, `high_radical.py` or `cubic_orbits.py`.

## Lean

Lean 4 checks three lemmas of the proof. The rest of the proof has no Lean version. Theorem 1.1, the reductions and the case analysis exist only as proofs in the paper, and the scripts above check the enumerations.

| Lean theorem | Statement | Use in the paper |
|---|---|---|
| `FugledeNine.fourBitPacking` | A binary code of length four and minimum distance three has at most two words | Lemma 6.1 |
| `FugledeNine.walshRectangle` | Two rational orthogonal changes of basis of a nonzero four-by-four matrix give four nonzero corners | Lemma 9.2 |
| `FugledeNine.centeredMoment` | A function from 32 cells to the natural numbers with sum 32 and a value at least three has positive centered third moment | Lemma 10.2 |

The project pins Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4`. Install [elan](https://github.com/leanprover/elan), run `lake exe cache get` once in the repository root, and then run

```sh
python fuglede-f2-9/scripts/verify_lean.py
```

The script first checks the SHA-256 of the three statement files, so any change to a statement fails. It then builds the proofs and checks in the kernel export that each theorem has its frozen type. Finally the Nanoda kernel replays each theorem with all its dependencies, and it accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`. Each replay ends with `Checked N declarations with no errors`. With Mathlib already built, the script takes about 40 seconds and 4 GB of memory.

## Prior work

Ferguson and Iosevich proved Fuglede's conjecture in $\mathbb F_2^8$ ([arXiv:2610.30712](https://arxiv.org/abs/2610.30712), [arXiv:2610.36417](https://arxiv.org/abs/2610.36417)). In $\mathbb F_2^9$ they settled every size except 64, and for 64 points they proved tiling under further conditions. Their later preprint [arXiv:2610.42005](https://arxiv.org/abs/2610.42005) constructs a 64-point spectral tile in $\mathbb F_2^9$ without a subspace complement. [Goyal](https://github.com/dvgyl/math-and-theory) gave a related example with a Lean formalization. The proof uses six results of arXiv:2610.30712v1, listed in §1 of the paper.

## Rebuilding the PDFs

Install Pandoc, XeLaTeX and a Chinese font, then run `python fuglede-f2-9/docs/render.py`. The option `--font` selects the Chinese font, by default Microsoft YaHei.
