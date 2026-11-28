[简体中文](three-translated-cycles.zh-CN.md)

# Lifting a fixed quotient word through a kernel of order three

Let $\pi:G\to Q$ be an epimorphism of finite abelian groups with kernel $H=\mathbb F_3$. We first decide whether a given projected cyclic word lifts. We then prove a sufficient condition for some word to lift. The paragraph on the limit of using only two cuts records a parity limit: for odd $t$, two of three laps that start over zero cannot use the same order.

## An exact test for a prescribed word

Give a closed cyclic word of length $3t$ over $B\subseteq Q\setminus\{0\}$ in which every color appears three times. List the initial vertex of each edge, omitting the closing repeat. If any quotient vertex occurs more than three times, there is no simple lift. Otherwise choose representatives $w_q\in G$ above quotient vertices and $u_b\in G$ above colors. The occurrence $i$ at $q_i$ gets a variable $X_i\in\mathbb F_3$, so its actual vertex is $w_{q_i}+X_i$. For an edge of color $b$ from $q_i$ to $q_{i+1}$, the difference from $u_b$ of its actual color is
$$
            Y_i=X_{i+1}-X_i+w_{q_{i+1}}-w_{q_i}-u_b\in H,
$$
with cyclic subscripts. A strong lift exists precisely when the following conditions have a simultaneous solution.

* For a vertex occurring twice, its two $X$ values differ.
* For a vertex occurring three times, its three $X$ values sum to zero and the first two differ.
* For each color, its three $Y$ values sum to zero and the first two differ.

Indeed a triple in $\mathbb F_3$ of sum zero is either constant or contains every field element. These tests give all distinct actual vertices and all three lifts of every prescribed color. Conversely a strong lift supplies the $X_i$ directly. A common translation permits fixing one vertex height. Gaussian elimination solves the equations first. Each surviving inequality excludes an affine hyperplane in the solution space unless it is already constant there.

## A condition on three cuts

Let $B$ have a strong zero-sum order of odd length $t\ge3$. Write $V$ for its $t$ quotient vertices, with the closing repeat omitted, and put
$$
                       r(d)=|\{u\in V:u+d\in V\}|.
$$

**Three-cut criterion.** Suppose three distinct vertices $u_0,u_1,u_2$ satisfy $r(u_j-u_i)\le2$ for each pair. Then $\pi^{-1}(B)$ has a strong zero-sum order, and deleting any one step leaves a strong order. The extension may be nonsplit. Only the three differences in this test are restricted.

To apply the criterion, start the original quotient cycle at $u_i$ and translate its vertices by $-u_i$. Use these three translated cycles in succession, with row $i=0,1,2$ starting at actual height $i$ above quotient zero. Here and below edges retain the forward direction of the original cycle. Every row uses every quotient color once.

Choose a lift $w_v$ of each original vertex $v$. For its original edge $e:v\to v'$, choose $\sigma_e\in\{1,-1\}$ with $\sum_e\sigma_e=0$ in $\mathbb F_3$. Such signs exist by using three positive signs and opposite pairs elsewhere. Choose $k^0_e$ with $\sum_e k^0_e=1$. Given free height variables $f_v\in\mathbb F_3$, take the actual step in row $i$ to be
$$
          w_{v'}-w_v+i\sigma_e+k^0_e+f_{v'}-f_v .
$$
For fixed $e$ this uses each of its three lifts exactly once. The whole row ends at height $i+1$. Thus the rows concatenate to a closed walk, with distinct visits over quotient zero before the closing return.

Within each row the quotient vertices are distinct. Between rows $i,j$, a common nonzero quotient vertex $q$ corresponds to original vertices $x=u_i+q$ and $y=u_j+q$. The two actual heights coincide on one affine hyperplane in the variables $f_v$. Telescoping the increments gives its normal vector
$$
        n=e_x-e_y-e_{u_i}+e_{u_j}\quad\text{in }\mathbb F_3^V,
