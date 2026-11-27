"""Zhan–Bie's first conjecture: an invertible map between sortable permutations
of 1,...,n and unary/binary Schröder trees with n-1 nonterminal nodes.

A Schröder tree is () for a tip, (t,) for a unary node or (s,t) for a
binary node. encode rejects unsortable inputs. decode accepts every tree.
The command-line check compares both maps with the two literal stacks.
With --symmetry it checks the colour-swap involution of Proposition 7.1.
"""
import argparse
from dataclasses import dataclass
from functools import cache
from itertools import permutations

from check_stacks import first_stack_literal, west_sort
from stack_slots import pack_slots, unpack_slots


@dataclass
class Plane:
    slots: tuple
    children: tuple


@dataclass
class Leaf:
    buds: tuple


@dataclass
class Fork:
    left: object
    right: object


def inorder(t):
    if t is not None:
        value, left, right = t
        yield from inorder(left)
        yield value
        yield from inorder(right)


def cartesian(word, pivot, n):
    if not word:
        return None
    i = min(range(len(word)), key=lambda j: (word[j] - pivot - 1) % n)
    return word[i], cartesian(word[:i], pivot, n), cartesian(word[i+1:], pivot, n)


def groups_from_tree(tree, pivot, n):
    """The end of a group is the next high letter in full postorder."""
    groups, pending = [], []

    def visit(t):
        if t is None or t[0] < pivot:
            pending.append(t)
            return
        value, left, right = t
        visit(left)
        visit(right)
        if value != n - len(groups):
            raise ValueError("high postorder contains an ascent")
        groups.append(tuple(pending))
        pending.clear()

    visit(tree)
    if not groups:
        groups.append(tuple(pending))
    start = 1
    for slots in groups:
        labels = sorted(v for t in slots for v in inorder(t))
        if labels != list(range(start, start + len(labels))):
            raise ValueError("a later low group contains a smaller label")
        start += len(labels)
    return groups


def plane_from_groups(groups, has_high):
    if not has_high:
        return Plane(groups[0], ())
    # A final empty nonroot leaf has no ornament. Its parent counts it.
    rows = iter([*groups, ()])

    def read(root):
        slots = next(rows)
        degree = len(slots) - int(root)
        return Plane(slots, tuple(read(False) for _ in range(degree)))

    return read(True)


def graft(slots, children):
    shape, counts = pack_slots(slots)
    leaves, buds = iter(counts), iter(children)

    def fill(t):
        if t is None:
            return Leaf(tuple(next(buds) for _ in range(next(leaves))))
        left, right = t
        return Fork(fill(left), fill(right))

    return fill(shape)


def code_from_plane(tree):
    # A high node of positive degree reserves its first child for the spine.
    def bud(node):
        if not node.children:
            return ()
        first, *rest = node.children
        side = graft(node.slots, map(bud, rest))
        return (side,) + bud(first)

    return graft(tree.slots, map(bud, tree.children))


def join(high, rest):
    g = Leaf(rest)
    for side in reversed(high):
        g = Fork(side, g)
    return g


def split(g):
    sides = []
    while isinstance(g, Fork):
        sides.append(g.left)
        g = g.right
    return tuple(sides), g.buds


def tree_from_code(g):
    if isinstance(g, Fork):
        return tree_from_code(g.left), tree_from_code(g.right)
    if not g.buds:
        return ()
    first, *rest = g.buds
    return (tree_from_code(join(first, tuple(rest))),)


def code_from_tree(t):
    if not isinstance(t, tuple):
        raise ValueError("expected a tuple tree")
    if len(t) == 2:
        return Fork(code_from_tree(t[0]), code_from_tree(t[1]))
    if len(t) == 1:
        first, rest = split(code_from_tree(t[0]))
        return Leaf((first,) + rest)
    if not t:
        return Leaf(())
    raise ValueError("a tree must have zero, one or two children")


def plane_from_code(g):
    counts, children = [], []

    def bud(sides):
        if not sides:
            return Plane((), ())
        side = plane_from_code(sides[0])
        return Plane(side.slots, (bud(sides[1:]),) + side.children)

    def read(t):
        if isinstance(t, Fork):
            return read(t.left), read(t.right)
        counts.append(len(t.buds))
        children.extend(map(bud, t.buds))
        return None

    shape = read(g)
    return Plane(tuple(unpack_slots(shape, counts)), tuple(children))


def relabel(t, start):
    if t is None:
        return None
    value, left, right = t
    return value + start, relabel(left, start), relabel(right, start)


