# Zhan–Bie 猜想 1

[English](README.md)

Zhan 和 Bie 研究了机器 $SC_{[123]}$：排列先经过一只避开模式 $123$、$231$、$312$ 的栈，再经过 West 栈。他们猜想，这台机器能排好的长度为 $n$ 的排列，个数是大 Schröder 数 $R_{n-1}$（[Integers 26 (2026) A15，猜想 1](https://math.colgate.edu/~integers/aa15/aa15.pdf)）。

**结果。** 猜想对每个 $n\ge1$ 成立。我们给出一个双射，把长度为 $n$ 的可排序排列对应到恰有 $n-1$ 个非叶节点的有序树，每个非叶节点是一元或二元节点。这个双射还按首字母 $a$ 细分计数，细分后的计数在 $a\mapsto n+1-a$ 下对称。

## 文件

| 路径 | 内容 |
|---|---|
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf)（[源文件](docs/proof.zh-CN.md)） | 中文版证明 |
| [`docs/proof.pdf`](docs/proof.pdf)（[源文件](docs/proof.md)） | 英文版证明，为主版本 |
| [aiXiv:2611.03105](https://aixiv.online/abs/2611.03105) | aiXiv 上的英文版证明，带时间戳和哈希 |
| [`lean/StackStatement.lean`](lean/StackStatement.lean) | 形式化命题：两只栈、计数和 `conjectureOne`，不含别的内容 |
| [`lean/StackConjectureOne.lean`](lean/StackConjectureOne.lean) | 主定理 `zhan_bie_conjecture_one` 和双射链 |
| [`scripts/verify_lean.py`](scripts/verify_lean.py) | 构建 Lean 证明，并在独立内核中重放 |
| [`scripts/check_stacks.py`](scripts/check_stacks.py) | 按原规则运行两只栈，并把细分计数和生成函数比较 |
| [`scripts/stack_bijection.py`](scripts/stack_bijection.py)、[`scripts/stack_slots.py`](scripts/stack_slots.py) | 双射的正向和逆向 Python 实现，以及命题 7.1 的对合 |

## 检查结果

在仓库根目录运行：

```sh
python zhan-bie-conjecture-1/scripts/verify_lean.py --cache
```

脚本先核对 `StackStatement.lean` 的 SHA-256，命题有任何改动都会失败。然后它构建证明，在内核导出中确认主定理的类型正是 `conjectureOne`，再用 Nanoda 内核重放该定理及全部依赖。只允许 `propext`、`Classical.choice` 和 `Quot.sound` 三个公理。成功时末行是 `Checked N declarations with no errors`。不加 `--cache` 时，脚本使用本机已有的 Mathlib 文件。

Python 检查只用标准库：

```sh
python zhan-bie-conjecture-1/scripts/check_stacks.py --max-n 12 --literal-through 8
python zhan-bie-conjecture-1/scripts/stack_bijection.py --max-n 8
python zhan-bie-conjecture-1/scripts/stack_bijection.py --symmetry --max-n 10
```

第一条命令把 $n\le12$ 的细分计数和生成函数比较（$n=12$ 的总数为 5,293,446），并对长度不超过 8 的每个排列运行两只栈。第二条命令把长度不超过 8 的每个可排序排列转换成树，再从独立生成的树逆向重建（长度 8 有 8,558 对）。第三条命令在长度不超过 10 的每个可排序排列上核对命题 7.1 的对合，它把首字母 $a$ 变成 $n+1-a$。末行是 `n=10  206,098 sortable permutations and coloured trees, by first letter [4862, 12870, 21879, 29535, 33903, 33903, 29535, 21879, 12870, 4862]`，用 Python 3.13 约需一分钟。

## 重新生成 PDF

安装 Pandoc、XeLaTeX 和中文字体后，运行 `python zhan-bie-conjecture-1/docs/render.py`。
