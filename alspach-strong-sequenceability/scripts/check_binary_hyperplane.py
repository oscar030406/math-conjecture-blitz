"""Construct an exterior coset with a prescribed strong ordering inside it."""
from functools import lru_cache
from itertools import accumulate
from operator import xor

from check_binary_subspace import differences, field, linear_table, verify


@lru_cache(maxsize=None)
def exterior(rank):
    powers, logs = field(rank)
    size = 1 << rank

    def square(x):
        return powers[2 * logs[x] % (size - 1)] if x else 0

    heights = [x ^ square(x) for x in range(size)]
    for coefficient in powers:
        root = next(x for x in powers if square(x) == coefficient)
        partner = [root if x == 0 else 0 if x == root else
                   powers[(logs[coefficient] - logs[x]) % (size - 1)]
                   for x in range(size)]
        middle = [0 if x in (0, root) else x ^ partner[x] for x in range(size)]
        cycle = []
        seen = set()
        x = 0
        while x not in seen:
            seen.add(x)
            cycle.append((x << 2) | 3)
            if len(seen) % 2:
                cycle.append((middle[x] << 2) | 2)
                x = partner[x]
            else:
                cycle.append((heights[x] << 2) | 1)
                x ^= 1
        if len(seen) == size:
            assert x == 0
            colors = set(differences(cycle))
            assert colors == {(z << 2) | q for q in (1, 2) for z in range(size)}
            assert len(set(cycle)) == len(cycle) == 2 * size
            moved = [x ^ heights[x] ^ middle[x] for x in range(size)]
            return cycle, moved, set(heights)
    raise AssertionError("No connected matching pair")


def construct(rank, inside, change=None):
    # Quotient labels are 0,3 for the hyperplane and 1,2 for its complement.
    size = 1 << rank
    cycle, moved, trace_zero = exterior(rank)
    if not inside:
        return differences([0, *cycle[1:]])
    assert inside[0] % 4 == 0 and set(x % 4 for x in inside) <= {0, 3}
    first = inside[0] >> 2
    target = next(z for z in range(size) if z not in trace_zero)
    if change is None:
        change = linear_table(rank, [first], [target])
    assert change[first] not in trace_zero
    inverse = {v: k for k, v in change.items()}
    transformed = [(change[x >> 2] << 2) | (x % 4) for x in inside]
    vertices = set(accumulate(transformed, xor, initial=0))
    lower = {x >> 2 for x in vertices if x % 4 == 0}
    upper = {x >> 2 for x in vertices if x % 4 == 3}
    for shift in range(size):
        free = {x ^ shift for x in upper} - {0}
        targets = {moved[x] for x in free}
        if len(targets) != len(free) or targets & lower:
            continue
        movable = free | {0}
        adjusted = [moved[x >> 2] << 2 if x % 4 == 3 and (x >> 2) in movable else x
                    for x in cycle]
        assert len(set(adjusted)) == len(cycle)
        word = differences(adjusted)
        assert set(word) == set(differences(cycle))
        word.extend(x ^ (shift << 2) if x % 4 == 3 else x for x in transformed)
        junction = len(cycle)
        word[junction-1], word[junction] = word[junction], word[junction-1]
        return [(inverse[(x >> 2) ^ (shift if x % 4 in (2, 3) else 0)] << 2)
                | (x % 4) for x in word]
    raise AssertionError("No shift for this inner order")


def one_extra(rank, core, extra):
    assert core and all(x % 4 == 0 for x in core) and extra % 4 == 3
    vertices = list(accumulate((x >> 2 for x in core), xor, initial=0))
    if vertices[-1]:
        return construct(rank, [*core, extra])
    size = 1 << rank
    _, moved, trace_zero = exterior(rank)
    a, b = core[-1] >> 2, core[0] >> 2
    used = set(vertices)
    z = next(x for x in range(size) if x not in used)
    d = next(x for x in trace_zero if x and moved[x] not in trace_zero)
    span = {0, d, moved[d], d ^ moved[d]}
    e = d ^ moved[d] if z == a ^ b else next(
        x for x in range(size) if x not in trace_zero and x not in span)
    change = linear_table(rank, [a, z, b], [d, moved[d], e])
    return construct(rank, [*core[:-1], extra, core[-1]], change)


if __name__ == "__main__":
    interior = 0
    spanning = 0
    extra_sets = 0
    for rank in range(1, 10):
        powers, _ = field(rank)
        outer = {(x << 2) | q for q in (1, 2) for x in range(1 << rank)}
        cases = [[], [4]]
        if rank >= 2:
            circle = differences([x << 2 for x in powers])
            cases.extend([circle, circle[:-1]])
            for core in (circle, circle[:-1]):
                for extra in (3, 7):
                    verify(one_extra(rank, core, extra), outer | set(core) | {extra})
                    extra_sets += 1
        for inside in cases:
            word = construct(rank, inside)
            expected = outer | set(inside)
            verify(word, expected)
            assert (word[0] ^ word[1]) % 4 == 3
            verify(word[2:], expected - set(word[:2]))
            interior += 1
        if rank >= 7:
            basis = [4, 3] + [4 << i for i in range(1, rank)]
            for inside in (basis, [*basis, list(accumulate(basis, xor))[-1]]):
                verify(construct(rank, inside), outer | set(inside))
                spanning += 1
    print(f"PASS: {interior} inner sets in a proper subspace and {spanning} spanning inner sets")
    print(f"PASS: {extra_sets} single extensions of open or closed cores")

    # The two exceptional colors lie in H minus K in the five-dimensional example.
    path = [0, 16, 24, 17, 11, 18, 6, 20, 15, 19, 5, 22, 9, 23, 2, 21, 13, 14, 31, 30, 28, 1]
    word = [x ^ y for x, y in zip(path, path[1:])]
    verify(word, set(range(16, 32)) | {1, 2, 3, 8, 9})
    print("PASS: two hyperplane exceptions, 21 steps and 22 distinct vertices")
