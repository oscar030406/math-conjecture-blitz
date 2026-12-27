# The largest sum-dominant subsets of an interval

A finite set $A$ of integers is sum-dominant if $|A+A|>|A-A|$. Chu proved that for $n\ge16$ the largest sum-dominant subsets of $\{0,1,\ldots,n-1\}$ have between $n-7$ and $n-4$ elements, and conjectured that they have exactly $n-7$ ([Integers 20 (2020) #A87, Conjecture 1.3](https://math.colgate.edu/~integers/u87/u87.pdf)). The arXiv versions of that paper ([arXiv:1906.03793](https://arxiv.org/abs/1906.03793)) state the conjecture for the subsets that contain $0$ and $n-1$. Zhi-Lin Zhang was the first to prove it, in both versions ([preprint of 7 October 2026](https://doi.org/10.5281/zenodo.23204248)). The GitHub repository [sniper](https://github.com/FlareZ123/sniper/tree/main/problems/chu-largest-mstd-subset) posted another proof on 15 December 2026, together with the four extremal sets and the order of growth below. The paper names two further proofs on GitHub.

**Result.**

- *Chu's conjecture.* The paper gives another proof. It also shows that for $n\ge19$ exactly four subsets with $n-7$ elements are sum-dominant, as sniper did before.
- *Larger differences.* For each $c\ge1$ there is an integer $r_c$ such that for $n\ge4r_c$ the largest subsets with $|A+A|-|A-A|\ge c$ have $n-r_c$ elements. The first values are $r_1=7$, $r_2=8$ and $r_c=3c+4$ for $3\le c\le25$. For $c\ge29$ this rule fails, because $r_c\le3c+3$. The values for $c\le6$ and the failure for large $c$ are also in sniper.
- *Order of growth.* The quotient $(r_c-c)/c^{3/4}$ has lower limit at least $\sqrt{8/3}\approx1.63$ and upper limit at most $2^{9/4}$. The upper bound and a lower bound of about $0.92$ were first proved in sniper.

**Paper.** [English](docs/paper.pdf), [Chinese](docs/paper.zh-CN.pdf), [aiXiv:2612.10713](https://aixiv.online/abs/2612.10713).

## Programs

```sh
# the finite cases of Chu's conjecture, the four extremal sets, and the examples in the paper
python scripts/check.py
# the lower bounds for r_c, by a search for pairs with |P| + |Q| <= 3c+3 and F(P, Q) >= c
g++ -O3 -std=c++20 -mpopcnt -mlzcnt -mbmi -mbmi2 -fopenmp -o threshold scripts/threshold.cpp
./threshold
```

`check.py` uses only the standard library, takes about 15 seconds and ends with `all checks passed`. `threshold` prints one line for each $c$, and every line must say `0 pairs`. Without arguments it covers $3\le c\le18$ and takes about 20 seconds on 24 threads. `./threshold 25` covers $3\le c\le25$ and takes about 6 hours. `./threshold 16 3 1` allows $|P|+|Q|\le3c+4$ and prints the numbers of pairs that attain $r_c$: 12 for $c=4$, 4 for $c=10$ and $c=16$, and 2 for each other $c$. Section 5.2 of the paper describes the search.

## Lean

The four statements are in [`lean/SumDominant/Statements.lean`](lean/SumDominant/Statements.lean).

| Theorem | Statement | In the paper |
|---|---|---|
| `SumDominant.pathTheorem` | If $A,B,M,T$ are finite subsets of an abelian group and $x+y\in M$ whenever $x\in A$, $y,z\in B$ and $x+y+z\in T$, then $2\sum_{x\in A}\lvert(x+B+B)\cap T\rvert\le\lvert M\rvert(\lvert M\rvert+\lvert A\rvert)$. | Lemma 6.1 |
| `SumDominant.lossTheorem` | If $r\ge1$, $n\ge4r$ and $A\subseteq\lbrace0,\ldots,n-1\rbrace$ misses at most $r$ elements, then $\delta=r-(\lvert A+A\rvert-\lvert A-A\rvert)$ satisfies $64(r-2\delta)^3\le9\delta^4$. | Proposition 6.2 |
| `SumDominant.constructionTheorem` | If $1\le r\le2b^4$ and $n\ge4r$, some subset that misses at most $r$ elements has $\lvert A+A\rvert-\lvert A-A\rvert\ge r-8b^3$. | Proposition 6.3 |
| `SumDominant.rangeTheorem` | If $c\ge29$ and $n\ge4(3c+3)$, some subset that misses at most $3c+3$ elements has $\lvert A+A\rvert-\lvert A-A\rvert\ge c$. | Proposition 5.3 |

The other results are proved only in the paper. Run `lake exe cache get` once in the repository root, and then:

```sh
python scripts/verify_lean.py
```

With Mathlib in place this takes about 40 seconds and 3 GB of memory. Each of the four replays ends with `Checked N declarations with no errors`.
