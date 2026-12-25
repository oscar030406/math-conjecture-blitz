# Strong sequencings in finite abelian groups

A *sequencing* of a set $A$ of nonzero elements of an abelian group is an ordering of $A$ in which no block of consecutive terms sums to 0, except possibly the whole ordering. A finite abelian group $G$ is *strongly sequenceable* if every subset of $G\setminus\lbrace0\rbrace$ has a sequencing. Alspach and Kalinowski asked which groups are strongly sequenceable, and Ollis records the conjecture that every finite abelian group is ([Electron. J. Combin. 32(1) (2025), #DS10v3, Conjecture 38](https://doi.org/10.37236/30)).

**Result.** The conjecture stays open in general. The paper proves these cases and tools:

| | Statement | Lean |
|---|---|---|
| Theorem A | Every abelian group of order at most 43 is strongly sequenceable. | $\mathbb F_2^5$ only: `BinaryFive.binaryFiveGroup`, `BinaryFive.sequenceableByExtensions` |
| Theorem B | Let $A\subseteq(H\setminus\lbrace0\rbrace)\cup(c+H)$ for a subgroup $H$, where $c+H$ has order $q$ in $G/H$. If $A$ has $m$ elements in $c+H$ with $1\le m<q$ and fewer than $15\cdot2^{m-1}$ elements in $H$, then $A$ has an ordering in which every block, including the whole, has a nonzero sum. | whole theorem: `GroupSequencing.cosetSequencing` |
| Theorem C | Take an ordering with sum 0 and pairwise distinct nonempty partial sums. Delete a term and start with the term after it. Then no block sums to 0. | whole theorem: `GroupSequencing.deleteAtCut` |
| Theorem D | There is an absolute constant $N_0$ such that every subset of $G\setminus\lbrace0\rbrace$ with at least $N_0$ elements has a sequencing. | two steps: `GroupSequencing.card_reachablePrefixes`, `GroupSequencing.appendDistinctPrefixSums` |
| Theorem E | If a homomorphism maps every element of $A$ to the same element of order $q\ge2$ and $\lvert A\rvert\le2q+1$, then $A$ has a sequencing. | one step: `GroupSequencing.cosetShortCheck` |
| Proposition F | If a set of $k$ nonzero elements has no sequencing, then some subset without one generates a subgroup of order at most $(k+1)^{(k+1)/2}/2^k$. | none |
| Theorem G | Every set of at most 13 nonzero elements of an abelian group has a sequencing, and so does every set of 14 nonzero elements with sum 0. | sets of at most 7 elements: `GroupSequencing.smallSequenceable` |
| Theorem H | $\mathbb F_2^6$ is strongly sequenceable, and every set of at most 53 nonzero vectors over $\mathbb F_2$ has a sequencing. | two steps: `GroupSequencing.BinaryLift.disjointEdges`, `GroupSequencing.BinaryLift.fiberPair` |
| Theorem I | Every set of at most 22 nonzero vectors over $\mathbb F_3$ has a sequencing. | none |

Theorem D uses Lemma A.1 of [Bedert, Bucić, Kravitz, Montgomery and Müyesser](https://arxiv.org/abs/2508.18254) and the proofs of [Nguyen, Tran and Vu](https://arxiv.org/abs/2610.40712), which I did not check again. The constant $N_0$ is not explicit.

The proof of Theorem G labels the elements of a minimal set without a sequencing and follows a finite tree of orderings. Each node of the tree assumes some integer relations among the elements. Its ordering is a sequencing unless one of a few further relations holds, and then the first of these relations that holds leads to a child. A search program writes one tree for each of the 68 cases with at most 13 elements, and a separate program checks the trees.

With Theorem G, Theorem B also holds with fewer than $27\cdot2^{m-1}$ elements in $H$. In Lean, `GroupSequencing.cosetSequencingOfSmall` proves the bound $(2r+1)\cdot2^{m-1}$ for every $r\ge2$ under the hypothesis that all sets of at most $r$ nonzero elements have a sequencing. Theorem G gives this hypothesis for $r=13$.

[Costa, Della Fiore, Fontana and Vena](https://arxiv.org/abs/2603.20961) state larger bounds than Theorem G: 20 elements for all sets and 22 for sets with sum 0. Section 13 of the paper describes four gaps in their public search code. The gaps concern the completeness of the search and do not show that the bounds are false.

**Paper.** [English](docs/strong-sequencings.pdf), [Chinese](docs/strong-sequencings-zh.pdf). The English PDF is version 4 of [aiXiv:2611.03107](https://aixiv.online/abs/2611.03107), of 25 December 2026. Version 1 has only Theorem A up to order 32, Theorems B and C, and the four gaps. Versions 2 and 3 prove Theorem G for 12 elements with results of Alspach and Liversidge and of Brent, Orrick, Osborn and Zimmermann.

**Earlier work.** Before this paper, Rao and Simnitt checked the cyclic groups of order at most 31 and at most 41 by computer. Alspach and Liversidge proved the case of at most 9 elements. Sections 1.1 and 3.2 of the paper compare the results in detail. On 28 November 2026, and again on 25 December 2026 for Theorem G, I searched aiXiv, arXiv, Zenodo, GitHub and the web and, apart from the work cited in the paper, found no source for these results.

## Lean

The statements are in the files `*Statement.lean` of [`lean/GroupSequencing/`](lean/GroupSequencing/).

```sh
python scripts/verify_lean.py --cache
```

The script builds the library and replays the eleven theorems named above. The build takes about 25 minutes and up to 9 GB of memory, and the replay in Nanoda about 80 minutes more, on one core and with less than 5 GB. The option `--cache` first downloads the compiled Mathlib files.

## Programs

Start with this command. In about 10 seconds it checks the stored certificates for $\mathbb F_2^5$ and for sets of at most 7 elements, the examples, and the two tables that come from stored logs. The last line starts with `PASS`.

```sh
python scripts/replay.py
```

The searches need compiled programs. Run everything below in this directory and in one shell.

```sh
out=$(mktemp -d)
for name in brute_force_abelian check_group_orbits binary_five_orbit_counts \
            check_binary_lifts binary_six_orbits ternary_orders thirteen_search check_thirteen; do
  g++ -std=c++20 -O3 -march=native -pthread scripts/$name.cpp -o "$out/$name"
done
```

**Theorem A, orders at most 32.** All subsets of all 55 groups, about 5 minutes with 24 threads. The first line compares the program with a Python reference on small groups.

```sh
python scripts/brute_force_reference.py "$out/brute_force_abelian"
"$out/brute_force_abelian"
```

**Theorem A, orders 33 to 43.** One set from each orbit of the automorphism group. With 8 threads the orders 33 to 39 take about 6 minutes and the orders 40 to 43 about 95 minutes. The Python script compares the orbit counts with Burnside's lemma. The logs of a complete run are in `certificates/group-orbits.txt` and `certificates/group-orbits-40-43.txt`.

```sh
python scripts/check_group_orbits_reference.py --binary "$out/check_group_orbits"
"$out/check_group_orbits" 33 39 8 > "$out/33-39.txt"
for g in 2,18 3,12 6,6; do "$out/check_group_orbits" --group $g 8 >> "$out/33-39.txt"; done
python scripts/check_group_orbits_reference.py --log "$out/33-39.txt"
"$out/check_group_orbits" 40 43 8 > "$out/40-43.txt"
for g in 2,20 2,2,10; do "$out/check_group_orbits" --group $g 8 >> "$out/40-43.txt"; done
python scripts/check_group_orbits_reference.py --log "$out/40-43.txt" --min-order 40 --max-order 43
```

**Theorem A for $\mathbb F_2^5$ and sets of at most 7 elements.** Orbit counts for Table 2, and the certificates built again from scratch. Both `cmp` commands print nothing.

```sh
"$out/binary_five_orbit_counts"
python scripts/build_tree.py 7 "$out/universal-7.json"
cmp "$out/universal-7.json" certificates/universal-7.json
python scripts/binary_five_generate.py "$out/binary_five.json"
cmp "$out/binary_five.json" certificates/binary_five.json
```

**Theorem G.** The first loop writes the trees, about 340 MB in all, in about 65 minutes with 14 threads, almost all of it for 13 elements. Its output does not depend on the number of threads. The checker then takes about one minute with 6 threads, and its last line starts with `PASS`.

```sh
mkdir "$out/trees"
for k in 3 4 5 6 7 8 9 10 11 12 13; do "$out/thirteen_search" $k 14 "$out/trees"; done
"$out/check_thirteen" "$out/trees" 6
```

**Theorems H and I.** About one minute together.

```sh
python scripts/check_binary_lifts.py --exe "$out/check_binary_lifts"
"$out/binary_six_orbits" 6 19 > "$out/six.txt"
python scripts/binary_six_burnside.py "$out/six.txt"
"$out/ternary_orders" 10 22
```

**Examples and the search code of Costa et al.** The second command replays their algorithm in exact arithmetic for $3\le k\le15$ in less than a minute and prints `certificates/source-audit.txt`. The last one tests the witnesses on their original file and needs NumPy.

```sh
python scripts/check_proof_examples.py
python scripts/audit_source.py --from-size 3 --through-size 15 --depth 7 --nodes 220000
curl -fLsS https://zenodo.org/api/records/18997905/files/treeSearch.py/content -o "$out/treeSearch.py"
python scripts/replay.py --source "$out/treeSearch.py"
```
