[English](README.md)

# 广义停车函数多面体的 magic positivity

作者：Zexin Lin

Hill、Luo、Trinh 和 Vindas-Meléndez 猜想，每个 $n\ge3$ 的广义停车函数多面体 $\mathfrak X_n(\mathbf b)$ 都是 magic positive。[原文猜想，第 27 页](https://arxiv.org/abs/2607.15503v1)

把 Ehrhart 多项式写成 $L_{\mathbf b}(t)=\sum_j\mu_jt^j(1+t)^{n-j}$，记 $e_2=[t^2]L_{\mathbf b}(t)$。Edwin Chan 首先用 14 维反例推翻了猜想。第 1 版于 2026 年 11 月 26 日 11:19 UTC 公开，第 2 版于同日 13:37 UTC 公开。[Chan，aiXiv:2611.03093](https://aixiv.online/abs/2611.03093)

Scott Schubr 证明了在 3 至 13 维，对每个正整数向量 $\mathbf b$，全部 magic 系数均为正，唯一的等号是三维的 $\mu_3(1,1,1)=0$。在 14 维的所有正整数参数中，使 $\mu_2<0$ 的 $\max_i b_i$ 最小值为 228，使 $e_2<0$ 的最小值为 253。他的定理 1.3 说明该维数中两种基都只有第二个系数可能为负。Luminary Research Archive 于 2026 年 11 月 27 日 02:50 UTC 公开了第 1 版。[Schubr，定理 1.1 至 1.3](https://doi.org/10.5281/zenodo.24575627)

本文的贡献有三项。[Lin，aiXiv:2611.03108v4](https://aixiv.online/abs/2611.03108v4)

1. 对 $\mu_2$ 给出第二份独立精确计算，重得 $3\le n\le13$ 时对所有参数都有 $\mu_2>0$。两种方法在 13 维的例外二次型和 14 维的双参数族上给出相同的值。路线 1 还复算了下文所列的两个 Schubr 见证。
2. 在 20 维取 $b_8=b_{14}=1+k$，其余分量为 1。Chan 已给出 $k=1$ 的情形。本文定理 1 证明，对每个整数 $k\ge2$，$\mu_2$ 和 $e_2$ 都为负。
3. 若 $\mathbf b\in\{1,2\}^n$，则 3 至 18 维的 $\mu_2$ 均为正。19 维可以为负，反例至少有四个分量等于 2，四个也足以构造反例。20 维有只需两个分量等于 2 的反例。

20 维族中，两个均匀拟阵独立集多面体之和 $I_{13,20}+I_{7,20}$ 的 $t^2$ 系数为负。[英文证明](docs/counterexample.pdf) · [中文证明](docs/counterexample-zh.pdf)

## 复算

在本目录运行以下命令，需 Python 3.10 或更新版本的标准库，约 40 秒。

```sh
python scripts/verify.py
```

路线 1 从原论文定理 5.9 提取一次系数 $e_1$ 和二次系数 $e_2$。路线 2 从定理 2.2 的不等式计数，再对膨胀参数插值。两条路线都复核 20 维族的关键数值、13 维例外二次型和 14 维双参数族。其余 $\mu_2$ 表项和二元参数搜索使用路线 1。

命令的最后两行给出 Schubr 的两个见证值，未列出的分量都等于 1。全参数阈值的证明见 Schubr 定理 1.2。完整预期输出见[英文说明](README.md)。

```text
Schubr, Route 1: (b_6, b_10) = (188, 228), mu_2 = -15899536567/50450400
Schubr, Route 1: (b_6, b_10) = (209, 253), e_2 = -516371122/525525
```

运行 `python scripts/verify.py --differences` 可输出论文表 2 的前向差分。
