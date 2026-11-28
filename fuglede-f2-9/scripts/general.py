"""Verify the 37-character projection theorem and the finite part of binary dimension nine."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile

from cubic_orbits import HERE, compile_check, insert
from quotient_cubics import classify, linear_value, orthogonal_basis
from rank_five import transform
from verify import dot, require


def has_clique(neighbors, candidates, needed):
    """Color the candidate graph greedily; each color contributes at most one vertex."""
    if needed <= 1:
        return needed == 0 or bool(candidates)
    order, bounds = [], []
    left, color = candidates, 0
    while left:
        color += 1
        available = left
        while available:
            bit = available & -available
            x = bit.bit_length() - 1
            order.append(x)
            bounds.append(color)
            left ^= bit
            available &= ~(bit | neighbors[x])
    for x, bound in zip(reversed(order), reversed(bounds)):
        if bound < needed:
            return False
        if has_clique(neighbors, candidates & neighbors[x], needed - 1):
            return True
        candidates ^= 1 << x
    return False


def check_bound(support, subspace, bound):
    n = len(subspace)
    require(len(set(subspace)) == n, "The specified subspace has dependent generators")
    neighbors = [sum(1 << j for j, y in enumerate(subspace)
                     if i != j and x ^ y not in support) for i, x in enumerate(subspace)]
    # Every clique translates to one containing zero.
    require(not has_clique(neighbors, neighbors[0], bound), "The proposed local bound is too small")
    require(has_clique(neighbors, neighbors[0], bound - 1), "The stated local maximum is not attained")


def five_points(support):
    for a, b in combinations(sorted(support), 2):
        if a ^ b not in support:
            continue
        neighbors = [c for c in support if c > b and a ^ c in support and b ^ c in support]
        if any(c ^ e in support for c, e in combinations(neighbors, 2)):
            return True
    return False


def input_for_core(core, dimension, automorphisms):
    points = [x for x in range(128) if x % (1 << dimension) in core]
    require(len(points) == 64, "The cylinder must contain 64 points")
    affine = [(1 << 64) - 1] + [sum((x >> i & 1) << j for j, x in enumerate(points)) for i in range(7)]
    quadratics, extended = {}, {}
    for i, u in enumerate(affine):
        insert(extended, u)
        for v in affine[:i + 1]:
            insert(quadratics, u & v)
    require(len(extended) == 8 and all(dot(c, a) == 0 for c in affine for a in quadratics.values()),
            "The affine evaluation code must be full and orthogonal to its square")
    free = [v for v in orthogonal_basis(quadratics, 64) if insert(extended, v)]
    require(len(free) == 64 - len(quadratics) - 8, "Dimension of the code extension quotient")

    # Add verified affine maps on the core, and shears and translations of the period directions.
    units = [1 << i for i in range(7)]
    maps = [(shift, columns + units[dimension:]) for shift, *columns in automorphisms]
    for i in range(dimension, 7):
        maps.append((1 << i, units))
        for j in range(7):
            if i != j:
                columns = units.copy()
                columns[j] ^= 1 << i
                maps.append((0, columns))
    permutations = []
    for shift, columns in maps:
        image = [shift ^ linear_value(columns, x) for x in range(128)]
        require(set(image) == set(range(128)) and {image[x] for x in points} == set(points),
                "A claimed affine generator does not preserve the cylinder")
        permutations.append([points.index(image[x]) for x in points])
    numbers = [len(free), len(maps), *points, *affine, *free]
    for perm in permutations:
        numbers.extend(perm)
    return points, " ".join(map(str, numbers))


def verify_lifts(model, core, executable):
    d = model["dimension"]
    points, data = input_for_core(core, d, model["automorphisms"])
    output = subprocess.run([executable], input=data, text=True, capture_output=True)
    require(output.returncode == 0, f"Lift enumeration failed: {output.stderr}")
    lines = [list(map(int, line.split())) for line in output.stdout.splitlines()]
    counts, orbits = lines[0], lines[1:]
    require(counts + [len(orbits)] == model["census"], "Extension census")
    require(sum(size for _, size in orbits) == counts[3] and sum(counts[1:]) == counts[0],
            "The counts do not partition all admissible words")
    bounds = {int(word): (basis, bound) for word, basis, bound in model["local_bounds"]}
    residual = 0
    for word, _ in orbits:
        q = {x | ((word >> j & 1) << 7) for j, x in enumerate(points)}
        walsh = transform([int(y in q) for y in range(256)])
        require(all(v % 16 == 0 for v in walsh), "A graph is not triply even")
        support = {y for y in range(1, 256) if walsh[y]}
        if five_points(support):
            continue
        require(word in bounds, "A graph without a five-clique needs a local bound")
        basis, bound = bounds.pop(word)
        subspace = [linear_value(basis, x) for x in range(1 << len(basis))]
        require(all(0 <= v < 256 for v in subspace), "A subspace is outside the eight-dimensional quotient")
        check_bound(support, subspace, bound)
        require(bound * (256 // len(subspace)) <= 36, "Local bound exceeds 36 globally")
        residual += 1
    require(not bounds, "Unused terminal certificate")
    print(f"Image {model['points'][2:]}: {counts[0]:,} valid words, {counts[3]:,} remaining, "
          f"{len(orbits)} orbits, {residual} bounds from Table 5.", flush=True)
    return counts[3], len(orbits), residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forms", type=Path, help="compare the trilinear catalogue with the BCF10 forms.npy")
    args = parser.parse_args()
    models = json.loads((HERE / "quotient_models.json").read_text(encoding="utf-8"))
    classify(models, args.forms)
    words = total = local = small = 0
    with tempfile.TemporaryDirectory(prefix="fuglede-projections-") as directory:
        executable = compile_check("quotient_lifts", Path(directory))
        for model in models:
            d = model["dimension"]
            mask = int(model["points"], 16)
            core = {x for x in range(1 << d) if mask >> x & 1}
            walsh = transform([int(x in core) for x in range(1 << d)])
            support = {x for x, w in enumerate(walsh) if x and w}
            core_max = model["orthogonal_limit"] // (128 >> d)
            check_bound(support, list(range(1 << d)), core_max)
            if model["orthogonal_limit"] == 16:
                print(f"Image {model['points'][2:]}: at most four orthogonal characters on B_0 "
                      "(Lemma 4.2).", flush=True)
                small += 1
                continue
            w, n, r = verify_lifts(model, core, executable)
            words += w
            total += n
            local += r
    require((small, words, total, local) == (2, 220029, 157, 13), "Final affine core or graph coverage")
    print("157 orbits of 220,029 words: Lemma 6.1 settles 144 and Table 5 settles 13. "
          "No graph admits more than 36 mutually orthogonal characters.")


if __name__ == "__main__":
    main()
