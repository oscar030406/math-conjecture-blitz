"""Build strong orders from pair differences over F_2. Vectors are bit masks."""
from functools import reduce
from itertools import accumulate, combinations
from math import factorial, prod
from operator import xor
from random import Random


def elimination(vectors):
    rows = {}
    relations = []
    for i, vector in enumerate(vectors):
        coefficient = 1 << i
        while vector and vector.bit_length() in rows:
            row, mask = rows[vector.bit_length()]
            vector ^= row
            coefficient ^= mask
        if vector:
            rows[vector.bit_length()] = vector, coefficient
        else:
            relations.append(coefficient)
    return rows, relations


def coordinates(x, rows):
    result = 0
    while x:
        if x.bit_length() not in rows:
            return None
        vector, mask = rows[x.bit_length()]
        x ^= vector
        result ^= mask
    return result


def pair_basis(values):
    pairs = list(zip(values[::2], values[1::2]))
    while True:
        ds = [a ^ b for a, b in pairs]
        rows, relations = elimination(ds)
        improvement = next(((i, j) for i, j in combinations(range(len(pairs)), 2)
                            if coordinates(pairs[i][0] ^ pairs[j][0], rows) is None
                            and any((rel >> i ^ rel >> j) & 1 for rel in relations)), None)
        if improvement is None:
            return pairs, rows, relations
        i, j = improvement
        a, b = pairs[i]
        c, d = pairs[j]
        pairs[i], pairs[j] = (a, c), (b, d)


def completions(m, prefix, blocks):
    """Count orders extending prefix with these consecutive unordered blocks."""
    outside = m - sum(map(len, blocks))
    phase = [-1] * m
    middle = []
    sizes = [len(group) for group in blocks] + [outside]
    for k, group in enumerate(blocks):
        for x in group:
            phase[x] = k
            middle.append(k)
    for x in prefix:
        sizes[phase[x]] -= 1
    wanted = [phase[x] for x in prefix]
    starts = sum(([-1] * j + middle + [-1] * (outside-j))[:len(prefix)] == wanted
                 for j in range(outside+1))
    return starts * prod(factorial(a) for a in sizes)


def follower_order(pairs):
    """Avoid a row's support immediately following its own label."""
    rows, relations = elimination(a ^ b for a, b in pairs)
    assert not relations
    m = len(pairs)
    events = []
    for i, (a, b) in enumerate(pairs):
        mask = coordinates(a, rows)
        if mask is not None and 0 not in (a, b):
            support = {j for j in range(m) if j != i and mask >> j & 1}
            assert support
            events.append([{i}, support])
    if sum(completions(m, (), e) for e in events) < factorial(m):
        prefix = []
        while len(prefix) < m:
            for i in range(m):
                if i not in prefix:
                    extended = [*prefix, i]
                    if sum(completions(m, extended, e) for e in events) < factorial(m-len(extended)):
                        prefix = extended
                        break
            else:
                raise AssertionError("No continuation of positive slack")
        return prefix

    # Equality leaves singleton rules with distinct targets and no opposite pair.
    follow = {next(iter(head)): next(iter(tail)) for head, tail in events if len(tail) == 1}
    seen = set()
    order = []
    starts = sorted(set(range(m)) - set(follow.values())) + list(range(m))
    for start in starts:
        path = []
        while start not in seen:
            path.append(start)
            seen.add(start)
            if start not in follow:
                break
            start = follow[start]
        order.extend(reversed(path))
    for i in range(m):
        cyclic_shift = order[i:] + order[:i]
        if all(not completions(m, cyclic_shift, e) for e in events):
            return cyclic_shift
    raise AssertionError("Singleton chains did not give an admissible cyclic cut")


def orient(pairs, last=(), forbidden=()):
    """Match each middle vertex to an allowed endpoint of its candidate edge."""
    p = 0
    lows = {0}
    edges = []
    for a, b in pairs:
        edges.append(None if 0 in (a, b) else (p ^ a, p ^ b))
        p ^= a ^ b
        lows.add(p)
    if last:
        lows.add(p ^ last[0])
    lows.update(forbidden)
    owner = {}

    def allocate(i, seen):
        for vertex in edges[i]:
            if vertex in seen or vertex in lows:
                continue
            seen.add(vertex)
            if vertex not in owner or allocate(owner[vertex], seen):
                owner[vertex] = i
                return True
        return False

    if not all(allocate(i, set()) for i, edge in enumerate(edges) if edge):
        return None
    assigned = {i: vertex for vertex, i in owner.items()}
    word = []
    p = 0
    for i, (a, b) in enumerate(pairs):
        if edges[i] is None:
            word.append(a ^ b)
        else:
            word.extend((a, b) if p ^ a == assigned[i] else (b, a))
        p ^= a ^ b
    return [*word, *last]


