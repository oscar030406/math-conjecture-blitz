# The largest sum-dominant subsets of an interval

A finite set $A$ of integers is sum-dominant if $|A+A|>|A-A|$. Chu proved that for $n\ge16$ the largest sum-dominant subsets of $\{0,1,\ldots,n-1\}$ have between $n-7$ and $n-4$ elements, and conjectured that they have exactly $n-7$ ([Integers 20 (2020) #A87, Conjecture 1.3](https://math.colgate.edu/~integers/u87/u87.pdf)). The arXiv versions of that paper ([arXiv:1906.03793](https://arxiv.org/abs/1906.03793)) state the conjecture for the subsets that contain $0$ and $n-1$.

**Result.** Zhi-Lin Zhang was the first to prove the conjecture, in both versions ([preprint of 7 October 2026](https://doi.org/10.5281/zenodo.23204248)). The paper here gives a second proof: for $n\ge16$ no subset of $\{0,1,\ldots,n-1\}$ that misses at most six elements is sum-dominant, and Chu's set with $n-7$ elements contains $0$ and $n-1$. It also shows that for $n\ge19$ exactly four subsets with $n-7$ elements are sum-dominant. The proof shows that when $A$ misses few elements, the difference $|A+A|-|A-A|$ depends only on the missing elements near the two ends. So for $n\ge4r$ its largest value over the sets that miss at most $r$ elements is a number $G(r)$ that does not depend on $n$. For each $c\ge1$, the largest subsets with $|A+A|-|A-A|\ge c$ then have $n-r_c$ elements once $n\ge4r_c$, where $r_c$ is the least $r$ with $G(r)\ge c$. The paper proves $c\le r_c\le3c+4$ and computes $r_1,\ldots,r_{10}=7,8,13,16,19,22,25,28,31,34$.

**Paper.** [English](docs/paper.pdf), [Chinese](docs/paper.zh-CN.pdf), [aiXiv:2612.10713](https://aixiv.online/abs/2612.10713). Version 2 of the paper does not cite Zhang's proof.

There is no Lean proof. The two programs below check the finite parts of the proof: the value $G(6)=0$, the four extremal pairs for $r=7$, the cases $16\le n\le23$ and Table 1.

## Programs

```sh
python scripts/check.py
g++ -O2 -std=c++20 -o fringe_table scripts/fringe_table.cpp
./fringe_table
```

`check.py` uses only the standard library, takes about 10 seconds and ends with `all checks passed`. `fringe_table` takes about two minutes. It prints Table 1 of the paper, which goes up to $r=34$, the least $r$ with $G(r)\ge c$ for $c\le10$, and the counts of sum-dominant sets with $n-7$ elements for $16\le n\le30$, ending with:

```text
16 <= n <= 23: no sum-dominant set misses at most 6 elements
sum-dominant sets missing exactly 7 elements, n = 16, ..., 30: 6 10 8 4 4 4 4 4 4 4 4 4 4 4 4
for 19 <= n <= 30 they are the four sets of Corollary 3.2
```

`./fringe_table 30` stops the table at $r=30$ and takes about 10 seconds. Both programs stop with an error at the first value that differs from the paper.
