# The odd boundary in a binary affine coset

[简体中文](binary-rank-pairs.zh-CN.md)

Let $A$ consist of distinct nonzero elements of an abelian group, and let $\pi$ be a homomorphism to a binary vector space. Write $r=\dim\langle\pi(A)\rangle$. Suppose $|A|=2r+1$ and the affine span of $\pi(A)$ omits zero. Then $A$ has a strong ordering. Different elements of $A$ may have the same projection. We use this boundary case in the proof for all binary vector sets of size at most $2r+1$. A strong ordering has distinct prefix vertices including its start with only the final return allowed. [All binary sets at the odd boundary](binary-rank-tails.md)

## Keeping the affine dimension after deleting the last step

We first reserve one element $a$ so the other $2r$ colors admit a pairing with exactly one independent relation on its projected pair sums. Let $s=\sum A$. The projected colors lie in $c+D$, with $c\notin D$ and $\dim D=r-1$. The odd cardinality gives $\pi(s)\in c+D$. For $r\le3$ the statement concerns at most seven colors, within the independently verified small-set bound. [Small-set theorem](twelve-element-sets.md)

Take $r\ge4$. We can delete some $a$ and preserve affine dimension while ensuring $\pi(a)\ne\pi(s)$. If any element $b$ is indispensable to the affine dimension, there is an affine binary functional that is one on $\pi(b)$ and zero on all other projected colors. Its value at $\pi(s)$ is one, because the number of summands is odd. Delete a color outside a fixed affine basis. That basis contains $b$, so the deleted color has functional value zero. If no color is indispensable, we can delete any element whose projection differs from $\pi(s)$. There is one since the affine dimension is positive.

For the remaining $2r$ elements the projected total is nonzero. The maximum-pairing formula in the general rank theorem gives $r$ pairs with sums $d_i$ whose projections span $D$. There is exactly one nonempty binary relation on these sums. Write $R$ for its support. The projected total shows $R$ is proper. [Pairing formula and the case of equal projections](pair-sums-and-rank.md)

## Separating the reserved endpoint from the paired path

In this section $u_i$ denotes the projection of one element of pair $i$. The projected intermediate vertices of each block lie in $c+D$. All block endpoints lie over $D$. Thus the only additional vertex that the intermediate steps must avoid is the actual endpoint $s$.

If $R=\{i\}$, we may assume the actual sum $d_i$ is nonzero or replace the pairing by one with $|R|\ge2$. Use the exchange for repeated projections in the general rank theorem. For a remaining singleton relation only the block endpoints on the two sides of $i$ have the same projection. Their actual difference is $d_i\ne0$. No cycle of the candidate edges is possible: a cycle gives the projected relation $R$ by summing its edge differences, but an actual edge has two distinct endpoints.

For $|R|\ge2$ put $U=\langle\pi(d_i):i\in R\rangle$. Outside differences are independent modulo $U$. Choose distinct $x,y\in R$ and $j\notin R$ so that $u_x+u_y\not\equiv\pi(d_j)\pmod U$. For $|R|\ge3$ the three pairwise sums of three vectors cannot all equal the same nonzero residue, since their total is zero. For $|R|=2$ there are at least two outside labels, as $r\ge4$, and their residues differ. Place blocks $x,j,y$ consecutively. The set $R$ is no longer an interval, so every block endpoint has a different projection. The two candidate edges with labels $x,y$ lie over different cosets of $U$: their coset difference is $u_x+u_y+\pi(d_j)$ modulo $U$. A graph cycle would use exactly the labels of $R$, and all its edge differences lie in $U$ after projection. It cannot meet both cosets.

The candidate edges therefore form a forest in both cases. Root the component of $s$ at $s$ if present, and root every other component anywhere. Direct the edges away from each root. Their heads specify distinct intermediate vertices and avoid $s$. Append $a$ to reach $s$ for the first time. This proves the theorem.

## Examples

For an example with repeated projections take $G=\mathbb F_2^4\times C_7$ and give the first coordinate as a bit mask. The nine steps $(8,0),(8,1),(9,0),(8,2),(8,3),(10,0),(8,4),(8,5),(12,0)$ have ten distinct actual prefix vertices. Their projected prefixes visit both $0$ and $9$ twice. The six copies of $8$ in the projection force some adjacent equal projected steps in every order, since only three other colors separate them. Run <code>python -B scripts/check_pair_sums.py</code> for this example.

Take $(2,3),(5,7),(10,14),(4,12)$ with binary coordinates and addition by exclusive-or. They have independent differences $1,2,4,8$. The block order $1,3,2,4$ joins two prescribed vertices in its candidate forest. The one-sided ordering rule of the general rank theorem supplies a valid block order. The checker verifies this example, then constructs strong paths for 23,098 nonempty sets in dimension four and 420 further samples. It checks the actual steps and prefix vertices of each output. Run <code>python -B scripts/check_binary_rank_pairs.py</code>. [One-sided ordering rule](pair-sums-and-rank.md)

**AI use.** I set the task. GPT-6.2 Astra and its prefix-constraints agent derived the affine boundary and checked the ordering procedure. The coordinating session extended the argument to repeated projected colors.
