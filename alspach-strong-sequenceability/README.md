[中文版](README.zh-CN.md)

# Alspach's conjecture: strong sequencings in finite abelian groups

Author: Zexin Lin. Updated 28 November 2026.

Ollis records Alspach's conjecture as follows ([Electron. J. Combin. 32(1) (2025), #DS10v3, Conjecture 38, p. 31](https://doi.org/10.37236/30)): "Every finite abelian group is strongly sequenceable."
A finite abelian group G is strongly sequenceable if every subset A of $G\setminus\{0\}$ has a sequencing.
A sequencing is an ordering of A in which no block of consecutive terms sums to 0, except possibly the whole ordering.

## Unpublished results, 28 November 2026

Every abelian group of order at most 43 is strongly sequenceable. For orders 40 through 43 the computation covers all six group types, including $C_2\times C_2\times C_{10}$. A second implementation counts every orbit by Burnside's lemma. [Counts and proof](docs/orders40-43.md)

Every inverse-closed subset of a cyclic group has a strong ordering. Over an odd prime the same holds with at most two unpaired elements. With three, it suffices that the total lies outside the set or the unpaired elements form an arithmetic progression. A zero-sum set may have four unpaired elements. The two-coset construction also orders any inverse-closed set contained in two opposite cosets of a cyclic subgroup of an abelian group. [Inverse pairs](docs/inverse-pairs.md) · [Three and four unpaired elements](docs/three-unpaired.md) · [Two opposite cosets](docs/inverse-coset-lifts.md)

In $C_N$, multiply the set by any unit and add its least positive representatives as integers. If the sum is at most $2N$, there is a strong ordering. For sum $2N+s$ with $0<s<N$, it suffices that the representatives at most $s$ have sum at most $s$. An additional criterion covers arbitrarily large sums when the only multiple of $N$ attained by a nonempty proper subset is $N$. [Two-turn proof and signed version](docs/cyclic-two-turns.md) · [One attainable multiple](docs/one-target-circle.md) · [Small steps at total $2N+s$](docs/three-turn-minimum.md)

In the additive group of a prime field, the union of any three cosets of a multiplicative subgroup has a strong ordering. Any number of cosets works if the subgroup has index $d\le7$ or the prime satisfies $p\ge8d^5$. Over any finite field of order $Q\ge8d^5$, the construction can also prescribe the vertex cosets for any $t\ge4$ distinct step cosets. For every prime and every $t\ge4$, a subgroup of order at least $8t^6$ suffices for any union of $t$ cosets. The two-orbit result applies more generally to a cyclic automorphism group acting freely on the nonzero elements of a finite abelian group. [One to three cosets](docs/prime-multiplicative-cosets.md) · [Prescribed vertex cosets and small indices](docs/coset-polygons.md)

Every set of at most twelve distinct nonzero elements in a finite abelian group has a strong ordering. So does every zero-sum set of thirteen. The twelve-element proof uses the determinant spectrum in order 13, paths or integer heights in 28 quotients, and 117 integer coefficients for the last 110 distributions. It starts from the independent eleven-element proof. Costa et al. report the larger general bound of 20. The conjecture at all sizes remains open. [Twelve-element proof](docs/twelve-element-sets.md) · [Verification record](docs/verification-twelve.md) · [Eleven-element proof](docs/eleven-element-sets.md)

Every union of punctured lines through the origin in $\mathbb F_q^2$ has a strong ordering, for every prime power $q$. For $q>2$ the proof constructs a cycle using every prescribed step once. [Plane construction and example over seven elements](docs/plane-line-orderings.md)

Suppose a homomorphism maps all $n$ elements of a set to the same element of order $q\ge2$. The set has a strong ordering whenever $n\le\max\{2q+1,q(q^2-117)/320\}$. At $q=101$ the bound is 3,182. If $q\ge2^{100}$, every set in that coset has a strong ordering at every size. More generally the same conclusion holds if the possible zero-sum lengths join each prefix time to at most $n/2^{100}$ other times. [Cubic bound](docs/zero-block-lengths.md) · [All-size degree criterion](docs/sparse-length-forest.md)

Let a homomorphism split the given set into a nonempty part inside its kernel and a nonempty part outside. A weak order of the kernel part and a weak order of the multiset of outside images together give a strong order of the original set. A weak order requires distinct nonempty prefix sums. Outside images may repeat. If there is just one extra copy of one image, a strong order of the distinct images suffices. Consequently every subgroup that meets a smallest counterexample and misses part of it must leave at least two extra copies among the outside images. [Proof and example modulo 25](docs/weak-kernel.md)

