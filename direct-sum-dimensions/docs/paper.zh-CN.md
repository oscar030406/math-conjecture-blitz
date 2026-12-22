---
title: 直和的最大 DS 维数与最大图维数
author: Zexin Lin
date: 2026 年 12 月 22 日
header-includes:
  - \renewcommand{\tablename}{表}
  - \renewcommand{\abstractname}{摘要}
abstract: |
  两个概念类的直和（direct sum）以一对输入为自变量，为两个任务各预测一个标签。Hanneke、Moran 和 Waknine 提出问题：直和的图维数、Natarajan 维数、Littlestone 维数以及 Daniely–Shalev-Shwartz 维数（Daniely–Shalev-Shwartz dimension, DS dimension）如何依赖于两个类各自的维数。Natarajan 维数和 Littlestone 维数已有精确答案。DS 维数和图维数则此前只确定到常数因子。本文构造出一组概念类，其直和的 DS 维数与“较小因子维数的两倍加上较大因子维数”至多相差一个平方根量级的项，在主阶上与 Wang 给出的上界吻合。由此可知，两个类的维数相等且较大时，直和几乎能把 DS 维数变为原来的三倍，而以往的构造只达到两倍半。另外还证明，直和所能达到的最大图维数，恰好等于 Dudley 研究过的一个量，即两个集族两两交集的最大 VC 维数。维数相等时，这一最大值随维数线性增长，常数介于 4.770 与 8.3826 之间，此前的结果给出的下界和上界分别为 3.5 和 9.089。
---

## 1. 引言

