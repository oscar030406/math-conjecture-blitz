"""Check the tail example and the probability counts on six labeled pairs."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial


def add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def neg(x, p):
    return tuple(-a % p for a in x)


def six_pairs():
    p, m = 3, 6
    zero = (0,) * m
    unit = [tuple(int(i == j) for j in range(m)) for i in range(m)]
    total = (1,) * m
    pairs = [(neg(unit[(i + 1) % m], p), add(unit[i], unit[(i + 1) % m], p))
             for i in range(m)]
    safe = 0
    conditional = Counter()
    all_hits, deep_hits = Counter(), Counter()
    for order in permutations(range(m)):
        if all((a + 1) % m != b for a, b in zip(order, order[1:])):
            safe += 1
            for length in (1, 2):
                conditional["left", order[:length]] += 1
                conditional["right", order[-length:]] += 1
        vertex = zero
        hits, deep = set(), set()
        for pos, i in enumerate(order, 1):
            middle = {add(vertex, color, p) for color in pairs[i]}
            vertex = add(vertex, unit[i], p)
            hits.update(middle)
            hits.add(vertex)
            if 3 <= pos <= m - 2:
                deep.update(middle)
            if 2 <= pos <= m - 2:
                deep.add(vertex)
        all_hits.update(hits - {zero, total})
        deep_hits.update(deep - {zero, total})

    count = factorial(m)
    rho = Fraction(safe, count)
    assert rho >= Fraction(1, 3)
    for (_, end), successes in conditional.items():
        assert Fraction(successes, factorial(m - len(end))) <= rho + Fraction(2 * len(end), m)
    assert max(all_hits.values()) <= count * Fraction(5, m)
    deep_bound = Fraction(2, m * (m - 1)) + Fraction(4, (m - 1) * (m - 2))
    assert max(deep_hits.values()) <= count * deep_bound
    for prime in (2, 3):
        layers = set(unit) | {add(total, neg(e, prime), prime) for e in unit}
        assert len(layers) == 2 * m
        assert all(add(x, y, prime) not in unit for x in layers for y in layers if x != y)
    print(f"PASS {count} orders, {safe} avoid all six adjacency rules")


def repeated_projections():
    m, modulus = 17, 40
    zero = (0,) * m
    word = []
    for i in range(1, m + 1):
        e = tuple(int(j == i) for j in range(1, m + 1))
        word.extend(((zero, i), (e, -i % modulus)))
    word.append((zero, 18))
    assert len(word) == len(set(word)) == 35
    assert sum(x == zero for x, _ in word) == 18
    projection, height = zero, 0
    seen = {(projection, height)}
    for x, h in word:
        projection, height = add(projection, x, 3), (height + h) % modulus
        assert (projection, height) not in seen
        seen.add((projection, height))
    assert (projection, height) == ((1,) * m, 18)
    print("PASS 35 distinct steps, 18 projecting to zero, 36 distinct prefix vertices")


if __name__ == "__main__":
    six_pairs()
    repeated_projections()
