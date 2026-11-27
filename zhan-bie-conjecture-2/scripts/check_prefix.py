"""Check Theorems 1 and 2 of docs/proof.md for every n up to a bound (default 10).

For each n the script runs the consecutive cyclic [123] stack on all n! permutations. It checks
that the longest prefix of the identity among the outputs has length floor(n/2) for n >= 3, that
y_n = 1,...,m, n, n-1, ..., m+1 is the only output with this prefix, and that the inputs sent to
y_n are exactly the words of Theorem 2 (1 word for even n, m+1 words for odd n).

    python scripts/check_prefix.py [max_n]
"""
from itertools import permutations
import sys

# Patterns of (incoming x, top a, entry b below a) that force a pop: 123, 231 and 312.
BAD = {(0, 1, 2), (1, 2, 0), (2, 0, 1)}


def pattern(x, a, b):
    s = sorted((x, a, b))
    return s.index(x), s.index(a), s.index(b)


def stack_sort(p):
    stack, out = [], []  # stack[-1] is the top
    for x in p:
        while len(stack) >= 2 and pattern(x, stack[-1], stack[-2]) in BAD:
            out.append(stack.pop())
        stack.append(x)
    return tuple(out + stack[::-1])


def prefix(q):
    k = 0
    while k < len(q) and q[k] == k + 1:
        k += 1
    return k


def normal_forms(n):
    """The inputs of Theorem 2: highs m+1..n in order, low r right after a distinct high."""
    m = n // 2
    highs = range(m + 1, n + 1)
    skips = [None] if n % 2 == 0 else range(n - m)
    words = set()
    for skip in skips:
        word, low = [], 1
        for r, h in enumerate(highs):
            word.append(h)
            if r != skip:
                word.append(low)
                low += 1
        words.add(tuple(word))
    return words


def main():
    max_n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    assert stack_sort((3, 1, 2, 4)) == (4, 2, 1, 3)  # Figure 3 of Zhan and Bie
    for n in range(3, max_n + 1):
        m = n // 2
        best, best_outputs, fibre = 0, set(), set()
        y = tuple(range(1, m + 1)) + tuple(range(n, m, -1))
        for p in permutations(range(1, n + 1)):
            q = stack_sort(p)
            k = prefix(q)
            if k > best:
                best, best_outputs = k, {q}
            elif k == best:
                best_outputs.add(q)
            if q == y:
                fibre.add(p)
        assert best == m, (n, best)
        assert best_outputs == {y}, (n, best_outputs)
        assert fibre == normal_forms(n), (n, fibre)
        print(f"n={n}: longest prefix {best}, unique output {' '.join(map(str, y))}, "
              f"{len(fibre)} input(s)")
    print("PASS")


if __name__ == "__main__":
    main()
