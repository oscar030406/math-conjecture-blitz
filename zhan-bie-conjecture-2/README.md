# Zhan–Bie Conjecture 2

[中文](README.zh-CN.md)

Zhan and Bie studied the consecutive cyclic stack $\underline{s}_{[123]}$. It pops its top entry whenever the incoming letter and the two top entries would form one of the consecutive patterns $123$, $231$, $312$. Put $m=\lfloor n/2\rfloor$ and $y_n=1,\ldots,m,n,n-1,\ldots,m+1$. Their Conjecture 2 ([Integers 26 (2026) A15](https://math.colgate.edu/~integers/aa15/aa15.pdf)) states that no other output of length $n$ shares as long a prefix with the identity as $y_n$.

**Result.** The conjecture holds for every $n\ge1$. For $n\ge3$ every output begins with at most $m$ letters of the identity, and only $y_n$ reaches $m$. The proof also lists the inputs of $y_n$: one for even $n$, and $m+1$ for odd $n$. These counts are Zhan–Bie Conjectures 3 and 4, which the Omega Institute proved first, with a Lean proof, in [the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing).

Status check on 27 November 2026, in aiXiv, arXiv, Zenodo, GitHub, lit-watch and a web search: there is no proof of Conjecture 2. Besides the Omega Institute repository, [facebookresearch/atlas-lean](https://github.com/facebookresearch/atlas-lean) formalizes Theorems 3 and 4 of Zhan and Bie, which are not conjectures.

## Files

| Path | Content |
|---|---|
| [`docs/proof.pdf`](docs/proof.pdf) ([source](docs/proof.md)) | The proof, written for mathematicians (4 pages) |
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf) ([source](docs/proof.zh-CN.md)) | Chinese copy of the proof |
| [aiXiv:2611.03167](https://aixiv.online/abs/2611.03167) | The proof on aiXiv, with its timestamp and hash |
| [`scripts/check_prefix.py`](scripts/check_prefix.py) | Exhaustive check of Theorems 1 and 2 for $3\le n\le10$ |
| [`docs/render.py`](docs/render.py) | Rebuilds both PDFs |

## Check

Run in this folder with Python 3.10 or later (standard library only). It takes about 10 seconds.

```sh
python scripts/check_prefix.py
```

Expected output, from `n=3` to `n=10`, ending with:

```text
n=9: longest prefix 4, unique output 1 2 3 4 9 8 7 6 5, 5 input(s)
n=10: longest prefix 5, unique output 1 2 3 4 5 10 9 8 7 6, 1 input(s)
PASS
```

There is no Lean proof of Conjecture 2 yet.

## Rebuilding the PDFs

`python docs/render.py` needs Pandoc, XeLaTeX and a CJK font for the Chinese copy (default `Microsoft YaHei`, change it with `--font`).