$$
where $e_z$ is the coordinate vector at $z$. Both cut vertices belong to its support. Indeed $x\ne u_i,\ y\ne u_j,\ x\ne y$, and a repeated occurrence with the same sign gives coefficient $2$ or $-2$, both nonzero. The number of extra common quotient vertices for this pair is $r(u_j-u_i)-1$, since $q=0$ is always a common vertex. There are at most three forbidden hyperplanes overall.

At most two proper affine hyperplanes cannot cover the parameter space. Three can cover it only if they are parallel: each accounts for exactly a third of the space, and any two with independent normals meet. It remains to exclude three proportional normals when each pair of cuts gives one hyperplane.

Their common support would contain all three cut vertices and have size at most four. If its size is four, each normal has two positive and two negative coordinates represented by $+1$ and $-1$. Proportionality determines a common bipartition of these four coordinates up to reversal. For the constraint from $i,j$, the coordinates of $u_i,u_j$ have opposite signs. Three cut vertices cannot be pairwise on opposite sides.

If the support has size three, it is exactly the set of cuts. For the pair $i,j$, exactly one of $x=u_j,\ y=u_i$ holds. The translates $u_i\mapsto x,\ u_j\mapsto y$ then show that the three cuts form a three-term arithmetic progression whose midpoint is one of $u_i,u_j$. For example, if $x=u_j$, its midpoint is $u_j$. For this to hold for each of the three pairs, at least two different cuts must be midpoints. If $2a=b+c$ and $2b=a+c$, then $3(a-b)=0$. The three distinct cuts are a coset of the group generated by $a-b$, of order three. Hence $r(a-b)\ge3$, contradicting the hypothesis. The forbidden hyperplanes therefore leave some choice of heights. It yields the claimed cycle. Cutting it after a deleted edge proves the deletion assertion.

**An additive-energy test.** Count ordered pairs, so $r(-d)=r(d)$ and $\sum_{d\ne0}r(d)=t(t-1)$. The criterion applies if
$$
               \sum_{d\ne0}r(d)(r(d)-1)
                   < 2\bigl(t(t-1)-2\lfloor t^2/4\rfloor\bigr).
$$
Indeed, form the graph on $V$ whose edges represent differences of multiplicity at most two. If it has no triangle, Mantel's bound gives at most $\lfloor t^2/4\rfloor$ edges. Each ordered pair outside these edges contributes at least two to the sum on the left. The triangle test itself can succeed even when this sufficient numerical bound fails.

**Example with a proper zero-sum subset.** In $C_{10}$ use the cyclic word $(1,2,3,9,5)$ on $V=(0,1,3,6,5)$. The steps $1,9$ already sum to zero. The differences from cuts $0,1,3$ have multiplicities $r(1)=r(2)=r(3)=2$. For $G=C_{10}\times C_3$, take the base vertex lifts of height zero. Use signs $(1,1,1,1,-1)$, constants $(0,0,0,1,0)$ and $f=0$. The following rows list the vertices before each step. The last step returns to $(0,0)$.

| Row | Five vertices |
|---|---|
| 0 | $(0,0),(1,0),(3,0),(6,0),(5,1)$ |
| 1 | $(0,1),(2,2),(5,0),(4,2),(9,1)$ |
| 2 | $(0,2),(3,1),(2,1),(7,2),(8,1)$ |

**A limit of using only two cuts.** In any construction using three complete laps of the quotient colors and starting every lap over zero, two identical linear orders cannot occur for odd $t$. To see this, index the rows by their three distinct starting heights $i$. For each color, its three actual lifts differ from a fixed lift by a permutation of $\mathbb F_3$, hence by $\sigma_e i+k_e$ with $\sigma_e=\pm1$. The return map on heights must be a three-cycle, hence a translation. Thus $\sum_e\sigma_e=0$. For two rows using the same linear order, their height difference at each common position is their initial nonzero difference multiplied by $D_j=1+\sum_{h\le j}\sigma_h$. Simplicity and distinct end heights force $D_j\ne0$ throughout. It starts at $1$, changes at every step and must alternate between the two nonzero values. For odd $t$ it ends at $-1$, whereas $\sum_e\sigma_e=0$ gives $D_t=1$.