If deleting at most three elements leaves a set with no nonempty zero-sum subset, the original set has a strong ordering at every size. After deleting $h$ elements it suffices that at least $2h^2+2h+1$ elements remain and form such a set. A local exchange lets a path avoid a specified vertex. [Proof, worked example and sharp two-target bound](docs/forbidden-prefixes.md)

If at least three elements lie in a subgroup and have a strong ordering there, three further elements outside it always extend to a strong ordering of the whole set. Four outside elements also work unless their images are four copies of a single nonzero element of order two. The quotient and the size of the subset inside the subgroup are unrestricted. [Three and four outside elements](docs/few-outside.md)

For every finite abelian group $P$ of odd prime-power order, all sets of 10, 11 or 12 distinct nonzero elements of $P\times C_2$ have strong orderings. Two constructions and 54 integer coefficients cover every distribution between the two cosets. [Index-two proof](docs/index-two-orders.md)

Every set of at most 22 nonzero vectors in $\mathbb F_3^r$ has a strong ordering in every dimension. In dimension four, the computation verifies orders of 13,622,716 projected multisets. Higher dimensions use a counting argument and an explicit ordering for a repeated pair. [Ternary proof](docs/ternary-orders.md)

Every ten-element subset of nonzero elements in a finite abelian $p$-group has a strong ordering. The result also holds at sizes 11 and 12 for every odd prime $p$. An integer coefficient test applies to every rank and exponent. These proofs are independent of the universal size bounds claimed in the 2026 search paper. [Coefficient proof](docs/primary-coefficients.md) · [Checks and their outputs](docs/verification-ternary-primary.md)

An inclusion-minimal counterexample of size $k$ generates a subgroup of order at most $D_k$, the maximum absolute determinant of a $k$ by $k$ binary matrix. Every family of proper zero-sum subsets that contains an interval from every ordering has full rational rank. The proof uses the integer-coordinate construction of Kravitz. [Subgroup bound](docs/minimal-obstructions.md)

Two disjoint sets with distinct subset sums inside each set always admit a strong ordering of their union. Three independent blocks suffice over any field for sets of at least 42 vectors. In any binary vector space there is a strong ordering at every size if at most four disjoint nonempty zero-sum subsets can be packed into the set. [Block constructions](docs/independent-blocks.md) · [Three-block bound and binary packing theorem](docs/binary-zero-packing.md)

Every subset of the 63 nonzero vectors of $\mathbb F_2^6$ has a strong ordering. In any dimension this holds for all sets of at most 53 distinct nonzero binary vectors. The lifting proof also orders sets in abelian 2-groups whose images satisfy the stated conditions at each level of the filtration by powers of two. A separate certificate bounds the failure probability of a random ordering of 21 vectors under a condition on their relations. [Binary lifting](docs/binary-lift.md) · [Probability certificate](docs/binary-intervals.md) · [Verification record](docs/verification-2026-11-28.md)

Jared Wilder previously reported sizes 21–28 for $C_{29}$, 21–30 for $C_{31}$, 21–36 for $C_{37}$, 21–40 for $C_{41}$ and 30–42 for $C_{43}$. His record combines these rows with the published general bound of 20. Our calculations cover every size independently for all five groups. Wilder's record dates to 11 September 2026 at 18:47:28 UTC. [Wilder's results at commit 5b1d424](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md)

## Unpublished results, 27 November 2026

Every sufficiently large subset has a strong sequencing. This includes nonzero total $s$ with $-s$ in the subset. The proof strengthens the local exchanges and the dense-subgroup construction of Nguyen, Tran and Vu. It uses the prescribed-endpoint construction in Appendix A of Bedert et al. The numerical threshold remains open. [Proof, Sections 1–3](docs/large-set-notes.md)

The finite search extends the group-order bound from 32 to 39. Every subset of at most $2q+1$ elements in a single coset of order $q\ge2$ has a strong sequencing. Any counterexample of size $k$ also occurs in a group of order at most $(3k^{k/2})^k$. The conjecture for all sizes remains open. [Proof, Sections 4–6](docs/large-set-notes.md) · [Checks and contributions](docs/verification-2026-11-27.md)

## The earlier paper

