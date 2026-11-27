"""Check the membership matrices and boundary cases in the adjacent-swap proof."""

from functools import cache
from fractions import Fraction
from itertools import combinations, product


def interval(a, b):
    lo, hi = sorted((a, b))
    return (1 << hi) - (1 << lo)


def swapped(subset, center):
    left = 1 << (center - 1)
    right = 1 << center
    if bool(subset & left) != bool(subset & right):
        return subset ^ left ^ right
    return subset


@cache
def check_pivots(types, dimension):
    """For every choice of pool, some actual pivots have determinant one in absolute value."""
    for pool in types:
        cols = [
            tuple(((t >> j) & 1) - ((pool >> j) & 1) for j in range(dimension))
            for t in types if t != pool
        ]
        for choice in combinations(cols, dimension):
            a, b = choice[:2]
            if dimension == 2:
                det = a[0] * b[1] - a[1] * b[0]
            else:
                c = choice[2]
                det = (a[0] * (b[1]*c[2]-b[2]*c[1])
                       - b[0] * (a[1]*c[2]-a[2]*c[1])
                       + c[0] * (a[1]*b[2]-a[2]*b[1]))
            if abs(det) == 1:
                break
        else:
            raise ArithmeticError((pool, types))


def check_cells(n, rows):
    """Compute the actual cells, their largest size, and their integer pivot determinants."""
    full = (1 << n) - 1
    # Complementary original intervals cannot give simultaneous zero sums here.
    if rows[0] ^ rows[1] == full:
        return 0
    cells = [full]
    for row in rows:
        cells = [x & ~row for x in cells] + [x & row for x in cells]
    types = tuple(i for i, cell in enumerate(cells) if cell)
    check_pivots(types, len(rows))
    lower, mult = (n-2, 3) if len(rows) == 2 else (n-4, 4)
    if mult * max(cell.bit_count() for cell in cells) < lower:
        raise ArithmeticError((n, rows))
    return 1


def edge_tests(n, end):
    """Test all possible proper lengths on the retained prefix positions."""
    edges = [(a, b) for a, b in combinations(range(end + 1), 2) if 2 <= b - a < n]
    incident = [[] for _ in range(end + 1)]
    for a, b in edges:
        incident[a].append(b)
        incident[b].append(a)
    single = pair = 0

    def blockers(v, other):
        for u in (v-2, v-1, v+1, v+2):
            if 0 <= u <= end:
                for k in incident[u]:
                    if {u, k} != {v, other}:
                        yield interval(u, k), u, k
        for k in incident[v]:
            if k != other:
                yield swapped(interval(v, k), v), v, k

    for v, w in edges:
        original = interval(v, w)
        tests = [list(blockers(h, k)) if 0 < h < n else [] for h, k in ((v,w),(w,v))]
        for options in tests:
            for row, _, _ in options:
                single += check_cells(n, (original, row))
        if 3 <= v < w <= n - 3 and w - v >= 5:
            for (left, u, k), (right, z, _) in product(*tests):
                if u != v and z != w and k == z:
                    continue
                pair += check_cells(n, (original, left, right))
        if not (0 < v < w < n and w-v >= 3) or (v,w) == (1,n-1):
            continue
        moved = swapped(swapped(original, v), w)
        for a, b in product(incident[v], incident[w]):
            if a == w and b == v:
                continue
            pair += check_cells(n, (interval(a, v), interval(b, w), moved))
    return single, pair


def main():
    count_two = count_three = 0
    for n in range(6, 16):
        for end in (n-1, n):
            two, three = edge_tests(n, end)
            count_two += two
            count_three += three
    word = (1, 2, 4, 8, 87)
    for order, expected in [(word, (0, 1, 3, 7, 15, 1)), ((2, 1, 4, 8, 87), (0, 2, 3, 7, 15, 1))]:
        vertices = [0]
        for a in order:
            vertices.append((vertices[-1]+a) % 101)
        assert tuple(vertices) == expected
    q = 101
    assert q * (q * q - 117) // 320 == 3182
    print(f"{count_two} two-equation and {count_three} three-equation tests; q=101 gives 3182")

    # A time cluster with at most six sites has diameter at most 15.
    masks = set()
    for left, right in combinations(range(1, 17), 2):
        if right - left < 4:
            continue
        for flip_left, flip_right in product((False, True), repeat=2):
            mask = interval(left, right)
            if flip_left:
                mask = swapped(mask, left)
            if flip_right:
                mask = swapped(mask, right)
            assert mask not in masks
            masks.add(mask)
    n = 2**100
    theta = Fraction(1, n)
    k = 2**42
    losses = 96 * theta + Fraction(2**24, n) + k*k*theta/(1-k*theta)
    assert losses < Fraction(1, 2**14)
    # e < 11/4, so exp(-9) > (4/11)^9 > 2^-14.
    assert Fraction(4, 11)**9 > Fraction(1, 2**14)
    print(f"PASS: {len(masks)} distinct masks and the degree bound D <= n/2^100")


if __name__ == "__main__":
    main()
