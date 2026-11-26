"""Python reference for brute_force_abelian.cpp.

It checks two things against the compiled program:
1. The list of groups: the abelian groups of order at most 32, built here from
   elementary divisors and compared with the invariant factors that the program lists.
2. The search: for every group of order 8 to 12, the number of sequencings of every
   subset, counted here directly from the definition (about 25 seconds).

Usage: python scripts/brute_force_reference.py BINARY
"""

import argparse
from itertools import product
import subprocess

# OEIS A000688: the number of abelian groups of order n, for n = 1, ..., 32.
A000688 = [1, 1, 1, 2, 1, 1, 1, 3, 2, 1, 1, 2, 1, 1, 1, 5, 1, 2, 1, 2, 1, 1, 1, 3, 2, 1, 3, 2, 1, 1, 1, 7]


def partitions(e, largest=None):
    """The partitions of e as non-increasing tuples."""
    largest = e if largest is None else largest
    if e == 0:
        yield ()
        return
    for first in range(min(e, largest), 0, -1):
        for rest in partitions(e - first, first):
            yield (first, *rest)


def abelian_groups(n):
    """Invariant factors d1 | d2 | ... | dr of the abelian groups of order n."""
    primes, m, p = [], n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m, e = m // p, e + 1
        if e:
            primes.append((p, e))
        p += 1
    groups = []
    for choice in product(*[list(partitions(e)) for _, e in primes]):
        width = max((len(part) for part in choice), default=0)
        factors = [1] * width
        for (q, _), part in zip(primes, choice):
            for i, exponent in enumerate(part):
                factors[i] *= q ** exponent
        groups.append(tuple(sorted(factors)))
    return sorted(groups)


def decode(x, factors):
    """Coordinates of the element x = c1 + d1*(c2 + d2*(...)), as in the C++ program."""
    coords = []
    for d in factors:
        coords.append(x % d)
        x //= d
    return tuple(coords)


def count_sequencings(elements, factors):
    """Orderings whose partial sums p_1..p_k are distinct and p_1..p_{k-1} are nonzero."""
    zero = tuple(0 for _ in factors)

    def extend(remaining, p, seen):
        if not remaining:
            return 1
        total = 0
        for i, a in enumerate(remaining):
            q = tuple((u + v) % d for u, v, d in zip(p, a, factors))
            if q in seen or (q == zero and len(remaining) > 1):
                continue
            total += extend(remaining[:i] + remaining[i + 1:], q, seen | {q})
        return total

    return extend(tuple(elements), zero, frozenset())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("binary")
    args = parser.parse_args()

    expected = []
    for n in range(1, 33):
        groups = abelian_groups(n)
        assert len(groups) == A000688[n - 1], (n, groups)
        expected += [",".join(map(str, g)) or "1" for g in groups]
    listed = subprocess.run([args.binary, "--list"], capture_output=True, text=True, check=True).stdout.split()
    assert sorted(listed) == sorted(expected) and len(listed) == 55, "group lists differ"
    print(f"groups: the program lists the same {len(listed)} groups as the elementary divisors")

    output = subprocess.run([args.binary, "--count", "8", "12", "11"],
                            capture_output=True, text=True, check=True).stdout
    program = {}
    for line in output.splitlines():
        factors, mask, count = line.split()
        program[(factors, int(mask))] = int(count)
    reference = {}
    for n in range(8, 13):
        for group in abelian_groups(n):
            key = ",".join(map(str, group))
            for mask in range(0, 1 << n, 2):
                elements = [decode(x, group) for x in range(n) if mask >> x & 1]
                reference[(key, mask)] = count_sequencings(elements, group)
    assert program == reference, "sequencing counts differ"
    print(f"counts: all {len(reference)} subsets in the groups of order 8 to 12, "
          f"{sum(reference.values())} sequencings in total, all equal")
    print("PASS: group list and sequencing counts agree with the C++ program.")


if __name__ == "__main__":
    main()
