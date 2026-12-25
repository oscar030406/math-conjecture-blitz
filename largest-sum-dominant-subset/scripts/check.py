"""Finite computations behind the proof of Chu's conjecture on sum-dominant sets.

A finite set A of integers is sum-dominant when |A+A| > |A-A|. Run with Python 3.10 or later
(standard library only):

    python scripts/check.py

The script stops with an AssertionError at the first value that differs from the paper and
prints "all checks passed" at the end. Sets are bit masks: bit x of a mask is set when x
belongs to the set.
"""
import itertools
import random


def popcount(m):
    return bin(m).count("1")


def excess(mask, n):
    """|A+A| - |A-A| for the set A contained in [0, n-1] that `mask` describes."""
    sums = diffs = 0
    for a in range(n):
        if mask >> a & 1:
            sums |= mask << a
            diffs |= (mask << (n - 1)) >> a
    return popcount(sums) - popcount(diffs)


def removals(n, k):
    """Masks of the subsets of [0, n-1] that miss exactly k elements, with the missing elements."""
    full = (1 << n) - 1
    for removed in itertools.combinations(range(n), k):
        mask = full
        for x in removed:
            mask ^= 1 << x
        yield mask, removed


def sums_below(x, y, w):
    """Mask of (X+Y) intersected with [0, w-1]."""
    out = 0
    for a in range(w):
        if x >> a & 1:
            out |= y << a
    return out & ((1 << w) - 1)


def fringe_value(p, q):
    """F(P, Q) for finite sets P, Q of positive integers (Section 2).

    X and Y are the complements of P and Q in the nonnegative integers. Every missing sum lies
    in P or in Q (Lemma 2.2), so it suffices to count the sums in [0, w-1], w = max(P, Q) + 1.
    """
    w = max(p.bit_length(), q.bit_length(), 1)
    full = (1 << w) - 1
    x, y = full ^ p, full ^ q
    missing = lambda a, b: w - popcount(sums_below(a, b, w))
    return 2 * missing(x, y) - missing(x, x) - missing(y, y)


