# Alspach 猜想：有限交换群中的强可序列化

[English](README.md)

作者：Zexin Lin。日期：2026 年 11 月 27 日。

Ollis 这样记录 Alspach 猜想（[Electron. J. Combin. 32(1) (2025), #DS10v3，猜想 38，第 31 页](https://doi.org/10.37236/30)）：“每个有限交换群都是强可序列化的。”
如果有限交换群 G 的每个子集 $A\subseteq G\setminus\{0\}$ 都有序列化排列，就称 G 是强可序列化的。
序列化排列是 A 的这样一个排列：除整个排列外，任何一段连续项的和都不为 0。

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

7. 在仓库根目录的 Lake 工程里编译 Lean 库，并在独立检查器 Nanoda 中重放六个主定理。脚本先检查八个命题文件没有改动，并检查每个定理恰好证明它的命题。脚本使用 Lean 4.35.0-rc4 和 Mathlib `v4.35.0-rc4`，只接受 `propext`、`Classical.choice` 和 `Quot.sound` 三个公理。在新克隆的仓库上，加 `--cache` 先下载编译好的 Mathlib 文件。

   ```sh
   python scripts/verify_lean.py
   ```

8. 用 Python 3.13 复算证明例子，全程不到一秒。局部交换例子输出 48/120，$q=5$ 时输出 66 例。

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

## 文件

- `docs/strong-sequencings.tex` 和 `docs/strong-sequencings.pdf`：证明（英文），导言区在 `docs/preamble-en.tex`。
- `docs/strong-sequencings-zh.tex` 和 `docs/strong-sequencings-zh.pdf`：中文副本，导言区在 `docs/preamble-zh.tex`。
- `docs/brute-force-table.tex` 和 `docs/brute-force-table-zh.tex`：表 1。命令 `python scripts/brute_force_table.py` 从 `certificates/brute-force.txt` 生成它们，`python scripts/replay.py` 检查它们与日志一致。
- `docs/audit-table.tex` 和 `docs/audit-table-zh.tex`：表 3。命令 `python scripts/audit_table.py` 从 `certificates/source-audit.txt` 生成它们，`python scripts/replay.py` 检查它们与日志一致。
- `certificates/`：F₂⁵ 的证书、至多 7 个元素的集合的证书、直接搜索的日志和审计日志。
- `scripts/`：检查器、生成器、直接搜索程序及其 Python 参考实现、审计脚本和 Lean 检查脚本。
- `lean/GroupSequencing/`：Lean 文件。每个 `*Statement.lean` 文件存放一条命题，去掉 `Statement` 的同名文件存放它的证明。库的根文件是 `lean/GroupSequencing.lean`。
