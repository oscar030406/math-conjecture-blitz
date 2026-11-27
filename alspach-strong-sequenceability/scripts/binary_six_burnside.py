"""Count binary point-set orbits by Burnside's lemma and check a binary_six_orbits log.

The primary automorphism count is the GL centralizer formula in Fulman and
Guralnick, Derangements in subspace actions of finite classical groups, §2.1.
"""

import argparse
from collections import Counter
from functools import cache
from itertools import product
from math import prod
from pathlib import Path


def exact_div(a, b):
    result, remainder = divmod(a, b)
    if remainder or result < 0:
        raise ValueError(f"expected a nonnegative integer: {a}/{b}")
    return result


# A bit at position i is the coefficient of x^i in F_2[x].
def remainder(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def polynomial_gcd(a, b):
    while b:
        a, b = b, remainder(a, b)
    return a


def multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1
    return result


def irreducibles(rank):
    polynomials = []
    for f in range(3, 1 << (rank + 1), 2):
        degree = f.bit_length() - 1
        if all(remainder(f, g) for g in polynomials if 2 * (g.bit_length() - 1) <= degree):
            polynomials.append(f)
    return polynomials


def partitions(total, largest):
    if total == 0:
        yield ()
    for part in range(1, min(total, largest) + 1):
        for tail in partitions(total - part, part):
            yield (part, *tail)


def primary_types(polynomials, dimension, start=0):
    if dimension == 0:
        yield ()
    for i in range(start, len(polynomials)):
        f = polynomials[i]
        degree = f.bit_length() - 1
        if degree > dimension:
            break
        for weight in range(1, dimension // degree + 1):
            for partition in partitions(weight, weight):
                for rest in primary_types(polynomials, dimension - degree * weight, i + 1):
                    yield ((f, partition), *rest)


def gl_order(n, q):
    return prod(q**n - q**i for i in range(n))


def primary_centralizer(f, partition):
    # Hom(R/f^a,R/f^b) has q^min(a,b) choices, q=|R/f|.
    # Modulo f, the map is block triangular by length. For each length,
    # its diagonal matrix must be invertible; all remaining choices are free.
    q = 1 << (f.bit_length() - 1)
    multiplicities = Counter(partition).values()
    dimension = sum(min(a, b) for a in partition for b in partition)
    free = dimension - sum(m*m for m in multiplicities)
    return q**free * prod(gl_order(m, q) for m in multiplicities)


@cache
def block_fixed_dimensions(f, length, points):
    modulus = 1
    for _ in range(length):
        modulus = multiply(modulus, f)
    # The kernel of multiplication by x^k-1 in R/(f^length) has dimension
    # deg gcd(x^k-1, f^length). In characteristic two, -1 equals +1.
    return [polynomial_gcd(modulus, (1 << k) | 1).bit_length() - 1
            for k in range(1, points + 1)]


def cycle_type(primary, points):
    dimensions = [0] * points
    for f, partition in primary:
        for length in partition:
            block = block_fixed_dimensions(f, length, points)
            dimensions = [a + b for a, b in zip(dimensions, block)]
    cycles = {}
    for k, dim in enumerate(dimensions, 1):
        fixed_nonzero = (1 << dim) - 1
        shorter = sum(d * count for d, count in cycles.items() if k % d == 0)
        count = exact_div(fixed_nonzero - shorter, k)
        if count:
            cycles[k] = count
    if sum(d * count for d, count in cycles.items()) != points:
        raise ValueError("cycles do not cover all nonzero vectors")
    return tuple(cycles.items())


def class_histogram(rank):
    group = gl_order(rank, 2)
    histogram = Counter()
    classes = 0
    for primary in primary_types(irreducibles(rank), rank):
        centralizer = prod(primary_centralizer(f, p) for f, p in primary)
        class_size = exact_div(group, centralizer)
        cycles = cycle_type(primary, (1 << rank) - 1)
        histogram[cycles] += class_size
        classes += 1
    if sum(histogram.values()) != group:
        raise ValueError("conjugacy class sizes do not sum to the order of GL")
    return histogram, classes


def small_check():
    # Directly list every invertible 3-by-3 matrix. Compare the entire
    # distribution of point permutations before using subset coefficients.
    actual = Counter()
    for columns in product(range(1, 8), repeat=3):
        image = [0]
        for c in columns:
            image += [v ^ c for v in image]
        if len(set(image)) != 8:
            continue
        unseen = set(range(1, 8))
        cycles = Counter()
        while unseen:
            point = next(iter(unseen))
            length = 0
            while point in unseen:
                unseen.remove(point)
                point = image[point]
                length += 1
            cycles[length] += 1
        actual[tuple(sorted(cycles.items()))] += 1
    expected, _ = class_histogram(3)
    if actual != expected:
        raise ValueError("rank-three direct matrix check failed")
    print(f"rank 3 direct check: {sum(actual.values())} matrices")


def orbit_counts(histogram, maximum):
    total = [0] * (maximum + 1)
    for cycles, elements in histogram.items():
        fixed = [1] + [0] * maximum
        # A fixed subset contains either all or none of each point cycle.
        for length, multiplicity in cycles:
            for _ in range(multiplicity):
                for k in range(maximum, length - 1, -1):
                    fixed[k] += fixed[k - length]
        total = [a + elements*b for a, b in zip(total, fixed)]
    return [exact_div(value, sum(histogram.values())) for value in total]


def read_log(path):
    raw = path.read_bytes()
    encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    lines = raw.decode(encoding).splitlines()
    header = "rank missing complement orbits extensions maps inherited dfs seconds"
    start = lines.index(header) + 1
    records = {}
    rank = None
    for line in lines[start:]:
        if line.startswith("PASS: all complements for missing sizes 0.."):
            last = int(line.split("..")[-1])
            if set(records) != set(range(last + 1)):
                raise ValueError("log has missing or extra layers")
            return rank, records
        fields = line.split()
        if len(fields) != 9:
            raise ValueError(f"malformed orbit record: {line}")
        r, k, complement, count = map(int, fields[:4])
        if r not in (5, 6) or (rank is not None and rank != r) or k in records:
            raise ValueError("unexpected rank or duplicate layer")
        if complement != (1 << r) - 1 - k:
            raise ValueError("wrong complement size")
        rank = r
        records[k] = count
    raise ValueError("orbit log is missing its completion line")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="completed binary_six_orbits output")
    rank, records = read_log(parser.parse_args().log)
    maximum = {5: 15, 6: 19}[rank]
    if set(records) != set(range(maximum + 1)):
        parser.error(f"expected exactly layers 0..{maximum}")
    small_check()
    histogram, classes = class_histogram(rank)
    counts = orbit_counts(histogram, maximum)
    print(f"rank={rank} classes={classes} elements={sum(histogram.values())}")
    for k, count in enumerate(counts):
        if records[k] != count:
            raise ValueError(f"size {k}: orbit log {records[k]}, Burnside {count}")
        print(f"size={k} orbits={count}")
    print(f"PASS: Burnside agrees with all {maximum + 1} orbit counts")


if __name__ == "__main__":
    main()
