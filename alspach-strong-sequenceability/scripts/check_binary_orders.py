"""Finite checks for the section that proves the binary theorem.

1. The two orders on a quotient with 8, 16 or 32 points.
2. The table of walks with eight colours.
3. The example with 11 vectors in F_2^4.
4. The numerical inequalities, with exact fractions.

Vectors are integers and addition is exclusive or.  The sets in F_2^5 are the
representatives in certificates/binary_five.json.
"""

from fractions import Fraction as F
from functools import reduce
from itertools import combinations
import json
from operator import xor
from pathlib import Path
import random

CERTIFICATE = Path(__file__).resolve().parents[1] / "certificates" / "binary_five.json"
rng = random.Random(1)


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def total(items):
    return reduce(xor, items, 0)


def dependent(rows):
    """Indices of the rows that depend on earlier rows (bit masks)."""
    pivots, result = {}, []
    for index, row in enumerate(rows):
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
        else:
            result.append(index)
    return result


def splits(rows):
    """Do the rows split into two independent families?  (Some random orders.)"""
    for _ in range(8):
        rng.shuffle(rows)
        if not dependent([rows[i] for i in dependent(rows)]):
            return True
    return False


# 1. Two orders on a quotient

def subsets_up_to_symmetry(m):
    """One subset of 1..m-1 from each orbit of the linear group."""
    if m == 32:
        full = frozenset(range(1, 32))
        for representatives, _ in json.loads(CERTIFICATE.read_text()):
            for points, *_ in representatives:
                yield frozenset(points)
                yield full - set(points)
        return
    # The transvection 1 -> 3 and the cyclic shift of the coordinates generate the group.
    maps = ([x ^ 2 * (x & 1) for x in range(m)], [x * 2 % m | x * 2 // m for x in range(m)])
    seen = set()
    for size in range(m):
        for points in map(frozenset, combinations(range(1, m), size)):
            if points in seen:
                continue
            yield points
            seen.add(points)
            stack = [points]
            while stack:
                current = stack.pop()
                for g in maps:
                    image = frozenset(g[x] for x in current)
                    if image not in seen:
                        seen.add(image)
                        stack.append(image)


def random_cycle(m):
    """The powers of a generator of the field of order m, after a random linear map."""
    images = [0]
    while len(images) < m:
        x = rng.randrange(1, m)
        if x not in images:
            images += [x ^ y for y in images]
    modulus, value, cycle = {8: 11, 16: 19, 32: 37}[m], 1, []
    for _ in range(m - 1):
        cycle.append(images[value])
        value *= 2
        if value >= m:
            value ^= modulus
    return cycle + cycle[:1]


def random_path(steps):
    """An ordering of the steps whose partial sums are distinct (the last may be 0)."""
    end = total(steps)
    while True:
        path, left = [0], set(steps)
        while len(left) > 1:
            choice = [q for q in left if path[-1] ^ q not in path and path[-1] ^ q != end]
            if not choice:
                break
            q = rng.choice(choice)
            left.remove(q)
            path.append(path[-1] ^ q)
        if len(left) == 1:
            return path + [end]


def merged_walk(cycle, path):
    """Insert the cycle into the path, then reverse parts until each visit uses one cycle edge."""
    r = path[-1] or path[1]
    i, j = cycle.index(r), path.index(r)
    walk = path[:j] + cycle[i:] + cycle[1:i + 1] + path[j + 1:]
    kind = "J" * j + "P" * (len(cycle) - 1) + "J" * (len(path) - 1 - j)
    for x in set(path) - {0, r}:
        a, b = [i for i, y in enumerate(walk) if y == x]
        if kind[a - 1] == kind[a]:
            walk[a:b + 1] = walk[a:b + 1][::-1]
            kind = kind[:a] + kind[a:b][::-1] + kind[b:]
    return walk, kind


def walk_rows(walk, kind, m, E):
    """Check the walk from the definitions and return the parity rows."""
    U, end = set(range(1, m)), total(E)
    edges = {t: [(a, b) for a, b, k in zip(walk, walk[1:], kind) if k == t] for t in "PJ"}
    require(walk[0] == 0 and walk[-1] == end and len(kind) == len(walk) - 1, "ends of the walk")
    for t, steps, vertices in (("P", U, U), ("J", E, None)):
        require(sorted(a ^ b for a, b in edges[t]) == sorted(steps), "steps")
        degree = {}
        for x in sum(edges[t], ()):
            degree[x] = degree.get(x, 0) + 1
        ends = {0, end} if t == "J" and end else set()
        require(all(degree[x] == (1 if x in ends else 2) for x in degree), "degrees")
        require(vertices is None or set(degree) == vertices, "vertices of the cycle")
        reached = {edges[t][0][0]}
        for _ in edges[t]:
            reached |= {x for e in edges[t] if reached & set(e) for x in e}
        require(reached == set(degree), "connected")
        if t == "J":
            common = set(degree) - {0}
    rows = []
    for x in U:
        visits = [i for i, y in enumerate(walk) if y == x]
        require(len(visits) == (2 if x in common else 1), "number of visits")
        if x in common:
            require(all((kind[i - 1] + kind[i:i + 1]).count("P") == 1 for i in visits), "one cycle edge per visit")
            a, b = visits
            rows.append(reduce(xor, (1 << (p ^ q) for p, q in zip(walk[a:b], walk[a + 1:b + 1]) if p ^ q in E), 0))
    return rows


def check_two_orders():
    for m in (8, 16, 32):
        count = 0
        for E in subsets_up_to_symmetry(m):
            if not E:
                continue
            count += 1
            for _ in range(2000):
                if splits(walk_rows(*merged_walk(random_cycle(m), random_path(E)), m, E)):
                    break
            else:
                require(False, f"no pair of orders for {sorted(E)}")
        print(f"two orders, {m} points: {count} sets E, one from each orbit")


# 2. Eight colours: E, the walk, and the members of the second family.  A digit
# from 8 to D is the point y of Y, written as 8 + y.  c5 stands for the row of
# the two J edges of colour 5.

EIGHT = """
0       096D2D086C2C4948 D 0 2 9
123     092C6D086C2D4948 0 6 D
145     0C284C2D096D4968 C 2 D 6
167     096C2D082C6D4948 0 2 D
246     0C6D2D094C284968 D C 4
257     092D6D082C496C48 0 9 C
347     0C29496C2D084D68 9 C 0
356     092C496D2D086C48 9 0 C
01247   092D6D496C082C48 D 9 C
01256   092C6D492D086C48 9 2 6
01346   096D2D492C086C48 D 9 C
01357   092C2D496D086C48 2 9 6
02345   092C6D2D08496C48 2 6 4
02367   0C694D086D2C4928 6 D C
04567   096C2D6D08492C48 6 2 4
1234567 0C6D09284C2D4968 0 C 2 D
"""


def check_eight_colours():
    found = set()
    for line in EIGHT.split("\n")[1:-1]:
        name, word, *second = line.split()
        E, walk = frozenset(map(int, name)), [int(c, 16) for c in word]
        require(walk[0] == 0 and walk[-1] == 8, "ends")
        require(sorted(walk) == sorted(2 * [0, 2, 4, 6, 8, 9, 12, 13]), "every point twice")
        edges = list(zip(walk, walk[1:]))
        require(all((a ^ b) & 8 for a, b in edges), "sides alternate")
        colour = [(a ^ b) & 7 for a, b in edges]
        P, J = edges[::2], colour[1::2]
        require(sorted(colour[::2]) == list(range(8)), "colours of P")
        require(max(map(J.count, J)) <= 2 and {q for q in J if J.count(q) == 1} == E, "colours of J")
        cycles = set()
        for x in walk:
            near = {y for e in P if x in e for y in e}
            cycles.add(frozenset(z for y in near for e in P if y in e for z in e))
            require(len(near) == 3, "degree in P")
        require(sorted(map(len, cycles)) == [4, 4], "two cycles of length four")
        # Rows: bit i belongs to the J edge number i; a P edge of colour q carries all J edges of colour q.
        label = [sum(1 << j for j in range(7) if J[j] == colour[i]) if i % 2 == 0 else 1 << i // 2 for i in range(15)]
        rows = {}
        for x in set(walk):
            a, b = [i for i, y in enumerate(walk) if y == x]
            rows[f"{x:X}"] = reduce(xor, label[a:b])
        for q in range(8):
            if J.count(q) == 2:
                rows[f"c{q}"] = sum(1 << j for j in range(7) if J[j] == q)
        require(not dependent([rows.pop(x) for x in second]), "second family")
        require(not dependent(list(rows.values())), "first family")
        found.add(E)
    odd = {frozenset(c) for k in (1, 3, 5, 7) for c in combinations(range(8), k) if total(c) == 0}
    require(found == odd and len(odd) == 16, "all sets E")
    print("eight colours: 16 walks")


# 3. The example.  A pair (q, h) is written as 4q + h.

def check_example():
    fibres = {0: {1, 2, 3}, 1: {0, 1, 2, 3}, 2: {1, 2, 3}, 3: {1}}
    walk = "00 01 03 13 22 21 33 20 31 10 32 11".split()
    points = [4 * int(p[0]) + int(p[1]) for p in walk]
    steps = [a ^ b for a, b in zip(points, points[1:])]
    require(sorted(steps) == sorted(4 * q + h for q in fibres for h in fibres[q]), "steps of the example")
    require(len(set(points)) == 12, "points of the example")
    print("example: 11 vectors, 12 distinct partial sums")


# 4. Inequalities.  C = 2.44, f(M) = M/3 - C sqrt(M).

C = F(244, 100)
ROOT2 = (F(141421, 100000), F(141422, 100000))
ROOT3 = (F(173205, 100000), F(173206, 100000))


def line(text, value, relation, bound):
    good = {"<": value < bound, ">": value > bound, ">=": value >= bound}[relation]
    print(f"  {text}: {float(value):.6g} {relation} {float(bound):.6g}")
    require(good, text)


def weight(d, n, m):
    """Upper bound for the sum of 2^(-r) over the m points of the quotient."""
    N, p = 2**d, 1 - F(n, 2**(d + 1))
    while N > m:
        p, N = p * p * F(N - 1, N - 2), N // 2
    return m * p


def check_inequalities():
    require(ROOT2[0]**2 < 2 < ROOT2[1]**2 and ROOT3[0]**2 < 3 < ROOT3[1]**2, "square roots")
    print("inequalities:")
    line("d = 7, n = 54, 8 points, sum of weights", weight(7, 54, 8), "<", F(1, 4))
    line("d = 8, n = 87, 8 points", weight(8, 87, 8), "<", F(1, 32))
    line("d = 9, n = 172, 16 points", weight(9, 172, 16), "<", F(1, 16))
    line("d = 12, n = 1367, 64 points", weight(12, 1367, 64), "<", F(1, 1024))
    line("d = 12, fibre of 0 after the last step", F(61 * 11 + 1367 - 64, 62), ">", F(31))
    line("f(128)", F(128, 3) - C * 8 * ROOT2[1], ">", F(1506, 100))
    line("d = 10, n = 343: 343/8 - 16", F(343, 8) - 16, ">", F(26))
    line("d = 11, n = 684: 684/16 - sqrt(2048)/2", F(684, 16) - 16 * ROOT2[1], ">", F(20))
    line("(C - 2) sqrt(128)", (C - 2) * 8 * ROOT2[0], ">=", F(2))
    # Halving with index 16: 1/(8 (beta + w/2)^2) <= 0.03 + 0.02 w^2 for w >= -2 sqrt 2.
    # On an interval [a, b] with beta + a/2 > 0 the left side is largest at a.
    beta = C - F(2, 32)
    grid = [-2 * ROOT2[1] + F(i, 200) for i in range(1600)]
    worst = min((F(3, 100) + F(2, 100) * min(abs(a), abs(b))**2 * (a * b > 0)) * 8 * (beta + a / 2)**2
                for a, b in zip(grid, grid[1:]))
    line("halving, right side over left side on [-2.83, 5.16]", worst, ">", F(125, 100))
    line("halving, failure probability", (16 * F(3, 100) + 8 * F(2, 100)) * F(2048, 2047), "<", F(65, 100))
    # Splitting into eight parts, M >= 1024.
    base = C * (ROOT2[0] / 4 - F(1, 8)) - F(2, 32)
    line("splitting, n <= M/3, margin", base, ">", F(495, 1000))
    low = ROOT2[1] * ROOT3[1] / 4            # sqrt(3/8)
    line("splitting, n <= M/3, sum of two squares below -0.36", 4 * F(36, 100)**2, ">", F(1, 2))
    p = (1 / (base - low / 2)**2 + 3 / (base - F(18, 100))**2) / 64 * F(256, 255)
    line("splitting, n <= M/3, failure probability", p, "<", F(92, 100))
    base = C * ROOT2[0] / 4 - F(2, 32)
    p = 4 / (base - F(3, 8))**2 / 64 * F(256, 255)
    line("splitting, n > M/3, failure probability", p, "<", F(35, 100))


if __name__ == "__main__":
    check_two_orders()
    check_eight_colours()
    check_example()
    check_inequalities()
    print("PASS")
