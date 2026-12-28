# Strong sequencings in finite abelian groups

A *sequencing* of a set $A$ of nonzero elements of an abelian group is an ordering of $A$ in which no block of consecutive terms sums to 0, except possibly the whole ordering. A finite abelian group $G$ is *strongly sequenceable* if every subset of $G\setminus\lbrace0\rbrace$ has a sequencing. Alspach and Kalinowski asked which groups are strongly sequenceable, and Ollis records the conjecture that every finite abelian group is ([Electron. J. Combin. 32(1) (2025), #DS10v3, Conjecture 38](https://doi.org/10.37236/30)).

**Result.** The conjecture holds for all elementary abelian 2-groups and for all sets of at least $2^{96}$ elements. It stays open in general. The paper proves:

| | Statement | Lean |
|---|---|---|
| Theorem A | Every set of nonzero vectors in a finite vector space over $\mathbb F_2$ has a sequencing. | two steps of the starting case: `GroupSequencing.BinaryLift.disjointEdges`, `GroupSequencing.BinaryLift.fiberPair` |
| Theorem B | Every finite set of at least $2^{96}$ nonzero elements of an abelian group has a sequencing. | none |
| Theorem C | A set of $n$ nonzero elements of an abelian group has a sequencing if it contains at least $\max\lbrace599,15\log_2n\rbrace$ elements whose subset sums are pairwise distinct. | none |
| Theorem D | Every abelian group of order at most 43 is strongly sequenceable. | $\mathbb F_2^5$ only: `BinaryFive.binaryFiveGroup`, `BinaryFive.sequenceableByExtensions` |
| Theorem E | Every set of at most 13 nonzero elements of an abelian group has a sequencing, and so does every set of 14 nonzero elements with sum 0. | sets of at most 7 elements: `GroupSequencing.smallSequenceable` |
| Theorem F | Every set of at most 22 nonzero vectors over $\mathbb F_3$ has a sequencing. | none |
| Theorem G | Let $A\subseteq(H\setminus\lbrace0\rbrace)\cup(c+H)$ for a subgroup $H$, where $c+H$ has order $q$ in $G/H$. If $A$ has $m$ elements in $c+H$ with $1\le m<q$ and fewer than $15\cdot2^{m-1}$ elements in $H$, then $A$ has an ordering in which every block, including the whole, has a nonzero sum. | whole theorem: `GroupSequencing.cosetSequencing`, and a larger bound under a hypothesis that Theorem E gives: `GroupSequencing.cosetSequencingOfSmall` |
| Theorem H | Take an ordering with sum 0 and pairwise distinct nonempty partial sums. Delete a term and start with the term after it. Then no block sums to 0. | whole theorem: `GroupSequencing.deleteAtCut` |
| Theorem I | If a homomorphism maps every element of $A$ to the same element of order $q\ge2$ and $\lvert A\rvert\le2q+1$, then $A$ has a sequencing. | one step: `GroupSequencing.cosetShortCheck` |
| Proposition J | If a set of $k$ nonzero elements has no sequencing, then some subset without one generates a subgroup of order at most $(k+1)^{(k+1)/2}/2^k$. | none |

With Theorem B and Proposition J, the conjecture holds in general if it holds for the groups of order at most $2^{47\cdot2^{96}+1}$. This bound is explicit but far too large for a search.

**Paper.** [English](docs/strong-sequencings.pdf), [Chinese](docs/strong-sequencings-zh.pdf). The English PDF is version 5 of [aiXiv:2611.03107](https://aixiv.online/abs/2611.03107). Versions 1 to 4 do not have Theorems A and C. Version 4 has Theorem B only without an explicit size and modulo one cited lemma, and Theorem A only for $\mathbb F_2^6$ and for at most 53 vectors.

**Earlier work.** Bedert, Bucić, Kravitz, Montgomery and Müyesser ($\mathbb F_2^n$), Nguyen, Tran and Vu, and Kuang and Wang treat sets that are larger than a constant that they do not compute, and Kuang and Wang treat sets with a large subset as in Theorem C. Section 1.1 of the paper compares the results. On 28 December 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web and, apart from the work cited in the paper, found no source for these results.

[Costa, Della Fiore, Fontana and Vena](https://arxiv.org/abs/2603.20961) state larger bounds than Theorem E: 20 elements for all sets and 22 for sets with sum 0. Section 14 of the paper describes four gaps in their public search code. The gaps concern the completeness of the search and do not show that the bounds are false.

## Lean

The statements are in the files `*Statement.lean` of [`lean/GroupSequencing/`](lean/GroupSequencing/).

```sh
python scripts/verify_lean.py --cache
```

The script builds the library and replays the nine theorems named above. The build takes about 25 minutes and up to 9 GB of memory, and the replay in Nanoda about 80 minutes more, on one core and with less than 5 GB. The option `--cache` first downloads the compiled Mathlib files.

## Programs

Start with this command. In about 10 seconds it checks the stored certificates for $\mathbb F_2^5$ and for sets of at most 7 elements, and the witnesses for the four gaps. The last line is `PASS`.

```sh
python scripts/replay.py
```

**Theorems A, B and C.** These commands check the finite computations and the numerical inequalities of the proofs. Each ends with `PASS`.

```sh
python scripts/check_binary_orders.py
python scripts/check_large_sets.py
python scripts/check_dense_sets.py
python scripts/check_dissociated.py
```

The searches need compiled programs. Run everything below in this directory and in one shell.

```sh
out=$(mktemp -d)
for name in brute_force_abelian check_group_orbits check_binary_sections \
            check_binary_lifts binary_six_orbits ternary_orders thirteen_search check_thirteen; do
  g++ -std=c++20 -O3 -march=native -pthread scripts/$name.cpp -o "$out/$name"
done
```

**Theorem A, segments in rows with 32 points.** About 15 seconds with 24 threads. The last line is `PASS`.

```sh
"$out/check_binary_sections" certificates/binary_five.json
```

**Theorem D, orders at most 32.** All subsets of all 55 groups, about 5 minutes with 24 threads. The first line compares the program with a Python reference on small groups. The log of a complete run is in `certificates/brute-force.txt`.

```sh
python scripts/brute_force_reference.py "$out/brute_force_abelian"
"$out/brute_force_abelian"
```

**Theorem D, orders 33 to 43.** One set from each orbit of the automorphism group. With 8 threads the orders 33 to 39 take about 6 minutes and the orders 40 to 43 about 95 minutes. The Python script compares the orbit counts with Burnside's lemma. The logs of a complete run are in `certificates/group-orbits.txt` and `certificates/group-orbits-40-43.txt`.

```sh
python scripts/check_group_orbits_reference.py --binary "$out/check_group_orbits"
"$out/check_group_orbits" 33 39 8 > "$out/33-39.txt"
for g in 2,18 3,12 6,6; do "$out/check_group_orbits" --group $g 8 >> "$out/33-39.txt"; done
python scripts/check_group_orbits_reference.py --log "$out/33-39.txt"
"$out/check_group_orbits" 40 43 8 > "$out/40-43.txt"
for g in 2,20 2,2,10; do "$out/check_group_orbits" --group $g 8 >> "$out/40-43.txt"; done
python scripts/check_group_orbits_reference.py --log "$out/40-43.txt" --min-order 40 --max-order 43
```

**Theorem D for $\mathbb F_2^5$ and sets of at most 7 elements.** The certificates built again from scratch. Both `cmp` commands print nothing.

```sh
python scripts/build_tree.py 7 "$out/universal-7.json"
cmp "$out/universal-7.json" certificates/universal-7.json
python scripts/binary_five_generate.py "$out/binary_five.json"
cmp "$out/binary_five.json" certificates/binary_five.json
```

**Theorem E.** The first loop writes the trees, about 340 MB in all, in about 65 minutes with 14 threads, almost all of it for 13 elements. Its output does not depend on the number of threads. The checker then takes about one minute with 6 threads, and its last line starts with `PASS`.

```sh
mkdir "$out/trees"
for k in 3 4 5 6 7 8 9 10 11 12 13; do "$out/thirteen_search" $k 14 "$out/trees"; done
"$out/check_thirteen" "$out/trees" 6
```

**Theorem F, and the starting case of Theorem A** ($\mathbb F_2^6$ and at most 53 vectors). About one minute together.

```sh
python scripts/check_binary_lifts.py --exe "$out/check_binary_lifts"
"$out/binary_six_orbits" 6 19 > "$out/six.txt"
python scripts/binary_six_burnside.py "$out/six.txt"
"$out/ternary_orders" 10 22
```

**The search code of Costa et al.** The witnesses for the four gaps are part of `replay.py`. This command also compares them with the original file, and it needs NumPy.

```sh
curl -fLsS https://zenodo.org/api/records/18997905/files/treeSearch.py/content -o "$out/treeSearch.py"
python scripts/check_search_gaps.py --source "$out/treeSearch.py"
```