def elements(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def check_fringe_formula(trials=4000):
    """Proposition 2.3: Delta(A) = F(P, Q) when 0, n-1 lie in A, |R| <= r and n >= 2r+1."""
    rng = random.Random(20261225)
    for _ in range(trials):
        r = rng.randint(1, 9)
        n = rng.randint(2 * r + 1, 4 * r + 20)
        removed = rng.sample(range(1, n - 1), min(rng.randint(0, r), n - 2))
        mask = (1 << n) - 1
        p = q = 0
        for x in removed:
            mask ^= 1 << x
            if x < 2 * r:
                p |= 1 << x
            if x >= n - 2 * r:
                q |= 1 << (n - 1 - x)
        assert excess(mask, n) == fringe_value(p, q), (n, sorted(removed))
    print(f"Proposition 2.3 holds for {trials} random sets")


def check_fringe_maxima():
    """G(r) for r <= 8 from its definition: 0 for r <= 6, 1 for r = 7, 2 for r = 8."""
    expected = [0, 0, 0, 0, 0, 0, 1, 2]
    for r, value in enumerate(expected, start=1):
        masks = range(0, 1 << r, 2)  # subsets of [1, r-1]
        pairs = [(p, q) for p in masks for q in masks if popcount(p) + popcount(q) <= r]
        g = max(fringe_value(p, q) for p, q in pairs)
        assert g == value, (r, g)
        if r == 6:
            assert len(pairs) == 848
            print(f"G(6) = 0: no pair among the {len(pairs)} pairs for r = 6 has a positive fringe value")
    print("G(1), ..., G(8) =", ", ".join(map(str, expected)))


def check_theorem_3_1():
    """Theorem 3.1 by brute force for (n, r) = (24, 6) and (28, 7), and Corollary 3.2.

    The largest excess of a subset of [0, n-1] that misses at most r elements is G(6) = 0 for
    n = 24 and G(7) = 1 for n = 28. For n = 28 exactly four sets reach it.
    """
    for n, r, value, size in ((24, 6, 0, 190051), (28, 7, 1, 1683218)):
        best, where, tested = None, [], 0
        for k in range(r + 1):
            for mask, removed in removals(n, k):
                tested += 1
                e = excess(mask, n)
                if best is None or e > best:
                    best, where = e, []
                if e == best:
                    where.append(removed)
        assert (best, tested) == (value, size), (n, best, tested)
        print(f"n = {n}: the largest excess of the {tested} sets with at most {r} missing elements is {best}")
    four = [(1, 4, 5, 6, 21, 23, 24), (2, 4, 5, 6, 21, 22, 24),
            (3, 4, 6, 21, 22, 23, 26), (3, 5, 6, 21, 22, 23, 25)]
    assert sorted(where) == four, where
    for removed in four:
        print(f"    sum-dominant for n = 28: [0, 27] minus {list(removed)}")


def check_small_n():
    """Theorem 1.1 for 16 <= n <= 23: no sum-dominant subset misses at most 6 elements.

    For n = 15 the only sum-dominant sets that miss at most 6 elements are Chu's set
    {0, 1, 2, 4, 5, 9, 12, 13, 14} and its reflection.
    """
    total = 0
    for n in range(15, 24):
        found, tested = [], 0
        for k in range(7):
            for mask, removed in removals(n, k):
                tested += 1
                if excess(mask, n) > 0:
                    found.append(removed)
        if n == 15:
            assert found == [(3, 4, 6, 7, 8, 11), (3, 6, 7, 8, 10, 11)], found
        else:
            assert not found, (n, found)
            total += tested
        print(f"n = {n}: {tested} sets miss at most 6 elements, {len(found)} of them sum-dominant")
    assert total == 509822, total
    print(f"16 <= n <= 23: {total} cases (n, R), none sum-dominant")


def check_chu_sets(n_max=60):
    """Chu's set [0, n-1] minus {3, 5, 6, n-7, n-6, n-5, n-3} has excess 1 for 16 <= n <= n_max."""
    for n in range(16, n_max + 1):
        mask = (1 << n) - 1
        for x in (3, 5, 6, n - 7, n - 6, n - 5, n - 3):
            mask ^= 1 << x
        assert excess(mask, n) == 1, n
    print(f"Chu's set K_n has |K+K| - |K-K| = 1 for 16 <= n <= {n_max}")


def check_small_n_needed():
    """The remark after Corollary 3.2: for n < 4r the largest excess can exceed G(r)."""
    for n, removed, value in ((15, (3, 6, 7, 8, 10, 11), 1), (18, (2, 6, 7, 9, 10, 11, 14), 2)):
        mask = (1 << n) - 1
        for x in removed:
            mask ^= 1 << x
        assert excess(mask, n) == value, n
        print(f"n = {n}: [0, {n - 1}] minus {list(removed)} has excess {value}")


def check_families(k_max=12):
    """Proposition 5.1(b) and (c) for k <= k_max.

    P_k = {1} + {5j+4, 5j+5, 5j+6}, Q_k = {5j+3, 5j+4, 5j+6} give F = 2k - 1, and
    P'_k = {2, 4} + {5j+7, 5j+8, 5j+9}, Q'_k = {3, 4} + {5j+6, 5j+8, 5j+9} give F = 2k,
    with j running over 0, ..., k-1.
    """
    def mask(xs):
        return sum(1 << x for x in xs)

    for k in range(1, k_max + 1):
        def blocks(offsets):
            return [5 * j + t for j in range(k) for t in offsets]

        for p, q, size, top, value in (
            (mask([1] + blocks((4, 5, 6))), mask(blocks((3, 4, 6))), 6 * k + 1, 5 * k + 1, 2 * k - 1),
            (mask([2, 4] + blocks((7, 8, 9))), mask([3, 4] + blocks((6, 8, 9))), 6 * k + 4, 5 * k + 4, 2 * k),
        ):
            assert popcount(p) + popcount(q) == size and max(p.bit_length(), q.bit_length()) == top + 1
            assert fringe_value(p, q) == value, (k, value)
    print(f"Proposition 5.1: F(P_k, Q_k) = 2k - 1 and F(P'_k, Q'_k) = 2k for k <= {k_max}")


if __name__ == "__main__":
    check_fringe_formula()
    check_fringe_maxima()
    check_theorem_3_1()
    check_small_n()
    check_chu_sets()
    check_small_n_needed()
    check_families()
    print("all checks passed")
