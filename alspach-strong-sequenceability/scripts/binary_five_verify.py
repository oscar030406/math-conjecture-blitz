"""Verify a complete strong sequencing certificate for F_2^5."""

import argparse
from itertools import chain
import json
from math import comb
from pathlib import Path


POINTS = frozenset(range(1, 32))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_order(points, order):
    require(len(order) == len(points) and set(order) == points, "wrong permutation")
    # Check proper intervals directly, including intervals of length k - 1.
    for start in range(len(order)):
        total = 0
        for end in range(start, len(order)):
            total ^= order[end]
            whole_order = start == 0 and end == len(order) - 1
            require(total != 0 or whole_order, f"zero interval {start + 1}..{end + 1}")


def transformations(columns):
    require(len(columns) == 5 and set(columns) <= POINTS, "wrong matrix columns")
    image = [0]
    for vector in columns:
        image += [value ^ vector for value in image]
    require(set(image) == POINTS | {0}, "matrix is singular")
    return image


def count_nonzero_sum_inside():
    # Fix a=1. A has sum a and contains a iff deleting a leaves a zero-sum set.
    # GL(5,2) acts transitively on a, and the sum determines a uniquely.
    layers = [[0] * 32 for _ in range(31)]
    layers[0][0] = 1
    for point in range(2, 32):
        for size in range(30, 0, -1):
            for value in range(32):
                layers[size][value] += layers[size - 1][value ^ point]
    at_size = {k: 31 * layers[k-1][0] for k in range(1, 32)}
    for low, high in [(21,21), (21,31)]:
        hard = sum(at_size[k] for k in range(low, high + 1))
        total = sum(comb(31,k) for k in range(low, high + 1))
        print(f"sizes {low}..{high}: nonzero sum inside={hard}, total={total}")


def verify_one_outside(full_order):
    """Check every H-minus-zero plus one outside point in the six-dimensional space."""
    verified = set()
    for normal in range(1, 64):
        hyperplane = {x for x in range(64) if (normal & x).bit_count() % 2 == 0}
        image = [0]
        for x in sorted(hyperplane):
            if x not in image:
                image += [y ^ x for y in image]
        require(len(image) == 32 and set(image) == hyperplane, "wrong hyperplane basis")
        kernel_order = [image[x] for x in full_order]
        for outside in set(range(64)) - hyperplane:
            points = frozenset((hyperplane - {0}) | {outside})
            order = kernel_order[:1] + [outside] + kernel_order[1:]
            check_order(points, order)
            total = 0
            for step in order:
                total ^= step
            require(total == outside, "wrong total")
            verified.add(points)
    require(len(verified) == 63 * 32, "wrong number of 32-element sets")
    print("F_2^6: 2016 distinct size-32 hyperplane-plus-one sets checked; each contains its sum.")


def verify(layers):
    require(len(layers) == 16, "expected layers 0 through 15")
    previous = []
    total_extensions = 0
    total_representatives = 0
    for size, layer in enumerate(layers):
        rows, extensions = layer
        representatives = []
        for points, order, complement_order in rows:
            point_set = frozenset(points)
            require(len(points) == len(point_set) == size and point_set <= POINTS,
                    f"wrong set at size {size}")
            check_order(point_set, order)
            check_order(POINTS - point_set, complement_order)
            representatives.append(point_set)
        require(len(set(representatives)) == len(representatives), "repeated set")
        if size == 0:
            require(representatives == [frozenset()] and not extensions, "wrong base case")
        expected = {(parent, point) for parent, points in enumerate(previous)
                    for point in POINTS - points}
        for parent, point, target, columns in extensions:
            require((parent, point) in expected, "unexpected or duplicate extension")
            expected.remove((parent, point))
            require(0 <= target < len(representatives), "wrong target index")
            image = transformations(columns)
            translated = {image[value] for value in chain(previous[parent], (point,))}
            require(translated == representatives[target], "wrong extension image")
        require(not expected, f"missing extensions at size {size}")
        print(f"sizes {size:2} and {31-size:2}: {len(representatives):3} representatives each, "
              f"{len(extensions):4} extensions checked")
        previous = representatives
        total_extensions += len(extensions)
        total_representatives += len(representatives)
    print(f"PASS: {2 * total_representatives} orderings and {total_extensions} extensions. "
          f"All {2**31:,} subsets of F_2^5 \\ {{0}} covered by induction and complementation.")


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[1] / "certificates" / "binary_five.json"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?", default=default)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="ascii"))
    verify(certificate)
    verify_one_outside(certificate[0][0][0][2])
    count_nonzero_sum_inside()