Without any multiplicity bound, the same three-cut verifications reduce lifting to finding a point outside the explicitly listed hyperplanes. For instance, if their number exceeds the rank of their normals by at most one, a choice exists. Prescribe the values on a maximal independent set of normals to avoid their respective forbidden values. There are two choices on each independent normal. A single remaining nonconstant linear form varies as one of its nonzero coordinates varies, so at least one of the two choices avoids the remaining hyperplane. This also applies to cuts with more than three overlaps. A failure to find admissible heights for a fixed choice of cuts and signs concerns only those row orders.

For fixed signs, put $L=\langle u_1-u_0,u_2-u_0\rangle$. Fix the three cut potentials, taking one to be zero by translation. All other potentials in a collision test over $q$ belong to $q+u_0+L$. Thus the cosets can be solved independently. In an elementary abelian 2-group, $L$ has order four. For each of the nine choices of the other two cut potentials, at most $3^4=81$ assignments per occupied coset suffice, even when the cycle uses almost all quotient vertices.

## Three distinct cuts can also fail

The following obstruction concerns a split extension. Suppose the three translations have the same quotient vertex set and $3\mid t$. Write $c_i$ for the positions of their cuts, numbered from zero along the original cycle. Any lift of this projected word forces
$$
                              c_0+c_1+c_2=0\pmod3 .
$$
To see this, index rows by starting height $i$. Relative to the split section, the actual height increment on edge $e$ in row $i$ is $i\sigma_e+k_e$ for some $\sigma_e=\pm1$. Write $P_j,D_j$ for the prefix sums of the $k_e,\sigma_e$ up to original position $j$. The returns to quotient zero form a three-cycle, so $D_t=0$ and $P_t=K\ne0$. At original position $j$ row $i$ has actual height
$$
              P_j+iD_j + (i-P_{c_i}-iD_{c_i}) +K\mathbf{1}_{j<c_i}.
$$
Sum over $i,j$. The first two terms sum to zero because $3=0$ and $\sum_i i=0$ in the field. The bracket sums to zero since $3\mid t$. The remaining sum is $K\sum_i c_i$. On the other hand every common quotient vertex is visited at all three heights, whose sum is zero. This proves the congruence.

In $Q=C_{11}\times C_3$, take the following cyclic list of nine vertices:
$$
  (0,0),(0,1),(1,0),(0,2),(1,2),(3,0),(3,2),(1,1),(3,1).
$$
Its edge differences are distinct. Its vertex set is $\{0,1,3\}\times C_3$, whose translation stabilizer is $\{0\}\times C_3$. Three distinct cuts give identical translated vertex sets only if their positions are one of $(0,1,3),(2,4,7),(5,6,8)$. All have sum $1\bmod3$. No such choice lifts. The very same nine colors do admit a lift to $Q\times C_3$ at cuts $(0,1,2)$. In row order the initial heights of its edges are $020222001,\ 211210210,\ 121220000$. Reading the quotient edges from the three cuts and adjoining these heights gives a 27-vertex cycle.

Run the independent check from the folder `alspach-strong-sequenceability`. It also checks the table of the $C_{10}$ example and the 27 heights above against their definitions:

~~~sh
python -B scripts/check_three_translated_cycles.py
~~~

It checks both a split and a nonsplit 15-step lift, the two-equal-order obstruction, both orientations of all three forbidden nine-step cut triples, and the positive 27-step lift. It verifies a positive witness directly from its actual vertices and differences.

**AI use.** I set the task. A GPT-6.2 Astra agent derived the construction and checked the examples.
