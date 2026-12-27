"""Finite computations for the paper "The largest sum-dominant subsets of an interval".

Run with Python 3.10 or later (standard library only):

    python scripts/check.py

The program stops with an AssertionError at the first value that differs from the paper and
prints "all checks passed" at the end. A finite set of nonnegative integers is a bit mask:
bit x is set when x belongs to the set.
"""
from itertools import combinations


def mask(elements):
    return sum(1 << x for x in elements)


def interval(a, b):
    return mask(range(a, b + 1))


def add(a, b):
    """The sumset of two sets."""
    out = 0
    while a:
        low = a & -a
        out |= b * low
        a ^= low
    return out


def sizes(a, n):
    """|A+A| and |A-A| for a subset A of [0, n-1]. A-A is a translate of A + (n-1-A)."""
    sums = differences = 0
    for x in range(n):
        if a >> x & 1:
            sums |= a << x
            differences |= a << (n - 1 - x)
    return sums.bit_count(), differences.bit_count()


def excess(a, n):
    sums, differences = sizes(a, n)
    return sums - differences


def fringe_value(p, q):
    """F(P, Q). Every integer missing from X+X, Y+Y or X+Y lies in P or in Q (Lemma 2.2)."""
    everything = (1 << max(p.bit_length(), q.bit_length())) - 1
    x, y = everything & ~p, everything & ~q
    missing = lambda a, b: (everything & ~add(a, b)).bit_count()
    return 2 * missing(x, y) - missing(x, x) - missing(y, y)


def ends(p, q, n):
    """The set A_{P,Q}: the interval [0, n-1] without P and without the reflection of Q."""
    return interval(0, n - 1) & ~p & ~mask(n - 1 - x for x in range(n) if q >> x & 1)


def check_first_values():
    """G(r) for r <= 8 and the pairs that attain G(7)."""
    values = []
    for r in range(1, 9):
        subsets = range(0, 1 << r, 2)  # the subsets of [1, r-1]
        pairs = [(p, q) for p in subsets for q in subsets if p.bit_count() + q.bit_count() <= r]
        value = {pair: fringe_value(*pair) for pair in pairs}
        values.append(max(value.values()))
        if r == 6:
            assert len(pairs) == 848
        if r == 7:
            k, l = (mask({3, 5, 6}), mask({2, 4, 5, 6})), (mask({3, 4, 6}), mask({1, 4, 5, 6}))
            assert {pair for pair in pairs if value[pair] == 1} == {k, k[::-1], l, l[::-1]}
    assert values == [0, 0, 0, 0, 0, 0, 1, 2]
    print("G(1), ..., G(8) =", *values)


def check_intervals():
    """The sum-dominant subsets of [0, n-1] that miss at most seven elements, 15 <= n <= 27."""
    cases = 0
    for n in range(15, 28):
        full, found = interval(0, n - 1), []
        for k in range(8):
            for missing in combinations([1 << x for x in range(n)], k):
                gone = sum(missing)
                if excess(full - gone, n) > 0:
                    found.append(gone)
                cases += 16 <= n <= 23 and k <= 6
        if n == 15:
            chu = full - mask({0, 1, 2, 4, 5, 9, 12, 13, 14})
            assert {g for g in found if g.bit_count() <= 6} == {chu, mask(14 - x for x in range(15) if chu >> x & 1)}
            continue
        assert all(g.bit_count() == 7 for g in found)
        k_n, l_n = {3, 5, 6, n - 7, n - 6, n - 5, n - 3}, {3, 4, 6, n - 7, n - 6, n - 5, n - 2}
        assert mask(k_n) in found
        if n <= 18:
            assert len(found) == {16: 6, 17: 10, 18: 8}[n]
        else:
            assert set(found) == {mask(s) for t in (k_n, l_n) for s in (t, {n - 1 - x for x in t})}
        print(f"n = {n}: no sum-dominant subset misses at most 6 elements, {len(found)} miss 7")
    assert cases == 509822


def check_bases():
    """The three sets B listed in the proof of Proposition 5.3."""
    first = mask({0, 1, 3, 4, 9, 14, 16, 21, 22, 24, 25})
    assert interval(0, 50) & ~add(first, first) == mask({11})
    second = mask({0, 1, 3, 4, 9, 11, 16, 18, 23, 24, 26, 27})
    assert add(second, second) == interval(0, 54)
    third = mask({0, 1, 3, 4, 9, 11, 16, 21, 23, 28, 29, 31, 32})
    assert add(third, third) == interval(0, 64)
    print("the sets B for c = 29, 30 <= c <= 32 and 33 <= c <= 38 have the stated sums")


def check_examples():
    """The sizes of A+A and A-A for the examples in Sections 3, 5.1 and 6.2."""
    assert excess(interval(0, 17) & ~mask({2, 6, 7, 9, 10, 11, 14}), 18) == 2
    p, q = interval(1, 50), interval(0, 50) & ~mask({0, 1, 3, 4, 9, 14, 16, 21, 22, 24, 25})
    a = ends(p, q, 360)
    assert (a.bit_count(), *sizes(a, 360)) == (270, 668, 639)
    digits = lambda i, j: mask(4**i * s + 4**j * t for s in range(4) for t in range(4))
    p = interval(0, 255) & ~(digits(0, 1) | digits(2, 3))
    q = interval(0, 255) & ~(digits(0, 3) | digits(1, 2))
    a = ends(p, q, 1800)
    assert (a.bit_count(), *sizes(a, 1800)) == (1800 - 450, 3599, 3437)
    print("the examples with n = 18, 360 and 1800 have the stated numbers of sums and differences")


if __name__ == "__main__":
    check_first_values()
    check_bases()
    check_examples()
    check_intervals()
    print("all checks passed")
