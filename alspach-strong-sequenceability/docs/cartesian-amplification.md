[简体中文](cartesian-amplification.zh-CN.md)

# Which projected walks lift to a strong Cartesian cycle?

Let $A$ be a nonempty set of distinct nonzero elements of a finite abelian group $G=\langle A\rangle$. We determine which repeated walks lift to strong cycles on $A\times\mathbb F_q^\times$ in the additive group $G\times\mathbb F_q$.

**Theorem.** Let $W$ be a closed walk of length $\ell\ge4$ in $G$ using every color of $A$ exactly $d$ times. Suppose $d\ge2$, $d\mid q-1$ and $q\ge8d^5$, where $q$ is a prime power. Set $m=(q-1)/d$. There is a strong cycle on $A\times\mathbb F_q^\times$ projecting to $m$ successive copies of $W$ if and only if $W$ visits each vertex at most $d$ times before its final return. The cycle can use successively scaled copies of a single list of height increments.

For necessity, a vertex occurring $r$ times per copy requires $mr$ distinct lifted vertices over it. There are $q=md+1$ available, so $r\le d$ since $m>1$.

For sufficiency, take the subgroup $H$ of order $m$ in $\mathbb F_q^\times$ and a generator $\lambda$. For each base color give its $d$ occurrences the $d$ different cosets of $H$ as their prescribed increment cosets. Independently, at each base vertex assign different height cosets to its occurrences before closure. The capacity assumption allows this assignment. At the closing phase prescribe the same vertex coset as at the initial phase.

The Jacobi–Fourier calculation for coset polygons gives heights $z_0,\ldots,z_\ell$ in these vertex cosets, with $z_\ell=\lambda z_0$, such that $z_{i+1}-z_i$ belongs to the prescribed increment coset. To see why repetitions of cosets at *different* base colors or vertices cause no problem, write the specified cosets as $w_iH$ and $c_iH$ and take $w_\ell=w_0$. The calculation counts tuples
$$
h_i\in H,\qquad (w_{i+1}/w_i)h_i-1\in(c_i/w_i)H,
\qquad \prod_i h_i=\lambda .
$$
The one-factor bounds hold for each pair of nonzero coset representatives. The product bound uses only these bounds and the number of factors. Its positive lower bound holds for every $\ell\ge4$ when $q\ge8d^5$. Distinctness of cosets in the one-coordinate polygon theorem enters only after this count. [Coset polygon calculation](coset-polygons.md)

Use heights $\lambda^j z_i$ in copy $j$, for $0\le j<m$. Consecutive copies join. At each base vertex different phases use disjoint cosets and each phase exhausts its coset. Each color likewise uses all nonzero heights. Translate the initial vertex to zero.

**Every base set has arbitrarily large strong Cartesian products by this construction.** Put $v=|G|$ and $k=|A|$. The directed Cayley graph has $k$ incoming and $k$ outgoing edges at every vertex. It is connected, so an Euler tour uses every color $v$ times and visits every vertex exactly $k<v$ times. Apply the theorem with $d=v$, assuming $vk\ge4$. For $vk<4$ take the Euler tour twice and use $d=2v$. In both cases there are arbitrarily large qualifying fields: take powers of any prime coprime to $d$ with exponents divisible by $\varphi(d)$, so that $d\mid q-1$. Thus strong cycles of these products exist for every base set, without using the large-set ordering theorem or assuming a strong base order.

There is also a finite threshold for feasible multiplicities. Write $s=\sum A$, choose any ordering of the $k$ colors, and let $o$ be the order of $s$, including $o=1$ for $s=0$. A closed walk using each color $d$ times requires $o\mid d$. Conversely, write $d=av+r$ with $0\le r<v$, $o\mid d$ and $a\ge1$. Use $a$ Euler tours. If $r>0$, attach another $r$ copies of the chosen order. Group them into batches of $o$ consecutive translated copies, each a closed walk. Start the batches in $r/o$ distinct cosets of $\langle s\rangle$, splicing them into the Euler tour when the selected starting vertices occur. The starting vertices of the $r$ individual copies are distinct. Each given phase of the chosen order therefore contributes at most one visit at each vertex among the added copies. Its $k$ phases add at most $k$ visits per vertex. The resulting bound is $ak+k$, so the capacity is respected whenever $a(v-k)\ge k-r$. For $r=0$ it holds automatically. In particular all compatible $d$ with $a\ge\max(1,\lceil(k-1)/(v-k)\rceil)$ are feasible.