两个学习任务的直和中，一个样本 $(x,x')$ 带有两个标签。假设由两个任务各自的假设组成，记为 $f\otimes g$，作用方式为 $(f\otimes g)(x,x')=(f(x),g(x'))$。对概念类 $\mathcal F$ 和 $\mathcal G$，记 $\mathcal F\otimes\mathcal G$ 为所有这类对组成的类。Hanneke、Moran 和 Waknine 在 [9] 的公开问题 6 中提出如下问题：当 $\dim$ 取图维数（graph dimension）、Natarajan 维数、Littlestone 维数或 Daniely–Shalev-Shwartz 维数（Daniely–Shalev-Shwartz dimension, DS dimension）时，$\dim(\mathcal F\otimes\mathcal G)$ 如何随 $\dim(\mathcal F)$ 和 $\dim(\mathcal G)$ 变化？同一问题也是 [10] 的公开问题 7。这些维数决定多类学习的性质，其中 DS 维数刻画可学习性 [1]，图维数控制一致收敛和经验风险最小化 [3]。换成学习的说法，问题就是：同时学两个任务，代价能否高于分别学习每个任务。

四个维数中有两个已有精确答案。记两个因子的维数为 $a$ 和 $b$。直和的 Natarajan 维数介于 $a+b-2$ 与 $a+b$ 之间 [9]。Shmalo [18] 和 Wang [21] 给出了精确公式，公式用到在一点固定标签后所得子类的维数。对 Littlestone 维数，Dewasurendra [5] 否定了 [9] 中断言的可加性，Wang [21] 证明了同类型的精确公式，其值等于两个维数之和，或比和少 1。

另外两个维数的已知结果没那么精确。对 DS 维数，Shmalo [19] 否定了 [9, Prop. 3(2)] 给出的下界 $a+b-1$，并证明了紧的下界 $\max(a,b,a+b-2)$，这一下界也见于 [14, 21]。上界方面，Shmalo [19] 和 Omar [14] 证明了约为 $2(a+b)$ 的界，Wang [21, Thm. 6.2] 将其改进为 $\min(2a+b-1,a+2b-1)$，并给出了达到 $a+b+\lfloor\min(a,b)/2\rfloor$ 的构造。因此，对 DS 维数均为 $d$ 的两个类，最大可能值此前只知道介于约 $2.5d$ 与 $3d-1$ 之间。对图维数，Omar [14] 和 Wang [21] 证明了常数乘以 $a+b$ 形式的上界。阶由此确定，常数仍未解决。

本文证明，直和的 DS 维数几乎可以达到 Wang 的上界。记 $M(a,b)$ 为 $\mathcal F\otimes\mathcal G$ 的 DS 维数可取的最大值，其中两个类取遍满足 $\mathrm{DS}(\mathcal F)\le a$ 和 $\mathrm{DS}(\mathcal G)\le b$ 的类。

**定理 1.1.** 对所有满足 $1\le a\le b$ 的整数，
$$2a+b-6\sqrt a\le M(a,b)\le 2a+b-1.$$
特别地，当 $d\to\infty$ 时，$M(d,d)/d\to3$。

两个维数相等且较大时，直和几乎能让 DS 维数变为三倍，且 $3$ 恰好是首项常数。上界来自 Wang [21, Thm. 6.2]，第 3.1 节收录了它的简短证明。下界是新的，来自一个显式的有限构造，即定理 3.5。当 $a\ge133$ 或 $121\le a\le129$ 时，这一构造超过了 Wang [21] 此前的下界 $a+b+\lfloor a/2\rfloor$（第 3.3 节）。

构造的思路是让两个因子共享同一个打散集合的一部分。每个因子给 $k$ 个*颜色点*（colour point）$\tau_i$ 着色，直和使用对角点 $(\tau_i,\tau_i)$。每个因子另有 $k$ 个*跟随点*（follower point），每个颜色点配一个，跟随点的标签让该颜色点的颜色沿一个圈变动。这样总共有 $3k$ 个点。每组约 $2\sqrt k$ 个颜色点都有一种专属颜色，任何函数都不能让整组都取这种颜色。若一个因子打散的集合含有完整的一组及其跟随点，它就必须实现这个禁止模式，所以每个因子单独的 DS 维数约为 $k+2\sqrt k$。在直和中，每个对角点上总有一个因子能改变颜色而不凑成禁止模式。由哪个因子来改，由一个下标集合决定，这个集合称为*证书*（certificate）。因此直和能打散全部 $3k$ 个点。

对图维数，最坏情形恰是 Dudley 研究过的一个经典量。记 $S(a,b)$ 为两两交 $A\cap B$ 构成的集族所能达到的最大 VC 维数，其中 $A\in\mathcal A$，$B\in\mathcal B$，而集族取遍满足 $\mathrm{VC}(\mathcal A)\le a$ 和 $\mathrm{VC}(\mathcal B)\le b$ 的情形 [6]。它的增长此前只确定到常数因子。下面证明极限 $\sigma=\lim_{k\to\infty}S(k,k)/k$ 存在，并从上下两侧给出它的界。

**定理 1.2.** (a) 对所有整数 $a,b\ge0$，在满足 $\mathrm d_G(\mathcal F)\le a$ 和 $\mathrm d_G(\mathcal G)\le b$ 的类上，$\mathcal F\otimes\mathcal G$ 的图维数的最大值等于 $S(a,b)$。(b) 极限 $\sigma$ 存在，$4.770<\sigma\le8.3826$，且对每个 $k\ge1$ 有 $S(k,k)\le8.3826\,k$。

作为对比，由 Dudley 的结果和引理 4.2 可得 $3.5\le\sigma\le9.089$（第 4.1 节）。

定理 1.2(a) 之所以成立，是因为图打散在每个点上提出两个二元问题：$f$ 是否取到枢轴标签（pivot label），即该点上固定的参考标签；$g$ 是否取到。因此，直和图打散一个集合，当且仅当两个二元集族能把该集合的所有子集都表示成交集。这一归约也见于 [14]。(b) 的下界构造中，一个集族是汉明球，另一个由有限多种大小的随机集合构成，并含有它们删去少量元素后得到的集合。随机集合能匹配每个子集，误差由汉明球修补。上界方面，先转到并集形式：每个子集都写成 $A\cup B$，而 $A$ 与 $B$ 中较大的一个至少覆盖它的一半。借助这个较大部分计数，就改进了 Dudley 的计数界。

第 2 节给出定义。第 3 节和第 4 节分别证明定理 1.1 和定理 1.2。第 5 节列出公开问题。第 6 节介绍计算部分，以及定理 3.5 在 Lean 4 中的形式化证明。

### 1.1 相关工作

**学习理论中的直和。** Hanneke、Moran 和 Waknine [9] 提出这一问题时附带了三个命题：相差 2 的 Natarajan 维数上下界；Littlestone 维数的可加性；DS 维数的下界 $a+b-1$。Dewasurendra [5] 否定了第二个命题，Shmalo [19] 否定了第三个，并证明了紧的下界 $\max(a,b,a+b-2)$。Natarajan 维数 [18, 21] 和 Littlestone 维数 [21] 都已有精确公式。Omar [14] 解决了 [9] 的另一个问题，并把 $r$ 个类的直和的图维数上界定为 $2D\log_2(3r)$，其中 $D$ 是这些类的图维数之和。More、Das 和 Gupta [12] 研究了直和的不可知学习（agnostic learning）。

最接近的已有工作出自 Wang [21]：该文证明了 DS 维数的上界 $\min(2a+b-1,a+2b-1)$，并构造出达到 $a+b+\lfloor\min(a,b)/2\rfloor$ 的类。Wang 还求出了若干小值，即 $M(1,b)=b+1$、$M(2,b)=b+3$（$b\ge2$）和 $M(3,3)\in\{7,8\}$，并在相差常数因子的意义下界定了图维数。本文确定了 $M(d,d)$ 的首项常数。最坏情形的图维数则等同于 Dudley 函数 $S(a,b)$，对这个函数也得到了新的常数。

**DS 维数的密度方法。** 第 3.1 节的上界依赖于 DS 维数有界的类所满足的一个密度界。这个界由 Daniely 和 Shalev-Shwartz [4] 猜想，Pabbaraju [15] 用代数论证给出了证明。此处使用的形式取自 Wang [21, Lemma D.1]。第 3.2 节的构造是新的，它说明 Wang 的界 $2a+b-1$ 中 $a$ 的系数 2 在 $a\le b$ 时无法再降低。

**并集与交集的 VC 维数。** Dudley [6, 7] 定义了 $S(a,b)$，证明了交集、并集和乘积集给出同一个最大值，并借助 Sauer–Shelah 引理对迹计数，从而得到它的上界。他还得到 $S(1,k)\le 2k+1$，且在 $k\le 3$ 时等号成立。Van der Vaart 和 Wellner [20] 综述了这些结果，并给出 $m$ 个类组合时的显式界。Eisenstat 和 Angluin [8] 以及 Csikós、Mustafa 和 Kupavskii [2] 证明，当 $d\ge5$ 时，VC 维数为 $d$ 的类作 $k$ 重并之后，VC 维数可以达到 $dk\log k$ 量级。他们的构造关注维数随类个数的增长。定理 4.3 和定理 4.4 关心的则是两个等维数类的常数。定理 4.4 的上界细化了 Dudley 的计数。

## 2. 定义与基本事实

本节给出直和、DS 维数、图维数以及集族的 VC 维数的定义，然后证明伪立方体（pseudo-cube）的几个初等性质，供后文使用。记 $[k]=\{1,\dots,k\}$，$\mathbb Z_\ell$ 表示模 $\ell$ 的整数。

**概念类与直和。** 概念类（concept class）是一个非空集合 $\mathcal H\subseteq Y^X$，其元素是从非空定义域 $X$ 到标签集 $Y$ 的函数，两个集合都可以是无限集。对 $W\subseteq X$，用 $\mathcal H|_W=\{h|_W:h\in\mathcal H\}$ 表示限制到 $W$ 上所得的类。$\mathcal F\subseteq Y^X$ 与 $\mathcal G\subseteq Z^{X'}$ 的直和是类
$$\mathcal F\otimes\mathcal G=\{f\otimes g:f\in\mathcal F,\ g\in\mathcal G\},\qquad (f\otimes g)(x,x')=(f(x),g(x')),$$
其中的函数定义在 $X\times X'$ 上，标签取值于 $Y\times Z$ [9]。直和的学习器看到样本 $(x,x')$ 后，必须同时预测两个标签。

**伪立方体与 DS 维数** [1, 4]**。** 设 $W$ 为有限集，$p,q:W\to Y$。对 $x\in W$，若 $q(x)\ne p(x)$，且对每个 $z\in W\setminus\{x\}$ 都有 $q(z)=p(z)$，则称 $q$ 是 $p$ 的一个 $x$-邻居（$x$-neighbour）。$W$ 上的伪立方体是由函数 $W\to Y$ 构成的有限非空集合 $P$，它满足：对每个 $p\in P$ 和每个 $x\in W$，$p$ 在 $P$ 中都有 $x$-邻居。若 $\mathcal H|_W$ 包含 $W$ 上的一个伪立方体，就说类 $\mathcal H$ DS 打散（DS-shatter）有限集 $W\subseteq X$。在 $\mathcal H$ 能 DS 打散的集合中，最大集合的大小即为 DS 维数 $\mathrm{DS}(\mathcal H)$。若不存在最大者，DS 维数记为 $\infty$。当 $Y=\{0,1\}$ 时，$p$ 唯一的 $x$-邻居是把 $p$ 在 $x$ 处的值翻转后得到的函数。对所有翻转都封闭的非空集合只有 $\{0,1\}^W$，因此二值类的 DS 维数就是它的 VC 维数。

**图维数** [3, 13]**。** 设 $W\subseteq X$ 为有限集。若存在函数 $\psi:W\to Y$，使得对每个 $T\subseteq W$，都有某个 $h\in\mathcal H$ 满足
$$\{x\in W:h(x)=\psi(x)\}=T,$$
则称 $\mathcal H$ 图打散（graph-shatter）$W$，$\psi$ 称为枢轴（pivot）。图维数 $\mathrm d_G(\mathcal H)$ 是 $\mathcal H$ 所能图打散的集合的最大规模，关于 $\infty$ 的约定同上。

**集族的 VC 维数。** 设 $\mathcal A$ 是集合 $\Omega$ 的子集族，$W\subseteq\Omega$ 为有限集。若 $\{A\cap W:A\in\mathcal A\}=2^W$，则称 $\mathcal A$ 打散（shatter）$W$。$\mathcal A$ 能打散的集合的最大规模记为 $\mathrm{VC}(\mathcal A)$。打散具有遗传性：若 $\mathcal A$ 打散某个集合，则它也打散该集合的每个子集。令
$$\Phi_d(n)=\sum_{i=0}^{d}\binom ni.$$
Sauer–Shelah 引理 [16, 17] 给出了有限集上迹（trace）的个数上界：若 $\mathrm{VC}(\mathcal A)\le d$ 且 $|W|=n$，则 $|\{A\cap W:A\in\mathcal A\}|\le\Phi_d(n)$。对二值类 $\{\mathbf 1_A:A\in\mathcal A\}$，其图维数等于 $\mathrm{VC}(\mathcal A)$，这一点在命题 4.1 的证明中给出。

估计这些计数时要用到二元熵 $H(x)=-x\log_2x-(1-x)\log_2(1-x)$，并约定 $H(0)=H(1)=0$。标准估计为 $\binom{n}{xn}=2^{(H(x)+o(1))n}$，以及当 $0\le x\le 1/2$ 时 $\Phi_{xn}(n)\le2^{H(x)n}$。

**两个极值函数。** 对 DS 维数，本文研究
$$M(a,b)=\max\{\mathrm{DS}(\mathcal F\otimes\mathcal G):\mathrm{DS}(\mathcal F)\le a,\ \mathrm{DS}(\mathcal G)\le b\},$$
即在满足这两个上界的所有类上，直和所能达到的最大 DS 维数。由命题 3.2，这个值有限。第 4 节研究图维数的类似最大值，命题 4.1 证明它等于 Dudley 函数 $S(a,b)$，该函数的定义见第 4.1 节。两个函数都是对称的，且对每个变元单调不减。

下面的引理说明三件事：伪立方体经过限制后仍是伪立方体，所有函数取值都相同的点不可能出现在打散集中，直和的 DS 维数不小于每个因子的 DS 维数。

**引理 2.1。** 设 $P$ 是有限集 $W$ 上的伪立方体。

(a) 对 $W$ 的每个非空子集 $W'\subseteq W$，限制集 $P|_{W'}=\{p|_{W'}:p\in P\}$ 是 $W'$ 上的伪立方体。

(b) 对每个 $x\in W$，$P$ 中有两个元素在 $x$ 处取值不同。特别地，若类 $\mathcal H$ 的所有函数在点 $x$ 取同一个值，则 $\mathcal H$ DS 打散的任何集合都不含 $x$。

(c) 对任意概念类 $\mathcal F$ 和 $\mathcal G$，$\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge\max(\mathrm{DS}(\mathcal F),\mathrm{DS}(\mathcal G))$。因此 $M(a,b)\ge\max(a,b)$。

*证明。* (a) 集合 $P|_{W'}$ 有限且非空。设 $p\in P$，$x\in W'$，并设 $q\in P$ 是 $p$ 在 $W$ 上的一个 $x$-邻居。$q|_{W'}$ 与 $p|_{W'}$ 在 $x$ 处取值不同，在 $W'\setminus\{x\}$ 上与之一致，于是它是 $p|_{W'}$ 在 $P|_{W'}$ 中的 $x$-邻居。

(b) 每个 $p\in P$ 在 $P$ 中都有 $x$-邻居，这个邻居在 $x$ 处的取值与 $p$ 不同。再看第二句。若 $\mathcal H|_W$ 中含有伪立方体且 $x\in W$，则其中的函数在 $x$ 处全都取那个公共值，而第一句排除了这种情形。

(c) 设 $\mathcal F$ 借助伪立方体 $P\subseteq\mathcal F|_W$ DS 打散 $W$。固定 $\mathcal G$ 定义域中的一点 $x'_0$ 和一个函数 $g_0\in\mathcal G$。点 $(x,x'_0)$（$x\in W$）两两不同。函数
$$(x,x'_0)\mapsto(p(x),g_0(x'_0)),\qquad p\in P,$$
在这些点上构成伪立方体，原因在于第二个标签恒定，第一个标签的邻居直接继承自 $P$。每个这样的函数都是某个 $f\otimes g_0$（$f\in\mathcal F$）的限制，所以 $\mathcal F\otimes\mathcal G$ DS 打散一个大小为 $|W|$ 的集合。对另一个因子，论证是对称的。

再证推论。由对称性不妨设 $b\ge a$。$b=0$ 的情形是平凡的，因此还可设 $b\ge1$。$[b]$ 上全体二值函数构成的类 $\{0,1\}^{[b]}$ 的 DS 维数为 $b$。由 (b)，只含一个函数的类 DS 维数为 $0$。因此二者的直和 DS 维数至少为 $b=\max(a,b)$。$\square$

后文会反复以如下形式使用引理 2.1(a)：把伪立方体投影到它的部分坐标上，得到的仍是伪立方体。

## 3. DS 维数

本节证明定理 1.1。第 3.1 节给出上界 $M(a,b)\le 2a+b-1$，第 3.2 节构造几乎达到这一上界的类，第 3.3 节把两部分合起来。

### 3.1 上界

下面证明命题 3.2，它出自 Wang [21, Thm. 6.2]，给出定理 1.1 中上界的那一半。下面的简短证明沿用 [21]。思路是在第一个因子中固定一个函数，伪立方体只能在少数几个点上改变它。在其余各点上必须改变第二个因子，所以第二个因子打散这些点。

设 $V\subseteq\prod_{i\in I}Y_i$ 是有限坐标集 $I$ 上的一个有限非空函数集，记 $N=|V|$。把 $V$ 看作定义域 $I$ 上的类，则 $\mathrm{DS}(V)$ 是满足以下条件的最大 $|W|$：$W\subseteq I$，且 $V|_W$ 包含 $W$ 上的一个伪立方体。对坐标 $i$，若 $V$ 的两个元素在 $i$ 以外的所有坐标上取值相同，就称二者属于同一个 *$i$-纤维*（$i$-fibre）。各个 $i$-纤维构成 $V$ 的一个划分。若 $v\in V$ 所在的 $i$-纤维至少含两个元素，即 $v$ 在 $V$ 中有 $i$-邻居，则称坐标 $i$ 在 $v$ 处*活跃*（active）。

下一个引理说明，DS 维数小的类中有一个成员，其活跃坐标很少。

**引理 3.1（密度引理 [15]，此处用 [21, Lemma D.1] 的形式）。** 若 $\mathrm{DS}(V)\le a$，则
$$\sum_{i\in I}\sum_{E}(|E|-1)\le a(N - 1),$$
其中 $E$ 取遍所有 $i$-纤维。因此，若 $a\ge1$，则某个 $v\in V$ 至多有 $2a-1$ 个活跃坐标。

*证明。* 先证依赖于至多 $a$ 个坐标的乘积张成 $V$ 上的全体实函数，再对由这类乘积组成的一组基计数。

*第 1 步（张成）。* 断言：$V$ 上的实函数由乘积 $v\mapsto\prod_{i\in T}u_i(v_i)$ 张成，其中 $T\subseteq I$，$|T|\le a$，$u_i:Y_i\to\mathbb R$ 任意。对 $|I|$ 归纳。若 $|I|\le a$，单个元素 $v$ 的示性函数就是其各坐标示性函数之积，断言成立。

设 $|I|>a$，令 $w:V\to\mathbb R$ 与所有这些乘积正交，即对每个这样的乘积 $g$ 都有 $\sum_{v\in V}w(v)g(v)=0$。固定 $i\in I$。删去坐标 $i$，就把 $V$ 映满到 $I\setminus\{i\}$ 上的一个函数集 $V_{-i}$。对 $W\subseteq I\setminus\{i\}$ 有 $V_{-i}|_W=V|_W$，所以 $\mathrm{DS}(V_{-i})\le a$。由归纳假设，满足 $T\subseteq I\setminus\{i\}$ 且 $|T|\le a$ 的乘积张成 $V_{-i}$ 上的函数。这些乘积与坐标 $i$ 无关，因此 $w$ 在 $V_{-i}$ 上的前推（push-forward，即在每个 $i$-纤维上对 $w$ 求和）与一个张成集正交，从而恒为零。于是 $w$ 在每个 $i$-纤维上的取值之和为零。

假设 $w\ne0$，记 $Z$ 为它的支撑集。对每个 $v\in Z$，$w$ 在 $v$ 所在 $i$-纤维上的取值之和为零，而 $w(v)\ne0$，所以这个纤维中还有 $Z$ 的另一个元素，即 $v$ 的一个 $i$-邻居。这对每个 $i\in I$ 都成立，故 $Z$ 是 $I$ 上的伪立方体。由此 $\mathrm{DS}(V)\ge|I|>a$，矛盾。所以 $w=0$，断言得证。

*第 2 步（计数）。* 用张成集中的乘积把常函数 $1$ 扩充为一组基，这组基属于 $V$ 上实函数构成的 $N$ 维空间。对每个基元素 $g$，取定一个至多含 $a$ 个坐标的集合 $T(g)$，使 $g$ 由这些坐标构成，并取 $T(1)=\emptyset$。于是 $\sum_g|T(g)|\le a(N - 1)$。

固定 $i$，记 $n_i$ 为 $i$-纤维的个数。满足 $i\notin T(g)$ 的基元素在每个 $i$-纤维上都是常数，因而落在一个 $n_i$ 维空间里。它们线性无关，所以至多有 $n_i$ 个。因此至少有 $N-n_i=\sum_E(|E|-1)$ 个基元素满足 $i\in T(g)$。对 $i$ 求和得
$$\sum_{i\in I}\sum_E(|E|-1)\le\sum_g|T(g)|\le a(N - 1).$$

*第 3 步（推论）。* 设 $a\ge1$。当 $|E|\ge2$ 时有 $|E|\le2(|E|-1)$，所以满足「$i$ 在 $v$ 处活跃」的数对 $(v,i)$ 的个数为
$$\sum_{i\in I}\sum_{|E|\ge2}|E|\le2\sum_{i\in I}\sum_E(|E|-1)\le2a(N - 1)<2aN.$$
因此活跃坐标的平均个数严格小于 $2a$，从而存在某个 $v$，其活跃坐标至多 $2a-1$ 个。$\square$

因此在直和中，一个因子的贡献至多约为其维数的两倍。

**命题 3.2（[21, Thm. 6.2]）。** 若 $\mathrm{DS}(\mathcal F)\le a$（其中 $a\ge1$）且 $\mathrm{DS}(\mathcal G)\le b$，则 $\mathrm{DS}(\mathcal F\otimes\mathcal G)\le 2a+b-1$。因此当 $a,b\ge1$ 时，$M(a,b)\le\min(2a+b-1,\,a+2b-1)$。

*证明。* 设 $X$ 和 $X'$ 分别是 $\mathcal F$ 和 $\mathcal G$ 的定义域。设 $P$ 是 $X\times X'$ 中 $m$ 个互不相同的点 $(x_1,x'_1),\dots,(x_m,x'_m)$ 上的伪立方体，其元素都是 $\mathcal F\otimes\mathcal G$ 中函数的限制。令 $A=\{x_1,\dots,x_m\}$，各 $x_j$ 之间可能有重复。每个 $p\in P$ 都是某个 $f\otimes g$ 的限制，它的第一分量决定 $f|_A$。记 $p^{(1)}=f|_A$。令 $V=\{p^{(1)}:p\in P\}\subseteq\mathcal F|_A$，于是 $\mathrm{DS}(V)\le a$。以 $A$ 为坐标集应用引理 3.1，可取 $v\in V$，使 $A$ 中至多有 $2a-1$ 个点在 $v$ 处活跃。

令 $J$ 为满足下述条件的下标 $j$ 组成的集合：存在某个 $l\ne j$ 使 $x_j=x_l$，或者 $x_j$ 在 $v$ 处不活跃。每个下标 $j\notin J$ 都有一个只属于它的活跃点 $x_j$，所以 $J$ 之外至多有 $2a-1$ 个下标。令 $P_v=\{p\in P:p^{(1)}=v\}$，它非空。

断言：对 $j\in J$ 和 $p\in P_v$，$p$ 在 $P$ 中的每个 $(x_j,x'_j)$-邻居 $q$ 都属于 $P_v$。$q$ 与 $p$ 在每个满足 $l\ne j$ 的点 $(x_l,x'_l)$ 上一致，所以函数 $q^{(1)}$ 在 $A\setminus\{x_j\}$ 上与 $v$ 一致。若存在某个 $l\ne j$ 使 $x_j=x_l$，则 $q^{(1)}$ 在 $x_j$ 处也与 $v$ 一致。否则 $x_j$ 在 $v$ 处不活跃，而 $q^{(1)}\in V$ 在 $x_j$ 以外处处与 $v$ 一致，故 $q^{(1)}=v$。断言得证。由此可知，$q$ 与 $p$ 在 $(x_j,x'_j)$ 处只在第二分量上不同。

点 $x'_j$（$j\in J$）互不相同。事实上，$(x_j,x'_j)$ 处的第二分量是 $\mathcal G$ 中某个函数在 $x'_j$ 处的值。若 $J$ 中有 $j\ne l$ 使 $x'_j=x'_l$，那么从 $p$ 到 $q$ 在 $(x_j,x'_j)$ 处的改动，也会改变 $(x_l,x'_l)$ 处的第二分量。然而 $p$ 与 $q$ 在该点一致，矛盾。

因此，让 $p$ 取遍 $P_v$，下标属于 $J$ 的各点上的第二分量组成的元组构成 $\{x'_j:j\in J\}$ 上的一个伪立方体，其元素都是 $\mathcal G$ 中函数的限制。所以 $\mathcal G$ DS 打散这个集合，$|J|\le b$，从而 $m\le b+2a-1$。交换两个因子，即得 $M(a,b)$ 的第二个上界。$\square$

把引理 3.1 中的 $a(|V|-1)$ 换成 $a|V|$，就是 Pabbaraju 的密度定理 [15]。由它得到的上界是 $2a+b$，比 $2a+b-1$ 大 1，不过对主项而言已经足够。

### 3.2 几乎达到上界的构造

下面证明定理 3.5，它给出定理 1.1 的下界部分。第 6 节介绍它在 Lean 4 中的形式化证明。

如引言所述，两个因子通过对角点 $(\tau_i,\tau_i)$ 共用 $k$ 个颜色点 $\tau_i$，每个因子另有 $k$ 个跟随点 $\xi_i$，各自与另一因子的一个固定点配对。在单个因子内部，颜色上的禁止模式限制了能够一起变动的颜色点和跟随点的个数（引理 3.3）。在直和中，每个对角点上由哪个因子变动，由证书决定（引理 3.4）。

**类的定义。** 设 $k\ge0$ 和 $\varphi\ge1$ 为整数。下面用到以下对象。

- $\mathcal K$ 是 $[k]$ 的全体 $\varphi$ 元子集构成的族。
- 标签集为 $\mathbb Z_\ell$，其中整数 $\ell\ge\max(2,\,|\mathcal K|+1)$ 是固定的。
- $\chi:\mathcal K\to\mathbb Z_\ell$ 是单射，称 $\chi(K)$ 为 $K$ 的专属颜色（private colour）。
- $\nu\in\mathbb Z_\ell$ 是中性颜色（neutral colour），不在 $\chi$ 的像中。
- 定义域为 $\Omega=\{\ast,\tau_1,\dots,\tau_k,\xi_1,\dots,\xi_k\}$，共 $2k+1$ 个点，其中 $\ast$ 是基点。

着色（colouring）指向量 $t\in\mathbb Z_\ell^k$。$t$ 的跟随向量（follower vector）指满足下述条件的向量 $x\in\mathbb Z_\ell^k$：对每个 $i$ 都有 $x_i\in\{t_i,t_i+1\}$。对这样的一对向量，定义 $f_{t,x}:\Omega\to\mathbb Z_\ell$ 为
$$f_{t,x}(\ast)=0,\qquad f_{t,x}(\tau_i)=t_i,\qquad f_{t,x}(\xi_i)=x_i .$$
若某个集合 $K$ 全部取其专属颜色，就说着色含有*禁止模式*（forbidden pattern）。容许着色（admissible colouring）指不含禁止模式的着色：
$$\mathcal T=\{t\in\mathbb Z_\ell^k:\ \text{对每个 }K\in\mathcal K\text{ 都有某个 }i\in K\text{ 使 }t_i\ne \chi(K)\}.$$
所考虑的类为
$$\mathcal F=\{f_{t,x}:\ t\in \mathcal T,\ x\text{ 是 }t\text{ 的跟随向量}\}.$$

跟随点使每一对 $(t_i,x_i)$ 在一个圈上移动。固定 $t_i$ 时，$x_i$ 恰有两个允许取值。固定 $x_i$ 时，$t_i$ 也恰有两个允许取值，即 $x_i$ 和 $x_i-1$，由于 $\ell\ge2$，二者互不相同。因此，允许的数对在 $\mathbb Z_\ell^2$ 中构成一个长为 $2\ell$ 的圈
$$(0,0),\ (0,1),\ (1,1),\ (1,2),\ \dots,$$
圈上各步交替改变 $x_i$ 和 $t_i$。

**单个因子的 DS 维数。** 若某个伪立方体对某个 $K\in\mathcal K$ 中的所有 $i$ 都同时用到 $\tau_i$ 和 $\xi_i$，它就必须走遍所有这些圈，从而碰上 $K$ 上的禁止模式。由此得到下面的界。

**引理 3.3。** $\mathrm{DS}(\mathcal F)\le k+\varphi-1$。

*证明。* 设 $Z\subseteq\mathcal F|_W$ 是 $W\subseteq\Omega$ 上的伪立方体。由引理 2.1(b) 得 $\ast\notin W$，因为 $\mathcal F$ 中所有函数在 $\ast$ 处都取值 $0$。令 $Q=\{i:\tau_i\in W\text{ 且 }\xi_i\in W\}$，则 $|W|\le k+|Q|$。

假设 $|Q|\ge\varphi$，取 $K\subseteq Q$ 使 $|K|=\varphi$。由引理 2.1(a)，$Z$ 在 $2\varphi$ 个点 $\tau_i,\xi_i$（$i\in K$）上的限制 $Z_K$ 是这些点上的伪立方体。$Z_K$ 的每个元素都是由上述圈上的数对组成的元组 $(t_i,x_i)_{i\in K}$。$\tau_i$-邻居必须改变 $t_i$ 而保持 $x_i$ 不变，而 $t_i$ 只有另一个取值是允许的。同样，$\xi_i$-邻居必须把 $x_i$ 改为 $t_i$ 所允许的唯一另一个值。因此，沿圈把任意一个数对朝任一方向移动一步，所得结果仍在 $Z_K$ 中。圈是连通的，所以 $Z_K$ 是这 $\varphi$ 个圈的整个乘积。

特别地，$Z_K$ 含有一个对所有 $i\in K$ 都满足 $t_i=\chi(K)$ 的元素。该元素是某个 $f_{t,x}\in\mathcal F$ 的限制，而这个函数的着色 $t$ 在整个 $K$ 上满足 $t_i=\chi(K)$，与 $t\in \mathcal T$ 矛盾。故 $|Q|\le\varphi-1$，从而 $|W|\le k+\varphi-1$。$\square$

当 $\varphi\le k+1$ 时，这个界可以取到。取 $Q\subseteq[k]$，使 $|Q|=\varphi-1$。每个 $K\in\mathcal K$ 都有一个下标在 $Q$ 之外，所以对 $i\notin Q$ 满足 $t_i=\nu$ 的着色都是容许的。相应的函数 $f_{t,x}$ 限制到 $k+\varphi-1$ 个点 $\xi_1,\dots,\xi_k$ 以及 $\tau_i$（$i\in Q$）上，构成一个伪立方体：每个 $i\in Q$ 对应的数对 $(t_i,x_i)$ 可以在自己的圈上自由移动，而每个 $i\notin Q$ 对应的 $x_i$ 取遍 $\nu$ 所允许的两个值。

**证书。** 处理直和时，需要一个由容许着色对 $(t,t')$ 组成的集合，使得在每个下标处，两个着色中有一个可以改动。这个集合用证书来刻画。对着色 $t$ 和 $K\in\mathcal K$，吻合下标（agreeing indices）定义为 $\mathrm{agr}_t(K)=\{i\in K:t_i=\chi(K)\}$。取定整数 $h$，使 $1\le h\le\varphi$。若 $|\mathrm{agr}_t(K)|\ge h$，就称 $K$ 对 $t$ 是高集（high set）。高集已经离禁止模式足够近，需要加以保护。若以下两条成立，就称集合 $L\subseteq[k]$ 是 $(t,t')$ 的证书：

1. 每个对 $t$ 为高集的 $K$ 都含有某个下标 $i\in L$，满足 $t_i\ne \chi(K)$；
2. 每个对 $t'$ 为高集的 $K$ 都含有某个下标 $i\notin L$，满足 $t'_i\ne \chi(K)$。

令 $R$ 为这样的对 $(t,t')$ 全体：存在某个 $L$ 是它的证书。记 $t[i\mapsto y]$ 为把 $t$ 的第 $i$ 个分量换成 $y$ 后得到的着色。

证书把下标分给两个因子：第一个着色的每个高集在 $L$ 内保留一个*见证下标*（witness），即颜色不同于该集合专属颜色的下标，第二个着色的每个高集则在 $L$ 外保留一个见证下标。要改变下标 $i$ 处的颜色时，若 $i\in L$，就改第二个着色，否则改第一个着色，这样不会碰到任何见证下标。下一个引理说明，按这条规则改动，得到的对总在 $R$ 中。

**引理 3.4。** (a) $R\subseteq \mathcal T\times \mathcal T$。由常值着色 $(\nu,\dots,\nu)$ 与 $(\nu,\dots,\nu)$ 组成的对属于 $R$。

(b) 若 $k<h(\varphi-h)$，则对每个 $(t,t')\in R$、每个下标 $i$ 以及所有 $y,y'\in\mathbb Z_\ell$，$(t[i\mapsto y],t')$ 与 $(t,t'[i\mapsto y'])$ 中至少有一个属于 $R$。

*证明。* (a) 设 $L$ 是 $(t,t')$ 的证书，$K\in\mathcal K$。若 $K$ 对 $t$ 是高集，由条件 1，$K$ 中有一个下标使 $t$ 在该处不等于 $\chi(K)$。否则 $K$ 中吻合的下标少于 $h\le\varphi=|K|$ 个，至少剩下一个取值不同的下标。所以 $t\in \mathcal T$。同理，由条件 2 得 $t'\in \mathcal T$。常值中性着色没有吻合下标，因此没有集合对它们是高集，$L=\emptyset$ 就是这一对的证书。

(b) 思路是保留原有的见证下标。若改动使某个新集合变成高集，再把一个下标移入或移出 $L$，充当该集合的见证下标。证明用到两个事实。

第一，对固定的着色 $t$，不同 $K$ 的集合 $\mathrm{agr}_t(K)$ 两两不交，因为每个下标只有一种颜色，而各颜色 $\chi(K)$ 互不相同。因此对 $t$ 为高集的集合至多有 $k/h$ 个。第二，把着色的一个分量改成 $y$ 时，吻合下标的个数只可能对满足 $\chi(K)=y$ 的那个唯一的 $K$ 增加（前提是 $y$ 确实是某个专属颜色），而且至多增加一个。

设 $L$ 是 $(t,t')$ 的证书。对每个对 $t$ 为高集的 $K$，固定一个见证下标 $w(K)\in K\cap L$，使 $t_{w(K)}\ne \chi(K)$。对每个对 $t'$ 为高集的 $K$，固定一个见证下标 $w'(K)\in K\setminus L$，使 $t'_{w'(K)}\ne \chi(K)$。令 $W_1$、$W_2$ 分别为全体见证下标 $w(K)$ 和 $w'(K)$ 组成的集合。于是 $W_1\subseteq L$，$W_2\cap L=\emptyset$，且 $|W_1|\le k/h$，$|W_2|\le k/h$。

*情形 $i\in L$。* 令 $t''=t'[i\mapsto y']$，下面证明 $(t,t'')\in R$。第一个着色及其见证下标都不变。若集合 $K$ 对 $t'$ 和 $t''$ 都是高集，它保留原来的见证下标 $w'(K)$。这个下标在 $L$ 外，所以不同于 $i$，颜色也没有变。若每个对 $t''$ 为高集的集合也对 $t'$ 是高集，则 $L$ 本身就是 $(t,t'')$ 的证书。

否则，对 $t''$ 是高集而对 $t'$ 不是高集的集合，只能是满足 $\chi(K_0)=y'$ 的那个唯一集合 $K_0$。该集合含有 $i$，并且对 $t''$ 恰有 $h$ 个吻合下标，于是 $K_0$ 中有 $\varphi-h$ 个下标在 $t''$ 中的颜色不是 $\chi(K_0)$。由于 $\varphi-h>k/h\ge|W_1|$，这些下标中有一个（记为 $j$）不在 $W_1$ 中。另外 $j\ne i$，因为 $i$ 处颜色吻合。于是 $L\setminus\{j\}$ 是 $(t,t'')$ 的证书：$W_1\subseteq L\setminus\{j\}$，原有的见证下标 $w'(K)$ 都在 $L$ 外，而 $j$ 是 $K_0$ 在 $L\setminus\{j\}$ 之外的见证下标。

*情形 $i\notin L$。* 令 $t''=t[i\mapsto y]$，下面证明 $(t'',t')\in R$。第二个着色及其见证下标都不变。若集合 $K$ 对 $t$ 和 $t''$ 都是高集，它保留见证下标 $w(K)$。这个下标在 $L$ 中，所以不同于 $i$，颜色也没有变。若没有集合新变成高集，$L$ 本身就是 $(t'',t')$ 的证书。

否则，新变成高集的只能是满足 $\chi(K_0)=y$ 的那个唯一集合 $K_0$。该集合含有 $i$，并且对 $t''$ 恰有 $h$ 个吻合下标，于是它有 $\varphi-h>k/h\ge|W_2|$ 个下标在 $t''$ 中的颜色不是 $\chi(K_0)$。从中选一个 $j\notin W_2$。于是 $L\cup\{j\}$ 是 $(t'',t')$ 的证书：它包含 $W_1$，与 $W_2$ 不交，并且 $j$ 是 $K_0$ 在 $L\cup\{j\}$ 之内的见证下标。$\square$

**直和。** 取 $e=0$ 时，下一个定理表明直和能打散 $3k$ 个点，而每个因子至多打散 $k+\varphi-1$ 个点。参数 $e$ 用于两个维数不相等的情形。

**定理 3.5。** 设 $h\ge1$ 和 $k,\varphi,e\ge0$ 为整数，满足 $k<h(\varphi-h)$。则存在有限类 $\mathcal F$ 和 $\mathcal G$，使 $\mathrm{DS}(\mathcal F)\le k+\varphi-1$，$\mathrm{DS}(\mathcal G)\le k+\varphi-1+e$，且 $\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge 3k+e$。

*证明。* 由假设得 $\varphi>h\ge1$。取 $\mathcal F$ 为上面构造的类，证书按这个 $h$ 定义。构造 $\mathcal G$ 时，在定义域 $\Omega$ 中添加 $e$ 个新点 $\varepsilon_1,\dots,\varepsilon_e$。$\mathcal G$ 的函数取为全体二元组 $(f,\beta)$，其中 $f\in\mathcal F$ 是 $\Omega$ 上的函数，$\beta\in\{0,1\}^e$ 是新点上的任意取值。

*因子部分。* 引理 3.3 给出了 $\mathrm{DS}(\mathcal F)$ 的上界。若 $\mathcal G$ DS 打散集合 $W$，则 $W\cap\Omega$ 要么为空，要么（由引理 2.1(a)）能由 $\mathcal F$ DS 打散。结合引理 3.3 得 $|W|\le k+\varphi-1+e$，从而 $\mathrm{DS}(\mathcal G)\le k+\varphi-1+e$。

*点与伪立方体。* 考虑以下 $3k+e$ 个互不相同的点：
$$(\tau_i,\tau_i),\quad(\xi_i,\ast),\quad(\ast,\xi_i)\quad(i\in[k]),\qquad(\ast,\varepsilon_j)\quad(j\in[e]).$$
在这些点上，$f_{t,x}\otimes(f_{t',x'},\beta)$ 依次取值
$$(t_i,t'_i),\quad(x_i,0),\quad(0,x'_i),\qquad(0,\beta_j).$$
令 $P$ 为这样的取值元组全体，范围取遍所有 $(t,t')\in R$、$t$ 的所有跟随向量 $x$、$t'$ 的所有跟随向量 $x'$ 以及所有 $\beta\in\{0,1\}^e$。由引理 3.4(a)，$P$ 非空，且由 $\mathcal F\otimes\mathcal G$ 中函数的限制组成。涉及的集合都有限，所以它也是有限的。

*邻居。* 取 $P$ 中由 $t,t',x,x',\beta$ 给出的元素。在 $(\xi_i,\ast)$ 处，把 $x_i$ 换成 $t_i$ 所允许的另一个值，就得到 $P$ 中的一个邻居。在 $(\ast,\xi_i)$ 处，对 $x'_i$ 做同样的操作。在 $(\ast,\varepsilon_j)$ 处，翻转 $\beta_j$ 即可。

在 $(\tau_i,\tau_i)$ 处，若 $x_i=t_i+1$，令 $y=t_i+1$。若 $x_i=t_i$，令 $y=t_i-1$。这时 $y\ne t_i$ 且 $x_i\in\{y,y+1\}$，所以 $x$ 仍是 $t[i\mapsto y]$ 的跟随向量。用 $t'_i$ 和 $x'_i$ 按同样方式定义 $y'$。由引理 3.4(b)，$(t[i\mapsto y],t')$ 或 $(t,t'[i\mapsto y'])$ 属于 $R$。配上原来的 $x,x',\beta$，这个对给出 $P$ 中的一个元素，它与原元素恰好只在 $(\tau_i,\tau_i)$ 处不同。

所以 $P$ 是这 $3k+e$ 个点上的伪立方体，由此得 $\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge3k+e$。$\square$

**例 3.6。** 取 $h=2$、$k=5$、$\varphi=5$，于是 $k=5<h(\varphi-h)=6$。唯一的 $\varphi$ 元集合是 $[5]$。取 $\ell=2$、$\chi([5])=1$、$\nu=0$。这时 $\mathcal T=\{0,1\}^5\setminus\{11111\}$，$\mathcal F$ 由 $11$ 个点上的 $31\cdot2^5=992$ 个函数组成。由引理 3.3 得 $\mathrm{DS}(\mathcal F)\le9$。

当 $t$ 至少有两个分量为 $1$ 时，$[5]$ 对 $t$ 是高集。若以下两个条件成立，集合 $L$ 就是 $(t,t')$ 的证书。当 $t$ 有两个或更多的 $1$ 时，$L$ 中某个下标满足 $t_i=0$。当 $t'$ 有两个或更多的 $1$ 时，$L$ 外某个下标满足 $t'_i=0$。例如，$L=\{3\}$ 是 $(11000,00011)$ 的证书。

为了演示引理 3.4(b) 中的一步，从 $(t,t')=(10000,00000)$ 和 $L=\emptyset$ 出发，把 $t_2$ 改为 $1$。这里 $2\notin L$。这一改动使 $[5]$ 对 $t''=11000$ 成为高集。它的下标 $3,4,5$ 颜色都是 $0$，且都不是 $t'$ 的见证下标，所以可以把下标 $3$ 加进来。此时 $L=\{3\}$ 是 $(11000,00000)$ 的证书。

在定理 3.5 中取 $e=0$，在点 $(\tau_i,\tau_i),(\xi_i,\ast),(\ast,\xi_i)$ 上得到 $\mathrm{DS}(\mathcal F\otimes\mathcal F)\ge15$。这个界小于 $9+9$，所以本例只用来说明机制。参数更大时，这一构造才能超过 Wang 的下界 $a+b+\lfloor a/2\rfloor$ [21]（见第 3.3 节）。

### 3.3 定理 1.1 的证明

定理 1.1 断言：对所有整数 $1\le a\le b$，都有 $2a+b-6\sqrt a\le M(a,b)\le2a+b-1$，特别地 $M(a,a)/a\to3$。剩下的工作是选取定理 3.5 中的参数，使每个因子超出 $k$ 的量 $\varphi-1$ 的量级为 $\sqrt a$。

*定理 1.1 的证明。* 上界即命题 3.2。对于下界，先注意到由引理 2.1(c) 有 $M(a,b)\ge b$。这就解决了 $a\le9$ 的情形，因为此时 $2a\le6\sqrt a$。

设 $a>9$，令 $n$ 为满足 $n(n+3)>a$ 的最小正整数。整数 $n_0=\lceil\sqrt a\,\rceil-1$ 是正的，且满足 $n_0\ge\sqrt a-1$，从而
$$n_0(n_0+3)\ge(\sqrt a-1)(\sqrt a+2)=a+\sqrt a-2>a.$$
因此 $n\le n_0<\sqrt a$，且 $2n<2\sqrt a<a$。

在定理 3.5 中取 $h=n$、$\varphi=2n+1$、$k=a-2n$、$e=b-a$。条件 $k<h(\varphi-h)=n(n+1)$ 等价于 $a<n^2+3n$，由 $n$ 的取法知它成立。由于 $k+\varphi-1=a$，得到 $\mathrm{DS}(\mathcal F)\le a$、$\mathrm{DS}(\mathcal G)\le a+e=b$，以及
$$\mathrm{DS}(\mathcal F\otimes\mathcal G)\ge3(a-2n)+(b-a)=2a+b-6n>2a+b-6\sqrt a .$$

当 $a=b$ 时，两个界给出 $3-6/\sqrt a\le M(a,a)/a\le3-1/a$，因此 $M(a,a)/a\to3$。$\square$

这一证明得到的界 $2a+b-6n$，在每个 $a\ge133$ 以及 $121\le a\le129$ 时都严格大于 Wang 的下界 $a+b+\lfloor a/2\rfloor$ [21]。对其余的 $a$，Wang 的界至少一样大。

## 4. 图维数

两个类之直和的最大图维数恰为 Dudley 函数 $S(a,b)$，这个量通过集族的交来定义。第 4.1 节证明这一恒等式，并汇集 $S$ 的已知取值。第 4.2 节和第 4.3 节分别证明定理 1.2 中关于 $S(k,k)$ 的下界和上界。第 4.4 节由此完成定理的证明。本文只处理两个因子的直和。

### 4.1 归约到 Dudley 函数

本小节证明命题 4.1，借此把图维数问题转化为关于集族 VC 维数的问题。

**Dudley 函数。** 对集合 $\Omega$ 的子集族 $\mathcal A,\mathcal B$，记
$$\mathcal A\sqcap\mathcal B=\{A\cap B:A\in\mathcal A,\ B\in\mathcal B\},\qquad \mathcal A\sqcup\mathcal B=\{A\cup B:A\in\mathcal A,\ B\in\mathcal B\}.$$
令 $S(a,b)$ 为 $\mathrm{VC}(\mathcal A\sqcap\mathcal B)$ 的最大值，其中 $\Omega$ 取遍所有集合，集族取遍所有满足 $\mathrm{VC}(\mathcal A)\le a$ 和 $\mathrm{VC}(\mathcal B)\le b$ 的集族。Dudley [6, Thm. 9.2.7] 证明了，并集 $\mathcal A\sqcup\mathcal B$ 与乘积集 $\{A\times B\}$ 取到同一个最大值（另见 [20]）。Dudley 要求 VC 维数恰为 $a$ 和 $b$。这给出同一个最大值，因为集族可以在新点上扩充到任意更大的 VC 维数，而在原有的点上不变。

对交与并而言，这一相等可由取补集得到。集族 $\mathcal A^c=\{\Omega\setminus A:A\in\mathcal A\}$ 与 $\mathcal A$ 的 VC 维数相同。此外 $(\Omega\setminus A)\cup(\Omega\setminus B)=\Omega\setminus(A\cap B)$。Dudley 的计数界 [6] 指出
$$S(a,b)\le\max\{r:\Phi_a(r)\,\Phi_b(r)\ge2^r\},$$
其中右端有限。

**有限形式（finite form）。** 数 $S(a,b)$ 是满足下述条件的最大 $m$：存在 $[m]$ 的子集族 $\mathcal A,\mathcal B$，使 $\mathrm{VC}(\mathcal A)\le a$，$\mathrm{VC}(\mathcal B)\le b$，且 $\mathcal A\sqcap\mathcal B=2^{[m]}$。为说明这一点，取一个被 $\mathcal A\sqcap\mathcal B$ 打散、大小为 $m$ 的集合 $W$，把两个集族限制到 $W$ 上。取迹不会增大 VC 维数。此外 $(A\cap W)\cap(B\cap W)=(A\cap B)\cap W$。借助补集，条件 $\mathcal A\sqcap\mathcal B=2^{[m]}$ 可换成 $\mathcal A\sqcup\mathcal B=2^{[m]}$，后者称为并集形式（union form）。

直和的图打散可以拆成一对二元问题：“$f$ 是否命中第一个枢轴标签”和“$g$ 是否命中第二个”。当两个回答都为是时，函数 $f\otimes g$ 在该点命中枢轴。下一个命题把这一点说得精确。

**命题 4.1。** 对所有整数 $a,b\ge0$，在所有满足 $\mathrm d_G(\mathcal F)\le a$ 和 $\mathrm d_G(\mathcal G)\le b$ 的类上，$\mathcal F\otimes\mathcal G$ 的最大图维数等于 $S(a,b)$。

*证明。* *上界。* 设 $\mathcal F\otimes\mathcal G$ 以枢轴 $\psi(z_j)=(y_j,y'_j)$ 图打散互不相同的点 $z_j=(x_j,x'_j)$，$j\in[m]$。对 $f\in\mathcal F$ 和 $g\in\mathcal G$，令
$$\alpha_f=\{j\in[m]:f(x_j)=y_j\},\qquad \beta_g=\{j\in[m]:g(x'_j)=y'_j\}.$$
由于 $(f\otimes g)(z_j)=\psi(z_j)$ 当且仅当 $j\in\alpha_f\cap\beta_g$，集族 $\mathcal A=\{\alpha_f:f\in\mathcal F\}$ 与 $\mathcal B=\{\beta_g:g\in\mathcal G\}$ 满足 $\mathcal A\sqcap\mathcal B=2^{[m]}$。

现断言 $\mathrm{VC}(\mathcal A)\le\mathrm d_G(\mathcal F)$。设 $\mathcal A$ 打散 $J\subseteq[m]$。先证点 $x_j$（$j\in J$）互不相同。假设 $J$ 中有 $j\ne l$ 使 $x_j=x_l$。

- 若 $y_j=y_l$，则 $j\in\alpha_f$ 当且仅当 $l\in\alpha_f$，因此没有哪个 $\alpha_f$ 能从 $J$ 中切出 $\{j\}$。
- 若 $y_j\ne y_l$，则没有哪个 $\alpha_f$ 同时包含 $j$ 和 $l$，因此没有哪个 $\alpha_f$ 能从 $J$ 中切出 $\{j,l\}$。

两种情形都与打散矛盾。所以 $\{x_j:j\in J\}$ 恰有 $|J|$ 个点。类 $\mathcal F$ 以枢轴 $x_j\mapsto y_j$ 图打散这个点集，因为集合 $\alpha_f\cap J$ 取遍 $J$ 的所有子集。因此 $|J|\le\mathrm d_G(\mathcal F)\le a$。同样的论证给出 $\mathrm{VC}(\mathcal B)\le\mathrm d_G(\mathcal G)\le b$。再由有限形式得 $m\le S(a,b)$。

*下界。* 令 $m=S(a,b)$。若 $m=0$，则无需证明。由有限形式，存在 $[m]$ 上的集族 $\mathcal A,\mathcal B$，满足 $\mathrm{VC}(\mathcal A)\le a$，$\mathrm{VC}(\mathcal B)\le b$，且 $\mathcal A\sqcap\mathcal B=2^{[m]}$。令 $\mathcal F=\{\mathbf 1_A:A\in\mathcal A\}$，$\mathcal G=\{\mathbf 1_B:B\in\mathcal B\}$，它们是 $[m]$ 上的二元类。对集合 $W\subseteq[m]$ 上的枢轴 $\psi:W\to\{0,1\}$，有
$$\{x\in W:\mathbf 1_A(x)=\psi(x)\}=(A\cap W)\,\triangle\,\{x\in W:\psi(x)=0\}.$$
对每个固定的 $N\subseteq W$，映射 $T\mapsto T\triangle N$ 都是 $2^W$ 上的双射，所以 $\mathcal F$ 图打散 $W$ 当且仅当 $\mathcal A$ 打散 $W$。因此 $\mathrm d_G(\mathcal F)=\mathrm{VC}(\mathcal A)\le a$。同理 $\mathrm d_G(\mathcal G)=\mathrm{VC}(\mathcal B)\le b$。

考虑对角点 $(i,i)$，$i\in[m]$，枢轴取 $(1,1)$。此时 $(\mathbf 1_A\otimes\mathbf 1_B)(i,i)=(1,1)$ 当且仅当 $i\in A\cap B$。由于集合 $A\cap B$ 取遍 $[m]$ 的所有子集，类 $\mathcal F\otimes\mathcal G$ 图打散这 $m$ 个点。$\square$

Omar [14] 用了同样的归约，并给出这个最大值的上界 $2(a+b)\log_26\approx5.17(a+b)$。

把两个构造放在不相交的点集上，维数就相加。由此 $S$ 是超可加的（superadditive），$S(k,k)$ 的增长率也有确定的极限。

**引理 4.2（超可加性）。** 对所有整数 $a_1,a_2,b_1,b_2\ge0$，
$$S(a_1+a_2,\,b_1+b_2)\ge S(a_1,b_1)+S(a_2,b_2).$$
因此由 Fekete 引理，极限 $\sigma=\lim_{k\to\infty}S(k,k)/k$ 存在，且等于 $\sup_{k\ge1}S(k,k)/k$。

*证明。* 对 $i=1,2$，令 $m_i=S(a_i,b_i)$。由有限形式，在 $[m_1]$ 上选取集族 $\mathcal A_1,\mathcal B_1$，再在另一个与之不相交、由 $m_2$ 个点组成的集合上选取集族 $\mathcal A_2,\mathcal B_2$，使 $\mathrm{VC}(\mathcal A_i)\le a_i$，$\mathrm{VC}(\mathcal B_i)\le b_i$，并且 $\mathcal A_i\sqcap\mathcal B_i$ 包含其底集的全部子集。取
$$\mathcal A=\{A_1\cup A_2:A_i\in\mathcal A_i\},\qquad\mathcal B=\{B_1\cup B_2:B_i\in\mathcal B_i\}.$$
被 $\mathcal A$ 打散的集合可以分成两部分，一部分被 $\mathcal A_1$ 打散，另一部分被 $\mathcal A_2$ 打散，所以 $\mathrm{VC}(\mathcal A)\le a_1+a_2$。同理 $\mathrm{VC}(\mathcal B)\le b_1+b_2$。交集
$$(A_1\cup A_2)\cap(B_1\cup B_2)=(A_1\cap B_1)\cup(A_2\cap B_2)$$
给出两个底集之并的全部子集，而这个并集有 $m_1+m_2$ 个点。不等式得证。

因此序列 $s_k=S(k,k)$ 是超可加的，且由 Dudley 计数界得 $s_k=O(k)$。Fekete 引理给出极限的存在性，并说明极限等于上确界。$\square$

**已知取值。** 下面列出此前的界，仅供对比。Dudley [7, Thm. 4.27, Prop. 4.38] 证明了对所有 $k\ge1$ 有 $S(1,k)\le2k+1$，且当 $k=1,2,3$ 时等号成立（另见 [20]）。特别地，$S(1,1)=3$，这与 [14] 的结果一致：$a=b=1$ 时最大图维数为 3。结合引理 4.2 得 $S(4,4)\ge S(1,3)+S(3,1)=14$，从而当 4 整除 $k$ 时 $S(k,k)\ge3.5k$。另一方向上，Dudley 计数界给出 $S(k,k)\le(9.0886+o(1))k$，原因是 $\Phi_k(r)^2\ge2^r$ 迫使 $H(k/r)\ge1/2$ 在相差 $o(1)$ 的意义下成立。这里 $H(x)=1/2$ 在 $[0,1/2]$ 中的解为 $x=0.11003$。所以在本文之前，已知的界是 $3.5\le\sigma\le9.089$。

### 4.2 下界

本小节以并集形式直接构造两个集族，由此证明定理 4.3。第一个集族是汉明球，由所有至多含 $\alpha m$ 个点的集合组成，用来修补小误差。另一个集族由有限多种大小的随机集合组成，每个集合允许删去至多 $\delta m$ 个点。

**定理 4.3。** 令 $\alpha=0.212$，$\delta=0.136$。令 $c$ 为下文 (4.2) 中定义的常数，其值保留五位小数为 $0.07125$。对每个 $\varepsilon>0$ 和每个足够大的 $m$，存在 $[m]$ 的子集族 $\mathcal A,\mathcal B$，满足 $\mathrm{VC}(\mathcal A)\le\alpha m$、$\mathrm{VC}(\mathcal B)\le(\delta+c+\varepsilon)m$ 以及 $\mathcal A\sqcup\mathcal B=2^{[m]}$。因此 $\sigma\ge2/(\alpha+\delta+c)>4.770$。

**思路。** 把大小为 $um$ 的集合 $U$ 写成 $A\cup B$。这里 $B$ 来自一个与 $U$ 大致吻合的随机集合 $C$（称为*码字*，codeword），删去 $C$ 中多出的点即得 $B$。集合 $A$ 收集 $U$ 中被 $C$ 漏掉的点。如果允许 $U$ 与 $C$ 在许多位置上不同，所需的码字就很少。漏掉的点由汉明球承担，多出的点靠删除处理。码字族的 VC 维数很小，原因是：由 $N$ 个密度为 $s$ 的集合组成的随机族，只能打散大约 $\log_2N/\log_2(1/s)$ 个点。每个集合大约包含给定集合的 $t$-子集中比例为 $s^t$ 的那部分，所以当 $Ns^t<1$ 时，这个族会漏掉其中一些子集。

**参数。** 下文略去把 $\alpha m$、$s_jm$ 等量取整的细节。取整只让每个密度改变 $O(1/m)$，可以并入 $o(1)$ 项。第 1 步中的界 $|A|\le\alpha m$ 和 $|C\setminus U|\le\delta m$ 没有余量，在那里把 $u_jm$ 向上取整，把 $a'_jm$ 和 $d'_jm$ 向下取整。令 $\eta=10^{-4}$ 为网格步长。*网格密度*指满足 $\alpha-\eta<u_j<1-\delta$ 的数 $u_j=j\eta$，共有 6520 个。

对网格密度 $u=u_j$，令 $a'_j=\alpha-\eta$，$d'_j=\min\big(\delta,(1-u)(1-a'_j/u)\big)$，$s_j=u-a'_j+d'_j$，并令
$$I_j=H(s_j)-u\,H\Big(\frac{a'_j}{u}\Big)-(1-u)\,H\Big(\frac{d'_j}{1-u}\Big),\qquad c_j=\frac{I_j}{\log_2(1/s_j)}.\tag{4.1}$$
在至多相差因子 $2^{o(m)}$ 的意义下，$2^{-I_jm}$ 等于如下概率：大小为 $s_jm$ 的均匀随机集合 $C$ 恰好漏掉固定集合 $U'$ 中的 $a'_jm$ 个点，并且恰有 $d'_jm$ 个点落在 $U'$ 之外，其中 $U'$ 的大小为 $um$。事实上，这个概率等于
$$\binom{um}{a'_jm}\binom{(1-u)m}{d'_jm}\Big/\binom{m}{s_jm}.$$
称 $c_j$ 为 $u_j$ 的*代价*（cost）。由于 $s_j\le u+\delta<1$，代价是有限的。若 $d'_j<\delta$，则 $s_j=1-a'_j/u$，且 $I_j=0$。令
$$c=\max_jc_j.\tag{4.2}$$
最大代价为 $c=0.0712469\ldots$，在 $u=0.6094$ 处取到，该处 $d'_j=\delta$，于是 $\alpha+\delta+c<0.41925$（第 6 节）。

*定理 4.3 的证明。* 设 $\varepsilon>0$。令 $\zeta=c+\varepsilon/3$，$y=c+\delta+2\varepsilon/3$，于是 $y>\zeta+\delta$。令 $\lambda=\min_j\log_2(1/s_j)$，由于每个 $s_j<1$，它是正数。令
$$\gamma=y\,H(\zeta/y)-(\zeta+\delta)\,H\big(\zeta/(\zeta+\delta)\big).$$
函数 $x\mapsto xH(\zeta/x)$ 是 $\binom{xm}{\zeta m}$ 的指数增长率，在 $x>\zeta$ 上严格递增，所以 $\gamma>0$。取定 $\varepsilon'$，使 $0<\varepsilon'<\min(\gamma,\varepsilon\lambda/9)$。

令 $\mathcal A=\{A\subseteq[m]:|A|\le\alpha m\}$，则 $\mathrm{VC}(\mathcal A)=\lfloor\alpha m\rfloor$。对每个网格下标 $j$，令 $\mathcal C_j$ 为由 $N_j=2^{(I_j+\varepsilon')m}$ 个 $[m]$ 的均匀随机子集组成的列表，这些子集相互独立，大小均为 $s_jm$。令
$$\mathcal B=\{\emptyset\}\cup\{[m]\setminus D:|D|\le\delta m\}\cup\bigcup_j\{C\setminus D:C\in\mathcal C_j,\ |D|\le\delta m\}.$$
第 1 步证明这些并集覆盖 $2^{[m]}$。第 2、3 步给出 $\mathrm{VC}(\mathcal B)$ 的上界，第 4 步由此推出关于 $\sigma$ 的界。

**第 1 步（覆盖）。** 下面证明：以 $1-o(1)$ 的概率，每个 $U\subseteq[m]$ 都能写成并集 $A\cup B$，其中 $A\in\mathcal A$，$B\in\mathcal B$。令 $u=|U|/m$。若 $u\le\alpha$，取 $A=U$，$B=\emptyset$。若 $u\ge1-\delta$，取 $A=\emptyset$，并取 $B=U=[m]\setminus D$，其中 $D=[m]\setminus U$。

其余情形下，令 $j=\lfloor u/\eta\rfloor$，则 $u-\eta<u_j\le u$，从而 $\alpha-\eta<u_j<1-\delta$。取 $U'\subseteq U$，使 $|U'|=u_jm$。假设某个 $C\in\mathcal C_j$ 满足
$$|U'\setminus C|=a'_jm\quad\text{且}\quad|C\setminus U'|=d'_jm.\tag{4.3}$$
令 $A=U\setminus C$，$B=U\cap C=C\setminus(C\setminus U)$，则 $A\cup B=U$。并且
$$|A|\le|U\setminus U'|+|U'\setminus C|<(\eta+a'_j)m\le\alpha m,$$
故 $A\in\mathcal A$。又因为 $|C\setminus U|\le|C\setminus U'|=d'_jm\le\delta m$，所以 $B\in\mathcal B$。

剩下要对每个 $U'$ 找到这样的 $C$。固定大小为 $u_jm$ 的 $U'$，$\mathcal C_j$ 中每个码字满足 (4.3) 的概率为 $p_j=2^{-(I_j+o(1))m}$。没有任何码字满足 (4.3) 的概率至多为
$$(1-p_j)^{N_j}\le\exp(-p_jN_j)=\exp\big(-2^{(\varepsilon'-o(1))m}\big).$$
对至多 $2^m$ 个集合 $U'$ 和 6520 个网格下标取联合界，第 1 步即告完成。

**第 2 步（与给定集合相交的码字计数）。** 对集合 $Y\subseteq[m]$、网格下标 $j$ 和满足 $0\le\rho\le m$ 的整数 $\rho$，令 $n_j(Y,\rho)$ 为满足 $|C\cap Y|=\rho$ 的 $C\in\mathcal C_j$ 的个数，按重数计。令 $p_j(Y,\rho)$ 为一个大小为 $s_jm$ 的随机码字满足 $|C\cap Y|=\rho$ 的概率，于是 $\mathbb E\,n_j(Y,\rho)=N_jp_j(Y,\rho)$。下面证明以 $1-o(1)$ 的概率有
$$n_j(Y,\rho)\le2^{\varepsilon'm}\big(1+N_jp_j(Y,\rho)\big)\quad\text{对所有 }Y,\ j\text{ 和 }\rho\text{ 同时成立}.\tag{4.4}$$
把 $n_j(Y,\rho)$ 和 $p_j(Y,\rho)$ 简记为 $n_j$ 和 $p_j$。由于 $n_j$ 是 $N_j$ 个独立示性变量之和，对每个整数 $q\ge1$ 有
$$\Pr[n_j\ge q]\le\binom{N_j}{q}p_j^q\le\Big(\frac{eN_jp_j}{q}\Big)^q.$$
令 $q$ 为满足 $q\ge2^{\varepsilon'm}\max(1,N_jp_j)$ 的最小整数。由于 $eN_jp_j/q\le e2^{-\varepsilon'm}$ 且 $q\ge2^{\varepsilon'm}$，当 $m$ 较大时，上述概率至多为 $(e2^{-\varepsilon'm})^{2^{\varepsilon'm}}$。若 $n_j<q$，则 $n_j\le2^{\varepsilon'm}\max(1,N_jp_j)$，这蕴含 (4.4) 中的界。对 $2^m\cdot(m+1)\cdot6520$ 种情况取联合界，即得 (4.4)。

**第 3 步（$\mathcal B$ 的 VC 维数）。** 固定随机列表的一组取值，使第 1 步和第 2 步的结论都成立。假设 $\mathcal B$ 打散某个满足 $|Y|=ym$ 的集合 $Y$。下面统计满足 $|Z|=\zeta m$ 且形如 $Z=B\cap Y$（其中 $B\in\mathcal B$）的集合 $Z\subseteq Y$，并证明这样的集合严格少于 $\binom{ym}{\zeta m}$ 个。

- 集合 $B=\emptyset$ 只给出 $Z=\emptyset$，大小不对。
- 形如 $B=[m]\setminus D$（其中 $|D|\le\delta m$）的集合给出 $|B\cap Y|\ge(y-\delta)m>\zeta m$，大小同样不对。
- 形如 $B=C\setminus D$（其中 $C\in\mathcal C_j$，$|D|\le\delta m$）的集合给出的 $Z$ 满足 $Z\subseteq C\cap Y$，且 $\zeta m\le|C\cap Y|\le(\zeta+\delta)m$。对满足 $|C\cap Y|=\rho$ 的一个 $C$，这样的集合 $Z$ 至多有 $\binom{\rho}{\zeta m}$ 个。

因此由 (4.4)，能实现的集合 $Z$ 至多有
$$\sum_j\sum_{\rho=\zeta m}^{(\zeta+\delta)m}2^{\varepsilon'm}\big(1+N_jp_j(Y,\rho)\big)\binom{\rho}{\zeta m}.\tag{4.5}$$

(4.5) 中来自被加项 1 的部分至多为
$$6520\,(m+1)\,2^{\varepsilon'm}\binom{(\zeta+\delta)m}{\zeta m}=2^{((\zeta+\delta)H(\zeta/(\zeta+\delta))+\varepsilon'+o(1))m}.$$
由于 $\varepsilon'<\gamma$，这部分比 $\binom{ym}{\zeta m}=2^{(yH(\zeta/y)+o(1))m}$ 指数级地小。

对于 (4.5) 中含 $N_jp_j(Y,\rho)$ 的部分，用两种方式计算大小为 $s_jm$ 的随机码字 $C$ 所含 $Y$ 的 $t$-子集的期望个数：
$$\sum_\rho p_j(Y,\rho)\binom{\rho}{t}=\mathbb E\binom{|C\cap Y|}{t}=\binom{ym}{t}\frac{\binom{m-t}{s_jm-t}}{\binom{m}{s_jm}}\le\binom{ym}{t}s_j^{\,t}.$$
取 $t=\zeta m$，并代入 $N_j=2^{(I_j+\varepsilon')m}$，这部分至多为
$$\binom{ym}{\zeta m}\sum_j2^{(I_j+2\varepsilon'-\zeta\log_2(1/s_j))m}.$$
对每个 $j$ 都有 $I_j=c_j\log_2(1/s_j)\le c\log_2(1/s_j)$，因此
$$I_j-\zeta\log_2(1/s_j)\le-\frac{\varepsilon}{3}\log_2(1/s_j)\le-\frac{\varepsilon\lambda}{3}<-3\varepsilon'.$$
所以每个指数都严格小于 $-\varepsilon'm$，这部分同样比 $\binom{ym}{\zeta m}$ 指数级地小。

于是当 $m$ 较大时，能实现的、大小为 $\zeta m$ 的集合 $Z\subseteq Y$ 严格少于 $\binom{ym}{\zeta m}$ 个，这与 $\mathcal B$ 打散 $Y$ 的假设矛盾。可打散集合的每个子集同样可打散，所以对所有足够大的 $m$ 有 $\mathrm{VC}(\mathcal B)<ym<(\delta+c+\varepsilon)m$。结合第 1 步，关于集族的结论得证。

**第 4 步（从集族到 $\sigma$）。** 由并集形式，
$$S\big(\lfloor\alpha m\rfloor,\lfloor(\delta+c+\varepsilon)m\rfloor\big)\ge m.$$
由 $S$ 的对称性，把引理 4.2 用于这一对参数及其交换后的参数对，得到 $S(k,k)\ge2m$，其中
$$k=\lfloor\alpha m\rfloor+\lfloor(\delta+c+\varepsilon)m\rfloor\le(\alpha+\delta+c+\varepsilon)m.$$
由引理 4.2 知 $\sigma=\sup_kS(k,k)/k$，故 $\sigma\ge2/(\alpha+\delta+c+\varepsilon)$。由 $\varepsilon>0$ 的任意性，$\sigma\ge2/(\alpha+\delta+c)>2/0.41925>4.770$。$\square$

沿比例 $a:b=0.212:0.20725$，同样的集族给出 $S(a,b)\ge(2.385-o(1))(a+b)$。

### 4.3 上界

本小节用计数法证明定理 4.4，并按每个集合中较大的部分将其拆分，以此改进 Dudley 的计数界。每个子集都是一个并集 $A\cup B$。$A$ 与 $B$ 中较大的那个已覆盖该子集的至少一半，所以另一个只需在剩余的点上加以描述。

**定理 4.4。** 对每个充分大的 $k$，有 $S(k,k)<8.3826\,k$。因此 $\sigma\le8.3826$。由于 $\sigma=\sup_kS(k,k)/k$，实际上对每个 $k\ge1$ 都有 $S(k,k)\le8.3826\,k$。

*证明。* 先对给定大小的集合个数给出上界，再比较指数。对实数 $x\ge0$，将 $\Phi_d(x)$ 理解为 $\Phi_d(\lfloor x\rfloor)$。

**断言。** 设 $\mathcal A,\mathcal B$ 是 $[m]$ 上的集族，满足 $\mathrm{VC}(\mathcal A)\le a$、$\mathrm{VC}(\mathcal B)\le b$ 且 $\mathcal A\sqcup\mathcal B=2^{[m]}$。则对每个使 $um$ 为整数的 $0\le u\le1$，有
$$\binom{m}{um}\le\Phi_a(m)\,\Phi_b\big((1-u/2)m\big)+\Phi_b(m)\,\Phi_a\big((1-u/2)m\big).$$

*断言的证明。* 把每个满足 $|U|=um$ 的 $U\subseteq[m]$ 写成 $U=A_U\cup B_U$，其中 $A_U\in\mathcal A$，$B_U\in\mathcal B$。两部分中至少有一个含有至少 $um/2$ 个点。先设 $|A_U|\ge um/2$。此时 $U=A_U\cup(B_U\setminus A_U)$ 由 $A_U$ 以及 $B_U$ 在 $[m]\setminus A_U$ 上的迹决定。对 $[m]$ 应用 Sauer–Shelah 引理，$A_U$ 至多有 $|\mathcal A|\le\Phi_a(m)$ 种选法。集合 $[m]\setminus A_U$ 至多有 $(1-u/2)m$ 个点，因此对每个 $A_U$，迹的选法至多有 $\Phi_b((1-u/2)m)$ 种。由此得到第一项。情形 $|B_U|\ge um/2$ 与之对称，给出第二项，断言得证。

*指数的比较。* 令 $m=S(k,k)$，$\theta=k/m$。由并集形式，$[m]$ 上存在 VC 维数至多为 $k$ 的集族 $\mathcal A,\mathcal B$，满足 $\mathcal A\sqcup\mathcal B=2^{[m]}$，于是可取 $a=b=k$，对它们应用断言。这里用到估计 $\Phi_d(n)\le2^{nH(\min(1/2,\,d/n))}$（其右端关于 $n$ 单调不减），以及估计 $\binom{m}{um}\ge2^{H(u)m}/(m+1)$。取对数并除以 $m$，得
$$H(u)\le H\Big(\min\Big(\tfrac12,\theta\Big)\Big)+\Big(1-\frac u2\Big)H\Big(\min\Big(\tfrac12,\tfrac{\theta}{1-u/2}\Big)\Big)+O\Big(\frac{\log m}{m}\Big)\tag{4.6}$$
对所有使 $um$ 为整数的 $u\in[0,1]$ 成立。

令 $\theta_0=1/8.3826$。假设 $\theta\le\theta_0$。(4.6) 右端去掉 $O$ 项后关于 $\theta$ 单调不减，所以把 $\theta$ 换成 $\theta_0$ 后 (4.6) 仍成立。在 $u=0.522$ 处，$1-u/2=0.739$，且 $\theta_0/0.739=0.161427\ldots<1/2$。于是
$$H(0.522)-H(\theta_0)-0.739\,H(\theta_0/0.739)=2.89\cdot10^{-6}>0.$$
这个差很小，所以 $\theta_0/0.739$ 必须不经舍入直接使用。由连续性，存在一个与 $0.522$ 相距不超过 $1/m$、且使 $um$ 为整数的密度，在该处这个差仍以某个正常数为下界。因此当 $m$ 足够大时，(4.6) 在该处不成立。又因为 $m=S(k,k)\ge k$，$k$ 大就意味着 $m$ 大，从而对每个充分大的 $k$ 都得到矛盾。故 $\theta>\theta_0$，即 $S(k,k)=m<8.3826\,k$。

除以 $k$ 并令 $k\to\infty$，得 $\sigma\le8.3826$。由引理 4.2，对每个 $k\ge1$ 有 $S(k,k)/k\le\sigma$，最后一个结论随之成立。$\square$

去掉 $O$ 项后，只要 $\theta\ge0.1192953$，(4.6) 就在步长为 $1/20000$ 的网格的每个格点 $u$ 处成立（第 6 节）。这表明，断言给不出比 $8.3826$ 小很多的常数。Dudley 的界对应于不利用较大部分的情形：把 $\binom{m}{um}$ 对 $u$ 求和，再与 $\Phi_a(m)\Phi_b(m)$ 比较，得到 $9.0886$。

### 4.4 定理 1.2 的证明

定理 1.2 指出，两个类的图维数分别至多为 $a$ 和 $b$ 时，其直和的最大图维数等于 $S(a,b)$。该定理还指出极限 $\sigma=\lim_{k\to\infty}S(k,k)/k$ 存在，满足 $4.770<\sigma\le8.3826$，并且对每个 $k\ge1$ 有 $S(k,k)\le8.3826\,k$。

*定理 1.2 的证明。* 与 $S(a,b)$ 的等式即命题 4.1。极限的存在性即引理 4.2。下界 $\sigma>4.770$ 即定理 4.3。上界 $\sigma\le8.3826$ 以及对每个 $k\ge1$ 成立的 $S(k,k)$ 的界都由定理 4.4 给出。$\square$

## 5. 公开问题

借助 [18, 21] 中 Natarajan 维数和 Littlestone 维数的精确公式，对于两个因子，[9] 所提问题中四种维数里有三种的最坏情形现在已在相差低阶项的意义下确定，图维数的最坏情形则确定到常数因子。Natarajan 维数和 Littlestone 维数在相差一个常数的意义下可加。对于 DS 维数，当 $a\le b$ 时，最坏情形的首项为 $2a+b$，即维数较小的因子计两次。对于图维数，最坏情形 $S(a,b)$ 的量级为 $a+b$。当 $a=b=k$ 时它等于 $(\sigma+o(1))k$，其中 $\sigma$ 只知道满足 $4.770<\sigma\le 8.3826$。

两个因子的情形还剩两处缺口。第一处是 $M(a,b)$ 的低阶项：当 $a\le b$ 时，是否有 $M(a,b)=2a+b-\Theta(\sqrt a)$？按第 3.3 节的参数，本文的构造损失了 $6n<6\sqrt a$：每个因子要在 $a$ 维中拿出 $2n$ 维用于禁止模式，于是 $k=a-2n$，直和打散 $3k+e=2a+b-6n$ 个点。若能更省地禁止这些模式，下界就会提高。Wang 的结果 $M(1,b)=b+1$ 和 $M(2,b)=b+3$（$b\ge2$）达到了上界 $2a+b-1$，因此 $M(3,3)\in\{7,8\}$ [21] 是第一个有待确定的情形。第二处缺口是 $\sigma$ 的值。它的两个界是否紧，都还不知道。下界只用了一种固定形状的集族，即一个汉明球，外加随机码字及其删除。上界分别计数每个并集中较大的部分和另一部分的迹。改变形状，或对两部分联合计数，都是自然的下一步。在不平衡情形，可以问是否对所有 $k$ 都有 $S(1,k)=2k+1$。对 $k\le 3$，这一点已经知道 [7]。

本文的定理只涉及两个类的直和。对于 $r$ 个因子，命题 4.1 的证明照样适用，只是把两两交集换成 $r$ 重交集，因为一个点被命中，当且仅当每个因子都命中自己的枢轴标签。这些交集的 VC 维数至多为 $(a_1+\dots+a_r)\log r$ 的常数倍 [14, 20]，当所有 $a_i$ 都等于某个 $d\ge5$ 时这一量级可以达到 [2, 8]，首项常数仍未确定。对于 DS 维数，三个及更多因子的最坏情形还不知道。

## 6. 计算与形式化证明

第 4 节的证明用到两个数值，它们来自对显式公式的有限计算。第一个是 (4.2) 中的常数 $c$，即 6520 个代价 $c_j$ 中的最大者。它等于 $c=0.0712469$，在 $u=0.6094$ 处取到，该处 $I_j=0.064581$，$s_j=0.53350$，由此得 $\alpha+\delta+c=0.4192469$。第二个是定理 4.4 证明中 $\theta=1/8.3826$、$u=0.522$ 处的值 $2.89\cdot10^{-6}$，用计算器即可复算。[11] 中的 Python 和 C++ 程序计算这两个数值，以及定理 4.4 之后讨论的最小值 $\theta=0.1192953$。

定理 3.5 另有 Lean 4（版本 4.35.0-rc4，配合 Mathlib）中的形式化证明，只用到 Lean 经典逻辑的三条标准公理：命题外延性、选择公理和商的可靠性。形式化陈述为：对所有满足 $0<h$ 和 $k<h(\varphi-h)$ 的自然数 $h,k,\varphi,e$，存在有限集 $X_1,X_2,Y$ 以及类 $\mathcal F\subseteq Y^{X_1}$、$\mathcal G\subseteq Y^{X_2}$，使 $\mathcal F$ DS 打散的每个集合至多含 $k+\varphi-1$ 个点，$\mathcal G$ DS 打散的每个集合至多含 $k+\varphi-1+e$ 个点，且 $\mathcal F\otimes\mathcal G$ DS 打散一个含 $3k+e$ 个点的集合。伪立方体和 DS 打散的定义与第 2 节相同。形式化证明取 $\ell=2^k+1$ 个标签，让 $[k]$ 的每个子集各有一种颜色，只禁止含 $\varphi$ 个元素的子集。这是第 3.2 节的类在 $\ell$ 和 $\chi$ 取特定值时的情形。引理 3.1、命题 3.2、定理 1.1 中的算术以及第 4 节都不在形式化证明的范围内。

所有程序和形式化证明都放在 [11] 的 `direct-sum-dimensions` 文件夹中，其 README 为每项检查各给出一条命令。

**AI 使用说明。** Anthropic 的语言模型完成了数学工作，编写了程序，也撰写了正文。Claude Opus 5.5 梳理了已有工作，把图维数问题归结为两个集族的交集问题。Claude Opus 5.6 找到了第 3.2 节的构造及其证明，写出定理 3.5 的 Lean 4 证明，还找到了定理 4.3 的随机构造、定理 4.4 计数界的最初形式，以及与 Dudley 函数的对应。Claude Opus 5.5 改进了定理 4.4 的常数，补全了定理 4.3 的证明，并编写了计算第 4 节常数的两个程序。Claude Opus 5.6 把笔记整理成本文各节的初稿。Claude Opus 5.5 汇总并修订全文，写出中文版。另一个独立的 Claude Opus 5.6 智能体用自己的程序重算了文中数值，并核查了证明。Claude Opus 5.6 在一个只含中英文两份 PDF 的独立会话中，手工审阅了本文的上一版，并提出了第 4.2 节的显式参数，以及引理 3.3 可以取到等号的证明。我设定任务，协调这些模型，核对结果，并对论文负责。

## 参考文献

[1] N. Brukhim, D. Carmon, I. Dinur, S. Moran and A. Yehudayoff, *A characterization of multiclass learnability*，63rd IEEE Symposium on Foundations of Computer Science (FOCS 2022)，943–955。

[2] G. Csikós, N. H. Mustafa and A. Kupavskii, *Tight lower bounds on the VC-dimension of geometric set systems*，Journal of Machine Learning Research 20 (2019)，paper 81。

[3] A. Daniely, S. Sabato, S. Ben-David and S. Shalev-Shwartz, *Multiclass learnability and the ERM principle*，Journal of Machine Learning Research 16 (2015)，2377–2404。

[4] A. Daniely and S. Shalev-Shwartz, *Optimal learners for multiclass problems*，Proceedings of the 27th Conference on Learning Theory (COLT 2014)，PMLR 35，287–316。

[5] P. Dewasurendra, *Collisions govern direct-sum learning*，预印本，2026 年 8 月 11 日，Zenodo，doi:10.5281/zenodo.21881509。

[6] R. M. Dudley, *A course on empirical processes*，École d'Été de Probabilités de Saint-Flour XII–1982，Lecture Notes in Mathematics 1097，Springer，1984，1–142。

[7] R. M. Dudley, *Notes on empirical processes*，MaPhySto Lecture Notes 4，Aarhus，1999。

[8] D. Eisenstat and D. Angluin, *The VC dimension of k-fold union*，Information Processing Letters 101 (2007)，181–184。

[9] S. Hanneke, S. Moran and T. Waknine, *Open problem: direct sums in learning theory*，Proceedings of the 37th Conference on Learning Theory (COLT 2024)，PMLR 247，5325–5329。

[10] S. Hanneke, S. Moran and T. Waknine, *List sample compression and uniform convergence*，预印本，arXiv:2403.10889v3，2026 年 3 月 21 日。

[11] Z. Lin, *math-conjecture-blitz: proofs and counterexamples for open conjectures*，软件仓库，文件夹 `direct-sum-dimensions`，https://github.com/oscar030406/math-conjecture-blitz，提交 2136bb9，存档于 Zenodo，doi:10.5281/zenodo.24593180。

[12] M. More, A. Das and D. Gupta, *A rate separation for agnostic direct sums*，预印本，arXiv:2608.06951v1，2026 年 8 月 7 日。

[13] B. K. Natarajan, *On learning sets and functions*，Machine Learning 4 (1989)，67–97。

[14] Omar, *Direct sums in learning theory: exact multiplicativity of minimal list size, sharp Daniely–Shwartz bounds, and super-linear graph-dimension and uniform-convergence scaling*，预印本，2026 年 12 月 7 日，GitHub 仓库 omar7550/ml-optimization-frontiers，提交 7dcb053，文件夹 `hanneke-moran-waknine-colt2024-direct-sums`。

[15] C. Pabbaraju, *The optimal sample complexity of multiclass and list learning*，预印本，arXiv:2604.24749v5，2026 年 11 月 3 日。

[16] N. Sauer, *On the density of families of sets*，Journal of Combinatorial Theory, Series A 13 (1972)，145–147。

[17] S. Shelah, *A combinatorial problem; stability and order for models and theories in infinitary languages*，Pacific Journal of Mathematics 41 (1972)，247–261。

[18] Y. Shmalo, *Natarajan dimension of products via one-point fibers*，预印本，Zenodo，doi:10.5281/zenodo.24712737，2026 年 12 月 1 日。

[19] Y. Shmalo, *A sharp lower bound for DS dimension under products and a counterexample to a stated product inequality*，预印本，Zenodo，doi:10.5281/zenodo.24720212，2026 年 12 月 1 日。

[20] A. van der Vaart and J. A. Wellner, *A note on bounds for VC dimensions*，High Dimensional Probability V: The Luminy Volume，IMS Collections 5 (2009)，103–107，doi:10.1214/09-IMSCOLL508。

[21] M. Wang, *When learning tasks meet: direct sums for risk, list width, and dimension*，预印本，2026 年 12 月 10 日，GitHub 仓库 Lixiaoyiao/learning-theory-lean，提交 24f3934，文件 `papers/01_direct_sums_learning_theory.pdf`。
