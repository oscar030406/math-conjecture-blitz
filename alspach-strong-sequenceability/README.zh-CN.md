[English](README.md)

# Alspach 猜想：有限交换群中的强可序列化

作者 Zexin Lin。第 2 版，2026 年 11 月 28 日。第 1 版是 2026 年 11 月 27 日的 [aiXiv:2611.03107v1](https://aixiv.online/abs/2611.03107)。

Ollis 这样记录 Alspach 猜想（[Electron. J. Combin. 32(1) (2025), #DS10v3，猜想 38，第 31 页](https://doi.org/10.37236/30)）：“每个有限交换群都是强可序列化的。”
如果有限交换群 G 的每个子集 $A\subseteq G\setminus\{0\}$ 都有序列化排列，就称 G 是强可序列化的。
序列化排列是 A 的这样一个排列：除整个排列外，任何一段连续项的和都不为 0。

证明见 [docs/strong-sequencings-zh.pdf](docs/strong-sequencings-zh.pdf)。
英文版 [docs/strong-sequencings.pdf](docs/strong-sequencings.pdf) 的内容相同。
一般情形的猜想仍未解决。

## 结果

- **定理 A。** 阶不超过 43 的每个交换群都是强可序列化的。Ollis 的综述只对阶不超过 21 的交换群列出了完整验证。直接搜索处理了阶不超过 32 的 55 个群中的全部子集。轨道搜索处理了阶为 33 到 43 的 16 个群。对 F₂⁵，第二个证明用到 GL(5,2) 作用下的 686 个代表元和一份由 Lean 检查的证书。
- **定理 G。** 交换群中每个至多含 12 个非零元素的集合都可序列化。每个含 13 个非零元素且和为 0 的集合也可序列化。证明对 8 元和 9 元集合用到 Alspach 和 Liversidge 的结果。对 12 元集合，证明还用到 Brent、Orrick、Osborn 和 Zimmermann 列出的 13 阶 ±1 矩阵的行列式（[arXiv:1112.4160](https://arxiv.org/abs/1112.4160)，定理 5）。
- **定理 H。** 群 F₂⁶ 是强可序列化的。在任意维数中，每个至多含 53 个非零二元向量的集合都可序列化。后续结果中的一篇笔记把第二条结论推广到 64 个向量，本文没有收入那个证明。
- **定理 I。** F₃ 上的向量空间中，每个至多含 22 个非零向量的集合都可序列化。
- **定理 D。** 存在绝对常数 N₀，使 $G\setminus\{0\}$ 中每个至少含 N₀ 个元素的子集都可序列化。这包括 s ≠ 0 且 −s 属于 A 的集合。这个证明只差一个引用的引理。这个引理是 [Bedert、Bucić、Kravitz、Montgomery 和 Müyesser](https://arxiv.org/abs/2508.18254) 的引理 A.1，它是 Müyesser 和 Pokrovskiy（Invent. Math. 240 (2025)）的引理 6.22 的一部分。我们按 Bedert 等人证明定理 A.2 时的形式使用它。
- **定理 B。** 设 H 是 G 的子群，陪集 c + H 在 G/H 中的阶是 q。设 $A\subseteq (H\setminus\{0\})\cup(c+H)$，A 有 m 个元素落在 c + H 中，且 1 ≤ m < q。再设 A 落在 H 中的元素少于 15·2^(m−1) 个。那么 A 有一个排列，其中任何一段连续项的和都不为 0，整个排列也是如此。c + H 中的 m 个元素可以按任意给定的次序出现。
- **定理 C。** 设一个和为 0 的排列的非空部分和两两不同。删去任意一项，再循环移位，使紧跟在删去项后面的那一项排在最前。结果中没有任何一段连续项的和为 0。所以和 s ≠ 0 且 $-s\notin A$ 的集合归结为零和集合 $A\cup\{-s\}$。
- **定理 E。** 设一个同态把 A 的每个元素都映到同一个阶为 q ≥ 2 的元素。如果 A 至多有 2q + 1 个元素，那么 A 可序列化。
- **命题 F。** 设由 k 个非零元素组成的集合 A 没有序列化排列。那么 A 有一个没有序列化排列的子集，它生成的子群的阶至多为 (k+1)^((k+1)/2)/2^k。
- **PDF 的审计一节。** Costa、Della Fiore、Fontana 和 Vena 公开的搜索代码（[arXiv:2603.20961](https://arxiv.org/abs/2603.20961)，Zenodo 记录 18997905）有四处缺口。每处缺口都有具体的见证。我们没有再次检验他们的上界 20、22 和 23。

已有工作覆盖了这些结果的一部分。
Alspach 和 Liversidge 对至多含 9 个元素的集合证明了这个猜想（[Art Discrete Appl. Math. 3 (2020), #P1.02](https://doi.org/10.26493/2590-9770.1291.c54)，推论 5.2）。
他们的表格覆盖 7 元和 8 元集合。对 9 元集合，他们报告了一次计算机检验，但没有给出表格。
Costa、Della Fiore、Ollis 和 Rovner-Frydman 处理了某些循环群中至多含 12 个元素的集合（[Electron. J. Combin. 29(3) (2022), #P3.33](https://doi.org/10.37236/11160)）。
Costa 等人对全部集合给出上界 20，对零和集合给出上界 22（[arXiv:2603.20961](https://arxiv.org/abs/2603.20961)）。
定理 G 和定理 I 独立证明了他们结论中的一部分。
结合 PDF 的推论 6.1，他们的结论还覆盖和 s 非零且 −s 不在集合中的 21 元向量集合，以及一部分 22 元向量集合。
对其余和非零的 21 元或 22 元向量集合，定理 I 超出了他们的结论。
2026 年 9 月 8 日的 [Rao 的记录](https://github.com/keshav55/erdos-lab/tree/87c2dc3d8c72dcb52f325a714cc0d419afda55a3/p475)检验了阶不超过 31 的循环群。
2026 年 11 月 22 日的 [Simnitt 的记录](https://github.com/star7js/erdos475/blob/6dea4d75b9b8cd6f6841a0f3843664b2c6d7c878/README.md)检验了阶不超过 41 的循环群。
2026 年 9 月 11 日的 [Wilder 的记录](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md)覆盖了 Z₄₁ 中含 21 到 40 个元素的集合，以及 Z₄₃ 中含 30 到 42 个元素的集合。
所以对阶为 22 到 43 的 17 个非循环群和阶为 42 和 43 的两个循环群，以往没有记录检验全部子集。
定理 A 检验了它们的全部子集。
本文第 1 版没有引用 Rao 和 Simnitt 的记录。
[Nguyen、Tran 和 Vu](https://arxiv.org/abs/2610.40712) 以及独立完成的 [Kuang 和 Wang](https://arxiv.org/abs/2610.34424) 证明了每个大集合都有一个非空部分和两两不同的排列。
这样的排列不一定是序列化排列，定理 D 补上了这个缺口。

2026 年 11 月 28 日，我们在 aiXiv、arXiv 和 Zenodo 中检索了短语“strongly sequenceable”“Alspach Liversidge”和“sequenceable abelian group”。
我们还做了网页搜索、文献检索工具 lit-watch 的检索和 GitHub 检索。
在 GitHub 上，我们用 `gh search repos` 检索“strongly sequenceable”和“Alspach conjecture”，用 `gh search code` 检索“strongly sequenceable”。
GitHub 检索找到了 Rao 和 Simnitt 的记录。
除上面引用的工作外，检索没有找到这些结果的其他来源。

| 结果 | 证明 | Lean 定理 | 其他检验 |
|---|---|---|---|
| 定理 A，阶 ≤ 32 | 直接搜索全部子集 | — | `scripts/brute_force_abelian.cpp`，由 `scripts/brute_force_reference.py` 检验 |
| 定理 A，阶 33–43 | 轨道搜索和推论 6.1 | — | `scripts/check_group_orbits.cpp`，由 `scripts/check_group_orbits_reference.py` 检验 |
| F₂⁵ 情形下的定理 A | 覆盖引理和证书 | `BinaryFive.sequenceableByExtensions`（引理 3.1 和 3.2）、`BinaryFive.binaryFiveGroup` | `scripts/binary_five_verify.py` |
| 引理 4.1（至多 7 个元素的集合） | 证书 | `GroupSequencing.smallSequenceable` | `scripts/check_tree.py` |
| 定理 B | 贪心引理和编织引理，加上引理 4.1 | `GroupSequencing.cosetSequencing` | 例子见 `scripts/coset_paths.py` |
| t < 19·2^(m−1) 时的定理 B | 同上，再加上 Alspach 和 Liversidge 的推论 5.2 | `GroupSequencing.cosetSequencingNine`，它以他们的结果为前提 | — |
| t < 25·2^(m−1) 时的定理 B | 同上，再加上定理 G（注 5.4） | — | — |
| 定理 C | 圈与剪开 | `GroupSequencing.deleteAtCut` | — |
| 定理 D | 修改 Nguyen、Tran 和 Vu 的两个构造，只差 Bedert 等人的引理 A.1 | `GroupSequencing.card_reachablePrefixes`（引理 7.1 中的计数）、`GroupSequencing.appendDistinctPrefixSums`（引理 7.3） | 例子见 `scripts/check_proof_examples.py` |
| 定理 E | 数坏窗口 | `GroupSequencing.cosetShortCheck`（归结为长为 q 的窗口） | `scripts/check_proof_examples.py` 中 q ≤ 5 时的 2q + 1 情形 |
| 命题 F | 极小反例和 Hadamard 不等式 | — | — |
| 定理 G | 极小反例生成的群、商群分布和整数系数 | `GroupSequencing.fiberAssignment`（引理 10.4 的选择步骤） | `scripts/ten_quotient_profiles.cpp`、`scripts/check_ten_sets.py`、`scripts/twelve_large_quotients.cpp`、`scripts/primary_coefficients.py`、`scripts/index_two_coefficients.py` |
| 定理 H | 从 F₂⁵ 的证书出发做二元提升 | `GroupSequencing.BinaryLift.disjointEdges`（引理 12.3）、`GroupSequencing.BinaryLift.fiberPair`（引理 12.1 中一对元素的次序） | `scripts/check_binary_lifts.cpp`、`scripts/check_binary_lifts.py`、`scripts/binary_six_orbits.cpp`、`scripts/binary_six_burnside.py` |
| 定理 I | 三元商空间、方向计数和四维搜索 | — | `scripts/ternary_orders.cpp` |
| 审计一节 | 见证和一次重放 | — | `scripts/audit_source.py`，日志 `certificates/source-audit.txt` |

### Lean 覆盖的内容

Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4` 证明了引理 4.1、定理 B、定理 C 和 F₂⁵ 情形下的定理 A。它还在 Alspach 和 Liversidge 的结果之下证明了定理 B 中的界 19·2^(m−1)。对定理 D，它证明了引理 7.1 中的计数和引理 7.3。对定理 E，它证明了到长为 q 的窗口的归结。对定理 G，它证明了引理 10.4 的选择步骤。对定理 H，它证明了引理 12.3 和引理 12.1 中一对元素的次序选择。独立检查器 Nanoda 重放了全部十二个主定理。

Lean 没有覆盖下面这些结论：

- F₂⁵ 以外的群的定理 A。阶不超过 32 时，搜索处理了约 1.7·10^10 个集合。阶为 33 到 43 时，搜索处理了 2.0·10^11 个代表元。
- 定理 D。它的证明依赖 Nguyen、Tran 和 Vu 以及 Bedert 等人的长篇概率证明。
- 定理 G 的商群搜索和整数系数、定理 H 的轨道搜索和定理 I 的搜索。
- 定理 E、命题 F、推论 3.4、3.5 和 6.1，以及引理 6.3。它们的手写证明只用有限计数和线性代数，所以可以写成 Lean 证明。
- 引用的结果：Alspach–Liversidge、Bedert 等人、Brent 等人、Costa 等人、Kuang–Wang、Lubin–Tate、Müyesser–Pokrovskiy 和 Nguyen–Tran–Vu。
- 审计一节，它陈述的是关于一个 Python 程序的事实。

## 后续结果

下面的笔记证明了本文定理没有用到的结果。它们不属于本文，保留仓库在提交 [acd18fd](https://github.com/oscar030406/math-conjecture-blitz/tree/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs) 时的措辞。关于用 33 个可用顶点做二元提升的笔记，把定理 H 的第二条结论从 53 个向量推广到 64 个向量。有四篇笔记的主要结果已由本文证明，它们还含有本文没有用到的结果：

- [用独立块构造强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/independent-blocks.zh-CN.md)：两个分离块、极小反例的盈余，以及三个独立块。
- [极小反例生成的子群](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/minimal-obstructions.zh-CN.md)：二元极小反例的关系码。
- [在二元商空间的排序中插入成对元素](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-lift.zh-CN.md)：交换 2 群中的集合。
- [任意维三元向量空间中至多 22 项的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-orders.zh-CN.md)：最小三元反例的维数。

其余笔记各自证明了下面的结果：

- [用 33 个可用顶点提升二元群的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-anchored-pairs.zh-CN.md)
- [删除至多有一个独立线性关系的二元向量](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-circuit-complements.zh-CN.md)
- [在二元超平面的陪集上加入一个已排序的子集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-hyperplane-coset.zh-CN.md)
- [至多有两个例外元素的二元超平面](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-hyperplane-slice.zh-CN.md)
- [21 个二元向量的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-intervals.zh-CN.md)
- [二元仿射陪集的奇数边界](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rank-pairs.zh-CN.md)
- [在二元独立配对之后追加元素](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rank-tails.zh-CN.md)
- [在二元矩形上加入两条已排序的坐标轴](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-rectangle-margins.zh-CN.md)
- [锚定 Sidon 差的一个最优阶的界](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-sidon-near-linear.zh-CN.md)
- [二元向量空间中子空间补集的排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-subspace-complements.zh-CN.md)
- [至多缺十个二元向量](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-ten-holes.zh-CN.md)
- [在二元向量空间中删去至多有两个独立关系的向量集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-two-relations.zh-CN.md)
- [强排序与不交零和子集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/binary-zero-packing.zh-CN.md)
- [哪些投影游走能提升为笛卡尔积的强环](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cartesian-amplification.zh-CN.md)
- [用乘法陪集构造强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/coset-polygons.zh-CN.md)
- [循环核的多个纤维中的逆元对排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cyclic-kernel-fibers.zh-CN.md)
- [循环群强排序的两个判据](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/cyclic-two-turns.zh-CN.md)
- [子群外有三个或四个元素时的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/few-outside.zh-CN.md)
- [删去三项后的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/forbidden-prefixes.zh-CN.md)
- [任意奇数阶核上零和简单环的提升](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/full-fiber-cycles.zh-CN.md)
- [保证强排序的一个充分秩](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/high-rank-block-review.zh-CN.md)
- [循环子群两个陪集中的逆元对](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/inverse-coset-lifts.zh-CN.md)
- [循环群中相反数对的排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/inverse-pairs.zh-CN.md)
- [极小障碍的一个对数检验](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/logarithmic-obstruction.zh-CN.md)
- [极小障碍的每种颜色都经过许多零和子集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/marked-zero-subsets.zh-CN.md)
- [只禁止一个正和时怎样切开圆](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/one-target-circle.zh-CN.md)
- [总和非零的路径及其完整纤维](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/open-full-fibers.zh-CN.md)
- [装填数为一的零和子集族的删除下影](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/packing-one-shadows.zh-CN.md)
- [两个无零和块与至多两个不交零和子集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/packing-two-swaps.zh-CN.md)
- [从初等交换商群构造强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/pair-sums-and-rank.zh-CN.md)
- [有限平面中直线并集的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/plane-line-orderings.zh-CN.md)
- [素域中乘法陪集的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/prime-multiplicative-cosets.zh-CN.md)
- [展开商群排序中的一步](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/quotient-edge-expansions.zh-CN.md)
- [在独立配对之后接上尾段](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/quotient-rank-tails.zh-CN.md)
- [有限向量空间中直线并集的排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/space-line-orderings.zh-CN.md)
- [由零和子集的大小得到强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/sparse-length-forest.zh-CN.md)
- [接近解离维数三进制上界的集合](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-extremal-dimension.zh-CN.md)
- [三元向量空间中缺项至多有两个独立关系的补集](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/ternary-nullity-two.zh-CN.md)
- [在三阶核上提升给定的商词](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-translated-cycles.zh-CN.md)
- [三圈与小于总和余数的步长](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-turn-minimum.zh-CN.md)
- [循环群中的三个未配对元素](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/three-unpaired.zh-CN.md)
- [把一个环接入一条路径](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/two-block-fiber-cycles.zh-CN.md)
- [加入商像相反的两个元素](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/two-opposite-steps.zh-CN.md)
- [提升核与商中的弱排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/weak-kernel.zh-CN.md)
- [只有少数长度可能零和时的强排序](https://github.com/oscar030406/math-conjecture-blitz/blob/acd18fd8338d0d486c06b76bf417a5734298b9d5/alspach-strong-sequenceability/docs/zero-block-lengths.zh-CN.md)

## 怎样检验这些结果

在本目录中运行每条命令。
Python 检验需要 Python 3.10 或更高版本，只用标准库。
C++ 程序需要 C++17 编译器。
C++ 程序和重建的证书都写到一个新建的临时目录，所以这些命令不会往仓库里写任何东西。

1. 检验全部证书、F₂⁶ 中的 2,016 个集合、Lean 证书模块、陪集例子和审计见证（约 10 秒）。这条命令还对照日志检查 PDF 的表 1 和表 9。末行以 `PASS` 开头。

   ```sh
   python scripts/replay.py
   ```

2. 对阶不超过 32 的情形证明定理 A。搜索处理阶不超过 32 的 55 个交换群中 $G\setminus\{0\}$ 的每个子集。用 24 个硬件线程时，搜索约需 5 分钟。脚本先拿程序和一个 Python 参考实现对比（约 25 秒）。它对比群的列表，以及阶为 8 到 12 的 9 个群中每个子集的序列化排列个数。每条命令输出的最后一行都以 `PASS` 开头。除秒数外，搜索的输出与 `certificates/brute-force.txt` 相同。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 -march=native scripts/brute_force_abelian.cpp -o "$out/brute-force"
   python scripts/brute_force_reference.py "$out/brute-force"
   "$out/brute-force"
   ```

3. 用 Burnside 引理计算 GL(5,2) 的轨道数。这些计数与 PDF 的表 2 相同。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 scripts/binary_five_orbit_counts.cpp -o "$out/orbit-counts"
   "$out/orbit-counts"
   ```

4. 从头重建证书。生成器是确定性的，它们的输出与 `certificates/` 中的文件逐字节相同。

   ```sh
   out=$(mktemp -d)
   python -B scripts/build_tree.py 7 "$out/universal-7.json"
   python -B scripts/check_tree.py "$out/universal-7.json"
   python -B scripts/binary_five_generate.py "$out/binary-five.json"
   python -B scripts/binary_five_verify.py "$out/binary-five.json"
   cmp "$out/universal-7.json" certificates/universal-7.json
   cmp "$out/binary-five.json" certificates/binary_five.json
   ```

5. 用精确运算对 k = 3, …, 15 重放公开的搜索算法（不到一分钟）。输出与 `certificates/source-audit.txt` 相同。

   ```sh
   python -B -u scripts/audit_source.py --from-size 3 --through-size 15 --depth 7 --nodes 220000
   ```

6. 在原始的 Zenodo 文件上运行审计见证。这一步会下载 `treeSearch.py`（12,868 字节），并且需要 NumPy。

   ```powershell
   $sourceFile = Join-Path $env:TEMP 'group-sequencing-zenodo-18997905.py'
   curl.exe -fLsS 'https://zenodo.org/api/records/18997905/files/treeSearch.py/content' -o $sourceFile
   uv run --with numpy python scripts/replay.py --source $sourceFile
   ```

7. 在仓库根目录的 Lake 项目中编译 Lean 库，并用独立检查器 Nanoda 重放十二个主定理。脚本先核对十二个命题文件的哈希值，并确认每个定理恰好证明它的命题。它只接受公理 `propext`、`Classical.choice` 和 `Quot.sound`。编译约需 25 分钟，最多占用 9 GB 内存，Nanoda 的重放还要约 15 分钟。在新克隆的仓库中，加上 `--cache` 可以先下载编译好的 Mathlib 文件。

   ```sh
   python scripts/verify_lean.py
   ```

8. 检验定理 D、E 和 G 的证明例子，用时不到一秒。局部交换给出 48/120。陪集检验对 $q=5$ 给出 66 种情形。在定理 G 的纤维例子中，四个区间依次在时刻 1、5、2 和 3 确定。

   ```sh
   python -B scripts/check_proof_examples.py
   ```

9. 检验阶为 33 到 39 的十个交换群。Python 参考实现用 Burnside 引理计算轨道数。每个群都给出一行 `PASS`。用 8 个线程时，十次搜索约需六分钟。若只想快速核对已存的计数，运行 `python -B scripts/check_group_orbits_reference.py --log certificates/group-orbits.txt`。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
   python -B scripts/check_group_orbits_reference.py --binary "$out/groups"
   "$out/groups" 33 39 8 > "$out/groups.txt"
   for factors in 2,18 3,12 6,6; do
     "$out/groups" --group "$factors" 8 >> "$out/groups.txt" || exit 1
   done
   python -B scripts/check_group_orbits_reference.py --log "$out/groups.txt"
   ```

10. 检验阶为 40 到 43 的六个交换群。每个被检验的代表元都有一个排列，程序直接检验它的部分和。Python 命令输出六个相符的 Burnside 计数。用 8 个线程时，运行约需 95 分钟。除秒数外，各行输出与 `certificates/group-orbits-40-43.txt` 相同，最后一条命令也可以单独检验这个文件。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
    "$out/groups" 40 43 8 > "$out/orders.txt" || exit 1
    for factors in 2,20 2,2,10; do
      "$out/groups" --group "$factors" 8 >> "$out/orders.txt" || exit 1
    done
    python -B scripts/check_group_orbits_reference.py --log "$out/orders.txt" --min-order 40 --max-order 43
    ```

11. 复现定理 H 对六维二元空间的两次计算。Python 驱动程序使用已认证的五维路径。每次有限搜索都检查它生成的见证。两次搜索合计不到 30 秒。最后一个稠密层有 366,180 个代表元，Burnside 检验独立计算轨道数。Lean 覆盖边的贪心选择和一对元素的两种次序。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/check_binary_lifts.cpp -o "$out/lifts"
    python -B scripts/check_binary_lifts.py --exe "$out/lifts"
    g++ -std=c++17 -O3 -march=native scripts/binary_six_orbits.cpp -o "$out/dense"
    "$out/dense" 6 19 > "$out/dense.txt"
    python -B scripts/binary_six_burnside.py "$out/dense.txt"
    ```

12. 检验定理 I 的四维三元计算，需要支持 128 位无符号整数的 C++17 编译器。运行约需 30 秒。末行报告 `distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1`。程序对每个大小、对数和核的大小都核对两种独立计数。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ternary_orders.cpp -o "$out/ternary"
    "$out/ternary" 10 22
    ```

13. 在一个 CPU 核心上重算定理 G 中 p 群一步的整数系数。计算约需一分钟。它输出每个系数，并以 `PASS: coefficient gcds 1, 4, 8` 结束。

    ```sh
    python -B scripts/primary_coefficients.py
    ```

14. 重算定理 G 的 54 个指数为二的系数。脚本还直接展开一个多项式，得到 $-263$。它约需两秒。末行是 `PASS: 54 coefficients in 27 profiles`。

    ```sh
    python -B scripts/index_two_coefficients.py
    ```

15. 检验定理 G 的十元情形。C++17 程序在十八个商群中计数生成的多重集，并检查它找到的每个排列或赋值。Python 驱动程序为余下的 43 种分布重算整数系数。各轨道的权重之和为 20,114,359 种带标号的分布。编译后检验用时不到十秒，并以 `PASS: 18 quotients, 43 residual profiles, 51 integer coefficients` 结束。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ten_quotient_profiles.cpp -o "$out/ten"
    python -B scripts/check_ten_sets.py --binary "$out/ten"
    ```

16. 在一个 CPU 核心上检验定理 G 的十一元情形。同样的两个程序这次覆盖 5,117,787,240 种带标号的分布。检验约需 12 分钟，并以 `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients` 结束。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=11 scripts/ten_quotient_profiles.cpp -o "$out/eleven"
    python -B scripts/check_ten_sets.py --size 11 --binary "$out/eleven"
    ```

17. 检验定理 G 十二元情形的前 25 个商群和整数证书。各轨道的权重之和为 17,402,190,661。末行是 `PASS: 25 quotients, 110 residual profiles, 117 integer coefficients`。在一个 CPU 核心上，商群扫描约需七分钟。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=12 scripts/ten_quotient_profiles.cpp -o "$out/twelve"
    python -B scripts/check_ten_sets.py --size 12 --binary "$out/twelve"
    ```

18. 检验十二元情形中余下的素数商群 37、41 和 43。三行输出都以 `open=0` 结尾。每个素数的 271 种重数模式合计对应 619,054,830,105 种带标号的分布。在一个核心上运行约需八分钟。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/twelve_large_quotients.cpp -o "$out/large"
    "$out/large"
    ```

## 文件

- `docs/strong-sequencings-zh.tex` 和 `docs/strong-sequencings-zh.pdf`：中文版，导言区在 `docs/preamble-zh.tex`。
- `docs/strong-sequencings.tex` 和 `docs/strong-sequencings.pdf`：英文版证明，导言区在 `docs/preamble-en.tex`。
- `docs/brute-force-table.tex` 和 `docs/brute-force-table-zh.tex`：表 1。命令 `python scripts/brute_force_table.py` 从 `certificates/brute-force.txt` 生成它们，`python scripts/replay.py` 检查二者一致。
- `docs/audit-table.tex` 和 `docs/audit-table-zh.tex`：审计一节的表。命令 `python scripts/audit_table.py` 从 `certificates/source-audit.txt` 生成它们，`python scripts/replay.py` 检查二者一致。
- `lean/GroupSequencing/Certificates/`：`python scripts/lean_certificates.py` 从 `certificates/universal-7.json` 和 `certificates/binary_five.json` 生成的 Lean 模块。命令 1 检查它们一致。
- `certificates/`：F₂⁵ 的证书和至多 7 个元素的集合的证书。这里还有直接搜索和轨道搜索的日志、定理 G 的整数系数和审计日志。
- `scripts/`：检查器、生成器、搜索程序及其 Python 参考实现、审计脚本和 Lean 检查脚本。
- `lean/GroupSequencing/`：Lean 文件。每个 `*Statement.lean` 文件写一个命题，去掉 `Statement` 后同名的文件写它的证明。库的根文件是 `lean/GroupSequencing.lean`。
