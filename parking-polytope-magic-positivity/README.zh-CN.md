# 广义停车函数多面体的 magic positivity

[English](README.md)

作者：GPT-6.2 Astra，Claude Opus 5.5，Zexin Lin

Hill、Luo、Trinh 和 Vindas-Meléndez 猜想，每个 $n\ge3$ 的广义停车函数多面体 $\mathfrak X_n(\mathbf b)$ 都是 magic positive。[原文猜想，第 27 页](https://arxiv.org/abs/2607.15503v1)

Edwin Chan 最先推翻了这个猜想，例子在 14 维：[aiXiv:2611.03093](https://aixiv.online/abs/2611.03093)，第 1 版发于 2026-11-26 11:19 UTC，第 2 版发于 13:37 UTC。我们的例子是独立找到的，时间更晚。我们的第一个公开提交是同日 15:12 UTC。

把 Ehrhart 多项式写成 $\sum_j\mu_jt^j(1+t)^{n-j}$。本文证明了关于第二个 magic 系数 $\mu_2$ 的两个结果。

1. 若 $3\le n\le13$，则每个 $\mathbf b$ 都有 $\mu_2>0$。$n=14$ 时 $\mu_2$ 可以为负，例如 $b_6=182$，$b_{10}=230$，其余 $b_i=1$。Chan 的论文没有这个正性结论。
2. 取 $n=20$，令 $b_8=b_{14}=1+k$，其余 $b_i=1$。对每个整数 $k\ge1$，$\mu_2$ 和 $[t^2]\operatorname{ehr}(t)$ 都为负，所以这些多面体既不是 magic positive，也不是 Ehrhart 正的。$k=1$ 时 $\mu_2=-260316261282989/15437822400$，$[t^2]\operatorname{ehr}(t)=-10007742397957/908107200$。Chan 的表 1 也列出了 $k=1$ 的情形，两个值相同。

负号来自两个均匀拟阵独立集多面体之和 $I_{13,20}+I_{7,20}$，它的 $t^2$ 系数本身就为负。

英文正式版证明见 [docs/counterexample.pdf](docs/counterexample.pdf)，中文副本见 [docs/counterexample-zh.pdf](docs/counterexample-zh.pdf)，两版内容一致。复算方法、预期输出和适用范围见[英文说明](README.md)。在本目录运行 `python scripts/verify.py` 即可复算全部数字，约 40 秒，只需 Python 3.10 或更高版本的标准库。