At $d=1$ the capacity condition itself requires a strong base cycle.

## Every proper subgroup index works for a near-simple base cycle

Let $X$ be a zero-sum set of distinct nonzero colors generating $G$. Suppose that some cyclic ordering $W$ of $X$ visits every vertex only once before closure, except possibly one vertex visited twice. Then **every integer $d\ge2$** admits a closed walk using each color $d$ times and each vertex at most $d$ times. Thus the product theorem works at every fixed proper scalar subgroup index, for fields of the indicated sizes.

If $W$ is simple, take $d$ copies. Otherwise move its repeated vertex to zero and write $U$ for its vertex support. We have $|U|=|X|-1$ and $\langle U\rangle=G$ because the step colors are differences of elements of $U$. The finite set $U$ containing zero cannot be closed under addition: it would be a subgroup containing the $|X|$ distinct nonzero colors. Choose $g=u+v\notin U$ with $u,v\in U$. In a second copy **reverse the order of the colors** and place its repeated vertex at $g$. Its support is $g-U$: reverse-order prefix sums of a zero-total list are negatives of the original prefix sums in reverse order. Translating and cyclically cutting at a visit to the repeated point gives the stated support even if the initial choice of basepoint was different. The double points $0,g$ occur in just one copy each, and $u=g-v$ is visited once in both. Splice the two closed walks at $u$. This gives capacity two.

Suppose a walk of capacity $d$ has been constructed, with support $B$. If $B=G$, the total number of visits is $d|X|<d|G|$, so choose $h\in B$ visited fewer than $d$ times. If $B\ne G$, choose $h\notin B$ such that $(h+U)\cap B\ne\varnothing$. Such $h$ exists since $B-U\subseteq B$ would make the finite set $B$ invariant under $\langle U\rangle=G$. In either case splice the translate of $W$ with double point $h$ at a shared vertex. At $h$ we add two visits with room for both. Elsewhere we add at most one. This gives capacity $d+1$.

This applies to the distinct zero-sum completion of any hypothetical minimum-cardinality bad set $A$ with nonzero sum $s$ and $-s\notin A$. Choose $a\in A$ different from $s$. The remaining set has a strong open ordering $P$ by minimality. In the closed word $a,P,-s$, the vertices seen from the end of the first step to the start of the last one are all distinct. Only the initial zero can occur twice. Thus enlarging the set and requesting a strong cycle with any fixed proper scalar symmetry still allows this hypothetical obstruction. A proof requiring the full scalar symmetry would need an additional argument.

If $x=-s$ already belongs to $A$, the same closed word has one duplicated color. Its support at a double point has size $|A|$, and still cannot be a subgroup containing $|A|$ distinct nonzero colors. The capacity-two splice works for the labeled word. In its two copies the actual color $x$ occurs four times and each other color twice. For $4\mid q-1$, $q\ge8\cdot4^5$, choose a subgroup of index four. Assign its four cosets to $x$ and any two fixed cosets to each other color. If the initial word was already simple, take two copies instead of splicing. The same product count constructs a large strong cycle on this genuine set with unequal fibers.

**Example.** In $C_3$ take the word $1,2,2,1$. Over $\mathbb F_{17}$ use $\lambda=9$ and heights $1,2,3,6,9$. Its two zero phases have heights $1,3$ in opposite square classes. Its increments $1,1,3,3$ give both classes for each color. The eight scaled copies give a 32-step strong cycle. Here $d=2$, and $q=17$ lies below the threshold $8d^5=256$ of the theorem, so the script checks this cycle directly. Run <code>python -B scripts/check_amplification_descent.py</code>. Its second line also checks the reflected splice above with capacities two through ten in $C_7$.

**AI use.** I set the task. A GPT-6.2 Astra agent derived the construction and checked the examples.
