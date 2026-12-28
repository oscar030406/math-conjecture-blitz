"""Check the witnesses for the four gaps in the public search code of Costa et al.

The functions below follow the algorithm of the file treeSearch.py in Zenodo record 18997905.
With --source FILE, the script also compares them with that file (needs NumPy).
"""
import argparse
from fractions import Fraction
import runpy


def row_of(labels, k):
    return tuple(int(i in labels) for i in range(1, k + 1))


def initial_constraints(k, zero_sum):
    for first in range(1, k):
        for last in range(first + 1, k + 1):
            row = row_of(range(first, last + 1), k)
            if last - first + 1 < k and (row[-2] == row[-1] if zero_sum else last < k):
                yield row


def intervals(order):
    """The intervals that the code uses, with positions counted from 1."""
    k = len(order)
    for i in range(1, k):
        for j in range(i + 1, min(k, i + k // 2) + 1):
            yield (i, j), row_of(order[i - 1:j], k)


def children(order, rows):
    for (i, j), row in intervals(order):
        if row not in rows:
            left = i - 2 if i >= 2 else j - 1
            child = list(order)
            child[left], child[left + 1] = child[left + 1], child[left]
            yield (i, j), tuple(child), row


def in_span(target, rows):
    """Is the target a rational combination of the rows?"""
    rows = [list(map(Fraction, row)) for row in rows]
    target = list(map(Fraction, target))
    for col in range(len(target)):
        pivot = next((row for row in rows if row[col]), None)
        if pivot is None:
            continue
        rows.remove(pivot)
        for row in (*rows, target):
            factor = row[col] / pivot[col]
            for t in range(len(target)):
                row[t] -= factor * pivot[t]
    return not any(target)


def closing_target(rows, k, zero_sum):
    units = [row_of([i], k) for i in range(1, k + 1)]
    differences = [tuple(a - b for a, b in zip(units[i], units[j]))
                   for i in range(k) for j in range(i + 1, k)]
    targets = (*units, *differences, *initial_constraints(k, zero_sum))
    return next((t for t in targets if in_span(t, rows)), None)


def walk(k, path, source=None):
    """Follow the children for the intervals in the path."""
    order, rows = tuple(range(1, k + 1)), ()
    node = source["SearchNode"](list(order), []) if source else None
    for interval in path:
        if source:
            published = [(c.interval, tuple(c.ordering), tuple(c.constraints[-1]))
                         for c in node.generate_children()]
            assert published == [((i - 1, j - 1), o, r) for (i, j), o, r in children(order, rows)]
            node = next(c for c in node.generate_children()
                        if c.interval == (interval[0] - 1, interval[1] - 1))
        _, order, row = next(c for c in children(order, rows) if c[0] == interval)
        rows += (row,)
    return order, rows


def zero_intervals(values, modulus):
    k = len(values)
    return [(i, j) for i in range(1, k + 1) for j in range(i, k + 1)
            if (i, j) != (1, k) and sum(values[i - 1:j]) % modulus == 0]


def check_gap(values, modulus, zero_sum, path, blocks, sequencing, source):
    """The values satisfy every assumption of the state at the end of the path,
    its ordering has exactly the zero intervals listed, and every new row fails."""
    k = len(values)
    dot = lambda row: sum(a * x for a, x in zip(row, values)) % modulus
    assert len(set(values)) == k and 0 not in values
    assert (sum(values) % modulus == 0) == zero_sum
    assert all(dot(row) for row in initial_constraints(k, zero_sum))
    order, rows = walk(k, path, source)
    assert not any(dot(row) for row in rows)
    assert closing_target(rows, k, zero_sum) is None
    assert zero_intervals([values[i - 1] for i in order], modulus) == blocks
    assert all(dot(row) for _, _, row in children(order, rows))
    assert sorted(sequencing) == sorted(values) and not zero_intervals(sequencing, modulus)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="the file treeSearch.py of Zenodo record 18997905")
    args = parser.parse_args()
    source = runpy.run_path(args.source) if args.source else None

    check_gap((1, 2, 4, 8, 87), 101, False, [], [(2, 5)], (2, 1, 4, 8, 87), source)
    print("ok   gap 1: an interval with more terms than the code allows")

    stem = (1, 2, 4, 8, 16, 32, 64, 128, 764)
    good = (16, 2, 4, 8, 1, 32, 64, 128, 764, 1002, 1006)
    check_gap(stem + (1002, 1006), 1009, True, [], [(3, 10)], good, source)
    check_gap(stem + (1006, 1002), 1009, True, [], [(4, 10)], good, source)
    print("ok   gap 2: the short complement wraps around the ends")

    values = (1, 2, 100, 4, 8, 90, 98)
    order, _ = walk(7, [(3, 6)])
    assert zero_intervals([values[i - 1] for i in order], 101) == [(1, 2), (3, 7)]
    check_gap(values, 101, True, [(3, 6), (1, 2)], [(3, 6)], (1, 2, 100, 4, 8, 98, 90), source)
    print("ok   gap 3: the row of the only zero interval is already present")

    _, rows = walk(10, [(8, 10), (6, 7), (6, 8), (5, 10)], source)
    r1, r2, r3, r4 = rows
    e = lambda i: row_of([i], 10)
    assert closing_target(rows, 10, False) == e(6)
    assert tuple(b + d - a - c for a, b, c, d in zip(*rows)) == tuple(2 * x for x in e(6))
    torsion = row_of([6, 7, 8, 10], 10)
    assert all(sum(a * x for a, x in zip(row, torsion)) % 2 == 0 for row in rows) and torsion[5] == 1
    assert tuple(d - a - c for a, c, d in zip(r1, r3, r4)) == tuple(a - b for a, b in zip(e(6), e(8)))
    print("ok   gap 4: the closing relation holds over the rationals but not modulo 2")
    print("PASS")


if __name__ == "__main__":
    main()