def construct(values):
    if len(values) <= 1:
        return list(values)
    s = reduce(xor, values, 0)
    rank = len(elimination(values)[0])
    if len(values) % 2:
        if not s:
            a = next(x for x in values if len(elimination(v for v in values if v != x)[0])
                     >= len(values) // 2)
            return [*construct([x for x in values if x != a]), a]
        if len(values) <= 2 * rank:
            pairs, _, rel = pair_basis([0, *values])
            assert not rel
            order = follower_order(pairs)
            return orient([pairs[i] for i in order])
        assert len(values) == 2 * rank + 1
        def affine_rank(items):
            return len(elimination(x ^ items[0] for x in items)[0])
        assert affine_rank(values) == rank - 1
        for a in values:
            rest = [x for x in values if x != a]
            if a != s and affine_rank(rest) == rank - 1:
                break
        else:
            raise AssertionError("No removable affine element other than the total")
        pairs, _, relations = pair_basis(rest)
        rel, = relations
        inside = [i for i in range(rank) if rel >> i & 1]
        outside = [i for i in range(rank) if i not in inside]
        rows, _ = elimination(pairs[i][0] ^ pairs[i][1] for i in inside)
        for x, y in combinations(inside, 2):
            for j in outside:
                if coordinates(pairs[x][0] ^ pairs[y][0] ^ pairs[j][0] ^ pairs[j][1], rows) is None:
                    front = [x, j, y]
                    return orient([pairs[i] for i in front +
                                   [k for k in range(rank) if k not in front]], (a,))
        raise AssertionError("No separating triple")
    pairs, rows, relations = pair_basis(values)
    if not relations:
        order = follower_order(pairs)
        return orient([pairs[i] for i in order])
    rel, = relations
    if not s:
        outsider = next(i for i, (a, _) in enumerate(pairs) if coordinates(a, rows) is None)
        closing = pairs.pop(outsider)
        order = follower_order(pairs)
        return orient([pairs[i] for i in order] + [closing])
    inner = [i for i in range(len(pairs)) if rel >> i & 1]
    j = next(i for i in range(len(pairs)) if i not in inner)
    front = [inner[0], j, inner[1]]
    return orient([pairs[i] for i in front + [k for k in range(len(pairs)) if k not in front]])


def verify(items, word):
    assert word is not None and sorted(word) == sorted(items)
    vertices = list(accumulate(word, xor, initial=0))
    if len(vertices) > 1 and vertices[-1] == 0:
        vertices.pop()
    assert len(vertices) == len(set(vertices))


if __name__ == "__main__":
    path = [(2, 3), (5, 7), (10, 14), (4, 12)]
    assert orient([path[i] for i in (0, 2, 1, 3)]) is None
    order = follower_order(path)
    verify(sum((list(pair) for pair in path), []), orient([path[i] for i in order]))
    two_paths = path + [(a << 4, b << 4) for a, b in path]
    order = follower_order(two_paths)
    verify(sum((list(pair) for pair in two_paths), []), orient([two_paths[i] for i in order]))
    print("PASS: obstructed pair order, repaired induced path and two separate components")
    small_count = 0
    for length in range(1, 10):
        for items in combinations(range(1, 16), length):
            rank = len(elimination(items)[0])
            if length <= 2 * rank or length == 2 * rank + 1 and not reduce(xor, items, 0):
                verify(items, construct(list(items)))
                small_count += 1
    print(f"PASS: {small_count} nonempty sets in the theorem in ambient dimension four")
    rng = Random(20261128)
    count = 0
    for rank in range(3, 12):
        for length in range(rank, 2 * rank + 1):
            for _ in range(3):
                items = rng.sample(range(1, 1 << rank), length)
                if len(elimination(items)[0]) == rank:
                    verify(items, construct(items))
                    count += 1
        if rank < 5:
            continue
        for _ in range(12):
            items = rng.sample(range(1 << (rank - 1), 1 << rank), 2 * rank + 1)
            if len(elimination(items)[0]) == rank:
                verify(items, construct(items))
                count += 1
        for length in (2 * rank, 2 * rank + 1):
            for _ in range(12):
                items = rng.sample(range(1, 1 << rank), length - 1)
                total = reduce(xor, items, 0)
                if total and total not in items and len(elimination(items)[0]) == rank:
                    items.append(total)
                    verify(items, construct(items))
                    count += 1
    print(f"PASS: {count} constructed samples, including zero sums and odd affine hyperplanes")
