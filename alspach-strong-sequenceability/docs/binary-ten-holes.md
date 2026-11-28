# At most ten missing binary vectors

[简体中文](binary-ten-holes.zh-CN.md)

**Theorem.** Let $V$ be a finite binary vector space, and let $D$ contain at most ten distinct nonzero vectors. The set $V\setminus(\{0\}\cup D)$ has an ordering in which every proper nonempty interval has nonzero sum. The ambient dimension is arbitrary.

## Reducing to three finite cases

Put $t=|D|$, $H=\langle D\rangle$, and $h=\dim H$. We reduce the theorem to the complements of spanning sets in dimensions seven and eight. When $t-h\le2$, use the two-relation theorem. For $h\le5$, both $H$ and $H\oplus\mathbb F_2$ have dimension at most six, where every subset has a strong order. For $h=6$ this also handles the complement in $H$. If the ambient codimension of $H$ is at least two and $h\ge2$, the subspace-complement theorem extends a strong order of $H\setminus(\{0\}\cup D)$ by every exterior color. Ranks zero and one already satisfy $t-h\le2$. This leaves $6\le h\le t-3$ and ambient dimension $h$ or $h+1$ greater than six. The table gives every such case. [Two relations](binary-two-relations.md) · [All subsets in dimension six](binary-lift.md) · [All exterior colors](binary-subspace-complements.md)

| Missing vectors $t$ | Rank $h$ | Ambient dimensions | Orbits | Spanning sets in dimension $h$ | Orders |
|---:|---:|:---|---:|---:|---:|
| 9 | 6 | 7 | 38 | 22,404,121,600 | 38 |
| 10 | 6 | 7 | 105 | 125,015,248,512 | 105 |
| 10 | 7 | 7, 8 | 80 | 193,128,787,410,944 | 160 |

For example, take $D=\{1,2,4,8,16,32,3,5,9\}$ in binary coordinates with addition by exclusive-or. Then $t=9$, $h=6$. In dimension seven the first row supplies an order after an invertible change of coordinates. In any dimension at least eight we can take the six-dimensional order and add all exterior colors.

## Counting the orbits by linear relations

We compute the number of spanning sets represented by each line of the certificate. Order $D$ and use its vectors as the columns of a rank-$h$ matrix. Its relation space $C$ has dimension $c=t-h$. Choose a basis of $C$ as the rows of a $c$ by $t$ matrix. For $z\in\mathbb F_2^c$ let $n_z$ count the columns equal to $z$ in this new matrix. Changing the relation basis permutes the tuple of counts by $\mathrm{GL}(c,2)$. Reordering $D$ preserves these counts.

Two spanning sets belong to the same $\mathrm{GL}(h,2)$ orbit exactly when their tuples belong to the same $\mathrm{GL}(c,2)$ orbit. After reordering columns and changing the relation basis, the two relation matrices then coincide. Both lists of vectors come from the images of the coordinate basis in the same quotient $\mathbb F_2^t/C$. This gives an isomorphism carrying one list to the other. Conversely, such an isomorphism preserves every relation.

Let $b$ be the size of the tuple's orbit. There are $bt!/\prod_z n_z!$ ordered relation matrices with such a tuple. Each relation space occurs $|\mathrm{GL}(c,2)|$ times, once per basis. For each space there are $|\mathrm{GL}(h,2)|$ isomorphisms from its quotient to the coordinate space of dimension $h$. Each unordered set was counted $t!$ times. The weight of a representative is therefore
$$
 \frac{b\,|\mathrm{GL}(h,2)|}{|\mathrm{GL}(c,2)|\prod_z n_z!}.
$$
For the example above one relation basis has supports $\{1,2,7\},\{1,3,8\},\{1,4,9\}$ in one-based positions. Its successive columns are $7,1,2,4,0,0,1,2,4$.

Independently let $S(h,t)$ count all spanning $t$-element subsets in dimension $h$. Partitioning all $t$-subsets by linear span gives
$$
 S(h,t)=\binom{2^h-1}{t}-\sum_{j=0}^{h-1}G(h,j) S(j,t).
$$
The factor $G(h,j)=\prod_{i=0}^{j-1}(2^h-2^i)/(2^j-2^i)$ counts $j$-dimensional subspaces by counting ordered bases. The checker rejects equivalent representatives and compares their total weight with $S(h,t)$ in each row. This proves coverage.

## Checking the orders

Each certificate line marked D gives a missing set. Each following line marked W gives an ambient dimension and an explicit list of steps. The checker requires each needed dimension exactly once, verifies the step set, and computes all prefix vertices starting from zero. It allows only a final zero to repeat. This proves the theorem for every orbit in the table. The first section extends the result to all dimensions. [Certificate](../certificates/binary-dense-orders.txt) · [Checker](../scripts/check_dense_binary.py)

Run <code>python -B scripts/check_dense_binary.py</code> from the conjecture directory. The final line is <code>PASS: 223 missing-set orbits, 303 checked orderings</code>.

**AI use.** I set the task. GPT-6.2 Astra derived the finite reduction, found the explicit words by local exchanges, and wrote the separate certificate checker.
