# Inverse pairs in two cosets of a cyclic subgroup

[简体中文](inverse-coset-lifts.zh-CN.md)

Let $K$ be a cyclic subgroup of a finite abelian group $G$ and let $t\in G$. Every set $A=-A$ of nonzero elements contained in $(t+K)\cup(-t+K)$ has a strong ordering. The cosets may coincide, and an arbitrary number of elements may come from one coset. A strong ordering has no nonempty proper consecutive interval of sum zero.

## A criterion using successive differences

This construction will order the elements when the two cosets are distinct. Write a set of opposite pairs as $\{\pm x_1,\ldots,\pm x_r\}$, with $x_i\ne -x_i$ and all pairs distinct. The choice of representatives and their order are part of the construction. Set $x_0=0$, $a=x_r$ and $d_i=x_i-x_{i-1}$. Suppose every nonempty subset of the indices $1,\ldots,r$ gives a nonzero sum of $d_i$, and no subset of the first $r-1$ indices has sum $-a$.

Take the alternating list $P=(x_1,-x_2,\ldots,(-1)^{r-2}x_{r-1})$, empty if $r=1$. A difference of two vertices of $P$ equals $\pm v$, where $v$ is a nonempty subsum of $d_1,\ldots,d_{r-1}$. To see this, take the sign that makes the last term of the interval positive and pair successive terms backwards. Each difference $x_j-x_{j-1}$ is $d_j$. An unpaired initial term $x_i$ contributes $d_1+\cdots+d_i$ with indices disjoint from those already used. Thus $v\ne0$ and $v\ne-a$. Also $a-v\ne0$, since its complementary sum includes $d_r$. The path has distinct vertices and its translate by $a$ is disjoint from it. Follow $P$, take step $a$, follow the negatives of $P$ in reverse order and return by $-a$. This visits both copies of the path and repeats only the initial vertex at the end.

One can check the hypothesis in stages. Let $\pi:G\to C_m$ give the representatives coordinates $0=y_0\le y_1\le\cdots\le y_r<m/2$, with $y_r>0$. Any subsum of the $d_i$ has coordinate between $0$ and $y_r$, so it misses $-a$. A subsum of coordinate zero uses only positions with $y_i=y_{i-1}$. It suffices that the corresponding differences in $\ker\pi$, taken together over the ties, have no nonempty zero subsum.

## The two cosets

Work in $\langle K,t\rangle$, whose quotient by $K$ is cyclic. If $t\in K$, use the cyclic inverse-pair construction. [Inverse pairs in a cyclic group](inverse-pairs.md)

Suppose $t+K\ne-t+K$. The quotient has order $m\ge3$ and we choose its generator $t+K$. Each pair has exactly one representative in $t+K$. Write these as $x_i=t+k_i e$ for a generator $e$ of $K$ of order $L$, sorting $0\le k_1<\cdots<k_r<L$. All have quotient coordinate $1$. The tied differences $d_i$ for $2\le i\le r$ have positive integer lengths $k_i-k_{i-1}$ of total $k_r-k_1<L$. No nonempty subsum vanishes in $K$, so the criterion applies.

Now suppose the two cosets coincide outside $K$. Write $2t=ce$. If $2f=c\bmod L$ has a solution, $h=t-fe$ is an involution outside $K$ and $\langle K,t\rangle=K\oplus\langle h\rangle$. Projection onto $K$ is injective on $h+K$. Its nonzero images form a set closed under negation. Lift a strong cyclic ordering of those images. If $h\in A$ and there are at least two other steps, insert $h$ at any internal vertex of that path. Its image occurs nowhere else, and the two lifts at this image differ by $h$. Only the outside endpoints can still coincide. For at most one other step, either placement works. If the congruence has no solution, $L$ is even and $c$ is odd. The element $h'=t-((c-1)/2)e$ satisfies $2h'=e$ and lies outside $K$. It generates $\langle K,t\rangle$, so the cyclic result applies directly.

## Examples

In $C_7\times C_7$, take $K=\{0\}\times C_7$ and take both signs of $(1,1),(1,3),(1,5),(1,6)$. The construction with $a=(1,6)$ has successive vertices
$$
(0,0),(1,1),(0,5),(1,3),(2,2),(1,4),(2,0),(1,6),(0,0).
$$
All eight steps project to just two residues in $G/K$.

In $C_2\times C_6$, take the entire coset $\{1\}\times C_6$. It contains two involutions, $(1,0)$ and $(1,3)$. Use the steps with second coordinates $1,0,4,3,2,5$. Their vertices are
$$
(0,0),(1,1),(0,1),(1,5),(0,2),(1,4),(0,3).
$$
Here $(1,0)$ was inserted after the step with second coordinate $1$.

**AI use.** I set the task. GPT-6.2 Astra and its agents derived the difference criterion and the coset construction, and checked the examples.
