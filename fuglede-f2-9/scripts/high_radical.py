"""Check contraction ranks seven and eight with weighted Walsh bounds and affine slices."""

import argparse
from itertools import combinations
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

from cubic_orbits import (HERE, compare_source, compile_check, contraction_ranks,
                          cubic_truth, monomial_masks, natural_coordinates)
from rank_five import transform
from verify import require


# Number of full assignments, viable assignments, strict majorities, small models, grids.
CENSUS = {
    (7, 0): (645120, 0, 0, 0, 0),
    (9, 0): (809728, 56320, 56064, 0, 256),
    (10, 0): (288, 288, 0, 288, 0),
    (11, 0): (76800, 28416, 28416, 0, 0),
    (12, 0): (43008, 0, 0, 0, 0),
    (13, 0): (23296, 1024, 1024, 0, 0),
    (16, 0): (256, 256, 256, 0, 0),
    (18, 0): (0, 0, 0, 0, 0),
    (12, 1): (2048, 0, 0, 0, 0),
    (13, 4): (2048, 0, 0, 0, 0),
}


def weighted_bound(weights, truth, domain, image_size):
    # Numerical order on a linear subspace identifies it linearly with binary coordinates.
    signed = [weights[h] * (-1 if truth[h] else 1) for h in domain]
    bias_squared = 0
    for h in range(len(signed)):
        derivative = [v * signed[h ^ x] for x, v in enumerate(signed)]
        bias_squared += max(map(abs, transform(derivative)))
    return image_size * (sum(weights[h] for h in domain) + isqrt(bias_squared)) // 32


def surviving_models(words):
    triples = list(combinations(range(10), 3))
    models = {}
    covered_rows = set()
    for row, word in enumerate(words, 1):
        d, terms = natural_coordinates([t for j, t in enumerate(triples) if word >> j & 1])
        if d not in (7, 8):
            continue
        covered_rows.add(row)
        if row == 6:
            require(d == 7 and monomial_masks(terms) == [7, 25, 97], "Linear-factor case")
            continue
        size = 1 << d
        weights = [16 >> (r // 2) for r in contraction_ranks(terms)[:size]]
        truth = cubic_truth(terms)
        total = sum(weights)
        threshold = 17 if d == 7 else 38
        if weighted_bound(weights, truth, range(size), 1) >= threshold:
            models[row, 0] = d, threshold, terms
        hyperplanes = [total]
        threshold = 38 if d == 7 else 64
        for line in range(1, size):
            domain = [h for h in range(size) if (h & line).bit_count() % 2 == 0]
            part = sum(weights[h] for h in domain)
            hyperplanes.append(part)
            if part >= 8 * threshold and weighted_bound(weights, truth, domain, 2) >= threshold:
                models[row, line] = d, threshold, terms
        if d == 7:
            for a, b in combinations(range(1, size), 2):
                if b < a ^ b:
                    common = (hyperplanes[a] + hyperplanes[b] + hyperplanes[a ^ b] - total) // 2
                    require(common < 256, "Unresolved image plane")
    require(covered_rows == set(range(6, 32)), "Rows of contraction rank seven or eight")
    require(models.keys() == CENSUS.keys(), "Initial rank-seven and rank-eight bounds")
    return models


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forms", type=Path, help="compare with the original BCF10 forms.npy")
    args = parser.parse_args()
    words = [int(row, 16) for row in (HERE / "cubic_catalogue.txt").read_text().splitlines()
             if row and not row.startswith("#")]
    require(len(words) == 348, "BCF10 row count")
    if args.forms:
        compare_source(args.forms, words)
    models = surviving_models(words)
    with tempfile.TemporaryDirectory(prefix="fuglede-slices-") as tmp:
        program = compile_check("critical_slices", Path(tmp))
        for (row, line), (d, threshold, terms) in models.items():
            print(f"Table 8, row {row}, generator {line}:", flush=True)
            inputs = [d, line, threshold, *CENSUS[row, line], *monomial_masks(terms)]
            subprocess.run([program, *map(str, inputs)], check=True)
    print("All critical models covered for contraction ranks seven and eight.")


if __name__ == "__main__":
    main()
