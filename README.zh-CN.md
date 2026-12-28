# math-conjecture-blitz

[English](README.md) · [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24593180.svg)](https://doi.org/10.5281/zenodo.24593180)

这里放八个组合与离散数学公开问题的论文、Lean 4 证明和验证程序。其中四个问题在这里解决，两个有部分结果。另外两个猜想已由别人先解决，这里的论文在此之上作了补充。

| 问题 | 论文证了什么 | 论文 | 机器核对了什么 |
|---|---|---|---|
| [Zhan–Bie 猜想 1](zhan-bie-conjecture-1/)：先过一只避开循环模式的栈，再过 West 栈，哪些排列能排好（[出处](https://math.colgate.edu/~integers/aa15/aa15.pdf)） | **已证明。** 对每个 $n\ge1$，能排好的长度为 $n$ 的排列有 $R_{n-1}$ 个，$R$ 是大 Schröder 数。 | [PDF](zhan-bie-conjecture-1/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03105) | Lean：整个猜想。 |
| [Zhan–Bie 猜想 2](zhan-bie-conjecture-2/)：连续循环栈的哪个输出最接近恒等排列（[出处](https://math.colgate.edu/~integers/aa15/aa15.pdf)） | **已证明。** 当 $n\ge3$ 时，输出和恒等排列至多有前 $m=\lfloor n/2\rfloor$ 个字母相同，只有 $1,\ldots,m,n,\ldots,m+1$ 达到 $m$。 | [PDF](zhan-bie-conjecture-2/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03167) | 没有 Lean 证明。程序对 $3\le n\le10$ 检查了全部排列。 |
| [$\mathbb F_2^9$ 中的 Fuglede 猜想](fuglede-f2-9/)：谱集恰好就是能平移铺砌的集合（[出处](https://arxiv.org/abs/2610.30712)） | **已证明。** 每个 64 点谱集都能铺砌。其余情形由 Ferguson 和 Iosevich 解决，所以猜想在 $\mathbb F_2^9$ 中成立。 | [PDF](fuglede-f2-9/docs/proof.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2611.03171) | 程序：证明中的有限枚举。Lean：三个辅助引理。 |
| [Chu 关于和占优集的猜想](largest-sum-dominant-subset/)：$\lbrace0,\ldots,n-1\rbrace$ 中满足 $\lvert A+A\rvert>\lvert A-A\rvert$ 的最大子集 $A$ 有 $n-7$ 个元素（[出处](https://math.colgate.edu/~integers/u87/u87.pdf)，猜想 1.3） | **[Zhang](https://doi.org/10.5281/zenodo.23204248) 最先证明。** 我给出另一个证明。对每个 $c\ge1$，只要 $n\ge4r_c$，满足 $\lvert A+A\rvert-\lvert A-A\rvert\ge c$ 的最大子集就有 $n-r_c$ 个元素。仓库 [sniper](https://github.com/FlareZ123/sniper) 最先证明了 $r_c-c$ 的阶是 $c^{3/4}$。我把下界常数从约 $0.92$ 提高到 $\sqrt{8/3}\approx1.63$，并证明当 $3\le c\le25$ 时 $r_c=3c+4$。 | [PDF](largest-sum-dominant-subset/docs/paper.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2612.10713) | Lean：得出 $c^{3/4}$ 这个阶的上下界，以及 $c\ge29$ 时 $r_c\le3c+3$。程序：Chu 猜想的有限情形，以及 $r_1,\ldots,r_{25}$ 的值。 |
| [Salas–Sokal 猜想 5.5 和 5.6](gkp-continued-fractions/)：Graham–Knuth–Patashnik 递推两个族的连分式（[出处](https://arxiv.org/abs/2008.03070)） | **已证明。** 族 9a 和 9b 的行多项式生成函数有猜想中的 T-分式和 J-分式，因此行多项式逐系数 Hankel 全正。在族 9a 所在的平面上，生成函数恰好在三条直线上有系数为多项式的 J-分式。 | [PDF](gkp-continued-fractions/docs/continued-fractions-zh.pdf) · [aiXiv](https://aixiv.online/abs/2612.10712) | 没有 Lean 证明。程序对 $n\le30$ 精确核验各等式。 |
| [强可序列化群](alspach-strong-sequenceability/)：每个有限交换群都是强可序列化的（[出处](https://doi.org/10.37236/30)，猜想 38） | **部分结果。** 所有初等交换 2-群和所有阶不超过 43 的交换群都是强可序列化的。在任意交换群中，至少含 $2^{96}$ 个和至多含 13 个非零元素的集合都可序列化。 | [PDF](alspach-strong-sequenceability/docs/strong-sequencings-zh.pdf) · [aiXiv](https://aixiv.online/abs/2611.03107) | 程序：2-群证明中的有限步骤、大集合证明中的不等式、小群中的搜索，以及至多 13 个元素的集合的排列树。Lean：群 $\mathbb F_2^5$、至多 7 个元素的集合、定理 G 和 H，以及定理 A、I 的个别步骤。 |
| [学习理论中的直和](direct-sum-dimensions/)：$\mathcal F\otimes\mathcal G$ 的 DS 维数和图维数怎样增长（[出处](https://proceedings.mlr.press/v247/hanneke24c.html)，公开问题 6） | **部分结果。** 当 $1\le a\le b$ 时，最大 DS 维数在 $2a+b-6\sqrt a$ 和 $2a+b-1$ 之间。最大图维数等于 Dudley 的 $S(a,b)$，并且 $4.770<\lim_k S(k,k)/k\le8.3826$。 | [PDF](direct-sum-dimensions/docs/paper.zh-CN.pdf) · [aiXiv](https://aixiv.online/abs/2612.08523) | Lean：DS 维数下界所用的构造。程序：图维数的常数。 |
| [Hill–Luo–Trinh–Vindas-Meléndez 猜想 8.1](parking-polytope-magic-positivity/)：广义停车函数多面体都是 magic positive（[出处](https://arxiv.org/abs/2607.15503)） | **[Chan](https://aixiv.online/abs/2611.03093) 最先推翻。** 我独立复算了第二个 magic 系数 $\mu_2$，给出 20 维的一族无穷多个反例，并找出 $\mathbf b\in\lbrace1,2\rbrace^n$ 时 $\mu_2$ 从哪一维起可以为负。 | [PDF](parking-polytope-magic-positivity/docs/counterexample-zh.pdf) · [aiXiv](https://aixiv.online/abs/2611.03108) | 没有 Lean 证明。程序重算论文中的数。 |

每个文件夹里，`docs/` 是论文（英文版和中文版），`lean/` 是 Lean 源码（有形式化证明时才有），`scripts/` 是程序，`README.md` 列出核对结果用的命令（英文）。

## 运行环境

- Python 3.10 或更高版本，各项检查只用标准库。
- C++ 程序需要支持 C++20 的编译器（`g++` 或 `clang++`）。
- Lean 证明需要 [elan](https://github.com/leanprover/elan)。所有证明共用本目录的 Lake 工程，版本锁定为 Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4`。先在本目录运行一次 `lake exe cache get`，下载编译好的 Mathlib，再运行各文件夹的 `verify_lean.py`。

每个 `verify_lean.py` 先把形式化命题和记录的哈希比较，再构建证明，最后用独立检查器 Nanoda 重放。它只接受 `propext`、`Classical.choice` 和 `Quot.sound` 三个公理。

重新生成 PDF 时，Markdown 写的论文运行 `python render.py`（需要 Pandoc、XeLaTeX 和一种中文字体），LaTeX 写的论文在 `docs/` 里用 `pdflatex` 编译，中文版用 `xelatex`。

## 作者和 AI 使用

我是 Zexin Lin。数学工作由语言模型 GPT-6.2 Astra、GPT-6.3 Astra、GPT-6.2 Sol（OpenAI）、Claude Opus 5.5 和 Claude Opus 5.6（Anthropic）完成。我设定任务，协调这些模型，核对结果，并对论文负责。每篇论文末尾写明了哪个模型做了什么。

引用本仓库请用 [`CITATION.cff`](CITATION.cff)。许可证是 [MIT](LICENSE)。
