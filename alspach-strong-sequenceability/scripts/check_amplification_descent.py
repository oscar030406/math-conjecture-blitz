"""Verify a repeated Cartesian lift, a midpoint obstruction, and deletion shadows."""

from fractions import Fraction
from collections import Counter
from itertools import permutations
from math import comb


def prefixes(steps, moduli):
    vertex = (0,) * len(moduli)
    path = [vertex]
    for step in steps:
        vertex = tuple((u + x) % m for u, x, m in zip(vertex, step, moduli))
        path.append(vertex)
    return path


def cartesian():
    base, heights = (1, 2, 2, 1), (1, 2, 3, 6, 9)
    differences = [y - x for x, y in zip(heights, heights[1:])]
    word = [(a, pow(9, j, 17) * b % 17)
            for j in range(8) for a, b in zip(base, differences)]
    assert set(word) == {(a, b) for a in base for b in range(1, 17)}
    path = prefixes(word, (3, 17))
    assert path[-1] == path[0] and len(set(path[:-1])) == len(word) == 32
    print("PASS 32-step Cartesian cycle with specified four-step projection")


def capacities():
    word = [1, 6, 2, 5]

    def phases(base, steps):
        return [(base + x[0]) % 7 for x in prefixes([(a,) for a in steps], (7,))[:-1]]

    def splice(base, steps, other_base, other_steps):
        first = phases(base, steps)
        second = phases(other_base, other_steps)
        join = min(set(first) & set(second))
        i, j = first.index(join), second.index(join)
        return join, steps[i:] + steps[:i] + other_steps[j:] + other_steps[:j]

    support = set(phases(0, word))
    assert support == {0, 1, 2} and 1 + 2 not in support
    base, steps = splice(0, word, 3, list(reversed(word)))
    for d in range(2, 11):
        visits = Counter(phases(base, steps))
        assert max(visits.values()) <= d and all(steps.count(a) == d for a in word)
        h = next(x for x in range(7) if visits[x] < d
                 and any((x + u) % 7 in visits for u in support))
        base, steps = splice(base, steps, h, word)
    print("PASS reflected splice and capacities two through ten in C7")


def midpoint():
    colors = (1, 3, 4, 5, 7)
    strong = 0
    for order in permutations(colors):
        path = prefixes([(x,) for x in order], (8,))
        if len(set(path)) == len(path):
            strong += 1
            assert (2,) in path[1:-1] and (6,) in path[1:-1]
    assert strong == 4
    order = (1, 3, 7, 4, 6, 5)
    assert set(order) == set(colors) | {6}
    assert len(set(prefixes([(x,) for x in order], (8,)))) == len(order) + 1
    print("PASS all four open base orders meet both midpoints; augmented order is strong")


def shadows():
    colors = [(1, 0, 0, 0), (0, 1, 0, 0), (1, -1, 0, 0),
              (0, 0, 1, 0), (-1, 0, -1, 0), (0, 0, 0, 1), (-1, 0, 0, -1)]
    n = len(colors)
    full = (1 << n) - 1
    zero_sets = []
    for mask in range(1, full):
        chosen = [x for i, x in enumerate(colors) if mask >> i & 1]
        if all(sum(coords) % 5 == 0 for coords in zip(*chosen)):
            zero_sets.append(mask)
    assert all(full ^ s in zero_sets for s in zero_sets)
    assert all(s == r or s & r != s for s in zero_sets for r in zero_sets)
    marked = {(s, s & ~r) for s in zero_sets for r in zero_sets
              if (s & ~r).bit_count() == 1}
    weight = sum(Fraction(1, comb(n, s.bit_count() - 1)) for s, _ in marked)
    assert len(zero_sets) == 4 and len(marked) == 2 and weight == Fraction(2, 21)
    path = prefixes([colors[i] for i in (0, 1, 3, 5, 2, 4, 6)], (5,) * 4)
    assert path[0] == path[-1] and len(set(path[:-1])) == n
    print("PASS seven-label example: four proper zero sets, two marked deletions, weight 2/21")


if __name__ == "__main__":
    cartesian()
    capacities()
    midpoint()
    shadows()