def permutation_from_plane(root):
    def preorder(p):
        yield p.slots
        for child in p.children:
            yield from preorder(child)

    groups = list(preorder(root))
    high = len(groups) - 1
    if high:
        groups.pop()
    total_low, shifted = 0, []
    for slots in groups:
        shifted.append([relabel(t, total_low) for t in slots])
        total_low += sum(1 for t in slots for _ in inorder(t))
    pivot = total_low + 1
    if not high:
        return (pivot, *inorder(shifted[0][0]))
    stack = []
    for i, slots in enumerate(shifted):
        stack.extend(slots)
        right, left = stack.pop(), stack.pop()
        stack.append((pivot + high - i, left, right))
    tree, = stack
    return (pivot, *inorder(tree))


def root_code(permutation):
    """A structural recognition algorithm and the encoding of Proposition 5.2."""
    n = len(permutation)
    if n == 0 or sorted(permutation) != list(range(1, n+1)):
        raise ValueError("expected a nonempty permutation of 1,...,n")
    pivot = permutation[0]
    tree = cartesian(permutation[1:], pivot, n)
    groups = groups_from_tree(tree, pivot, n)
    return code_from_plane(plane_from_groups(groups, pivot < n))


def encode(permutation):
    return tree_from_code(root_code(permutation))


def decode(tree):
    """Reconstruct a sortable permutation directly from its Schröder tree."""
    return permutation_from_plane(plane_from_code(code_from_tree(tree)))


@cache
def trees(n):
    if not n:
        return ((),)
    unary = ((t,) for t in trees(n-1))
    binary = ((s, t) for k in range(n)
              for s in trees(k) for t in trees(n-1-k))
    return (*unary, *binary)


# A coloured tree is () for a node without children or (colour, child, ...).
def coloured(g):
    """The map Psi of Proposition 7.1."""
    sides, buds = split(g)
    if not buds:
        return ("w", *map(coloured, sides)) if sides else ()
    first, *rest = buds
    return ("b", coloured(join(sides, tuple(rest))), *map(coloured, first))


def uncoloured(t):
    if not t:
        return Leaf(())
    colour, first, *rest = t
    if colour == "w":
        return join(tuple(map(uncoloured, t[1:])), ())
    sides, buds = split(uncoloured(first))
    return join(sides, (tuple(map(uncoloured, rest)),) + buds)


def swap(t):
    return t and ({"w": "b", "b": "w"}[t[0]], *map(swap, t[1:]))


def edges(t):
    """The numbers of edges below white nodes and below black nodes."""
    if not t:
        return 0, 0
    counts = [len(t) - 1, 0] if t[0] == "w" else [0, len(t) - 1]
    for child in t[1:]:
        counts = [c + d for c, d in zip(counts, edges(child))]
    return tuple(counts)


@cache
def forests(e):
    """Sequences of coloured trees with e edges in all, counting each root's edge."""
    return ((),) if not e else tuple(
        (t,) + f for i in range(1, e+1) for t in coloured_trees(i-1)
        for f in forests(e-i))


@cache
def coloured_trees(e):
    return ((),) if not e else tuple((c,) + f for c in "wb" for f in forests(e))


def check_symmetry(max_n):
    for n in range(1, max_n+1):
        ordered = list(range(1, n+1))
        sortable = {p for p in permutations(ordered)
                    if west_sort(first_stack_literal(p)) == ordered}
        images, counts = set(), [0] * n
        for p in sortable:
            g = root_code(p)
            t = coloured(g)
            assert uncoloured(t) == g and edges(t) == (p[0]-1, n-p[0]), p
            q = permutation_from_plane(plane_from_code(uncoloured(swap(t))))
            assert q in sortable and q[0] == n+1-p[0] and t not in images, (p, q)
            images.add(t)
            counts[p[0]-1] += 1
        assert images == set(coloured_trees(n-1)), n
        print(f"n={n:2d}  {len(images):,} sortable permutations and coloured "
              f"trees, by first letter {counts}", flush=True)


def check(max_n):
    for n in range(1, max_n+1):
        ordered = list(range(1, n+1))
        images = set()
        for p in permutations(ordered):
            sortable = west_sort(first_stack_literal(p)) == ordered
            try:
                t = encode(p)
            except ValueError:
                assert not sortable, ("rejected", p)
                continue
            assert sortable and decode(t) == p and t not in images, (p, t)
            images.add(t)
        model = trees(n-1)
        assert len(images) == len(model) and images == set(model), n
        for t in model:
            p = decode(t)
            assert len(p) == n and encode(p) == t, (t, p)
        print(f"n={n:2d}  two-sided bijection on {len(model):,} objects", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--symmetry", action="store_true")
    args = parser.parse_args()
    if args.max_n < 1:
        parser.error("use max-n >= 1")
    (check_symmetry if args.symmetry else check)(args.max_n)