The proofs are in [docs/strong-sequencings.pdf](docs/strong-sequencings.pdf).
The Chinese copy [docs/strong-sequencings-zh.pdf](docs/strong-sequencings-zh.pdf) has the same content.
The English paper is also on aiXiv as [aiXiv:2611.03107](https://aixiv.online/abs/2611.03107), with its timestamp and hash.

## Results

- **Theorem A.** Every abelian group of order at most 32 is strongly sequenceable. For each of the 55 groups G, all 2^(n−1) subsets of $G\setminus\{0\}$ have a sequencing. The survey of Ollis lists complete checks only for abelian groups of order at most 21. A computer search proves the theorem. For F₂⁵, the group that needs the most search steps, a second proof uses 686 representatives under GL(5,2) and a certificate.
- **Theorem B.** Let H be a subgroup of G, and let the coset c + H have order q in G/H. Suppose that $A\subseteq (H\setminus\{0\})\cup(c+H)$ and that A has m elements in c + H, with 1 ≤ m < q. Suppose also that A has fewer than 15·2^(m−1) elements in H. Then A has an ordering in which every block, including the whole ordering, has a nonzero sum. The m coset elements can appear in any prescribed order.
- **Theorem C.** Let an ordering with sum 0 have pairwise distinct nonempty partial sums. Delete any one term, and rotate the rest so that the term after the deleted one comes first. Then no block of the result sums to 0. So a set with sum s ≠ 0 and $-s\notin A$ reduces to the zero-sum set $A\cup\{-s\}$.
- **Section 7 of the PDF.** The public search code of Costa, Della Fiore, Fontana and Vena ([arXiv:2603.20961](https://arxiv.org/abs/2603.20961), Zenodo record 18997905) has four gaps. Each gap has an explicit witness. We did not check their bounds 20, 22 and 23 a second time.

The paper left the large sets with nonzero sum s and −s in A as an open case. The two preprints it cites give distinct nonempty partial sums for large sets. Kuang and Wang also give strong sequencings under a lower bound on additive dimension. [Nguyen, Tran and Vu](https://arxiv.org/abs/2610.40712) · [Kuang and Wang](https://arxiv.org/abs/2610.34424)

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

2. Prove Theorem A: search every subset of $G\setminus\{0\}$ in each of the 55 abelian groups of order at most 32. The search takes about 5 minutes with 24 hardware threads. First, the script compares the program with a Python reference (about 25 seconds). It compares the list of groups, and the number of sequencings of every subset in the 9 groups of order 8 to 12. Each command ends with a line that starts with `PASS`. Apart from the seconds, the output of the search equals `certificates/brute-force.txt`.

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

7. Build the Lean library and replay the fourteen theorem exports in Nanoda. The verifier checks the fifteen statement files first. It uses Lean 4.35.0-rc4 and the matching Mathlib release. Nanoda allows only the axioms `propext`, `Classical.choice` and `Quot.sound`. A fresh clone can fetch the compiled dependencies with `--cache`.

   ```sh
   python scripts/verify_lean.py
   ```

8. Check the proof examples with Python 3.13 in less than one second. The bounded exchanges give 48/120. The coset check gives 66 cases for $q=5$. The three-block bound is 39511/39585.

   ```sh
   python -B scripts/check_proof_examples.py
   ```

9. Check all ten abelian groups of orders 33 through 39 on a CPU. The Python reference counts the orbits by Burnside's lemma. Every group gives a `PASS` line. The ten searches took about four minutes with 12 threads. For a quick check of the stored counts, run `python -B scripts/check_group_orbits_reference.py --log certificates/group-orbits.txt`.

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
   python -B scripts/check_group_orbits_reference.py --binary "$out/groups"
   "$out/groups" 33 39 12 > "$out/groups.txt"
   for factors in 2,18 3,12 6,6; do
     "$out/groups" --group "$factors" 12 >> "$out/groups.txt" || exit 1
   done
   python -B scripts/check_group_orbits_reference.py --log "$out/groups.txt"
   ```

The three new Lean theorems count possible prefix sets, justify appending the missing colour, and reduce the coset check to length $q$ when $m\le2q$. The probability estimates, the $2q+1$ case, the group-order bound and the finite searches use the written proofs or the scripts. [Verification record](docs/verification-2026-11-27.md)

10. Run the exact arithmetic for the probability bound in less than one second with Python 3.13. The last line reads `PASS: all five binary interval bounds`. Lean checks the binomial estimates for relation codes of dimension at most ten.

    ```sh
    python -B scripts/check_binary_intervals.py
    ```

11. Reproduce the two computations for the six-dimensional binary space. The Python driver uses the certified five-dimensional paths. Each finite search checks the witnesses it produces. The two searches take about 16 seconds in total. The final dense layer has 366180 representatives. The Burnside check counts the orbits independently. The new Lean proofs cover the greedy choice of edges and the two orientations of a pair. The proof that these operations give a strong ordering is in the binary lifting notes.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/check_binary_lifts.cpp -o "$out/lifts"
    python -B scripts/check_binary_lifts.py --exe "$out/lifts"
    g++ -std=c++17 -O3 -march=native scripts/binary_six_orbits.cpp -o "$out/dense"
    "$out/dense" 6 19 > "$out/dense.txt"
    python -B scripts/binary_six_burnside.py "$out/dense.txt"
    ```

12. Check the rank-four ternary calculation with a C++17 compiler that supports 128-bit unsigned integers. The CPU run takes about 30 seconds. The final line reports `distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1`. The program checks both independent counts for every size, pair count and kernel size.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ternary_orders.cpp -o "$out/ternary"
    "$out/ternary" 10 22
    ```

13. Recompute the integer coefficients on one CPU core with Python 3.13. The calculation takes about one minute. It prints each coefficient and ends with `PASS: coefficient gcds 1, 4, 8`. The proof notes give the ternary argument and the formal group argument. Check 7 lists the statements covered by Lean.

    ```sh
    python -B scripts/primary_coefficients.py
    ```

14. Recompute the 54 index-two coefficients with Python 3.13. The script also multiplies one polynomial directly and gives $-263$. It takes about three seconds. Its last line reads `PASS: 54 coefficients in 27 profiles`.

    ```sh
    python -B scripts/index_two_coefficients.py
    ```

15. Check the universal ten-element result on a CPU. The C++17 program counts generating multisets in eighteen quotient groups and checks each ordering or assignment it finds. The Python driver recomputes the integer coefficients for the remaining 43 distributions. The orbit weights add up to 20,114,359 labelled distributions. With Python 3.13 the check takes about six seconds after compilation and ends with `PASS: 18 quotients, 43 residual profiles, 51 integer coefficients`.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ten_quotient_profiles.cpp -o "$out/ten"
    python -B scripts/check_ten_sets.py --binary "$out/ten"
    ```

16. Check the universal eleven-element result on one CPU core. The same two programs now cover 5,117,787,240 labelled distributions. The check takes about twelve minutes and ends with `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients`.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=11 scripts/ten_quotient_profiles.cpp -o "$out/eleven"
    python -B scripts/check_ten_sets.py --size 11 --binary "$out/eleven"
    ```

17. Check the first 25 quotients and the integer certificates for twelve elements. The orbit weights sum to 17,402,190,661. The last line reads `PASS: 25 quotients, 110 residual profiles, 117 integer coefficients`. On one CPU core the quotient scan takes about six minutes.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=12 scripts/ten_quotient_profiles.cpp -o "$out/twelve"
    python -B scripts/check_ten_sets.py --size 12 --binary "$out/twelve"
    ```

18. Check the remaining prime quotients for twelve elements. Each of the three output lines ends in `open=0`. The 271 multiplicity patterns at each prime account for 619,054,830,105 labelled profiles in total. The run takes about eight minutes on one core with a C++17 compiler.

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/twelve_large_quotients.cpp -o "$out/large"
    "$out/large"
    ```

19. Check the integer matrices and boundaries in the two length criteria. Python takes about half a second. It tests 76,450 pairs of equations and 273,003 triples, then prints `PASS: 312 distinct masks and the degree bound D <= n/2^100`.

    ~~~sh
    python -B scripts/check_zero_lengths.py
    ~~~

20. Check the exact probability and the table in the binary packing argument. Python prints `PASS 40 margins, minimum 3` in under one second.

    ~~~sh
    python -B scripts/check_packing.py
    ~~~

21. Check the finite parameters of the plane construction. The analytic proof treats all larger fields. In about two seconds Python prints `PASS 22 fields, 742 (q,t) pairs, 160106 gap profiles`.

    ~~~sh
    python -B scripts/plane_line_orderings.py
    ~~~

22. Replay the weak kernel and quotient construction on every pair of admissible input words in seven cyclic quotients. Python prints `PASS: 9016 lifts over seven cyclic quotients and the C25 example` in under one second.

    ~~~sh
    python -B scripts/check_weak_lift.py
    ~~~

Lean checks the selection of elements within fibers, the adjacent swap that avoids a vertex, and uniqueness for the two unknown entries in a pair of subset equations. The notes and computations supply the group reductions, integer coefficients, probability estimates and structural arguments. [Fiber assignment](docs/fiber-choices.md) · [Adjacent swap](lean/GroupSequencing/AvoidVertexStatement.lean) · [Two subset equations](lean/GroupSequencing/TwoSubsetStatement.lean) · [Outputs of checks 19–22](docs/verification-structures.md)

23. Compute the cyclotomic remainders and coefficient gcds for subgroup orders 2 through 287. Python 3.13 takes under one second. The last line is `PASS: 286 subgroup orders and both C61 classes`.

    ~~~sh
    python -B scripts/check_multiplicative_cosets.py
    ~~~

24. Check the remaining prime-field cases at indices up to seven. Python 3.13 takes under one second and prints `PASS 7050 polygons and 4 direct words`. Lean checks that scaling nonzero vertices with distinct $m$-th powers gives distinct vertices throughout the cycle. The character estimates and the integer calculation are proved in the notes. [Formal statement](lean/GroupSequencing/ScalarPolygonStatement.lean) · [Certificate table](docs/coset-polygons.md#numerical-bounds-and-small-indices)

    ~~~sh
    python -B scripts/check_coset_patterns.py
    ~~~

25. Run the constructors for inverse pairs. The script checks every proper interval of each output word. The first four counts for moduli 2 through 19 are 2,026, 11,780, 1,590 and 33,414. For primes 7, 11 and 13 the last four counts are 1,144, 510, 116 and 348, with overlap between criteria. Python 3.13 takes under one second. Lean proves that the two lists of reflected vertices are disjoint and have no repetitions. The signs, placements of missing steps and final deletions are proved in the notes. [Formal statement](lean/GroupSequencing/ReflectedPathStatement.lean) · [Construction](docs/inverse-pairs.md)

    ~~~sh
    python -B scripts/check_inverse_pairs.py
    ~~~

26. Check the cyclic sum criteria on a CPU. Python tests all 3,015 eligible positive sets for $N\le14$ and all 4,297 signed pairs for $N\le11$, then checks the one-target and small-step cases for $N\le15$. These give 2,417 one-target cases and 2,327 small-step cases. The final line counts 704 gap constructions and 939 expansions. Python 3.13 takes under one second. [Proof and examples](docs/three-turn-minimum.md)

    ~~~sh
    python -B scripts/check_two_turns.py
    ~~~

27. Check the six abelian groups of orders 40 through 43 with a C++17 compiler and Python 3.13. Each checked representative has an ordering whose prefix sums are tested directly. The Python command prints six matching Burnside counts. The run took 48 minutes using 16 CPU threads. To check the recorded counts alone, give the last command the file `certificates/group-orbits-40-43.txt`. [Count for each group](docs/orders40-43.md)

    ~~~sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
    "$out/groups" 40 43 16 > "$out/orders.txt" || exit 1
    for factors in 2,20 2,2,10; do
      "$out/groups" --group "$factors" 16 >> "$out/orders.txt" || exit 1
    done
    python -B scripts/check_group_orbits_reference.py --log "$out/orders.txt" --min-order 40 --max-order 43
    ~~~

## Files

- `docs/strong-sequencings.tex` and `docs/strong-sequencings.pdf`: the proofs (English), with the preamble `docs/preamble-en.tex`.
- `docs/strong-sequencings-zh.tex` and `docs/strong-sequencings-zh.pdf`: the Chinese copy, with the preamble `docs/preamble-zh.tex`.
- `docs/brute-force-table.tex` and `docs/brute-force-table-zh.tex`: Table 1. The command `python scripts/brute_force_table.py` writes them from `certificates/brute-force.txt`, and `python scripts/replay.py` checks that they match.
- `docs/audit-table.tex` and `docs/audit-table-zh.tex`: Table 3. The command `python scripts/audit_table.py` writes them from `certificates/source-audit.txt`, and `python scripts/replay.py` checks that they match.
- `certificates/`: the certificate for F₂⁵, the certificates for sets of at most 7 elements, the log of the direct search and the audit log.
- `scripts/`: the checkers, the generators, the direct search with its Python reference, the audit scripts and the Lean check.
- `lean/GroupSequencing/`: the Lean files. Each `*Statement.lean` file holds a statement, and the file with the same name without `Statement` holds its proof. The library root is `lean/GroupSequencing.lean`.
