"""Shared bit helpers, and checks of the two published examples used in the paper.

Without options, the script rebuilds the example of arXiv:2610.42005 from its published layer
table and checks its complements, cubic tensor and critical map (Example 2.8 and Section 9.3).
The options compare with the authors' ancillary files.
"""

import argparse
from itertools import combinations
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dot(x, y):
    return (x & y).bit_count() % 2


def walsh(points, u):
    return sum(1 - 2 * dot(x, u) for x in points)


def span(basis):
    points = {0}
    for vector in basis:
        points |= {p ^ vector for p in points}
    return points


def mask(points):
    return sum(1 << x for x in points)


def cliques(candidates, allowed, size):
    """Increasing lists. Pair differences, including differences from zero, must be allowed."""
    if size == 0:
        yield ()
        return
    for index, x in enumerate(candidates):
        if len(candidates) - index < size:
            break
        neighbors = [y for y in candidates[index + 1:] if (x ^ y) in allowed]
        for tail in cliques(neighbors, allowed, size - 1):
            yield (x,) + tail


def control(attachment):
    # Table 1 of arXiv:2610.42005. Construct offline, or compare with the original point lists.
    bases = [(7, 28, 42), (11, 28, 37), (21, 26, 35),
             (14, 19, 41), (22, 25, 37), (13, 19, 38)]
    sequence = (0, 1, 2, 3, 4, 5, 0, 3)
    domain = {x + 64*y for y, i in enumerate(sequence) for x in span(bases[i])}
    circuit = {0, 1, 2, 4, 8, 16, 32, 63}
    spectrum = {x + 64*y for x in circuit for y in range(8)}
    if attachment:
        data = json.loads(Path(attachment).read_text(encoding="utf-8"))
        require(set(data["E"]) == domain and set(data["Lambda"]) == spectrum,
                "Attachment and published layer table disagree")
    require(len(domain) == len(spectrum) == 64, "Control cardinalities")
    orthogonal = sum(walsh(domain, a ^ b) == 0 for a, b in combinations(spectrum, 2))
    holes = set(range(512)) - {a ^ b for a in domain for b in domain}
    normalized = [{0, *c} for c in cliques(sorted(holes), holes, 7)]
    linear = sum(all((x ^ y) in t for x in t for y in t) for t in normalized)
    total = len(normalized) * 512 // 8
    require((orthogonal, len(holes), len(normalized), linear, total) == (2016, 28, 8, 0, 512),
            "Failed the nonlinear control")
    coordinate_basis = (1, 20, 34, 11, 22, 39, 64, 128, 256)
    require(len(span(coordinate_basis)) == 512, "Cubic coordinate basis")
    terms = {triple for triple in combinations(range(9), 3)
             if sum(all(dot(coordinate_basis[i], x) for i in triple) for x in domain) % 2}
    require(terms == {(0, 1, 2), (3, 4, 5)}, "Cubic tensor of the published control")
    zeros = set()
    for bits in range(512):
        x1, x2, x3, x4, x5, x6 = (bits >> i & 1 for i in range(6))
        critical = (x2 & x3 ^ x2 ^ x3 ^ x5 ^ x6, x1 & x3 ^ x6, x1 & x2 ^ x2 ^ x4 ^ x5,
                    x5 & x6, x4 & x6, x4 & x5 ^ x4)
        if not any(critical):
            point = 0
            for i, f in enumerate(coordinate_basis):
                if bits >> i & 1:
                    point ^= f
            zeros.add(point)
    require(zeros == spectrum, "The critical map of Example 2.8 does not vanish exactly on X")
    print(f"Example 2.8: all {orthogonal} pairs of the spectrum are orthogonal, "
          f"{total} complements, {linear} of them subspaces.")
    print("Example 2.8: cubic 123 + 456, contraction rank six, G vanishes exactly on X.")


def triply_even_pair(path):
    # Example 3.3: the authors' 64-point pair with both members triply even.
    pair = json.loads(Path(path).read_text(encoding="utf-8"))
    points, spectrum = set(pair["E"]), set(pair["Lambda"])
    require(len(points) == len(spectrum) == 64, "Pair cardinalities")
    require(all(walsh(points, a ^ b) == 0 for a, b in combinations(spectrum, 2)),
            "Orthogonal spectrum")
    require(all(walsh(points, u) % 16 == 0 for u in range(512)), "Triply even point set")
    require([walsh(spectrum, u) for u in (14, 98, 14 ^ 98)] == [48, -16, -16],
            "Walsh values at 14, 98 and 108")
    shifts = span((14, 98, 290))
    require(len({x ^ t for x in points for t in shifts}) == 512, "Three-space complement")
    print("Example 3.3: the span of 14, 98 and 290 gives all 512 points by unique sums.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--example-json", help="compare with the authors' example.json")
    parser.add_argument("--pair-json", help="check Example 3.3 with the authors' "
                        "triply_even_both_fully_filtered_stress.json")
    args = parser.parse_args()
    control(args.example_json)
    if args.pair_json:
        triply_even_pair(args.pair_json)
