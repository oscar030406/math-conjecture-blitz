"""Exact five-dimensional calculation for a spectrum containing a four-flat."""

from itertools import combinations, permutations

from verify import dot, mask


def elements(bitmap):
    while bitmap:
        low_bit = bitmap & -bitmap
        yield low_bit.bit_length() - 1
        bitmap ^= low_bit


ALL = mask(range(1, 32))
BASIS = mask((1, 2, 4, 8, 16))
LINES = [(a, b, a ^ b) for a, b in combinations(range(1, 32), 2) if b < a ^ b]
LINE_MASKS = [mask(line) for line in LINES]


def has_triangle(points):
    return any(line & points == line for line in LINE_MASKS)


def candidate_cells():
    cells = []
    for a, b, _ in LINES:
        colors = [dot(t, a) + 2 * dot(t, b) for t in range(32)]
        classes = [mask(t for t in range(1, 32) if colors[t] == c) for c in (1, 2, 3)]
        good = classes[0] | classes[1] | classes[2]
        if BASIS & good == BASIS:
            cells.append((good, classes))
    return cells


def coordinate_orbits(point_sets):
    permuted = [
        [sum(((t >> j) & 1) << p[j] for j in range(5)) for t in range(32)]
        for p in permutations(range(5))
    ]
    remaining = set(point_sets)
    while remaining:
        rep = min(remaining)
        for p in permuted:
            remaining.discard(mask(p[t] for t in elements(rep)))
        yield rep


def possible_supports(cells):
    # Two units exclude their sum, leaving only the sixteen words of weight >= 3.
    optional = [x for x in range(32) if x.bit_count() >= 3]
    labeled = []
    for k in range(len(optional) + 1):
        for extra in combinations(optional, k):
            candidate = BASIS | mask(extra)
            if not has_triangle(candidate):
                good = common_good(cell for cell in cells if cell[0] & candidate == candidate)
                if not has_triangle(good):
                    labeled.append(candidate)
    supports = list(coordinate_orbits(labeled))
    assert (len(optional), len(labeled), len(supports)) == (16, 2259, 79)
    return supports


def compatible(left, right):
    # Positive weights preclude strict inclusion between two equal-mass classes.
    return all(a == b or a & b not in (a, b) for a in left for b in right)


def maximal_cliques(chosen, pending, excluded, neighbors):
    if not (pending | excluded):
        yield chosen
        return
    pivot = max(elements(pending | excluded), key=lambda j: (pending & neighbors[j]).bit_count())
    for j in elements(pending & ~neighbors[pivot]):
        yield from maximal_cliques(chosen | (1 << j), pending & neighbors[j],
                                   excluded & neighbors[j], neighbors)
        pending ^= 1 << j
        excluded |= 1 << j


def common_good(cells):
    points = ALL
    for good, _ in cells:
        points &= good
    return points


def search(support, candidates):
    cells = []
    for good, classes in candidates:
        if support & good == support:
            restricted = [s & support for s in classes]
            if all(restricted):
                cells.append((good, restricted))
    neighbors = [
        mask(j for j, (_, other) in enumerate(cells) if i != j and compatible(colors, other))
        for i, (_, colors) in enumerate(cells)
    ]
    for clique in maximal_cliques(0, (1 << len(cells)) - 1, 0, neighbors):
        selected = [cells[i] for i in elements(clique)]
        if not has_triangle(common_good(selected)):
            yield selected


def check_seven(support, cells, left, right):
    # Every one of these nine cells is necessary. Three equal-mass pairs
    # within each of the disjoint triples force all six weights to be eight.
    assert len(cells) == 9
    for i in range(9):
        assert has_triangle(common_good(cells[:i] + cells[i + 1:]))
    classes = {part for _, partition in cells for part in partition}
    for triple in (left, right):
        assert all(mask(pair) in classes for pair in combinations(triple, 2))
    assert len(set(left) | set(right)) == 6
    assert len(set(support) - set(left) - set(right)) == 1


def check():
    cells = candidate_cells()
    assert len(LINES) == 155 and len(cells) == 40
    supports = possible_supports(cells)
    exceptions = [(tuple(elements(s)), chosen) for s in supports for chosen in search(s, cells)]
    seven = {
        (1, 2, 4, 8, 13, 16, 19): ((4, 8, 13), (2, 16, 19)),
        (1, 2, 4, 7, 8, 16, 31): ((1, 2, 4), (8, 16, 31)),
    }
    six = (1, 2, 4, 8, 16, 31)
    assert sorted(s for s, _ in exceptions) == sorted([*seven, six])
    for support, chosen in exceptions:
        if support in seven:
            check_seven(support, chosen, *seven[support])
        else:
            assert len(chosen) == 15
            assert all(cls.bit_count() == 2 for _, part in chosen for cls in part)
    print("Four-flat: 40 planes, 2259 supports S, 79 up to permutations of the five coordinates.")
    print("Table 6: maximal cliques of 9, 9 and 15 planes. The masses exclude both seven-element cases.")


if __name__ == "__main__":
    check()
