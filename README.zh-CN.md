# math-conjecture-blitz

[English](README.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24593180.svg)](https://doi.org/10.5281/zenodo.24593180)

这里收录近期数学论文中公开猜想的证明和反例。每个结果都附有能在普通电脑上运行的检查：有形式化证明的给出 Lean 4 代码，其余给出独立的验证脚本。

**作者：** Zexin Lin。数学工作由语言模型 GPT-6.2 Astra（OpenAI）、Claude Opus 5.5 和 Claude Opus 5.6（Anthropic）完成。每篇论文末尾写明了它们的用途，每个提交都把参与其中工作的模型列为共同作者。

## 结果

| 问题 | 结果 | 证明 | Lean 定理 | 检查 |
|---|---|---|---|---|
| [Zhan–Bie 猜想 1](zhan-bie-conjecture-1/README.zh-CN.md)：循环避型栈接 West 栈能排好的排列（[Integers 26 (2026) A15](https://math.colgate.edu/~integers/aa15/aa15.pdf)） | 已证明：个数是大 Schröder 数 $R_{n-1}$ | [论文](zhan-bie-conjecture-1/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03105) | `CyclicStack.ConjectureOne.zhan_bie_conjecture_one` | `python zhan-bie-conjecture-1/scripts/verify_lean.py --cache` |
| [Zhan–Bie 猜想 2](zhan-bie-conjecture-2/README.zh-CN.md)：连续循环栈最接近恒等排列的输出（[Integers 26 (2026) A15](https://math.colgate.edu/~integers/aa15/aa15.pdf)） | 已证明：最长公共前缀为 $\lfloor n/2\rfloor$，只有 $1,\ldots,m,n,\ldots,m+1$ 达到 | [论文](zhan-bie-conjecture-2/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03167) | — | `cd zhan-bie-conjecture-2 && python scripts/check_prefix.py` |
| [Hill–Luo–Trinh–Vindas-Meléndez 猜想 8.1](parking-polytope-magic-positivity/README.zh-CN.md)：广义停车函数多面体的 magic positivity（[arXiv:2607.15503](https://arxiv.org/abs/2607.15503)） | [Chan](https://aixiv.online/abs/2611.03093) 于 11 月 26 日 11:19 UTC 给出反例。[Schubr](https://doi.org/10.5281/zenodo.24575627) 于 27 日 02:50 UTC 证明了 3 至 13 维的正性及 14 维的全参数阈值。本文给出 $\mu_2$ 的独立精确复算、20 维族中 $k\ge2$ 的证明及 $\mathbf b\in\{1,2\}^n$ 的结果。 | [论文](parking-polytope-magic-positivity/docs/counterexample-zh.pdf) · [aiXiv](https://aixiv.online/abs/2611.03108) | — | `cd parking-polytope-magic-positivity && python scripts/verify.py` |
| [Alspach 猜想](alspach-strong-sequenceability/README.zh-CN.md)：每个有限交换群都是强可序列化的（[Electron. J. Combin. 32(1) (2025) #DS10v3，猜想 38](https://doi.org/10.37236/30)） | 部分结果：阶不超过 43 的全部交换群和 F₂⁶ 都是强可序列化的。至多含 12 个元素的集合和大集合（只差一个引用的引理）都可序列化。 | [论文](alspach-strong-sequenceability/docs/strong-sequencings-zh.pdf) · [aiXiv](https://aixiv.online/abs/2611.03107) | `GroupSequencing.smallSequenceable`、`GroupSequencing.cosetSequencing`、`GroupSequencing.deleteAtCut`、`BinaryFive.binaryFiveGroup`，以及其 README 列出的另外八个定理 | `cd alspach-strong-sequenceability && python scripts/replay.py`，以及[其 README 第 2 步](alspach-strong-sequenceability/README.zh-CN.md#怎样检验这些结果)的 C++ 搜索 |
| [九维二元向量空间中的 Fuglede 猜想](fuglede-f2-9/README.zh-CN.md)：$\mathbb F_2^9$ 的子集是谱集当且仅当它铺砌（[arXiv:2610.30712](https://arxiv.org/abs/2610.30712)，定理 1.2 留下的 64 点情形） | 已证明：每个 64 点谱集都铺砌，猜想在 $\mathbb F_2^9$ 中成立 | [论文](fuglede-f2-9/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03171) | 三个辅助引理：`FugledeNine.fourBitPacking`、`FugledeNine.walshRectangle`、`FugledeNine.centeredMoment` | `python fuglede-f2-9/scripts/general.py`，以及[其 README](fuglede-f2-9/README.zh-CN.md#检查) 中的其他命令 |
| [学习理论中的直和](direct-sum-dimensions/README.zh-CN.md)：直和 $\mathcal F\otimes\mathcal G$ 的 DS 维数和图维数怎样随 $\mathcal F$ 与 $\mathcal G$ 的维数增长（[Hanneke、Moran 和 Waknine，COLT 2024，公开问题 6](https://proceedings.mlr.press/v247/hanneke24c.html)） | 部分结果：$a\le b$ 时最大 DS 维数介于 $2a+b-6\sqrt a$ 与 $2a+b-1$ 之间，维数相等时常数为 3。最大图维数等于 Dudley 函数 $S(a,b)$，且 $4.770<\lim_k S(k,k)/k\le8.3826$。Natarajan 维数已由 Shmalo 和 Wang 解决，Littlestone 维数已由 Wang 解决。 | [论文](direct-sum-dimensions/docs/paper.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2612.08523) | `DirectSumDims.dsLowerTheorem` | `python direct-sum-dimensions/scripts/graph_bounds.py`，以及[其 README](direct-sum-dimensions/README.zh-CN.md#检查) 中的其他命令 |

## 目录结构

每个猜想一个文件夹，用猜想命名。文件夹里有 `README.md`、`docs/` 下的证明（英文为主，附中文副本）、`scripts/` 下的检查脚本，有形式化证明时另有 `lean/` 下的 Lean 源码。

所有 Lean 证明共用仓库根目录的一个 Lake 工程，锁定 Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4`。每个猜想在 `lakefile.toml` 里加一个库。

## 运行环境

- Python 3.10 或更高版本。脚本只用标准库。
- 部分文件夹要编译 C++ 程序（例如 Fuglede 猜想的检查和 Alspach 猜想的搜索），需要 C++20 编译器（`g++` 或 `clang++`）。
- Lean 证明需要安装 [elan](https://github.com/leanprover/elan)。各文件夹的 README 写明怎样取得已编译的 Mathlib 文件（`verify_lean.py --cache` 或 `lake exe cache get`）。

## 引用

见 [`CITATION.cff`](CITATION.cff)。GitHub 页面的 "Cite this repository" 也会显示它。

## 许可证

[MIT](LICENSE)。
