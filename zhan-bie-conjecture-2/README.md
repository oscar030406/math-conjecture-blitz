# Zhan–Bie Conjecture 2

The consecutive cyclic stack $\underline{s}_{[123]}$ of Zhan and Bie pops its top entry whenever the incoming letter and the two top entries would form one of the consecutive patterns $123$, $231$, $312$. Put $m=\lfloor n/2\rfloor$ and $y_n=1,\ldots,m,n,n-1,\ldots,m+1$. They conjectured that no other output of length $n$ shares as long a prefix with the identity as $y_n$ ([Integers 26 (2026) A15, Conjecture 2](https://math.colgate.edu/~integers/aa15/aa15.pdf)).

**Result.** The conjecture holds for every $n\ge1$. For $n\ge3$ every output begins with at most $m$ letters of the identity, and only $y_n$ reaches $m$. The paper also finds all inputs that give $y_n$: one for even $n$ and $m+1$ for odd $n$. These two counts are Conjectures 3 and 4 of Zhan and Bie, which the [Omega Institute](https://github.com/the-omega-institute/trureturing) proved first, with a Lean proof.

**Paper.** [English](docs/proof.pdf), [Chinese](docs/proof.zh-CN.pdf), [aiXiv:2611.03167](https://aixiv.online/abs/2611.03167). On 27 November 2026 I searched aiXiv, arXiv, Zenodo, GitHub and the web and found no earlier proof of Conjecture 2.

There is no Lean proof of Conjecture 2.

## Program

```sh
python scripts/check_prefix.py
```

The script runs the stack on all $n!$ permutations for $3\le n\le10$ and checks both theorems of the paper. It takes about 10 seconds and ends with:

```text
n=10: longest prefix 5, unique output 1 2 3 4 5 10 9 8 7 6, 1 input(s)
PASS
```
