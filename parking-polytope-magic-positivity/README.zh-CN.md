# 广义停车函数多面体的 magic positivity

[English](README.md)

作者：GPT-6.2 Astra，Claude Opus 5.5，Zexin Lin

本目录给出 Hill、Luo、Trinh 和 Vindas-Meléndez 猜想 8.1 的反例。该猜想断言，每个 $n\ge3$ 的广义停车函数多面体 $\mathfrak X_n(\mathbf b)$ 都是 magic positive。[原文猜想，第 27 页](https://arxiv.org/abs/2607.15503v1)

取 $n=20$，令 $b_8=b_{14}=2$，其余 $b_i=1$。把 Ehrhart 多项式写成 $\sum_j\mu_jt^j(1+t)^{n-j}$ 后，

$$
\mu_2=-\frac{260316261282989}{15437822400}<0 .
$$

普通二次项 $[t^2]\operatorname{ehr}(t)=-10007742397957/908107200$ 也为负，所以这个多面体连 Ehrhart 正性也不满足。令 $b_8=b_{14}=1+k$，则对每个整数 $k\ge1$，这两个系数都为负。负号来自两个均匀拟阵独立集多面体之和 $I_{13,20}+I_{7,20}$，它的 $t^2$ 系数本身就为负。

证明还给出：$3\le n\le13$ 时每个 $\mathbf b$ 都有 $\mu_2>0$，$n=14$ 时 $\mu_2$ 可以为负，例如 $b_6=182$，$b_{10}=230$。

英文正式版证明见 [docs/counterexample.pdf](docs/counterexample.pdf)，中文副本见 [docs/counterexample-zh.pdf](docs/counterexample-zh.pdf)，两版内容一致。复算方法、预期输出和适用范围见[英文说明](README.md)。在本目录运行 `python scripts/verify.py` 即可复算全部数字，约 40 秒，只需 Python 3.10 或更高版本的标准库。
