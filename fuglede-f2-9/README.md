# Fuglede's conjecture in the nine-dimensional binary vector space

A nonempty set $E\subset\mathbb F_2^9$ *tiles* if translates of $E$ partition $\mathbb F_2^9$. It is *spectral* if some set of characters forms an orthogonal basis of the complex functions on $E$. Fuglede's conjecture in this group says that the spectral sets are exactly the tiles. Ferguson and Iosevich ([arXiv:2610.30712](https://arxiv.org/abs/2610.30712), Theorem 1.2) proved that every tile is spectral and that every spectral set tiles unless it has 64 points.

**Result.** Every 64-point spectral set in $\mathbb F_2^9$ tiles. With the theorem of Ferguson and Iosevich, Fuglede's conjecture holds in $\mathbb F_2^9$.

**Paper.** [English](docs/proof.pdf), [Chinese](docs/proof.zh-CN.pdf), [aiXiv:2611.03171](https://aixiv.online/abs/2611.03171).

The proof uses six results of arXiv:2610.30712v1, listed in §1 of the paper, and the classification of Boolean cubic forms by Khoruzhii, Gelß and Pokutta ([arXiv:2606.28473](https://arxiv.org/abs/2606.28473)). On 28 November 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web and found no other proof of the 64-point case.

## Lean

Lean checks three auxiliary lemmas. The main theorem, the reductions and the case analysis are proved only in the paper.

| Lean theorem | Statement | Used in |
|---|---|---|
| `FugledeNine.fourBitPacking` | A binary code of length four and minimum distance three has at most two words. | Lemma 6.1 |
| `FugledeNine.walshRectangle` | Two rational orthogonal changes of basis of a nonzero four-by-four matrix give four nonzero corners. | Lemma 9.2 |
| `FugledeNine.centeredMoment` | A function from 32 cells to the natural numbers with sum 32 and a value of at least three has a positive centered third moment. | Lemma 10.2 |

The statements are in the files `*Statement.lean` of [`lean/FugledeNine/`](lean/FugledeNine/). Run `lake exe cache get` once in the repository root, and then:

```sh
python scripts/verify_lean.py
```

With Mathlib in place this takes about 40 seconds and 4 GB of memory. Each of the three replays ends with `Checked N declarations with no errors`.

## Programs

Several steps of the proof are finite enumerations. These scripts repeat them and stop with an error at the first count that differs from the paper. They compile the C++ files in `scripts/` themselves, with the compiler named in `CXX` if it is set. Each needs less than 1 GB of memory.

| Command | Part of the proof | Time |
|---|---|---|
| `python scripts/general.py` | Theorem 3.1 (§§4–6) | 30 s |
| `python scripts/affine_flat.py` | Proposition 7.1 (§7.1) | 1 s |
| `python scripts/rank_five.py` | Theorem 8.1 (§8) | 1 s |
| `python scripts/cubic_orbits.py --rank-six` | Theorem 9.1 (§9.2) | 40 s |
| `python scripts/high_radical.py` | Theorem 10.1 (§10) | 1 min |
| `python scripts/cubic_orbits.py` | Theorem 11.1 (§11) | 10 s |
| `python scripts/verify.py` | Example 2.8 | 1 s |

Two optional comparisons use files published by other authors:

- The cubic forms in `scripts/cubic_catalogue.txt` are rows 1–348 of the data set [BCF10](https://doi.org/10.5281/zenodo.20773273). To compare them with the original, download its `forms.npy` and add `--forms forms.npy` to `general.py`, `high_radical.py` or `cubic_orbits.py`.
- `verify.py` takes [example.json](https://arxiv.org/src/2610.42005v1/anc/example.json) with `--example-json` to compare Example 2.8, and [this file](https://arxiv.org/src/2610.30712v1/anc/code/binary/support/d9_size64_reductions/switching/triply_even_both_fully_filtered_stress.json) with `--pair-json` to check Example 3.3.
