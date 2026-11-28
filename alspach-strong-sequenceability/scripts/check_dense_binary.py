"""Check explicit dense binary orderings and count their missing-set orbits."""

from collections import Counter
from functools import cache
from itertools import accumulate
from math import comb, factorial, prod
from operator import xor
from pathlib import Path
import sys

from check_binary_rank_pairs import elimination


def linear_group_size(rank):
    return prod(2**rank - 2**i for i in range(rank))


def gaussian(dimension, rank):
    return prod(2**dimension - 2**i for i in range(rank)) // linear_group_size(rank)


@cache
def spanning_subsets(dimension, size):
    proper = sum(gaussian(dimension, j) * spanning_subsets(j, size) for j in range(dimension))
    return comb(2**dimension - 1, size) - proper


def relation_columns(holes):
    pivots, relations = elimination(holes)
    columns = [sum(((row >> i) & 1) << j for j, row in enumerate(relations))
               for i in range(len(holes))]
    counts = Counter(columns)
    return len(pivots), tuple(counts[x] for x in range(2**len(relations)))


def histogram_orbit(counts, nullity):
    """Coordinate swaps and one transvection generate all changes of relation basis."""
    vectors = range(1 << nullity)
    generators = []
    for i in range(1, nullity):
        generators.append(tuple(x ^ ((1 << i) + 1) * (((x >> i) ^ x) & 1) for x in vectors))
    if nullity >= 2:
        generators.append(tuple(x ^ ((x & 1) << 1) for x in vectors))
    seen = {counts}
    stack = [counts]
    while stack:
        current = stack.pop()
        for move in generators:
            target = tuple(current[j] for j in move)
            if target not in seen:
                seen.add(target)
                stack.append(target)
    return seen


def verify_word(dimension, holes, word):
    colors = set(range(1, 1 << dimension)) - set(holes)
    if len(word) != len(colors) or set(word) != colors:
        raise ValueError("wrong step set")
    points = list(accumulate(word, xor, initial=0))
    if points[-1] == 0:
        points.pop()
    if len(set(points)) != len(points):
        raise ValueError("a proper interval has zero sum")


def check_certificate(source, maximum):
    # A new group of lines lists one missing set, then one word per required dimension.
    expected = {(t, h) for t in range(1, maximum + 1) for h in range(6, t - 2)}
    totals = Counter()
    representatives = Counter()
    words = Counter()
    recorded = set()
    dimensions = set()
    for line in source.read_text(encoding="ascii").splitlines():
        if not line or line.startswith("#"):
            continue
        tag, *data = line.split()
        if tag == "D":
            if dimensions:
                raise ValueError("missing word for a dimension")
            holes = tuple(map(int, data))
            size = len(holes)
            rank, counts = relation_columns(holes)
            if (size, rank) not in expected or len(set(holes)) != size:
                raise ValueError("unexpected size or rank")
            if not all(0 < x < 2**rank for x in holes):
                raise ValueError("a hole is outside its stated punctured space")
            nullity = size - rank
            orbit = histogram_orbit(counts, nullity)
            key = (size, rank, min(orbit))
            if key in recorded:
                raise ValueError("equivalent missing sets")
            recorded.add(key)
            stabilizer = linear_group_size(nullity) * prod(factorial(n) for n in counts)
            weight, remainder = divmod(linear_group_size(rank) * len(orbit), stabilizer)
            if remainder:
                raise ValueError("nonintegral orbit size")
            totals[size, rank] += weight
            representatives[size, rank] += 1
            dimensions = {rank, rank + 1} - {6}
        elif tag == "W":
            dimension, *word = map(int, data)
            dimensions.remove(dimension)
            verify_word(dimension, holes, word)
            words[size, rank] += 1
        else:
            raise ValueError("unknown certificate line")
    if dimensions or set(totals) != expected:
        raise ValueError("incomplete certificate")
    for size, rank in sorted(expected):
        if totals[size, rank] != spanning_subsets(rank, size):
            raise ValueError(("incomplete orbit count", size, rank))
        print(f"holes={size} rank={rank} representatives={representatives[size,rank]} "
              f"labelled={totals[size,rank]} words={words[size,rank]}")
    print(f"PASS: {sum(representatives.values())} missing-set orbits, "
          f"{sum(words.values())} checked orderings")


if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[1] / "certificates"
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else folder / "binary-dense-orders.txt"
    maximum = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    check_certificate(source, maximum)
