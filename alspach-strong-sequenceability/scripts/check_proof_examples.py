"""Check the prefix, coset and three-block estimates in the research notes."""

from fractions import Fraction
from itertools import combinations, permutations
from math import comb


def prefixes(word, modulus):
    sums = [0]
    for value in word:
        sums.append((sums[-1] + value) % modulus)
    return sums


def local_exchanges():
    values = (1, 2, 4, 8, 87)
    positions = range(len(values))
    admissible = [order for order in permutations(positions)
                  if all(abs(i - j) <= 1 for i, j in enumerate(order))]
    unmodified = 0
    reachable = 0
    trials = 0
    for word in permutations(values):
        trials += 1
        unmodified += prefixes(word, 101)[1:-1].count(0)
        reachable += any(0 in prefixes((word[i] for i in order), 101)[1:-1]
                         for order in admissible)
    assert Fraction(unmodified, trials) == Fraction(1, 5)
    assert Fraction(reachable, trials) == Fraction(2, 5)
    assert reachable <= 2**2 * unmodified
    print(f"Mod 101: {reachable}/{trials} orderings can acquire a zero proper prefix.")
    for word, expected in [((1, 3, 4, 2), [0, 1, 4, 2, 4]),
                           ((1, 4, 3, 2), [0, 1, 5, 2, 4])]:
        assert prefixes(word, 6) == expected
    print("Mod 6: final vertex 4 repeated in the first extension and new in the second.")


def critical_cosets():
    # Elements of {1} x Z/h are identified by their second coordinate.
    for q in range(2, 6):
        h = 2 * q + 3
        largest = Fraction(0)
        cases = 0
        for support in combinations(range(h), 2 * q + 1):
            target = sum(support) % h
            if target not in support:
                continue
            rest = tuple(x for x in support if x != target)
            outside = sum(sum(block) % h == 0 for block in combinations(rest, q))
            inside = sum((sum(block) + target) % h == 0 for block in combinations(rest, q - 1))
            bound = Fraction(outside, comb(2 * q, q)) + q * Fraction(inside, comb(2 * q, q - 1))
            assert bound <= Fraction(1, q + 1) + Fraction(q, q + 2) < 1
            largest = max(largest, bound)
            cases += 1
        print(f"q={q}: {cases} middle-element cases, maximum union bound {largest}")


def five_fibers():
    word = (0, 1, 1, 2, 0, 4, 3, 2, 4, 3)
    sums = prefixes(word, 5)
    order = (0, 6, 7, 5, 2, 4, 9, 3, 8, 1)
    times = {slot: t for t, slot in enumerate(order, 1)}
    intervals = []
    for start, stop in combinations(range(11), 2):
        if sums[start] != sums[stop] or stop - start not in range(2, 10):
            continue
        known = 0
        for h in range(5):
            slots = [i for i, label in enumerate(word) if label == h]
            inside = max((times[i] for i in slots if start <= i < stop), default=0)
            outside = max((times[i] for i in slots if not start <= i < stop), default=0)
            known = max(known, min(inside, outside))
        intervals.append((start, stop, known))
    assert intervals == [(1, 10, 1), (2, 7, 5), (3, 9, 2), (6, 8, 3)]
    print("Five quotient fibers: four intervals become determined at times 1, 5, 2, 3.")


if __name__ == "__main__":
    local_exchanges()
    critical_cosets()
    five_fibers()
    shallow = 24 * sum(Fraction(j, comb(29, j)) for j in range(1, 5))
    tail = Fraction(3 * 29 * (29 + 10), comb(29, 5))
    assert shallow + tail == Fraction(39511, 39585) < 1
    print(f"Three independent blocks: collision probability at most {shallow + tail}.")
