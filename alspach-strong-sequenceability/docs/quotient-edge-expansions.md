[简体中文](quotient-edge-expansions.zh-CN.md)

# Expanding one step of a quotient ordering

Let $\pi:G\to Q$ be a homomorphism of finite abelian groups. A strong ordering visits distinct prefix vertices from its initial zero, up to a permitted final return to zero. We give two ways to expand a quotient path. The first replaces one step by many actual colors. The second restores the opposite colors $a,-a$ on opposite sides of a step. Both require checking the original colors in $G$.

## A repeated projected color among positive multiples

Let $D$ be a subset of a set $A$ of distinct nonzero colors. Fix a quotient element $v$ of order $l$. Suppose $m\ge2$ colors of $D$ project to $v$. The other $e$ colors of $D$ project to positive integer multiples of $v$. Assign weight one to each of the $m$ colors and the corresponding positive integer to each of the others. Suppose the total weight $M$ is less than $l$ and
$$
                 e\le (m-1)(m-2)/2 .
$$
Replace $D$ by one step of projection $Mv$. If the resulting quotient labels are distinct and nonzero and have a strong ordering, then $A$ has a strong ordering.

In particular a globally smallest counterexample cannot have such a projection. The shortened quotient set has fewer elements than $A$. This also gives a direct construction if the shortened set is covered by a known size or group-order bound. For a single repeated label the conclusion holds for every multiplicity $2\le m<l$ as long as $mv$ is a new label and the other quotient labels have the indicated properties.

To prove the assertion, lift the shortened ordering using the aggregate $\sum D$ for its new step. If the projected word is closed, rotate its simple cycle to start with the new step. Along the segment to be expanded the interior offsets from its start are $jv$ with $0<j<M$. These are distinct. Each corresponding quotient vertex has at most one old actual vertex above it. In the closed case these offsets avoid the repeated zero at the two ends. Write $F(j)$ for the forbidden old vertex if one exists.

Keep the other $e$ colors in any fixed order. When $u=m,m-1,\ldots,2$ of the weight-one colors remain, put one of them next, followed by up to $u-2$ of the fixed colors. Allocate the fixed colors to these groups in advance. Their total capacity is $\sum_{u=2}^m(u-2)=(m-1)(m-2)/2$. At the beginning of a group the actual prefix is fixed. For each new vertex in this group its projected offset is independent of which weight-one color is chosen. Meeting $F(j)$ excludes at most one of the $u$ distinct actual choices, by cancellation in $G$. The group visits at most $u-1$ new vertices, so a permitted choice exists. The last weight-one color reaches the prescribed old endpoint. Increasing offsets prevent collisions among the new vertices. Every other possible collision was excluded by the choices.

The allowance for two weight-one colors cannot be increased to one extra color for this fixed-edge claim. Take $G=C_{101}\times C_5$ and project to the first coordinate. Use $x=(1,0),y=(1,1),z=x+y=(2,1)$. A lifted compressed path has vertices
$$
 (0,0),(4,2),(1,0),(12,0),(2,1),(25,0),(3,2).
$$
Its first step represents $D=\{x,y,z\}$. Its six quotient steps are distinct and its seven quotient vertices are distinct. If $z$ appears first or last in the expansion, its intermediate vertex $z=x+y$ is old. Otherwise the word is $x,z,y$ or $y,z,x$. The former meets $x$, and the latter meets $y+z$. A different ordering of the eight actual colors works, as the checker verifies.

## Restoring an inverse pair when its image is an involution

Let $P=(p_0,\ldots,p_k)$ be the actual vertices of a nonempty path whose projected vertices are distinct. Suppose its actual step colors are distinct. Fix $a$ such that $a\ne-a$, neither color occurs on this path, and $\pi(a)$ has order two. We may replace a step of color $b$ by $(a,b,-a)$ or $(-a,b,a)$.

Unless the following two conditions both hold, at least one such replacement gives a strong ordering. All vertices in $P$ are paired into pairs $\{u,u+a\}$. Along $P$ the initial and terminal ends of these pairs occur in strict alternation. In that exceptional case every one of the indicated replacements fails. In particular every strong quotient path of positive even length with distinct projected vertices permits a replacement.

Indeed the two added vertices from replacing the edge $u,w$ are $u+a,w+a$ or $u-a,w-a$. They are distinct. For each old vertex $u$ at most one of $u+a,u-a$ is old. The two candidates are different and project to the same quotient point. Thus the directed pairs $u\to u+a$ of old vertices form a matching. At an unpaired vertex both signs are available. At an initial or terminal end of a matched edge exactly one sign is available, and these signs are opposite. A replacement works exactly when the two consecutive vertices share an available sign. If every replacement fails, no vertex is unpaired and the two types alternate at each step. Conversely strict alternation of the paired ends blocks both signs at every step. An even length gives an odd number of vertices, which cannot admit a perfect matching. The same reasoning works around a simple actual cycle whose distinct cyclic vertices project injectively. In particular a cycle of odd length always admits a replacement.

For a sharp example project $C_{101}\times C_4$ to $C_{101}\times C_2$, and take $a=(0,1)$. Write $(t_0,t_1,t_2,t_3)=(0,1,4,13)$. Read the indices $0,1,2,0,3,2,1,3$ in order. At position $j$, starting from zero, use vertex $(t_i,j\bmod2)$ for the listed index $i$. The projected vertices and the projected edge colors are distinct. Its eight vertices pair with opposite heights, in strict alternation. All 14 replacements fail. Truncating the last edge gives seven vertices and two successful replacements.

Run <code>python -B scripts/check_quotient_expansions.py</code>. It checks the worked paths against every proper interval, all 81 forbidden height profiles for three equal weights and one heavier step in a three-element kernel, and an example attaining the six-extra-color allowance for five equal weights.

**AI use.** I set the task. GPT-6.2 Astra derived the two expansions, constructed the two fixed-path obstructions and wrote the interval checker.
