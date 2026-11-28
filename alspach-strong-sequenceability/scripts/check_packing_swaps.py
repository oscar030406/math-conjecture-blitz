"""Verify disjoint interiors from the original sums in two cyclic groups."""

from itertools import accumulate, combinations, permutations


def subset_sums(word, modulus):
    sums = [0]
    for a in word:
        sums += [(b+a) % modulus for b in sums]
    return sums


def packing_at_most_two(values):
    """For a zero-total list, two nested proper zero sets make three pieces."""
    zero = [m for m in range(1, len(values)-1) if values[m] == 0]
    return all((a & b) not in (a, b) for a, b in combinations(zero, 2))


def vertices(word, modulus):
    return tuple(v % modulus for v in accumulate(word, initial=0))


def interiors(word, modulus):
    return {frozenset(vertices(order, modulus)[1:-1]) for order in permutations(word)}


def check_cyclic_partitions(modulus):
    entries = range(1, modulus)
    # Up to three colors in each block, distinct within blocks. Opposite
    # blocks may reuse a value. Check every such ordered pair of blocks.
    blocks = []
    for m in (1, 2, 3):
        for word in combinations(entries, m):
            sums = subset_sums(word, modulus)
            if 0 not in sums[1:]:
                blocks.append((word, sums[-1], interiors(word, modulus)))
    checked = 0
    for u, total, p in blocks:
        for qword, end, q in blocks:
            if end != total:
                continue
            word = u + tuple(-b for b in qword)
            if packing_at_most_two(subset_sums(word, modulus)):
                assert any(not (a & b) for a in p for b in q)
                checked += 1
    return checked


if __name__ == "__main__":
    cycle = (3, 1, 8, 7, 8, 12)
    assert vertices(cycle, 13) == (0, 3, 4, 12, 6, 1, 0)
    assert packing_at_most_two(subset_sums(cycle, 13))
    cut = cycle[3:] + cycle[:2]
    assert vertices(cut, 13) == (0, 7, 2, 1, 4, 5)
    vector_order = (1, 2, 4, 3, 6, 7, 5)
    v = tuple(accumulate(vector_order, int.__xor__, initial=0))
    assert v == (0, 1, 3, 7, 4, 2, 5, 0)
    sums = [0]
    for a in vector_order:
        sums += [b ^ a for b in sums]
    assert packing_at_most_two(sums)
    masks = range(1 << len(vector_order))
    zero = [m for m in masks if m and sums[m] == 0]
    assert all(any((a & m) in (0, a) for a in zero) for m in masks)
    counts = [check_cyclic_partitions(modulus) for modulus in (7, 9)]
    print(f"PASS {counts[0]} ordered partitions in C7 and {counts[1]} in C9")
    print("PASS repeated 8 in C13 and 128 partitions of seven binary vectors")
