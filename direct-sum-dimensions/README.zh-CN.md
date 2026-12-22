# 直和的 DS 维数与图维数

[English](README.md)

两个概念类 $\mathcal F$ 和 $\mathcal G$ 的直和（direct sum）$\mathcal F\otimes\mathcal G$，由所有形如 $(x,x')\mapsto(f(x),g(x'))$ 的函数组成，其中 $f\in\mathcal F$，$g\in\mathcal G$。学习直和，就是同时预测两个任务的标签。Hanneke、Moran 和 Waknine（[COLT 2024，PMLR 247，开放问题 6](https://proceedings.mlr.press/v247/hanneke24c.html)，也是 [arXiv:2403.10889v3](https://arxiv.org/abs/2403.10889v3) 的开放问题 7）问：$\mathcal F\otimes\mathcal G$ 的图维数、Natarajan 维数、Littlestone 维数和 Daniely–Shalev-Shwartz 维数（Daniely–Shalev-Shwartz dimension, DS dimension）如何随 $\mathcal F$ 和 $\mathcal G$ 的维数变化。Natarajan 维数和 Littlestone 维数的精确公式已在 2026 年 12 月给出（Shmalo，Wang）。这个文件夹确定了 DS 维数的首项，并把图维数归结为 Dudley 的一个经典函数。

**结果。**

- *DS 维数。* 记 $M(a,b)$ 为 $\mathrm{DS}(\mathcal F)\le a$、$\mathrm{DS}(\mathcal G)\le b$ 时 $\mathcal F\otimes\mathcal G$ 的 DS 维数的最大值。对所有整数 $1\le a\le b$，有 $2a+b-6\sqrt a\le M(a,b)\le 2a+b-1$。上界属于 Wang，下界是新的，来自论文定理 3.5 的显式构造，Lean 4 检查了这一构造。因此 $M(d,d)/d\to3$，此前的构造只达到 $2.5d$。
- *图维数。* 图维数分别不超过 $a$ 和 $b$ 时，$\mathcal F\otimes\mathcal G$ 的图维数的最大值等于 Dudley 的 $S(a,b)$，即 VC 维数分别不超过 $a$ 和 $b$ 的两个集族的两两交集所能达到的最大 VC 维数。极限 $\sigma=\lim_k S(k,k)/k$ 存在，且 $4.770<\sigma\le8.3826$。此外，对每个 $k\ge1$ 都有 $S(k,k)\le8.3826\,k$。Dudley 的界给出的是 $3.5\le\sigma\le9.089$。

2026 年 12 月 22 日的现状检索：用八个短语检索了 aiXiv、arXiv 和 Zenodo，用 "DS dimension direct sum"、"graph dimension product classes" 和 "VC dimension of intersections of two classes" 三种说法检索了几个文献数据库，用三种说法检索了 GitHub 的仓库和代码，又用三种说法做了网页检索。截至该日，没有发现别的工作给出 DS 维数的常数 3，也没有发现别的工作给出常数 $\sigma$ 的界。

## 文件

| 路径 | 内容 |
|---|---|
| [`docs/paper.pdf`](docs/paper.pdf)（[源文件](docs/paper.md)） | 论文，写给数学工作者（18 页） |
| [`docs/paper.zh-CN.pdf`](docs/paper.zh-CN.pdf)（[源文件](docs/paper.zh-CN.md)） | 论文的中文版 |
| [aiXiv:2612.08523](https://aixiv.online/abs/2612.08523) | aiXiv 上的英文版论文，带时间戳和哈希 |
| [`scripts/ds_construction.cpp`](scripts/ds_construction.cpp) | 第 3.2 节：对小参数穷举检查构造 |
| [`scripts/graph_bounds.py`](scripts/graph_bounds.py) | 第 4 节：定理 4.3 和定理 4.4 的常数 |
| [`scripts/graph_bounds.cpp`](scripts/graph_bounds.cpp) | 第 4 节：由另行编写的第二个程序计算同样的常数 |
| [`lean/`](lean/) | 定理 3.5 的 Lean 4 证明。定理 3.5 的形式化陈述在 [`lean/DirectSumDims/Statements.lean`](lean/DirectSumDims/Statements.lean) |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | 构建 Lean 证明，并在独立内核中重放 |
| [`docs/render.py`](docs/render.py) | 重新生成两份 PDF |

## 检查

每条命令都在仓库根目录运行。脚本只需要 Python 3.10 或更高版本的标准库，以及一个 C++20 编译器。我们用的是 Windows 11 上的 Python 3.13.12 和 GCC 16.2.0。每个程序占用的内存都不到 100 MB。

小参数下第 3.2 节的构造，约 2 秒。第一部分用穷举算出单个因子的 DS 维数，与引理 3.3 比较。第二部分不用证书，算出在定理 3.5 的各步移动下封闭的最大着色对集合，再检查所得伪立方体在 $3k$ 个乘积点上的每一步移动。只要有一个值和论文不符，程序就报错退出。

```sh
g++ -O2 -std=c++20 -o ds_construction direct-sum-dimensions/scripts/ds_construction.cpp
./ds_construction
```

```text
Part 1: DS dimension of the class F (Lemma 3.3)
  k = 3, phi = 2, ell = 4: DS(F) = 4, bound k + phi - 1 = 4
  k = 3, phi = 3, ell = 3: DS(F) = 5, bound k + phi - 1 = 5
  k = 4, phi = 2, ell = 7: DS(F) = 5, bound k + phi - 1 = 5
  k = 4, phi = 3, ell = 5: DS(F) = 6, bound k + phi - 1 = 6
  k = 5, phi = 5, ell = 2: DS(F) = 9, bound k + phi - 1 = 9
Part 2: pseudo-cube on the 3k product points (Theorem 3.5)
  k = 5, phi = 5, ell = 2 (h = 2): |R| = 956, so F (x) F DS-shatters 15 points; DS(F) = 9
  k = 5, phi = 5, ell = 3 (h = 2): |R| = 58544, so F (x) F DS-shatters 15 points; DS(F) = 9
  k = 6, phi = 6, ell = 2 (h = 3): |R| = 3963, so F (x) F DS-shatters 18 points; DS(F) = 11
all checks passed
```

第 4 节的常数，Python 约 1 秒：

```sh
python direct-sum-dimensions/scripts/graph_bounds.py
```

```text
lower bound: alpha = 0.212, delta = 0.136, eta = 0.0001, 6520 grid densities, largest cost c = 0.0712469 at u = 0.6094 (I = 0.064581, s = 0.53350), alpha + delta + c = 0.4192469, so sigma >= 4.7705
upper bound: least theta = 0.1192953, so S(k, k) <= 8.3826 k; at theta = 1/8.3826 the inequality fails at u = 0.5220 by 2.89e-06
```

第二个程序算出同样的常数，不到 1 秒：

```sh
g++ -O2 -o graph_bounds direct-sum-dimensions/scripts/graph_bounds.cpp
./graph_bounds
```

```text
lower: 6520 grid densities, largest cost 0.0712469 at u = 0.6094 (I = 0.064581, s = 0.53350), total 0.4192469 -> sigma >= 4.7705
upper: least theta = 0.1192953 -> S(k,k) <= 8.3826 k; at theta = 1/8.3826, u = 0.522 the gap is 2.89e-06
```

## Lean

Lean 4 检查了 DS 维数下界背后的构造。

| Lean 定理 | 陈述 | 在论文中的位置 |
|---|---|---|
| `DirectSumDims.dsLowerTheorem` | 对整数 $h>0$、$k<h(\varphi-h)$ 和任意 $e\ge0$，存在有限类 $\mathcal F$ 和 $\mathcal G$，它们 DS 打散的集合分别不超过 $k+\varphi-1$ 和 $k+\varphi-1+e$ 个点，而它们的直和 DS 打散 $3k+e$ 个点 | 定理 3.5 |

论文的其余部分没有 Lean 版本。引理 3.1 和命题 3.2（Wang 的上界）、定理 1.1 中的算术以及第 4 节只有论文中的证明，第 4 节的常数由上面的程序计算。

项目固定使用 Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4`。先安装 [elan](https://github.com/leanprover/elan)，在仓库根目录运行一次 `lake exe cache get`，然后运行

```sh
python direct-sum-dimensions/scripts/verify_lean.py
```

脚本先把陈述文件和存好的哈希值比较，陈述有任何改动，脚本都会停下。接着构建证明，并在内核导出中确认 `dsLowerTheorem` 的类型就是 `Statements.lean` 中定义的 `DSLowerStatement`。最后由 Nanoda 内核连同全部依赖重放这个定理，只接受 `propext`、`Classical.choice` 和 `Quot.sound` 三个公理。重放以 `Checked 7145 declarations with no errors` 结束。Mathlib 已构建好时，在空闲的机器上脚本约需 20 秒和 2 GB 内存。

## 已有工作

- Shmalo（[Zenodo 10.5281/zenodo.24712737](https://doi.org/10.5281/zenodo.24712737)，2026 年 12 月 1 日）给出了直和的 Natarajan 维数的精确公式。他的另一份记录（[Zenodo 10.5281/zenodo.24720212](https://doi.org/10.5281/zenodo.24720212)，2026 年 12 月 1 日）证明了 DS 维数的紧下界 $\max(a,b,a+b-2)$，否定了 Hanneke、Moran 和 Waknine 给出的下界 $a+b-1$，并给出约为 $2(a+b)$ 的上界。
- Omar（[GitHub，文件夹 `hanneke-moran-waknine-colt2024-direct-sums`](https://github.com/omar7550/ml-optimization-frontiers)，2026 年 12 月 7 日）把直和的图维数归结为二元类的交，对图维数之和为 $D$ 的 $r$ 个类给出上界 $2D\log_2(3r)$，证明 $a=b=1$ 时最大值为 3，并证明最小列表长度可乘。
- Wang（[GitHub，`papers/01_direct_sums_learning_theory.pdf`](https://github.com/Lixiaoyiao/learning-theory-lean)，2026 年 12 月 10 日）给出了 Natarajan 维数和 Littlestone 维数的精确公式、DS 维数的上界 $\min(2a+b-1,a+2b-1)$ 以及达到 $a+b+\lfloor\min(a,b)/2\rfloor$ 的构造、$M(1,b)=b+1$ 和 $M(2,b)=b+3$ 这两个值，还给出了图维数不超过 $a+b$ 的常数倍的界。
- Dewasurendra（[Zenodo 10.5281/zenodo.21881509](https://doi.org/10.5281/zenodo.21881509)，2026 年 8 月 11 日）否定了 Hanneke、Moran 和 Waknine 给出的 Littlestone 维数可加性。
- Dudley（Saint-Flour 讲义，1984 年，MaPhySto 讲义，1999 年）定义了 $S(a,b)$，给出了它的计数上界，并证明 $S(1,k)\le2k+1$，且 $k\le3$ 时取等号。

## 重新生成 PDF

安装 Pandoc、XeLaTeX 和一种中文字体，然后运行 `python direct-sum-dimensions/docs/render.py`。选项 `--font` 指定中文字体，默认是 Microsoft YaHei。
