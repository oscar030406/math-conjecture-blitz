"""Recompute the three-block bound and the low-rank packing table."""

from fractions import Fraction
from math import comb


def griesmer(dimension, distance):
    """Minimum length required by the binary Griesmer bound."""
    return sum((distance + 2**i - 1) // 2**i for i in range(dimension))


def distance_ceiling(length, rank):
    """Largest minimum distance allowed by the Griesmer and sphere bounds."""
    dimension = length - rank
    assert dimension > 0
    for distance in range(1, length + 2):
        radius = (distance - 1) // 2
        volume = sum(comb(length, j) for j in range(radius + 1))
        if griesmer(dimension, distance) > length or volume > 2**rank:
            return distance - 1
    raise ArithmeticError("distance exceeds word length")


def main():
    block_sum = sum(Fraction(1, comb(14, i)) for i in range(1, 14))
    risk = 3 * block_sum + Fraction(6, 14)
    assert risk == Fraction(7619, 8008)
    print(f"Three-block bound {risk}")
    print("rank  d1  d2  margin(n0)  margin(n0+1)")
    all_margins = []
    for rank in range(4, 24):
        local = 3 * rank - 3
        first = distance_ceiling(local, rank)
        second = distance_ceiling(local - first, rank)
        n0 = max(54, 3 * rank + 1)
        margins = []
        for size in (n0, n0 + 1):
            global_rank = (size - rank - 1) // 2
            remaining = size - 4 - first - second
            dimension = remaining - global_rank
            assert dimension > 0
            margins.append(griesmer(dimension, dimension) - remaining)
        print(rank, first, second, *margins)
        all_margins.extend(margins)
    assert min(all_margins) > 0
    print(f"PASS {len(all_margins)} margins, minimum {min(all_margins)}")


if __name__ == "__main__":
    main()
