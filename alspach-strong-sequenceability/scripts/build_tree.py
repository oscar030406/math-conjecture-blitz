"""Build a contradiction tree for arbitrary abelian groups, using row differences."""

import argparse
import json
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path


def orderings(n):
    choices = []
    for order in permutations(range(n)):
        if n > 1 and order[0] > order[-1]:
            continue
        blocks = 0
        for start in range(n):
            mask = 0
            for end in range(start, n):
                mask |= 1 << order[end]
                if 1 < end - start + 1 < n:
                    blocks |= 1 << mask
        choices.append((blocks, order))
    return choices


def incompatible(i, j):
    left = (i & ~j).bit_count()
    right = (j & ~i).bit_count()
    return max(left, right) == 1


def exact_leaf(n, state):
    """Prefer short signed sums, then use unimodular elimination with coefficients."""
    masks = [m for m in range(1, 1 << n) if (state >> m) & 1]
    width = len(masks)
    for length in range(2, min(5, width) + 1):
        for chosen in combinations(masks, length):
            for signs in product((-1, 1), repeat=length - 1):
                terms = list(zip(chosen, (1, *signs)))
                total = [sum(s for mask, s in terms if mask & (1 << i)) for i in range(n)]
                if sorted(x for x in total if x) in ([-1], [1], [-1, 1]):
                    return {"sum": terms}
    rows = [[(mask >> i) & 1 for i in range(n)] +
            [int(j == k) for k in range(width)] for j, mask in enumerate(masks)]
    pivots = []
    for col in range(n):
        pos = len(pivots)
        pivot = next((j for j in range(pos, width) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[pos], rows[pivot] = rows[pivot], rows[pos]
        for j in range(pos + 1, width):
            while rows[j][col]:
                q = rows[pos][col] // rows[j][col]
                rows[pos], rows[j] = rows[j], [a - q*b for a, b in zip(rows[pos], rows[j])]
        pivots.append(col)
    for high in range(n):
        for low in range(-1, high):
            target = [int(i == high) - int(i == low) for i in range(n)] + [0]*width
            for row, col in zip(rows, pivots):
                q, remainder = divmod(target[col], row[col])
                if remainder:
                    break
                target = [a - q*b for a, b in zip(target, row)]
            else:
                if not any(target[:n]):
                    return {"sum": [[m, -c] for m, c in zip(masks, target[n:]) if c]}
    return None


@lru_cache(maxsize=10000)
def relabel(n, state):
    """Choose an isomorphic state. The checker receives and verifies the bijection."""
    rows = [m for m in range(1, 1 << n) if (state >> m) & 1]
    groups = defaultdict(list)
    signatures = []
    for i in range(n):
        incident = tuple(row for row in rows if (row >> i) & 1)
        signatures.append(incident)
        groups[tuple(sorted(row.bit_count() for row in incident))].append(i)
    choices = []
    for _, points in sorted(groups.items()):
        if len({signatures[i] for i in points}) == 1:
            choices.append([points])
        else:
            twins = [(a,b) for a in points for b in points if a < b and signatures[a] == signatures[b]]
            choices.append([p for p in permutations(points) if all(p.index(a) < p.index(b) for a,b in twins)])
    best_state = None
    for pieces in product(*choices):
        image = [0] * n
        for index, original in enumerate(i for part in pieces for i in part):
            image[original] = index
        transformed = 1
        for row in rows:
            mapped = sum(1 << image[i] for i in range(n) if (row >> i) & 1)
            transformed |= 1 << mapped
        if best_state is None or transformed < best_state:
            best_state, best_map = transformed, image
    return best_state, best_map


def build(n):
    choices = orderings(n)
    conflicts = [sum(1 << j for j in range(1 << n) if incompatible(i, j))
                 for i in range(1 << n)]
    nodes = {}

    def prove(rows):
        key = format(rows, "x")
        if key in nodes:
            return
        impossible = 0
        for mask in range(1 << n):
            if (rows >> mask) & 1:
                impossible |= conflicts[mask]
        best = None
        for blocks, order in choices:
            if blocks & rows:
                continue
            live = blocks & ~impossible
            number = live.bit_count()
            if best is None or number < best[0]:
                best = number, order, live
                if number == 0:
                    break
        if best is None:
            certificate = exact_leaf(n, rows)
            if certificate is None:
                raise ValueError(f"No ordering or integer certificate in state {key}")
            nodes[key] = certificate
            return
        _, order, live = best
        maps = {}
        nodes[key] = {"order": list(order), "rename": maps}
        while live:
            bit = live & -live
            new_row = bit.bit_length() - 1
            next_state, image = relabel(n, rows | bit)
            maps[str(new_row)] = image
            prove(next_state)
            live ^= bit

    prove(1)  # The empty subset has sum zero in every group.
    return {"n": n, "nodes": nodes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = build(args.n)
    args.output.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(f"k={args.n} states={len(data['nodes'])}")
