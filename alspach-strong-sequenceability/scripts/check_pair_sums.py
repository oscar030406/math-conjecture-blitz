"""Reconstruct the small pair examples in pair-sums-and-rank.md."""

from itertools import permutations, product


def add(left, right, moduli):
    return tuple((x + y) % modulus for x, y, modulus in zip(left, right, moduli))


def vertices(word, moduli):
    path = [(0,) * len(moduli)]
    for step in word:
        path.append(add(path[-1], step, moduli))
    return path


def valid(word, colors, moduli, prime, rank, kernel_end):
    if sorted(word) != sorted(colors):
        return False
    path = vertices(word, moduli)
    check = path[:-1] if path[-1] == path[0] else path
    if len(set(check)) != len(check):
        return False

    def in_kernel(vertex):
        return all(x % prime == 0 for x in vertex[:rank])

    return (
        not any(in_kernel(v) for v in path[1:-1])
        and in_kernel(path[-1]) == kernel_end
    )


def avoids_late_endpoints(order, moduli):
    sums = [add(x, y, moduli) for x, y in order]
    low = vertices(sums, moduli)
    for index, pair in enumerate(order):
        if any(add(low[index], x, moduli) in low[index + 1:] for x in pair):
            return False
    return True


def verify(name, moduli, prime, rank, pairs, displayed, appended=None):
    suffix = () if appended is None else (appended,)
    colors = tuple(x for pair in pairs for x in pair) + suffix
    assert len(colors) == len(set(colors)) and (0,) * len(moduli) not in colors
    assert valid(displayed, colors, moduli, prime, rank, bool(suffix))
    for order in permutations(pairs):
        if not avoids_late_endpoints(order, moduli):
            continue
        for first in product(range(2), repeat=len(order)):
            word = tuple(
                x for pair, i in zip(order, first) for x in (pair[i], pair[1 - i])
            ) + suffix
            if valid(word, colors, moduli, prime, rank, bool(suffix)):
                print(f"PASS {name}: {len(colors)} steps")
                return
    raise AssertionError(f"No ordering found for {name}")


def main():
    steps = ((0, 2, 0), (1, 1, 0), (1, 0, 1), (2, 0, 0), (0, 1, 1), (0, 0, 2))
    ternary_pairs = (steps[:2], steps[4:], steps[2:4])
    assert [add(x, y, (3, 3, 3)) for x, y in ternary_pairs] == [
        (1, 0, 0), (0, 1, 0), (0, 0, 1)
    ]
    verify("F3^3 directed cycle", (3, 3, 3), 3, 3, ternary_pairs, steps)

    quarter = (4, 4)
    opposite = ((1, 0), (3, 0))
    other = ((1, 2), (1, 1))
    assert add(*opposite, quarter) == (0, 0)
    repaired = ((opposite[0], other[0]), (opposite[1], other[1]))
    assert add(*repaired[0], quarter) == (2, 2)
    verify("C4^2 opposite pair", quarter, 2, 2, repaired, repaired[1] + repaired[0])

    u, minus_u = (1, 0, 0), (2, 0, 0)
    v, minus_v, kernel = (0, 1, 0), (0, 2, 0), (0, 0, 1)
    initial = (v, kernel, minus_u, minus_v)
    verify(
        "C3^2 x C2 nonzero kernel endpoint", (3, 3, 2), 3, 2,
        (initial[:2], initial[2:]), initial + (u,), appended=u,
    )

    # Six actual colors project to the same point of a binary affine hyperplane.
    encoded = [(8, 0), (8, 1), (9, 0), (8, 2), (8, 3), (10, 0), (8, 4), (8, 5), (12, 0)]
    binary = [tuple((v >> j) & 1 for j in range(4)) + (h,) for v, h in encoded]
    path = vertices(binary, (2, 2, 2, 2, 7))
    assert len(set(binary)) == 9 and len(set(path)) == 10
    assert len({v[:4] for v in path}) < len(path)
    print("PASS F2^4 x C7 affine boundary: 9 steps, 10 distinct actual vertices")


if __name__ == "__main__":
    main()
