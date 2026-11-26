"""Audit the interval search published at https://zenodo.org/records/18997905."""

import argparse
import runpy
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path


@lru_cache(maxsize=8192)
def unit(j, n):
    return tuple(int(i == j) for i in range(n))


def incidence(labels, n):
    selected = set(labels)
    return tuple(int(i in selected) for i in range(n))


def initial_constraints(n, mode):
    """Replicate both public generators, in their original order."""
    for length in range(2, n):
        for first in range(n - length + 1):
            end = first + length
            row = incidence(range(first, end), n)
            if mode == "nonzero" and row[-1] == 0:
                yield row
            if mode == "zero" and row[-2] == row[-1]:
                yield row


def intervals(order):
    n = len(order)
    for first in range(n - 1):
        for last in range(first + 1, min(n - 1, first + n // 2) + 1):
            yield first, last, incidence(order[first:last + 1], n)


def edges(order, rows):
    for first, last, row in intervals(order):
        if row in rows:
            continue
        left = first - 1 if first else last
        child = list(order)
        child[left], child[left + 1] = child[left + 1], child[left]
        yield (first, last), tuple(child), row


def subtract_multiple(row, other, multiple):
    return tuple(a - multiple * b for a, b in zip(row, other))


def rational_remainder(row, basis):
    """Fraction-free reduction with primitive representatives."""
    for pivot, other in basis:
        if row[pivot]:
            row = tuple(other[pivot] * a - row[pivot] * b for a, b in zip(row, other))
            divisor = gcd(*row)
            if divisor > 1:
                row = tuple(a // divisor for a in row)
    return row


def rational_extend(basis, row):
    residual = rational_remainder(row, basis)
    if any(residual):
        pivot = next(i for i, value in enumerate(residual) if value)
        return tuple(sorted((*basis, (pivot, residual))))
    return basis


def lattice_basis(rows, n):
    """Construct a triangular integer row basis using unimodular operations."""
    pending = list(rows)
    basis = []
    for col in range(n):
        pivot = next((j for j, row in enumerate(pending) if row[col]), None)
        if pivot is None:
            continue
        row = pending.pop(pivot)
        for j, other in enumerate(pending):
            while other[col]:
                row, other = other, subtract_multiple(row, other, row[col] // other[col])
            pending[j] = other
        if row[col] < 0:
            row = tuple(-value for value in row)
        basis.append((col, row))
    return basis


def normal_form(row, basis):
    for col, other in basis:
        row = subtract_multiple(row, other, row[col] // other[col])
    return row


def lattice_contains(row, basis):
    return not any(normal_form(row, basis))


def candidate_rows(n, mode):
    units = [unit(j, n) for j in range(n)]
    yield from units
    for first, second in combinations(units, 2):
        yield subtract_multiple(first, second, 1)
    yield from initial_constraints(n, mode)


def first_rational_terminal(basis, n, mode):
    """Find the first target killed in the rational quotient, in source order."""
    pivots = dict(basis)
    free = [j for j in range(n) if j not in pivots]
    scale = prod(abs(row[col]) for col, row in basis)
    zero = (0,) * len(free)
    signatures = [zero] * n
    for j in reversed(range(n)):
        if j in pivots:
            row = pivots[j]
            signatures[j] = tuple(-sum(row[i] * signatures[i][t] for i in range(j + 1, n))
                                  // row[j] for t in range(len(free)))
        else:
            signatures[j] = tuple(scale * (j == i) for i in free)

    if zero in signatures:
        return unit(signatures.index(zero), n)
    if len(set(signatures)) != n:
        first, second = next((i, j) for i, j in combinations(range(n), 2)
                             if signatures[i] == signatures[j])
        return subtract_multiple(unit(first, n), unit(second, n), 1)

    prefixes = [zero]
    for vector in signatures:
        prefixes.append(tuple(a + b for a, b in zip(prefixes[-1], vector)))
    limit = n - (1 if mode == "nonzero" else 2)
    if mode == "nonzero" and len(set(prefixes[:limit + 1])) == limit + 1:
        return None
    shortest = None
    seen = {}
    for end, vector in enumerate(prefixes[:limit + 1]):
        if vector in seen:
            first = seen[vector]
            key = end - first, first
            if shortest is None or key < shortest:
                shortest = key
        seen[vector] = end
    if mode == "zero":
        first = seen.get(prefixes[-1], 0)
        if first:
            key = n - first, first
            if shortest is None or key < shortest:
                shortest = key
    if shortest is not None:
        length, first = shortest
        return incidence(range(first, first + length), n)
    return None


def dot(row, assignment):
    return sum(a * x for a, x in zip(row, assignment))


def valid(prefixes):
    zero = (0,) * len(prefixes[0])
    return len(prefixes) == len(set(prefixes)) and zero not in prefixes[:-1]


def compression_constraints(n, split):
    for first in range(n):
        for end in range(first + 2, n + 1):
            if end - first < n and first != split + 1 and end != split + 1:
                yield incidence(range(first, end), n)
    merged = incidence((split, split + 1), n)
    for j in range(n):
        if j not in (split, split + 1):
            yield subtract_multiple(merged, unit(j, n), 1)


def finite_quotient(rows, basis, forbidden, n):
    # The product of the pivots annihilates the saturation quotient. Doubling
    # also separates every forbidden class with a nonzero free component.
    modulus = prod(row[col] for col, row in basis)
    while True:
        period_rows = tuple(tuple(modulus * value for value in unit(j, n)) for j in range(n))
        finite_basis = lattice_basis((*rows, *period_rows), n)
        if all(not lattice_contains(row, finite_basis) for row in forbidden):
            return modulus, finite_basis
        modulus *= 2


def witness(rows, candidates, n, mode):
    # Test the actual compression as well as the assumptions in the source.
    ones = (1,) * n
    if mode == "zero":
        rows = (*rows, ones)
        slots = (n - 2,)
    else:
        candidates = (*candidates, ones)
        slots = range(n - 1)
    basis = lattice_basis(rows, n)
    for split in slots:
        forbidden = (*candidates, *compression_constraints(n, split))
        if all(not lattice_contains(row, basis) for row in forbidden):
            modulus, quotient = finite_quotient(rows, basis, forbidden, n)
            return split, modulus, quotient
    return None


def rational_certificate(rows, target):
    n = len(target)
    augmented = [tuple(map(Fraction, r)) + unit(i, len(rows)) for i, r in enumerate(rows)]
    target = tuple(map(Fraction, target)) + (0,) * len(rows)
    for col in range(n):
        pivot = next((j for j, row in enumerate(augmented) if row[col]), None)
        if pivot is None:
            continue
        other = augmented.pop(pivot)
        target = subtract_multiple(target, other, target[col] / other[col])
        augmented = [subtract_multiple(row, other, row[col] / other[col]) for row in augmented]
    assert not any(target[:n])
    return tuple(-value for value in target[n:])


def report(n, mode, path, rows, target, assignment):
    split, modulus, finite_basis = assignment
    coefficients = rational_certificate(rows, target)
    denominator = lcm(*(c.denominator for c in coefficients))
    assert all(lattice_contains(row, finite_basis) for row in rows)
    assert not lattice_contains(target, finite_basis)
    print(f"Witness n={n} mode={mode} depth={len(rows)} group Z^{n}/(relations + {modulus}*Z^{n})")
    print("compressed slot (1-based)", split + 1)
    print("assignment", tuple(normal_form(unit(j, n), finite_basis) for j in range(n)))
    print("target", target, "multiplier", denominator, "row coefficients",
          tuple(int(denominator * c) for c in coefficients))
    order = tuple(range(n))
    old_rows = ()
    for interval in path:
        assert not any(not any(rational_remainder(c, rational_basis(old_rows)))
                       for c in candidate_rows(n, mode))
        edge = next(edge for edge in edges(order, old_rows) if edge[0] == interval)
        print("order", tuple(j + 1 for j in order), "chosen interval (1-based)",
              tuple(j + 1 for j in interval), "row", edge[2])
        _, order, row = edge
        old_rows += (row,)
    assert old_rows == rows
    print("leaf order", tuple(j + 1 for j in order))
    compressed_prefixes = [normal_form(incidence(range(end), n), finite_basis)
                           for end in range(1, n + 1) if end != split + 1]
    print("compressed prefixes", compressed_prefixes)
    assert valid(compressed_prefixes)
    return True


def rational_basis(rows):
    basis = ()
    for row in rows:
        basis = rational_extend(basis, row)
    return basis


def audit(n, mode, max_depth, max_nodes, cross_check, examples):
    candidates = tuple(candidate_rows(n, mode))
    queue = deque([(tuple(range(n)), (), (), ())])
    seen = set()
    counts = Counter({"no integral certificate": 0})
    while queue and counts["nodes"] < max_nodes:
        order, rows, path, basis = queue.popleft()
        counts["nodes"] += 1
        target = first_rational_terminal(basis, n, mode)
        if cross_check:
            direct = next((row for row in candidates if not any(rational_remainder(row, basis))), None)
            assert target == direct, (order, rows, target, direct)
        if target is not None:
            counts["rational terminals"] += 1
            exact = lattice_basis(rows, n)
            if not lattice_contains(target, exact):
                counts["first rational certificate not integral"] += 1
                alternative = next((row for row in candidates if lattice_contains(row, exact)), None)
                if alternative is None:
                    counts["no integral certificate"] += 1
                    assignment = witness(rows, candidates, n, mode)
                    if assignment:
                        print(f"n={n} mode={mode}: {dict(counts)}")
                        return report(n, mode, path, rows, target, assignment)
                elif examples and counts["first rational certificate not integral"] == 1:
                    print("Alternative integral certificate", n, mode,
                          tuple((first + 1, last + 1) for first, last in path), rows, target, alternative)
            continue
        if any(row in rows for _, _, row in intervals(order)):
            counts["live nodes with a repeated interval row"] += 1
        if len(path) == max_depth:
            counts["depth-limited"] += 1
            continue
        children = tuple(edges(order, rows))
        if not children:
            counts["live leaves without new rows"] += 1
        for interval, child, row in children:
            child_rows = (*rows, row)
            key = child, frozenset(child_rows)
            if key in seen:
                continue
            seen.add(key)
            queue.append((child, child_rows, (*path, interval), rational_extend(basis, row)))
    print(f"n={n} mode={mode}: {dict(counts)}, queue={len(queue)}")
    return False


def zero_blocks(order, modulus):
    n = len(order)
    return tuple((i + 1, j) for i in range(n) for j in range(i + 2, n + 1)
                 if j - i < n and sum(order[i:j]) % modulus == 0)


def source_edges(node):
    return tuple((child.interval, tuple(j - 1 for j in child.ordering), tuple(child.constraints[-1]))
                 for child in node.generate_children())


def replay(n, mode, path, source=None):
    """Replay one public path. Intervals have one-based inclusive endpoints."""
    order = tuple(range(n))
    rows = ()
    if source:
        node = source["SearchNode"](list(range(1, n + 1)), [])
        generator = (source["generate_initial_cons"] if mode == "zero" else
                     source["generate_initial_cons_non_zero"])
        initial = generator(n)
    for first, last in path:
        assert first_rational_terminal(rational_basis(rows), n, mode) is None
        interval = (first - 1, last - 1)
        _, order, row = next(edge for edge in edges(order, rows) if edge[0] == interval)
        rows += (row,)
        if source:
            assert not node.is_solution(initial)
            node = next(child for child in node.generate_children() if child.interval == interval)
            assert tuple(j - 1 for j in node.ordering) == order
            assert tuple(map(tuple, node.constraints)) == rows
    terminal = first_rational_terminal(rational_basis(rows), n, mode)
    if source:
        assert node.is_solution(initial) == (terminal is not None)
        if terminal is None:
            assert source_edges(node) == tuple(edges(order, rows))
    return order, rows, terminal


def literal_examples(source):
    groups = (
        ("nonzero", (1, 2, 4, 8, 87), 0, ((2, 5),), ()),
        ("zero", (1, 2, 4, 8, 16, 71, 100), 5, ((2, 6),), ()),
        ("zero", (1, 2, 4, 8, 16, 32, 5, 36, 98), 7, ((3, 8),), ()),
        ("nonzero", (1, 2, 4, 97, 9), 3, ((3, 4),), ()),
    )
    for mode, values, split, collisions, swapped_collisions in groups:
        n = len(values)
        modulus = 101
        assert len(set(values)) == n and all(0 < value < modulus for value in values)
        compressed = values[:split] + (sum(values[split:split + 2]) % modulus,) + values[split + 2:]
        assert len(set(compressed)) == n - 1 and 0 not in compressed
        assert not zero_blocks(compressed, modulus)
        assert zero_blocks(values, modulus) == collisions
        assert zero_blocks(values[:split] + values[split:split + 2][::-1] + values[split + 2:], modulus) == swapped_collisions
        assert (sum(values) % modulus == 0) == (mode == "zero")
        if n == 9:
            assert not any((-value) % modulus in values for value in values)
        forbidden = tuple(initial_constraints(n, mode))
        zero_forbidden = tuple(row for row in forbidden if dot(row, values) % modulus == 0)
        admissible = tuple((first + 1, last + 1) for first, last, row in intervals(tuple(range(n)))
                           if dot(row, values) % modulus == 0)
        if n == 5 and split == 3:
            assert admissible == collisions and len(zero_forbidden) == 1
        else:
            assert not admissible and not zero_forbidden
        if source:
            constructor = source["SearchNode"]
            generator = (source["generate_initial_cons"] if mode == "zero" else
                         source["generate_initial_cons_non_zero"])
            assert tuple(map(tuple, generator(n))) == forbidden
            root = constructor(list(range(1, n + 1)), [])
            assert source_edges(root) == tuple(edges(tuple(range(n)), ()))
        print(mode, values, "compressed", compressed, "zero blocks", collisions,
              "admitted zero blocks", admissible, "zero source initial constraints", zero_forbidden)

    # The genuine deletion induction also permits reversing the ordered remainder.
    # Both orientations can still yield only long zero suffixes.
    prefix = (3, 4, 8, 16, 1, 2)
    for ordered, bad in ((prefix, (2, 7)), (prefix[::-1], (3, 7))):
        expanded = ordered + (70,)
        assert sum(ordered) % 101 and not zero_blocks(ordered, 101)
        assert zero_blocks(expanded, 101) == (bad,)
        assert all(dot(row, expanded) % 101 for row in initial_constraints(7, "nonzero"))
        root_edges = tuple(edges(tuple(range(7)), ()))
        if source:
            assert source_edges(source["SearchNode"](list(range(1, 8)), [])) == root_edges
        assert all(dot(row, expanded) % 101 for _, _, row in root_edges)
    assert not zero_blocks((4, 3, 8, 16, 1, 2, 70), 101)
    print("Both orientations after deletion", prefix, "append", 70, "missing", ((2, 7), (3, 7)))

    modulus = 1009
    stem = (1, 2, 4, 8, 16, 32, 64, 128, 764)
    values = stem + (1002, 1006)
    compressed = stem + (sum(values[-2:]) % modulus,)
    assert len(set(values)) == 11 and len(set(compressed)) == 10
    assert all(value and (-value) % modulus not in values for value in values)
    assert sum(values) % modulus == 0 and not zero_blocks(compressed, modulus)
    root_edges = tuple(edges(tuple(range(11)), ()))
    if source:
        root = source["SearchNode"](list(range(1, 12)), [])
        assert root_edges == source_edges(root)
    for expanded, collision in ((values, (3, 10)), (stem + (1006, 1002), (4, 10))):
        assert zero_blocks(expanded, modulus) == (collision,)
        assert zero_blocks(expanded[::-1], modulus) == ((12 - collision[1], 12 - collision[0]),)
        assert all(dot(row, expanded) % modulus != 0 for _, _, row in root_edges)
        assert all(dot(row, expanded) % modulus != 0 for row in candidate_rows(11, "zero"))
    reordered = (16, 2, 4, 8, 1) + values[5:]
    assert sorted(values) == sorted(reordered) and not zero_blocks(reordered, modulus)
    print("Both split orders miss the interval cutoff", values, "modulus", modulus,
          "compressed", compressed, "zero blocks", ((3, 10), (4, 10)))

    repeated_examples = (
        ((1, 2, 100, 4, 8, 90, 98), ((3, 6), (1, 2)), (3, 7)),
        ((1, 2, 32, 98, 4, 8, 16, 76, 66), ((4, 8), (1, 3)), (4, 9)),
    )
    for values, path, extra_block in repeated_examples:
        n = len(values)
        order, rows, terminal = replay(n, "zero", path, source)
        first_order, _, _ = replay(n, "zero", path[:1], source)
        assert order == tuple(range(n)) and terminal is None
        assert sum(values) % 101 == 0
        assert all(dot(row, values) % 101 == 0 for row in rows)
        assert all(dot(row, values) % 101 != 0 for row in candidate_rows(n, "zero"))
        assert zero_blocks(values, 101) == path[:1]
        assert zero_blocks(tuple(values[j] for j in first_order), 101) == (path[1], extra_block)
        assert all(dot(row, values) % 101 != 0 for _, _, row in edges(order, rows))
        assert n != 9 or not any((-value) % 101 in values for value in values)
        compressed = values[:-2] + (sum(values[-2:]) % 101,)
        assert len(set(compressed)) == n - 1 and 0 not in compressed and not zero_blocks(compressed, 101)
        assert not zero_blocks(values[:-2] + values[-2:][::-1], 101)
        print("Repeated-row witness", values, "path", path, "compressed", compressed,
              "no generated edges satisfy the assignment")

    path = ((1, 3), (2, 3), (2, 4))
    _, rows, terminal = replay(4, "zero", path, source)
    assert terminal == unit(1, 4)
    assert rational_certificate(rows, terminal) == (Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2))
    basis = lattice_basis(rows, 4)
    assert not lattice_contains(terminal, basis)
    assert lattice_contains(subtract_multiple(unit(1, 4), unit(3, 4), 1), basis)
    torsion = (0, 1, 1, 1)
    assert all(dot(row, torsion) % 2 == 0 for row in rows)
    assert dot(terminal, torsion) % 2 == 1
    print("First rational target is not integral", path, "2*e2 = R1 + R2 - R3",
          "e2 - e4 = R1 - R3")

    path = ((8, 10), (6, 7), (6, 8), (5, 10))
    _, rows, terminal = replay(10, "nonzero", path, source)
    assert terminal == unit(5, 10)
    assert rational_certificate(rows, terminal) == tuple(Fraction(x, 2) for x in (-1, 1, -1, 1))
    basis = lattice_basis(rows, 10)
    assert not lattice_contains(terminal, basis)
    assert lattice_contains(subtract_multiple(unit(5, 10), unit(7, 10), 1), basis)
    print("First rational target is not integral", path, "2*e6 = R2 + R4 - R1 - R3",
          "e6 - e8 = R4 - R1 - R3")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-size", type=int, default=4)
    parser.add_argument("--through-size", type=int, default=8)
    parser.add_argument("--depth", type=int, default=4)
    parser.add_argument("--nodes", type=int, default=20000)
    parser.add_argument("--mode", choices=("nonzero", "zero", "both"), default="both")
    parser.add_argument("--cross-check", action="store_true", help="verify quotient tests by separate elimination")
    parser.add_argument("--examples", action="store_true", help="print and verify examples from the audit")
    parser.add_argument("--source", type=Path, help="replay examples on the official source (requires NumPy)")
    args = parser.parse_args()
    if args.examples:
        literal_examples(runpy.run_path(str(args.source)) if args.source else None)
    modes = ("nonzero", "zero") if args.mode == "both" else (args.mode,)
    for n in range(args.from_size, args.through_size + 1):
        for mode in modes:
            if audit(n, mode, args.depth, args.nodes, args.cross_check, args.examples):
                return


if __name__ == "__main__":
    main()
