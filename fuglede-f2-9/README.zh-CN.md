# 九维二元向量空间中的 Fuglede 猜想

[English](README.md)

设 $E\subset\mathbb F_2^9$ 非空。若存在集合 $T$，使 $\mathbb F_2^9$ 的每个点都恰好以一种方式写成 $e+t$，其中 $e\in E$，$t\in T$，则称 $E$ *铺砌*。若某组特征 $x\mapsto(-1)^{\lambda\cdot x}$ 构成 $E$ 上复函数空间的正交基，则称 $E$ 为*谱集*。这个群中的 Fuglede 猜想断言：谱集恰好是铺砌集。Ferguson 和 Iosevich（[arXiv:2610.30712](https://arxiv.org/abs/2610.30712)，定理 1.2）证明了每个铺砌集都是谱集，也证明了点数不是 64 的谱集都铺砌。

**结果。** $\mathbb F_2^9$ 中每个 64 点谱集都铺砌。结合 Ferguson 和 Iosevich 的定理，$\mathbb F_2^9$ 的非空子集是谱集当且仅当它铺砌。因此 Fuglede 猜想在 $\mathbb F_2^9$ 中成立。若 $E$ 上所有线性取值字的重量都是 8 的倍数，则某个三维子空间是 $E$ 的补集。Ferguson 和 Iosevich 在 [arXiv:2610.42005](https://arxiv.org/abs/2610.42005) 中给出的例子说明，补集有时必须是非线性的。

证明按 $E$ 的三次矩张量的收缩秩分情形，收缩秩只能是 0、3、5、6、7、8 或 9。秩 0 和秩 3 归结为八维空间中关于 64 点集的一个定理（论文的定理 3.1）。其余的秩用到 Khoruzhii、Gelß 和 Pokutta 对布尔三次型的分类（[arXiv:2606.28473](https://arxiv.org/abs/2606.28473)，数据集 [BCF10](https://doi.org/10.5281/zenodo.20773273)）。证明中有几步是精确的有限枚举。下面的脚本在 CPU 上重放每一步枚举，Lean 4 检查三个辅助引理。

现状检索（2026 年 11 月 28 日）：我们在 aiXiv、arXiv、Zenodo、lit-watch、GitHub 和网页上各用三种说法检索，没有找到 64 点情形的其他证明。证明用到的 Ferguson 和 Iosevich 的三篇预印本仍是第 1 版。

## 文件

| 路径 | 内容 |
|---|---|
| [`docs/proof.pdf`](docs/proof.pdf)（[源文件](docs/proof.md)） | 证明，供数学家阅读（32 页） |
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf)（[源文件](docs/proof.zh-CN.md)） | 证明的中文版 |
| [aiXiv:2611.03171](https://aixiv.online/abs/2611.03171) | aiXiv 上的英文版证明，带时间戳和哈希 |
| [`scripts/general.py`](scripts/general.py)、[`scripts/quotient_cubics.py`](scripts/quotient_cubics.py) | 第 4–6 节：定理 3.1 用到的八个像、图提升和正交界 |
| [`scripts/affine_flat.py`](scripts/affine_flat.py) | 第 7.1 节：命题 7.1 用到的平面和极大团 |
| [`scripts/rank_five.py`](scripts/rank_five.py) | 第 8 节：收缩秩 5 的轮廓和数组 |
| [`scripts/cubic_orbits.py`](scripts/cubic_orbits.py) | 第 11 节：317 类的筛选和收缩秩 9 的证书。加 `--rank-six` 时运行第 9.2 节 |
| [`scripts/high_radical.py`](scripts/high_radical.py) | 第 10 节：收缩秩 7 和 8 的切片枚举 |
| `scripts/verify.py` | 共用的位运算函数，以及两个已发表例子（例 2.8 和例 3.3）的检查 |
| `scripts/*.cpp`、[`scripts/critical_weights.hpp`](scripts/critical_weights.hpp) | C++ 写的内层循环，由 Python 脚本编译并运行 |
| [`scripts/cubic_catalogue.txt`](scripts/cubic_catalogue.txt) | BCF10 的第 1–348 行，即自然维数不超过 9 的三次型 |
| [`scripts/quotient_models.json`](scripts/quotient_models.json) | 表 3 的八个像、它们的计数和表 5 的界 |
| [`scripts/cubic_parity.json`](scripts/cubic_parity.json) | 第 11.2 节中第 46、52、64 行的奇偶证书 |
| [`lean/`](lean/) | 三个引理的 Lean 4 证明。每个 `*Statement.lean` 文件存放一条冻结的命题 |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | 构建 Lean 证明，并在独立的内核中重放 |
| [`docs/render.py`](docs/render.py) | 重新生成两个 PDF |

## 检查

在仓库根目录运行下面的命令。脚本需要 Python 3.10 或更高版本（只用标准库），还需要一个 C++20 编译器（`g++` 或 `clang++`，也可以设置 `CXX`）。我们在 Windows 11 上用 Python 3.13.12 和 GCC 16.2.0 运行。每个脚本的内存占用都低于 1 GB。任何一个计数和论文不符时，脚本报错并停止。

定理 3.1，第 4–6 节，约 30 秒：

```sh
python fuglede-f2-9/scripts/general.py
```

```text
Table 2: 1576, 46 and 7 cubic phases in rows 1, 2 and 5. Table 3: eight images B_0.
Image d878: 7,565,440 valid words, 0 remaining, 0 orbits, 0 bounds from Table 5.
Image edb86530: 2,190,976 valid words, 58,374 remaining, 12 orbits, 0 bounds from Table 5.
Image 80dadada: at most four orthogonal characters on B_0 (Lemma 4.2).
Image 8f2ad52a: 2,431,360 valid words, 12,288 remaining, 1 orbits, 0 bounds from Table 5.
Image 9ec4a26e: at most four orthogonal characters on B_0 (Lemma 4.2).
Image 5d52ada2ada2ada2: 1,188,992 valid words, 73,620 remaining, 55 orbits, 5 bounds from Table 5.
Image 8eee9c0c0666be2e: 1,187,200 valid words, 3,656 remaining, 16 orbits, 0 bounds from Table 5.
Image db44c9a653cceb84: 1,120,384 valid words, 72,091 remaining, 73 orbits, 8 bounds from Table 5.
157 orbits of 220,029 words: Lemma 6.1 settles 144 and Table 5 settles 13. No graph admits more than 36 mutually orthogonal characters.
```

命题 7.1，第 7.1 节，不到 1 秒：

```sh
python fuglede-f2-9/scripts/affine_flat.py
```

```text
Four-flat: 40 planes, 2259 supports S, 79 up to permutations of the five coordinates.
Table 6: maximal cliques of 9, 9 and 15 planes. The masses exclude both seven-element cases.
```

定理 8.1，第 8 节，不到 1 秒：

```sh
python fuglede-f2-9/scripts/rank_five.py
```

```text
Equal sheets (2,2): 10 profiles, 55 pairs, only the uniform pair remains.
Unequal sheets (1,3): 7462 arrays, only six cells of mass eight remain.
```

定理 9.1，第 9.2 节，约 40 秒：

```sh
python fuglede-f2-9/scripts/cubic_orbits.py --rank-six
```

```text
Forms with 0, 7 and 14 contractions of rank two: 268, 874, 750.
Table 7. At least 15 members of X in an affine four-flat: 12110281.
Proper affine span or a four-point hyperplane section: 7043081.
A three-dimensional space in the support of the transform: 159922164.
Uniform product of two four-point affine bases: 39.
Total: 179075565.
```

定理 10.1，第 10 节，约 1 分钟：

```sh
python fuglede-f2-9/scripts/high_radical.py
```

表 8 的十行各对应两行输出，最后几行是：

```text
Table 8, row 18, generator 0:
Full assignments 0, pass cuts 0, majority 0, 18 labels 0, 26 labels 0, 18-label arrays 0.
All critical models covered for contraction ranks seven and eight.
```

定理 11.1，第 11 节，约 5 秒：

```sh
python fuglede-f2-9/scripts/cubic_orbits.py
```

```text
317 types of natural dimension nine: 268 have Omega < 1024, 39 fail the weight subtraction, and the 10 rows of Table 9 remain.
Row 46: loss 30 exceeds margin 0.
Row 52: loss 28 exceeds margin 16.
Row 64: loss 30 exceeds margin 16.
Row 37: four disjoint bases of a row space of rank 28, 1536 truth tables.
1536 corrections, each with one 64-point fiber violating divisibility.
Row 41: four disjoint bases of a row space of rank 28, 1536 truth tables.
1536 corrections, each with one 64-point fiber violating divisibility.
Horizontal rank 0: 1 matrices, 1, 1, 1 survive.
Horizontal rank 1: 3969 matrices, 396, 12, 0 survive.
Horizontal rank 2: 15600 matrices, 36, 0, 0 survive.
Both terminal configurations use the zero matrix and exchange the two slices.
```

两个已发表的例子（例 2.8 和例 3.3），约 1 秒。先下载作者的文件 [example.json](https://arxiv.org/src/2610.42005v1/anc/example.json) 和 [triply_even_both_fully_filtered_stress.json](https://arxiv.org/src/2610.30712v1/anc/code/binary/support/d9_size64_reductions/switching/triply_even_both_fully_filtered_stress.json)。不加 `--example-json` 时，脚本按 arXiv:2610.42005 的表 1 构造第一个例子。不加 `--pair-json` 时，脚本跳过例 3.3。

```sh
python fuglede-f2-9/scripts/verify.py --example-json example.json --pair-json triply_even_both_fully_filtered_stress.json
```

```text
Example 2.8: all 2016 pairs of the spectrum are orthogonal, 512 complements, 0 of them subspaces.
Example 2.8: cubic 123 + 456, contraction rank six, G vanishes exactly on X.
Example 3.3: the span of 14, 98 and 290 gives all 512 points by unique sums.
```

脚本读取仓库里存放的 BCF10 各行。要和原始数据比对，从 [BCF10](https://doi.org/10.5281/zenodo.20773273) 下载 `forms.npy`，再给 `general.py`、`high_radical.py` 或 `cubic_orbits.py` 加上 `--forms forms.npy`。

## Lean

Lean 4 检查证明中的三个引理。证明的其余部分没有 Lean 版本：定理 1.1、各步归约和分情形论证只有论文中的证明，枚举由上面的脚本检查。

| Lean 定理 | 命题 | 论文中的位置 |
|---|---|---|
| `FugledeNine.fourBitPacking` | 长度为 4、最小距离为 3 的二元码至多有两个码字 | 引理 6.1 |
| `FugledeNine.walshRectangle` | 对非零的 4×4 有理矩阵做两次有理正交基变换，得到四个非零角 | 引理 9.2 |
| `FugledeNine.centeredMoment` | 从 32 个格子到自然数的函数，和为 32 且有一个值不小于 3 时，其中心三阶矩为正 | 引理 10.2 |

项目固定使用 Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4`。安装 [elan](https://github.com/leanprover/elan)，在仓库根目录运行一次 `lake exe cache get`，然后运行

```sh
python fuglede-f2-9/scripts/verify_lean.py
```

脚本先检查三个命题文件的 SHA-256，命题有任何改动都会失败。接着它构建证明，并在内核导出中检查每个定理的类型是冻结的命题。最后 Nanoda 内核重放每个定理及其全部依赖，只接受 `propext`、`Classical.choice` 和 `Quot.sound` 三个公理。每次重放以 `Checked N declarations with no errors` 结束。Mathlib 已经构建好时，脚本约需 40 秒和 4 GB 内存。

## 已有工作

Ferguson 和 Iosevich 证明了 Fuglede 猜想在 $\mathbb F_2^8$ 中成立（[arXiv:2610.30712](https://arxiv.org/abs/2610.30712)、[arXiv:2610.36417](https://arxiv.org/abs/2610.36417)）。在 $\mathbb F_2^9$ 中，他们解决了 64 以外的所有点数，并在附加条件下证明了 64 点谱集铺砌。他们后来的预印本 [arXiv:2610.42005](https://arxiv.org/abs/2610.42005) 构造了 $\mathbb F_2^9$ 中一个没有子空间补集的 64 点谱铺砌集。[Goyal](https://github.com/dvgyl/math-and-theory) 给出了一个相关的例子，并附有 Lean 形式化。证明用到 arXiv:2610.30712v1 的六个结果，论文第 1 节逐条列出。

## 重新生成 PDF

安装 Pandoc、XeLaTeX 和一种中文字体，然后运行 `python fuglede-f2-9/docs/render.py`。选项 `--font` 指定中文字体，默认是 Microsoft YaHei。
