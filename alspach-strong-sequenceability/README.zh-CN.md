[English](README.md)

# Alspach 猜想：有限交换群中的强可序列化

作者 Zexin Lin。更新于 2026 年 11 月 28 日。

Ollis 这样记录 Alspach 猜想（[Electron. J. Combin. 32(1) (2025), #DS10v3，猜想 38，第 31 页](https://doi.org/10.37236/30)）：“每个有限交换群都是强可序列化的。”
如果有限交换群 G 的每个子集 $A\subseteq G\setminus\{0\}$ 都有序列化排列，就称 G 是强可序列化的。
序列化排列是 A 的这样一个排列：除整个排列外，任何一段连续项的和都不为 0。

## 2026 年 11 月 28 日的后续结果

若一个零和列表至多含两个两两不交的非空零和子集，且可以分成两个各自无零和子集、内部项值互异的块，则它有强圈。只假设项值全异和上述不交数上界时，仍可令闭合前至多一个顶点重复一次。另外，包含指定元素的零和子集数也给出任意有限交换群上的显式排序判据。[双块交换证明](docs/packing-two-swaps.zh-CN.md) · [指定元素判据](docs/marked-zero-subsets.zh-CN.md)

奇阶子群的每个非零完整陪集都有强排序。更一般地，商群上的零和强环可以通过任意奇阶核提升。若给定排序的总和 $s$ 非零，且终点前的各顶点模 $\langle s\rangle$ 两两不同，则完整原像也有强排序。一个九步例子说明，提升后可能无法保留模总和的顶点互异性。[零和环及删一步](docs/full-fiber-cycles.zh-CN.md) · [非零总和与完整陪集](docs/open-full-fibers.zh-CN.md)

有限二元向量空间中至多 64 个非零向量总能强排序。在三元向量空间中，从全体非零向量中任意删去至多六个，所得集合也可强排。删项个数不限时，只要删项的线性关系空间至多二维，或删项是线性回路与余圈元的直和，同样成立。[二元配对证明和计数](docs/binary-anchored-pairs.zh-CN.md) · [三元补集证明](docs/ternary-nullity-two.zh-CN.md)

若一个按包含关系极小的反例有 $n$ 个元素，记 $r$ 为其中子集和互异的最大集合大小，则 $r<10^8\log(n+1)$，且反例生成的子群的阶至多为 $(n\sqrt r)^r$。特别地，若 $p$ 是群阶的最小素因子，则 $n+1\le\exp\sqrt{\log p/(1.5\cdot10^8)}$ 足以保证任意 $n$ 元集合都有强排序。[显式常数和证明](docs/logarithmic-obstruction.zh-CN.md) · [无条件的生成元秩判据](docs/high-rank-block-review.zh-CN.md)

在任意维的有限向量空间 $\mathbb F_q^d$ 中，取过原点的至多 $q+1$ 条直线，从并集中删去零向量，所得集合有强排序。$q=101$ 时，无条件界为 139 条。[直线构造和更高秩的界](docs/space-line-orderings.zh-CN.md)

设 $d$ 为生成子群 $\langle A\rangle$ 的最少生成元数。若 $|A|\le2d$，则 $A$ 有强排序。界 $|A|\le3d-303$ 也足够，两条界之间还可用素域商的秩给出判据。构造允许投影等于零，也允许不同元素有相同投影。对线性秩为 $r$ 的二元向量集合，奇数边界 $|A|=2r+1$ 全部成立。[配对和与秩](docs/pair-sums-and-rank.zh-CN.md) · [更多元素的情形](docs/quotient-rank-tails.zh-CN.md) · [二元奇数边界和尾段长度](docs/binary-rank-tails.zh-CN.md)

在任意有限二元向量空间中，从全部非零向量里删去至多十个，余集总有强排序。若删去的向量只满足至多两个独立关系，则其个数可以任意大。构造从子空间外的全部向量出发，也允许在两条坐标轴上分别加入已有强排序的子集。[十个删项及轨道证书](docs/binary-ten-holes.zh-CN.md) · [两个独立关系](docs/binary-two-relations.zh-CN.md) · [两条坐标轴](docs/binary-rectangle-margins.zh-CN.md)

每个阶数至多为 43 的有限交换群都强可序列化。40 至 43 阶的计算覆盖全部六个群，包括 $C_2\times C_2\times C_{10}$。另一份实现用 Burnside 引理独立计算了所有轨道数。[各群计数及证明](docs/orders40-43.zh-CN.md)

循环群的每个逆闭子集都有强排序。在奇素数阶循环群中，至多两个元素在集合里没有负元时，结论也成立。恰有三个这样的元素时，总和在集合外或三者成等差数列，均足以给出强排序。零和集合可以有四个未配对元素。任意交换群中，若逆闭集合落在循环子群的两个互为负元的陪集中，也可构造强排序。[逆元对](docs/inverse-pairs.zh-CN.md) · [三个和四个未配对元素](docs/three-unpaired.zh-CN.md) · [两个陪集](docs/inverse-coset-lifts.zh-CN.md)

对 $C_N$ 的一个集合，乘以任意一个单位后，计算最小正代表的整数和。只要这个和至多为 $2N$，集合就有强排序。若和为 $2N+s$ 且 $0<s<N$，只要所有不超过 $s$ 的代表的和至多为 $s$，结论也成立。另一条判据允许任意大的总和，其条件是真非空子集能够达到的 $N$ 的倍数只有 $N$。[两圈证明和有符号情形](docs/cyclic-two-turns.zh-CN.md) · [一个可能的倍数](docs/one-target-circle.zh-CN.md) · [总和为 $2N+s$ 时的小步](docs/three-turn-minimum.zh-CN.md)

在素数域的加法群中，任一乘法子群的三个不同陪集的并都有强排序。若子群指数 $d\le7$ 或素数满足 $p\ge8d^5$，则陪集数不限。对大小 $Q\ge8d^5$ 的任意有限域，给定 $t\ge4$ 个不同的步长陪集后，还可指定各步的起点在哪些顶点陪集中。任意素数下，只要子群阶至少为 $8t^6$，任取 $t\ge4$ 个陪集的并也都有强排序。两轨道结论适用于一般有限交换群上在非零元素中自由作用的循环自同构群。[一至三个陪集的证明](docs/prime-multiplicative-cosets.zh-CN.md) · [指定顶点陪集和小指数证明](docs/coset-polygons.zh-CN.md)

任意有限交换群中，至多含十二个互异非零元素的集合都有强排序。十三元零和集合也都有强排序。十二元证明用到了十三阶行列式谱、28 个商群中的路径或整数高度，以及最后 110 种分布的 117 个整数系数。证明以独立验证的十一元定理为起点。Costa 等人所报的一般界为 20。任意大小的猜想仍然开放。[十二元证明](docs/twelve-element-sets.zh-CN.md) · [检查记录](docs/verification-twelve.md) · [十一元证明](docs/eleven-element-sets.zh-CN.md)

设 $q$ 为任意素数幂。在 $\mathbb F_q^2$ 中任选若干条过原点的直线，取出线上全部非零向量，所得集合都有强排序。当 $q>2$ 时，证明构造一条简单圈，其中每个指定向量恰好用作一步。[平面构造及七元域算例](docs/plane-line-orderings.zh-CN.md)

若某个群同态将集合的全部 $n$ 个元素映到同一个 $q$ 阶元素，其中 $q\ge2$，则 $n\le\max\{2q+1,q(q^2-117)/320\}$ 时有强排序。取 $q=101$，此界为 3,182。当 $q\ge2^{100}$ 时，任意大小都成立。更一般地，根据可能的零和子集大小，将距离为其中一个大小的前缀时刻连边。只要任一时刻的邻点数至多为 $n/2^{100}$，集合就有强排序。[三次界](docs/zero-block-lengths.zh-CN.md) · [所有大小的度数判据](docs/sparse-length-forest.zh-CN.md)

设群同态的核内、核外各有至少一个原集合元素。如果核内部分有弱序，核外元素的商像多重集也有弱序，则原集合有强排序。弱序只要求非空前缀和互异，核外元素的商像可以重复。若只有一个商像多出一份，只需去重后的商像集合有强排序。因此，任何与最小反例相交且没有包含它的子群，都要求核外元素的商像至少多出两份。[提升证明及模 25 的例子](docs/weak-kernel.zh-CN.md)

若删去至多三个元素后，剩余集合的每个非空子集的和都非零，则原集合在任意大小下都有强排序。一般地，若删去 $h$ 个元素后剩余至少 $2h^2+2h+1$ 个元素，且剩余集合有上述性质，也能得到强排序。证明用相邻交换避开指定顶点。[证明、算例及两个禁点的最优界](docs/forbidden-prefixes.zh-CN.md)

若落在子群内的元素至少有三个，且已有强排序，则再加入任意三个子群外元素，整个集合都有强排序。对四个外元，结论也成立，唯一留下的商像类型是同一个非零二阶元素出现四次。商群及子群内的元素个数都没有上界。[三个和四个外元的证明](docs/few-outside.zh-CN.md)

设 $P$ 是任意奇素数幂阶的有限交换群。$P\times C_2$ 中每个由 10、11 或 12 个互异非零元素组成的集合都有强排序。两个分块构造和 54 个整系数覆盖了两个陪集的全部元素数分布。[指数二情形](docs/index-two-orders.zh-CN.md)

任意维数的 $\mathbb F_3^r$ 中，每个至多含 22 个互异非零向量的集合都有强排序。四维的计算验证了 13,622,716 个商群多重集的排序。更高维数只需计数并处理一对落在同一纤维中的元素。[三元证明](docs/ternary-orders.zh-CN.md)

任意有限交换 $p$ 群中的十个互异非零元素都有强排序。对任意奇素数 $p$，十一元、十二元集合也有强排序。整系数判据适用于任意秩和指数。这两份证明均独立于 2026 年搜索论文所报的一般大小界。[系数证明](docs/primary-coefficients.zh-CN.md) · [检查命令与输出](docs/verification-ternary-primary.md)

设 $D_k$ 是 $k$ 阶零一矩阵的行列式绝对值的最大值。任一大小为 $k$ 的极小反例，在原群内生成的子群的阶至多为 $D_k$。任何能在每个排序中命中一个真连续段的零和子集族，其指示向量都在有理数上满秩。证明用到 Kravitz 的整数坐标构造。[子群阶数界](docs/minimal-obstructions.zh-CN.md)

若两个互不相交的块各自具有不同的子集和，则它们的并有强排序。在向量空间中，若至少 42 个向量能分成三个线性无关块，它们在任意域上都有强排序。在二元向量空间中，只要集合中最多能选出四个两两不交的非空零和子集，它就有强排序，集合大小任意。[分块构造](docs/independent-blocks.zh-CN.md) · [三个块的界及二元证明](docs/binary-zero-packing.zh-CN.md)

$\mathbb F_2^6$ 的 63 个非零向量的每个子集都有强排序。原提升证明给出的任意维数上界是 53。第 33 项检验把界提高到 64。沿有限交换 $2$ 群的倍增子群逐层应用此定理，还能给大小无界的一族集合排序。另一份证书在给定零和关系条件下，给出 21 个向量的随机排序失败的概率上界。[二元群的插入构造](docs/binary-lift.zh-CN.md) · [概率证书](docs/binary-intervals.zh-CN.md) · [复算记录](docs/verification-2026-11-28.md)

Jared Wilder 已于 2026 年 9 月 11 日 18:47:28 UTC 报告了 $C_{29}$ 中大小 21 至 28、$C_{31}$ 中大小 21 至 30、$C_{37}$ 中大小 21 至 36、$C_{41}$ 中大小 21 至 40 和 $C_{43}$ 中大小 30 至 42 的计算。他将这些结果与已发表的 20 元一般界结合。本目录的计算独立覆盖这五个群的所有大小。[Wilder 的原始记录，提交 5b1d424](https://github.com/jaredwilder/graham-alspach-z53-z71/blob/5b1d4244f810c40d6658e2fed0875d0d34fb523a/README.md)

## 2026 年 11 月 27 日的后续结果

每个足够大的集合都有强排序，包括总和 $s$ 非零且 $-s$ 属于集合的情形。证明加强了 Nguyen、Tran 和 Vu 的局部交换与稠密子群构造，并使用 Bedert 等人在附录 A 中给出的指定端点路径。绝对阈值的数值仍未知。[证明的前 3 节](docs/large-set-notes.zh-CN.md)

小阶群的完整验证从 32 阶推进到 39 阶。如果同态把集合的每个元素都映到同一个阶为 $q$ 的元素，那么集合的大小至多为 $2q+1$ 时也有强排序。若存在大小为 $k$ 的反例，则阶至多为 $(3k^{k/2})^k$ 的群中也有反例。所有大小的猜想仍然开放。[证明第 4 至 6 节](docs/large-set-notes.zh-CN.md) · [复算记录与分工](docs/verification-2026-11-27.md)

## 已发表的论文

证明见 [docs/strong-sequencings.pdf](docs/strong-sequencings.pdf)（英文）。
中文副本 [docs/strong-sequencings-zh.pdf](docs/strong-sequencings-zh.pdf) 内容相同。
英文论文也发布在 aiXiv 上，编号 [aiXiv:2611.03107](https://aixiv.online/abs/2611.03107)，带时间戳和哈希。

## 结果

- **定理 A。** 阶不超过 32 的每个交换群都是强可序列化的：对 55 个群中的每个群 G，$G\setminus\{0\}$ 的全部 2^(n−1) 个子集都有序列化排列。Ollis 的综述只对阶不超过 21 的交换群列出了完整验证。一次计算机搜索证明这个定理。对搜索步数最多的群 F₂⁵，第二个证明用到 GL(5,2) 下的 686 个代表和一份证书。
- **定理 B。** 设 H 是 G 的子群，陪集 c + H 在 G/H 中的阶是 q。设 $A\subseteq (H\setminus\{0\})\cup(c+H)$，A 有 m 个元素落在 c + H 中，且 1 ≤ m < q。再设 A 落在 H 中的元素少于 15·2^(m−1) 个。那么 A 有一个排列，它的每一段（包括整个排列）的和都不为零。这 m 个陪集元素可以按任意给定的次序出现。
- **定理 C。** 设一个和为 0 的排列的非空部分和两两不同。删去任意一项，再循环移位，使紧跟在删去项后面的那一项排在最前。结果中没有任何一段的和为 0。所以和 s ≠ 0 且 $-s\notin A$ 的集合，可以归结为和为零的集合 $A\cup\{-s\}$。
- **PDF 第 7 节。** Costa、Della Fiore、Fontana 和 Vena 公开的搜索代码（[arXiv:2603.20961](https://arxiv.org/abs/2603.20961)，Zenodo 记录 18997905）有四处缺口。每处缺口都有具体的见证。我们没有重新检验他们的上界 20、22 和 23。

这篇论文把总和 s 非零且 $-s\in A$ 的大集合作为开放问题。它引用的两篇预印本都证明大集合可以排成非空前缀和互异。Kuang 和 Wang 还在加法维数足够高时证明了强排序。[Nguyen、Tran 和 Vu](https://arxiv.org/abs/2610.40712) · [Kuang 和 Wang](https://arxiv.org/abs/2610.34424)

| 结果 | 证明 | 检验 |
|---|---|---|
| 定理 A | 直接搜索全部子集 | `scripts/brute_force_abelian.cpp`，由 `scripts/brute_force_reference.py` 检验 |
| F₂⁵ 情形下定理 A 的第二个证明 | 覆盖引理和证书 | Lean `BinaryFive.sequenceableByExtensions`、`scripts/binary_five_verify.py` |
| 小集合（引理 4.1） | 证书 | `scripts/check_tree.py` |
| t < 2^(m+1) 时的定理 B | 贪心引理和编织引理 | Lean `GroupSequencing.cosetSequencing` |
| t < 15·2^(m−1) 时的定理 B | 手工证明，用到引理 4.1 | 例子见 `scripts/coset_paths.py` |
| 定理 C | 圈与剪开 | Lean `GroupSequencing.deleteAtCut` |
| 第 7 节 | 见证和一次重放 | `scripts/audit_source.py`，日志 `certificates/source-audit.txt` |

## 怎样检验这些结果

在本目录运行下面的命令。
Python 检验只需 Python 3.10 或更高版本，只用标准库。
C++ 程序和重建的证书都放进一个新建的临时目录，所以这些命令不往仓库里写任何文件。

1. 检验全部证书、F₂⁶ 中的 2,016 个集合、陪集例子、审计见证，并检查 PDF 的表 1 和表 3 与各自的日志一致（约 10 秒）。末行以 `PASS` 开头。

   ```sh
   python scripts/replay.py
   ```

2. 证明定理 A：对阶不超过 32 的 55 个交换群，逐个搜索 $G\setminus\{0\}$ 的每个子集（24 个硬件线程上约 5 分钟）。脚本先拿这个程序和一个 Python 参考实现比对：比对群的清单，再比对阶 8 到 12 的 9 个群中每个子集的序列化排列个数（约 25 秒）。每条命令的末行都以 `PASS` 开头。除秒数外，搜索的输出与 `certificates/brute-force.txt` 相同。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 -march=native scripts/brute_force_abelian.cpp -o "$out/brute-force"
   python scripts/brute_force_reference.py "$out/brute-force"
   "$out/brute-force"
   ```

3. 用 Burnside 引理计算 GL(5,2) 的轨道数。结果与 PDF 的表 2 一致。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O2 scripts/binary_five_orbit_counts.cpp -o "$out/orbit-counts"
   "$out/orbit-counts"
   ```

4. 从头重新生成证书。生成器是确定性的，输出与 `certificates/` 中的文件逐字节相同。

   ```sh
   out=$(mktemp -d)
   python -B scripts/build_tree.py 7 "$out/universal-7.json"
   python -B scripts/check_tree.py "$out/universal-7.json"
   python -B scripts/binary_five_generate.py "$out/binary-five.json"
   python -B scripts/binary_five_verify.py "$out/binary-five.json"
   cmp "$out/universal-7.json" certificates/universal-7.json
   cmp "$out/binary-five.json" certificates/binary_five.json
   ```

5. 用精确运算对 k = 3, …, 15 重放公开的搜索算法（约 1 分钟）。输出与 `certificates/source-audit.txt` 相同。

   ```sh
   python -B -u scripts/audit_source.py --from-size 3 --through-size 15 --depth 7 --nodes 220000
   ```

6. 在原始的 Zenodo 文件上运行审计见证。这一步会下载 `treeSearch.py`（12,868 字节），并且需要 NumPy。

   ```powershell
   $sourceFile = Join-Path $env:TEMP 'group-sequencing-zenodo-18997905.py'
   curl.exe -fLsS 'https://zenodo.org/api/records/18997905/files/treeSearch.py/content' -o $sourceFile
   uv run --with numpy python scripts/replay.py --source $sourceFile
   ```

7. 编译 Lean 库并用 Nanoda 独立重放十七个导出的定理。验证器先核对十八个命题文件。它使用 Lean 4.35.0-rc4 和同版本 Mathlib，允许的公理为 `propext`、`Classical.choice`、`Quot.sound`。新克隆的仓库可加 `--cache` 获取编译好的依赖。

   ```sh
   python scripts/verify_lean.py
   ```

8. 用 Python 3.13 复算证明例子，全程不到一秒。局部交换例子输出 48/120，$q=5$ 时输出 66 例，三个独立块的概率界为 39511/39585。

   ```sh
   python -B scripts/check_proof_examples.py
   ```

9. 在 CPU 上检查 33 至 39 阶的全部十个交换群。Python 参考程序独立地用 Burnside 引理核对轨道数。每个群给出一行 `PASS`。12 个线程运行这十个搜索约需四分钟。要快速核对已存计数，运行 `python -B scripts/check_group_orbits_reference.py --log certificates/group-orbits.txt`。

   ```sh
   out=$(mktemp -d)
   g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
   python -B scripts/check_group_orbits_reference.py --binary "$out/groups"
   "$out/groups" 33 39 12 > "$out/groups.txt"
   for factors in 2,18 3,12 6,6; do
     "$out/groups" --group "$factors" 12 >> "$out/groups.txt" || exit 1
   done
   python -B scripts/check_group_orbits_reference.py --log "$out/groups.txt"
   ```

本轮新增的三条 Lean 定理分别核对局部交换能产生的前缀位置集数、最后一条边的添加条件，以及 $m\le2q$ 时只需检查长度 $q$ 的连续段。概率估计、$2q+1$ 的端点情形、群阶界和有限枚举分别见手工证明与检验程序。[复算记录](docs/verification-2026-11-27.md)

10. 用 Python 3.13 复算概率证书，耗时不到一秒。末行是 `PASS: all five binary interval bounds`。Lean 还验证了关系码维数至多为 10 时所用的二项式不等式。

    ```sh
    python -B scripts/check_binary_intervals.py
    ```

11. 复现六维二元向量空间的两次计算。Python 驱动从五维证书提取路径。两次有限搜索都检查生成的见证。两次搜索合计约 16 秒。缺失 19 项的最后一层有 366180 个代表。Burnside 检查独立计算各层的轨道数。新的 Lean 证明覆盖贪心选边以及每对元素的两种顺序。二元提升笔记给出由此构造强排序的证明。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/check_binary_lifts.cpp -o "$out/lifts"
    python -B scripts/check_binary_lifts.py --exe "$out/lifts"
    g++ -std=c++17 -O3 -march=native scripts/binary_six_orbits.cpp -o "$out/dense"
    "$out/dense" 6 19 > "$out/dense.txt"
    python -B scripts/binary_six_burnside.py "$out/dense.txt"
    ```

12. 用支持 128 位无符号整数的 C++17 编译器复算四维三元群。普通 CPU 约需 30 秒。最后一行含 `distinct_full_rank_orders=13622716 distinct_lower_rank_profiles=1`。程序按集合大小、同纤维对数及核中元素数，逐项核对两种独立计数。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ternary_orders.cpp -o "$out/ternary"
    "$out/ternary" 10 22
    ```

13. 用 Python 3.13 在单个 CPU 核上复算全部整系数，约需一分钟。程序打印每个系数，最后一行是 `PASS: coefficient gcds 1, 4, 8`。三元情形和形式群论证各有书面证明。Lean 已验的命题见命令 7。

    ```sh
    python -B scripts/primary_coefficients.py
    ```

14. 用 Python 3.13 复算指数二情形的 54 个整数系数。程序还直接展开一个多项式，得到 $-263$。普通 CPU 约需三秒。最后一行是 `PASS: 54 coefficients in 27 profiles`。

    ```sh
    python -B scripts/index_two_coefficients.py
    ```

15. 在普通 CPU 上验证一般十元定理。C++17 程序在十八个商群中计算生成多重集的数量，逐个验证得到的排序或位置分配。Python 程序复算剩余 43 种分布的整数系数。按轨道大小加权，共有 20,114,359 个带标签分布。编译后用 Python 3.13 运行约需六秒，末行为 `PASS: 18 quotients, 43 residual profiles, 51 integer coefficients`。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/ten_quotient_profiles.cpp -o "$out/ten"
    python -B scripts/check_ten_sets.py --binary "$out/ten"
    ```

16. 在单核 CPU 上验证一般十一元定理。上述两份程序共覆盖 5,117,787,240 个带标签分布。复算约需十二分钟，末行为 `PASS: 25 quotients, 70 residual profiles, 72 integer coefficients`。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=11 scripts/ten_quotient_profiles.cpp -o "$out/eleven"
    python -B scripts/check_ten_sets.py --size 11 --binary "$out/eleven"
    ```

17. 对十二元情形核对前 25 个商群和整数证书。轨道权重之和为 17,402,190,661。最后一行是 `PASS: 25 quotients, 110 residual profiles, 117 integer coefficients`。用单核 CPU 枚举商群约需六分钟。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -DSEQUENCING_LENGTH=12 scripts/ten_quotient_profiles.cpp -o "$out/twelve"
    python -B scripts/check_ten_sets.py --size 12 --binary "$out/twelve"
    ```

18. 核对十二元情形的另外三个素数阶商群。程序输出三行，每行以 `open=0` 结尾。每个素数各有 271 种重数类型，共覆盖 619,054,830,105 个带标号分布。用 C++17 编译后，在单核 CPU 上约需八分钟。

    ```sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native scripts/twelve_large_quotients.cpp -o "$out/large"
    "$out/large"
    ```

19. 检查两个长度判据的整系数矩阵和端点情形。Python 约用半秒，核对 76,450 组两个方程和 273,003 组三个方程。末行是 `PASS: 312 distinct masks and the degree bound D <= n/2^100`。

    ~~~sh
    python -B scripts/check_zero_lengths.py
    ~~~

20. 重新计算二元证明中的精确概率和表中差值。Python 在一秒内输出 `PASS 40 margins, minimum 3`。

    ~~~sh
    python -B scripts/check_packing.py
    ~~~

21. 检查平面构造中需要有限计算的参数。较大的域已由不等式覆盖。Python 约两秒输出 `PASS 22 fields, 742 (q,t) pairs, 160106 gap profiles`。

    ~~~sh
    python -B scripts/plane_line_orderings.py
    ~~~

22. 在七个循环群的商中，把每对满足条件的弱排序代入提升构造。Python 在一秒内输出 `PASS: 9016 lifts over seven cyclic quotients and the C25 example`。

    ~~~sh
    python -B scripts/check_weak_lift.py
    ~~~

Lean 验证了纤维元素的选择、避开一个顶点的相邻交换，以及两个子集方程何时唯一确定两个未知元。群的归约、整数系数、概率估计和各结构定理见书面证明与复算程序。[纤维元素的分配](docs/fiber-choices.zh-CN.md) · [相邻交换](lean/GroupSequencing/AvoidVertexStatement.lean) · [两个子集方程](lean/GroupSequencing/TwoSubsetStatement.lean) · [检查 19 至 22 及输出](docs/verification-structures.md)

23. 对 2 至 287 的子群阶计算模分圆多项式的余式和系数最大公约数。Python 3.13 在一秒内完成，末行为 `PASS: 286 subgroup orders and both C61 classes`。

    ~~~sh
    python -B scripts/check_multiplicative_cosets.py
    ~~~

24. 验证素数域中指数至多为七时余下的参数。Python 3.13 在一秒内输出 `PASS 7050 polygons and 4 direct words`。Lean 验证了各顶点非零且 $m$ 次幂互异时，整个标量倍循环中的顶点互异。特征和估计和整系数计算见证明。[形式命题](lean/GroupSequencing/ScalarPolygonStatement.lean) · [证书数表](docs/coset-polygons.zh-CN.md)

    ~~~sh
    python -B scripts/check_coset_patterns.py
    ~~~

25. 构造逆元对集合的排序，逐一核对每个输出排列的所有非空真连续段。模数 2 至 19 的前四项计数是 2,026、11,780、1,590 和 33,414。模 7、11、13 时最后四项计数为 1,144、510、116 和 348，各判据允许重叠。Python 3.13 耗时不到一秒。Lean 证明反射所得的两组顶点各自互异且彼此不交。步的符号、缺项的位置和删步结论见书面证明。[形式命题](lean/GroupSequencing/ReflectedPathStatement.lean) · [构造](docs/inverse-pairs.zh-CN.md)

    ~~~sh
    python -B scripts/check_inverse_pairs.py
    ~~~

26. 用普通 CPU 核对循环群中的整数和判据。Python 遍历 $N\le14$ 的 3,015 个符合条件的正代表集合，以及 $N\le11$ 的 4,297 对有符号列表。随后检验 $N\le15$ 时只有一个可能倍数和小步总和受限的情形。两类计数分别为 2,417 和 2,327。最后一行给出 704 个间距构造和 939 个拆步例子。Python 3.13 耗时不到一秒。[证明和样例](docs/three-turn-minimum.zh-CN.md)

    ~~~sh
    python -B scripts/check_two_turns.py
    ~~~

27. 使用 C++17 编译器和 Python 3.13 检查 40 至 43 阶的全部六个交换群。程序直接检验每个代表排列的前缀和。最后的 Python 命令给出六个相符的 Burnside 轨道计数。使用 16 个 CPU 线程时共耗时约 48 分钟。只核对已保存的轨道计数时，把最后一条命令的日志路径改为 `certificates/group-orbits-40-43.txt`。[各群结果](docs/orders40-43.zh-CN.md)

    ~~~sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -march=native -pthread scripts/check_group_orbits.cpp -o "$out/groups"
    "$out/groups" 40 43 16 > "$out/orders.txt" || exit 1
    for factors in 2,20 2,2,10; do
      "$out/groups" --group "$factors" 16 >> "$out/orders.txt" || exit 1
    done
    python -B scripts/check_group_orbits_reference.py --log "$out/orders.txt" --min-order 40 --max-order 43
    ~~~

28. 在四个群中核对配对构造，其中一例有六个元素的非零投影相同。第二条命令检查六个块的 720 种次序，以及一个含 18 个投影为零的元素的 35 步例子。Python 3.13 用时不到一秒。Lean 证明在指定关系下交换两对元素会严格增大配对和的张成空间。群中的排序和概率界见书面证明。[Lean 命题](lean/GroupSequencing/PairExchangeStatement.lean) · [素域商](docs/pair-sums-and-rank.zh-CN.md) · [尾段估计](docs/quotient-rank-tails.zh-CN.md)

    ~~~sh
    python -B scripts/check_pair_sums.py
    python -B scripts/check_quotient_rank_tails.py
    ~~~

29. 为四维的 23,098 个集合及另 420 个样例构造二元强排序。第二条命令用七个块的全排列检查条件计数，再构造 28 个排序，其中尾段最长有十步。两条命令合计约一秒。[仿射边界](docs/binary-rank-pairs.zh-CN.md) · [更长的尾段](docs/binary-rank-tails.zh-CN.md)

    ~~~sh
    python -B scripts/check_binary_rank_pairs.py
    python -B scripts/check_binary_rank_tails.py
    ~~~

30. 构造子空间余集与矩形的排序。第一条命令检查 36 个子空间余集，469 次删一步、375 次删两步的构造，以及 96 次加入子空间内部元素和两类切去外部步的构造。第二条检查 2,112 对坐标轴子集。第三条检查真子空间内的 34 个子集、六个张成子集、32 次加入单个例外元素，以及有两个例外元素的 21 步例子。三条命令合计不到一秒。[子空间定理](docs/binary-subspace-complements.zh-CN.md) · [矩形定理](docs/binary-rectangle-margins.zh-CN.md) · [超平面内的张成子集](docs/binary-hyperplane-coset.zh-CN.md) · [两个例外元素](docs/binary-hyperplane-slice.zh-CN.md)

    ~~~sh
    python -B scripts/check_binary_subspace.py
    python -B scripts/check_rectangle_axes.py
    python -B scripts/check_binary_hyperplane.py
    ~~~

31. 验证删去的向量具有一至两个独立关系时用到的有限情形。第一条命令检查维数至九的 120 个代表及 28 个缺去三步的构造。第二条检查六对未访问顶点、超平面中的两个指定顶点，以及由三组关系组成的例子。两条命令各耗时不到一秒。[一个关系](docs/binary-circuit-complements.zh-CN.md) · [两个关系](docs/binary-two-relations.zh-CN.md)

    ~~~sh
    python -B scripts/check_binary_circuits.py
    python -B scripts/check_binary_theta.py
    ~~~

32. 验证至多十个删项的证书。检查器重新计算轨道权重，与按张成空间得到的总数比较，再逐步检查证书中的每个排序。Python 3.13 约两秒输出 <code>PASS: 223 missing-set orbits, 303 checked orderings</code>。[维数归约与例子](docs/binary-ten-holes.zh-CN.md) · [证书](certificates/binary-dense-orders.txt)

    ~~~sh
    python -B scripts/check_dense_binary.py
    ~~~

33. 检验六维二元空间中 33 个锚点的配对定理。C++17 程序构造匹配，检查所有端点和指定差。五组检验分别覆盖 3,842、7,912、145、15,865 和 15,236 个分布。用 Python 3.13 与 GCC 编译后运行约 100 秒。末行报告规模 64。驱动程序从 `certificates/binary_five.json` 读取五维轨道代表元，其完备性由第 4 项检验。Sidon 差集的界另有手工证明。[有限归约及结果](docs/binary-anchored-pairs.zh-CN.md) · [Sidon 差集](docs/binary-sidon-near-linear.zh-CN.md)

    ~~~sh
    out=$(mktemp -d)
    g++ -std=c++17 -O3 -Wall -Wextra scripts/check_binary_anchors.cpp -o "$out/anchors"
    python -B scripts/check_binary_anchors.py --through 64 --binary "$out/anchors"
    ~~~

34. 核对对数维数界、从一个弱排序余集出发的构造及秩判据。第一条命令切开一个 51 步的弱排序，再检查 22,577 个非空真区间。第二条命令检查样例分块布局的 3,754 个真区间和一个 18,435 步的秩算例。两条合计不到一秒。[维数界](docs/logarithmic-obstruction.zh-CN.md) · [秩算例](docs/high-rank-block-review.zh-CN.md)

    ~~~sh
    python -B scripts/check_logarithmic_obstruction.py
    python -B scripts/check_high_rank_blocks.py
    ~~~

35. 检验奇阶核上两类提升，合计不到一秒。闭路例子分别有 15 和 21 步，开路例子包括非分裂素数阶提升及一个九步障碍。程序检查后者全部 33 组符合重数的转移。另有经过两种九阶层和循环核层的完整提升各一个，以及三处单陪集插入。第 7 条命令用 Lean 验证反射截面等式。群中的排序见书面证明。[闭路](docs/full-fiber-cycles.zh-CN.md) · [开路](docs/open-full-fibers.zh-CN.md) · [Lean 命题](lean/GroupSequencing/ReflectionHeightStatement.lean)

    ~~~sh
    python -B scripts/check_reflection_fibers.py
    python -B scripts/check_open_full_fibers.py
    ~~~

36. 重构三元补集的排序例子，两条命令合计不到一秒。第一条命令核对 658 个点对计数以及两个各含 299 个真区间的例子。第二条命令给 243 个秩二支撑集分类，检查三个构造词的全部真区间，分别为 252、2,774 和 2,774 个。第三个词在闭核排序处交换接点，程序还核对直接拼接会失败。[三元极值附近的结构](docs/ternary-extremal-dimension.zh-CN.md) · [两个关系和直和](docs/ternary-nullity-two.zh-CN.md)

    ~~~sh
    python -B scripts/check_ternary_extremal.py
    python -B scripts/check_ternary_nullity_two.py
    ~~~

37. 核对环的拼接、三阶核上指定投影次序的精确判据，以及商中两步互为相反数的构造。拼接在闭路和开路上分别有 21 和 18 对有效切点。后两条命令核对固定投影笔记中的 15 点表和 27 步高度串，以及 45 阶群中两次遍历 90 种插入的障碍。合计约两秒。[切点计数](docs/two-block-fiber-cycles.zh-CN.md) · [固定投影](docs/three-translated-cycles.zh-CN.md) · [互为相反数的两步](docs/two-opposite-steps.zh-CN.md)

    ~~~sh
    python -B scripts/check_cycle_splice.py
    python -B scripts/check_three_translated_cycles.py
    python -B scripts/check_two_opposite_steps.py
    ~~~

38. 核对直线并集及商中一步的两种展开方式，合计不到一秒。域阶为 101 时，三组直线数上界为 139、996 和 1,392。第二条命令核对 81 个高度分布和 12,768 条三顶点路径。[任意维数的直线并](docs/space-line-orderings.zh-CN.md) · [展开一步](docs/quotient-edge-expansions.zh-CN.md)

    ~~~sh
    python -B scripts/check_space_line_orderings.py
    python -B scripts/check_quotient_expansions.py
    ~~~

39. 核对笛卡尔积提升、从零和子集删一项的计数以及循环核上多个陪集的拼接。第一条命令为笛卡尔积笔记检查一个 32 步积空间环，以及 $C_7$ 中容量二到十的反射拼接。它再为删一项笔记检查中点障碍和一个权重为 2/21 的七元素例子。末条命令包含一条 17 步开路径。合计不到一秒。[笛卡尔积](docs/cartesian-amplification.zh-CN.md) · [删一项](docs/packing-one-shadows.zh-CN.md) · [循环核](docs/cyclic-kernel-fibers.zh-CN.md)

    ~~~sh
    python -B scripts/check_amplification_descent.py
    python -B scripts/check_cyclic_kernel_fibers.py
    ~~~

40. 检查循环群中的有序分块和二元七点例。程序输出 $C_7$ 的 90 个分块和 $C_9$ 的 396 个分块，并检查七个二元向量的全部 128 个分块。Lean 在第 7 项核对交换论证中的极值选择。两块的路径论证见[完整证明](docs/packing-two-swaps.zh-CN.md)。

    ```sh
    python -B scripts/check_packing_swaps.py
    ```

41. 检查一个元素只在两个零和子集中的例子。程序核对 54 种短区间位置参数与 24 个直接子集和计数，再核查模 729000000 下的 54001 个不同顶点。两条命令使用 Python 3.13，各耗时不足一秒。[判据及实例](docs/marked-zero-subsets.zh-CN.md)

    ```sh
    python -B scripts/check_zero_subset_frequency.py
    ```

## 文件

- `docs/strong-sequencings.tex` 和 `docs/strong-sequencings.pdf`：证明（英文），导言区在 `docs/preamble-en.tex`。
- `docs/strong-sequencings-zh.tex` 和 `docs/strong-sequencings-zh.pdf`：中文副本，导言区在 `docs/preamble-zh.tex`。
- `docs/brute-force-table.tex` 和 `docs/brute-force-table-zh.tex`：表 1。命令 `python scripts/brute_force_table.py` 从 `certificates/brute-force.txt` 生成它们，`python scripts/replay.py` 检查它们与日志一致。
- `docs/audit-table.tex` 和 `docs/audit-table-zh.tex`：表 3。命令 `python scripts/audit_table.py` 从 `certificates/source-audit.txt` 生成它们，`python scripts/replay.py` 检查它们与日志一致。
- `certificates/`：F₂⁵ 的证书、至多 7 个元素的集合的证书、直接搜索的日志和审计日志。
- `scripts/`：检查器、生成器、直接搜索程序及其 Python 参考实现、审计脚本和 Lean 检查脚本。
- `lean/GroupSequencing/`：Lean 文件。每个 `*Statement.lean` 文件存放一条命题，去掉 `Statement` 的同名文件存放它的证明。库的根文件是 `lean/GroupSequencing.lean`。
