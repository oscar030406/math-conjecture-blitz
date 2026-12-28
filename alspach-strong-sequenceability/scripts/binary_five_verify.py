"""Verify a complete strong sequencing certificate for F_2^5."""

import argparse
from itertools import chain
import json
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
