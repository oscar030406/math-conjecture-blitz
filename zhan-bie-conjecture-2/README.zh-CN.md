# Zhan–Bie 猜想 2

[English](README.md)

Zhan 和 Bie 研究了连续循环栈 $\underline{s}_{[123]}$：当新来的字母和栈顶两项会构成连续模式 $123$、$231$、$312$ 之一时，它就弹出栈顶。他们的猜想 2 说，在长度为 $n$ 的所有输出中，与恒等排列公共前缀最长的输出唯一，就是 $y_n=1,\ldots,m,n,n-1,\ldots,m+1$，其中 $m=\lfloor n/2\rfloor$（[Integers 26 (2026) A15，猜想 2](https://math.colgate.edu/~integers/aa15/aa15.pdf)）。

**结果。** 猜想对每个 $n\ge1$ 成立。当 $n\ge3$ 时，每个输出至多以恒等排列的前 $m$ 个字母开头，只有 $y_n$ 达到 $m$。证明同时列出 $y_n$ 的全部输入：$n$ 为偶数时 $1$ 个，$n$ 为奇数时 $m+1$ 个。这两个计数是 Zhan–Bie 猜想 3 和 4，Omega Institute 已先在 [the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing) 中给出证明，并在 Lean 中形式化。

2026 年 11 月 27 日在 aiXiv、arXiv、Zenodo、GitHub、lit-watch 和网页搜索中查新：没有猜想 2 的证明。除 Omega Institute 的仓库外，[facebookresearch/atlas-lean](https://github.com/facebookresearch/atlas-lean) 形式化了 Zhan 和 Bie 的定理 3 和 4，它们不是猜想。

## 文件

| 路径 | 内容 |
|---|---|
| [`docs/proof.zh-CN.pdf`](docs/proof.zh-CN.pdf)（[源文件](docs/proof.zh-CN.md)） | 中文版证明 |
| [`docs/proof.pdf`](docs/proof.pdf)（[源文件](docs/proof.md)） | 英文版证明，为主版本（4 页） |
| [aiXiv:2611.03167](https://aixiv.online/abs/2611.03167) | aiXiv 上的英文版证明，带时间戳和哈希 |
| [`scripts/check_prefix.py`](scripts/check_prefix.py) | 对 $3\le n\le10$ 穷举检验定理 1 和 2 |
| [`docs/render.py`](docs/render.py) | 重新生成两份 PDF |

## 检验

在本目录下用 Python 3.10 或更高版本运行（只用标准库），约需 10 秒：

```sh
python scripts/check_prefix.py
```

输出从 `n=3` 到 `n=10`，最后三行是：

```text
n=9: longest prefix 4, unique output 1 2 3 4 9 8 7 6 5, 5 input(s)
n=10: longest prefix 5, unique output 1 2 3 4 5 10 9 8 7 6, 1 input(s)
PASS
```

猜想 2 还没有 Lean 证明。

## 重新生成 PDF

`python docs/render.py` 需要 Pandoc、XeLaTeX，中文副本还需要一种中文字体（默认 `Microsoft YaHei`，可用 `--font` 修改）。
