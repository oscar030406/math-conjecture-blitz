# Alspach's conjecture: strong sequencings in finite abelian groups

[中文版](README.zh-CN.md)

Author: Zexin Lin. Date: 27 November 2026.

Ollis records Alspach's conjecture as follows ([Electron. J. Combin. 32(1) (2025), #DS10v3, Conjecture 38, p. 31](https://doi.org/10.37236/30)): "Every finite abelian group is strongly sequenceable."
A finite abelian group G is strongly sequenceable if every subset A of G \ {0} has a sequencing.
A sequencing is an ordering of A in which no block of consecutive terms sums to 0, except possibly the whole ordering.

The proofs are in [docs/strong-sequencings.pdf](docs/strong-sequencings.pdf).
The Chinese copy [docs/strong-sequencings-zh.pdf](docs/strong-sequencings-zh.pdf) has the same content.
The English paper is also on aiXiv as [aiXiv:2611.03107](https://aixiv.online/abs/2611.03107), with its timestamp and hash.

## Results

- **Theorem A.** Every abelian group of order at most 32 is strongly sequenceable. For each of the 55 groups G, all 2^(n−1) subsets of G \ {0} have a sequencing. The survey of Ollis lists complete checks only for abelian groups of order at most 21. A computer search proves the theorem. For F₂⁵, the group that needs the most search steps, a second proof uses 686 representatives under GL(5,2) and a certificate.
- **Theorem B.** Let H be a subgroup of G, and let the coset c + H have order q in G/H. Suppose that A ⊆ (H \ {0}) ∪ (c + H) and that A has m elements in c + H, with 1 ≤ m < q. Suppose also that A has fewer than 15·2^(m−1) elements in H. Then A has an ordering in which every block, including the whole ordering, has a nonzero sum. The m coset elements can appear in any prescribed order.
- **Theorem C.** Let an ordering with sum 0 have pairwise distinct nonempty partial sums. Delete any one term, and rotate the rest so that the term after the deleted one comes first. Then no block of the result sums to 0. So a set with sum s ≠ 0 and −s ∉ A reduces to the zero-sum set A ∪ {−s}.
- **Section 7 of the PDF.** The public search code of Costa, Della Fiore, Fontana and Vena ([arXiv:2603.20961](https://arxiv.org/abs/2603.20961), Zenodo record 18997905) has four gaps. Each gap has an explicit witness. We did not check their bounds 20, 22 and 23 a second time.

The general conjecture stays open.
Nguyen, Tran and Vu ([arXiv:2610.40712](https://arxiv.org/abs/2610.40712)) and Kuang and Wang ([arXiv:2610.34424](https://arxiv.org/abs/2610.34424)) independently treat sets of size at least an absolute constant.
Each such set has an ordering with pairwise distinct nonempty partial sums.
In such an ordering a partial sum before the last one can be 0, so these results do not settle the conjecture for large sets.
With Theorem C, they leave only the large sets with s ≠ 0 and −s ∈ A.

| Result | Proof | Check |
|---|---|---|
| Theorem A | direct search of all subsets | `scripts/brute_force_abelian.cpp`, checked by `scripts/brute_force_reference.py` |
| Theorem A for F₂⁵, second proof | covering lemma and certificate | Lean `BinaryFive.sequenceableByExtensions`, `scripts/binary_five_verify.py` |
| Small sets (Lemma 4.1) | certificate | `scripts/check_tree.py` |
| Theorem B with t < 2^(m+1) | greedy and weaving lemmas | Lean `GroupSequencing.cosetSequencing` |
| Theorem B with t < 15·2^(m−1) | hand proof with Lemma 4.1 | examples in `scripts/coset_paths.py` |
| Theorem C | cycle and cut | Lean `GroupSequencing.deleteAtCut` |
| Section 7 | witnesses and a replay | `scripts/audit_source.py`, log `certificates/source-audit.txt` |

## How to check the results

Run each command in this directory.
Python 3.10 or later suffices for the Python checks, and they use only the standard library.
The C++ programs and the rebuilt certificates go to a new temporary directory, so the commands write nothing into the repository.

1. Check all certificates, the 2,016 sets in F₂⁶, the coset examples and the audit witnesses (about 10 seconds). The command also checks Tables 1 and 3 of the PDF against their logs. The last line starts with `PASS`.

   ```sh
   python scripts/replay.py
   ```

2. Prove Theorem A: search every subset of G \ {0} in each of the 55 abelian groups of order at most 32. The search takes about 5 minutes with 24 hardware threads. First, the script compares the program with a Python reference (about 25 seconds). It compares the list of groups, and the number of sequencings of every subset in the 9 groups of order 8 to 12. Each command ends with a line that starts with `PASS`. Apart from the seconds, the output of the search equals `certificates/brute-force.txt`.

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

5. Replay the public search algorithm for k = 3, …, 15 with exact arithmetic (about 1 minute). The output equals `certificates/source-audit.txt`.

   ```sh
   python -B -u scripts/audit_source.py --from-size 3 --through-size 15 --depth 7 --nodes 220000
   ```

6. Run the audit witnesses on the original Zenodo file. This step downloads `treeSearch.py` (12,868 bytes) and needs NumPy.

   ```powershell
   $sourceFile = Join-Path $env:TEMP 'group-sequencing-zenodo-18997905.py'
   curl.exe -fLsS 'https://zenodo.org/api/records/18997905/files/treeSearch.py/content' -o $sourceFile
   uv run --with numpy python scripts/replay.py --source $sourceFile
   ```

7. Build the Lean library in the Lake project at the repository root, and replay the three main theorems in the independent checker Nanoda. The script first checks that the five statement files match their recorded hashes and that each theorem proves exactly its statement. It uses Lean 4.35.0-rc4 and Mathlib `v4.35.0-rc4`, and it accepts only the axioms `propext`, `Classical.choice` and `Quot.sound`. On a fresh clone, add `--cache` to download the compiled Mathlib files first.

   ```sh
   python scripts/verify_lean.py
   ```

## Files

- `docs/strong-sequencings.tex` and `docs/strong-sequencings.pdf`: the proofs (English), with the preamble `docs/preamble-en.tex`.
- `docs/strong-sequencings-zh.tex` and `docs/strong-sequencings-zh.pdf`: the Chinese copy, with the preamble `docs/preamble-zh.tex`.
- `docs/brute-force-table.tex` and `docs/brute-force-table-zh.tex`: Table 1. The command `python scripts/brute_force_table.py` writes them from `certificates/brute-force.txt`, and `python scripts/replay.py` checks that they match.
- `docs/audit-table.tex` and `docs/audit-table-zh.tex`: Table 3. The command `python scripts/audit_table.py` writes them from `certificates/source-audit.txt`, and `python scripts/replay.py` checks that they match.
- `certificates/`: the certificate for F₂⁵, the certificates for sets of at most 7 elements, the log of the direct search and the audit log.
- `scripts/`: the checkers, the generators, the direct search with its Python reference, the audit scripts and the Lean check.
- `lean/GroupSequencing/`: the Lean files. Each `*Statement.lean` file holds a statement, and the file with the same name without `Statement` holds its proof. The library root is `lean/GroupSequencing.lean`.
