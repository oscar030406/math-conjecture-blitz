"""Check all full-contraction-rank cubic tensors for a spectral pair of order 64."""

import argparse
from collections import Counter
from functools import reduce
from itertools import combinations
from math import isqrt
from operator import xor
import os
from pathlib import Path
from random import Random
import shutil
import subprocess
import tempfile

from verify import require


HERE = Path(__file__).resolve().parent
MONOMIALS = [1 << i for i in range(9)] + [
    (1 << i) | (1 << j) for i, j in combinations(range(9), 2)]
ROWS = [sum((x & m == m) << i for i, m in enumerate(MONOMIALS)) for x in range(512)]


def insert(pivots, word):
    while word:
        leading = word.bit_length() - 1
        if leading not in pivots:
            pivots[leading] = word
            return True
        word ^= pivots[leading]
    return False


def polar_matrices(terms, n):
    matrices = [[0] * n for _ in range(n)]
    for a, b, c in terms:
        for i, j, k in ((a, b, c), (b, c, a), (c, a, b)):
            matrices[i][j] ^= 1 << k
            matrices[i][k] ^= 1 << j
    return matrices


def natural_coordinates(terms):
    """Restrict to a coordinate complement of the radical of the trilinear form."""
    pivots = {}
    selected = {}
    for i, matrix in enumerate(polar_matrices(terms, 10)):
        packed = sum(row << (10 * j) for j, row in enumerate(matrix))
        if insert(pivots, packed):
            selected[i] = len(selected)
    return len(selected), [tuple(selected[i] for i in triple) for triple in terms
                           if all(i in selected for i in triple)]


def contraction_ranks(terms):
    matrices = [tuple([0] * 9)]
    for matrix in polar_matrices(terms, 9):
        matrices += [tuple(a ^ b for a, b in zip(row, matrix)) for row in matrices]
    ranks = []
    for matrix in matrices:
        pivots = {}
        for row in matrix:
            insert(pivots, row)
        ranks.append(len(pivots))
    return ranks


def monomial_masks(terms):
    return [sum(1 << j for j in triple) for triple in terms]


def cubic_truth(terms):
    masks = monomial_masks(terms)
    return [sum(x & m == m for m in masks) % 2 for x in range(512)]


def compare_source(path, words):
    with path.open("rb") as stream:
        header = stream.read(10)
        require(header[:8] == bytes((147, 78, 85, 77, 80, 89, 1, 0)), "NumPy version")
        stream.read(int.from_bytes(header[8:10], "little"))
        require(stream.read(16 * len(words)) == b"".join(w.to_bytes(16, "little") for w in words),
                "Catalogue rows differ from the supplied BCF10 file")


def screen(forms):
    lines = (HERE / "cubic_catalogue.txt").read_text(encoding="ascii").splitlines()
    words = [int(line, 16) for line in lines if line and not line.startswith("#")]
    require(len(words) == 348, "Catalogue row count")
    if forms:
        compare_source(forms, words)
    triples = list(combinations(range(10), 3))
    stages = Counter()
    survivors = {}
    for label, word in enumerate(words, 1):
        terms10 = [triple for j, triple in enumerate(triples) if word & (1 << j)]
        dimension, terms = natural_coordinates(terms10)
        if dimension != 9:
            continue
        ranks = contraction_ranks(terms)
        require(ranks.count(0) == 1, "Contraction map has a radical")
        weights = [16 >> (r // 2) for r in ranks]
        total = sum(weights)
        minimum = 4 * ((512 - isqrt(32 * total) + 7) // 8)
        if total < 1024:
            stages["gauss"] += 1
        elif total - sum(sorted(weights[1:])[:minimum]) < 1024:
            stages["weight"] += 1
        else:
            survivors[label] = terms, weights, minimum
    require(stages == {"gauss": 268, "weight": 39}, "Contraction census")
    require(set(survivors) == {32,33,34,37,38,41,46,52,55,64}, "Remaining orbits")
    print("317 types of natural dimension nine: 268 have Omega < 1024, 39 fail the weight "
          "subtraction, and the 10 rows of Table 10 remain.", flush=True)
    return survivors


PARITY_FLATS = {46: (32, 0), 52: (30, 16), 64: (38, 16)}


def parity_flats(survivors, k=2):
    """Count affine three-flats on which q must differ from b, each h in at most |w_h - k|."""
    for label, expected in PARITY_FLATS.items():
        terms, weights, minimum = survivors[label]
        cubic = cubic_truth(terms)
        target = [int(w < k) for w in weights]
        allowance = [abs(w - k) for w in weights]
        allowance[0] = 0
        margin = sum(weights) - k * minimum + sum(max(k - w, 0) for w in weights) - 1024
        eligible = [h for h in range(1, 512) if allowance[h]]
        flats = 0
        for x, y, z in combinations(eligible, 3):
            w = x ^ y ^ z
            if w <= z or not (allowance[x] and allowance[y] and allowance[z] and allowance[w]):
                continue
            for h in eligible:
                if h <= w:
                    continue
                flat = (x, y, z, w, h, x ^ y ^ h, x ^ z ^ h, y ^ z ^ h)
                if any(a >= b for a, b in zip(flat, flat[1:])) or not all(allowance[v] for v in flat):
                    continue
                if sum(cubic[v] ^ target[v] for v in flat) % 2:
                    require(reduce(xor, (ROWS[v] for v in flat), 0) == 0,
                            "A flat fails to annihilate a quadratic coordinate")
                    for v in flat:
                        allowance[v] -= 1
                    flats += 1
                    if not (allowance[x] and allowance[y] and allowance[z] and allowance[w]):
                        break
        require((flats, margin) == expected and flats > margin, "Parity flats")
        print(f"Row {label}: {flats} parity flats exceed the margin {margin}.", flush=True)


def solve(rows):
    """Particular solution and a nullspace basis for affine equations on 45 bits."""
    pivots = {}
    for word, value in rows:
        while word:
            i = word.bit_length() - 1
            if i not in pivots:
                pivots[i] = word, value
                break
            row, bit = pivots[i]
            word ^= row
            value ^= bit
        require(word or not value, "Inconsistent Boolean interpolation")
    def complete(coefficients, homogeneous):
        for i, (word, rhs) in sorted(pivots.items()):
            target = 0 if homogeneous else rhs
            if (coefficients & word).bit_count() % 2 != target:
                coefficients ^= 1 << i
        return coefficients
    return (complete(0, False),
            [complete(1 << i, True) for i in range(45) if i not in pivots])


def evaluate(coefficients, rows):
    return sum(((coefficients & word).bit_count() % 2) << j for j, word in enumerate(rows))


def corrected_cubics(terms, weights):
    truth = cubic_truth(terms)
    cubic = sum(value << x for x, value in enumerate(truth))
    low = [x for x in range(1, 512) if weights[x] > 2]
    rows = [ROWS[x] for x in low]
    low_cubic = sum(truth[x] << j for j, x in enumerate(low))
    rank_two = sum((weights[x] == 8) << j for j, x in enumerate(low))
    require(len(low) == 127 and rank_two.bit_count() == 19, "Low contraction ranks")
    pending = list(range(len(low)))
    order = Random(49)
    for _ in range(4):
        order.shuffle(pending)
        pivots = {}
        basis = [j for j in pending if insert(pivots, rows[j])]
        require(len(basis) == 28, "Information set rank")
        pending = [j for j in pending if j not in basis]
        base, _ = solve((rows[j], truth[low[j]]) for j in basis)
        pattern = low_cubic ^ evaluate(base, rows)
        changes = [evaluate(solve((rows[j], j == k) for j in basis)[0], rows) for k in basis]
        allowed = set()
        for n in range(6):
            for flips in combinations(changes, n):
                candidate = reduce(xor, flips, pattern)
                if candidate.bit_count() + 2 * (candidate & rank_two).bit_count() <= 20:
                    allowed.add(candidate)
        require(allowed == {0}, "Nonzero admissible low-rank pattern")
    base, kernel = solve((ROWS[x], truth[x]) for x in low)
    require(len(kernel) == 17, "Dimension of unrestricted corrections")
    candidates = [cubic ^ evaluate(base, ROWS)]
    for vector in kernel:
        direction = evaluate(vector, ROWS)
        candidates += [q ^ direction for q in candidates]
    usable = [q for q in candidates if q.bit_count() <= 172]
    require(len(usable) == len(set(usable)) == 1536 and all(q.bit_count() == 160 for q in usable),
            "Cubic correction census")
    return usable


def compile_check(name, directory):
    compiler = os.environ.get("CXX") or shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise SystemExit("Set CXX to a C++20 compiler.")
    binary = directory / (name + (".exe" if os.name == "nt" else ""))
    flags = ["-O2", "-std=c++20"]
    if os.name == "nt":
        flags.append("-static")
    subprocess.run([compiler, *flags, str(HERE / (name + ".cpp")), "-o", str(binary)], check=True)
    return str(binary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forms", type=Path, help="compare the 348 stored rows with the authors' forms.npy")
    parser.add_argument("--rank-six", action="store_true", help="check the six-dimensional radical quotient")
    args = parser.parse_args()
    if args.rank_six:
        with tempfile.TemporaryDirectory(prefix="fuglede-six-") as tmp:
            subprocess.run([compile_check("rank_six", Path(tmp))], check=True)
        return
    survivors = screen(args.forms)
    parity_flats(survivors)
    with tempfile.TemporaryDirectory(prefix="fuglede-cubic-") as tmp:
        directory = Path(tmp)
        fibers = compile_check("critical_fibers", directory)
        for label in (37, 41):
            terms, weights, _ = survivors[label]
            tables = corrected_cubics(terms, weights)
            path = directory / f"{label}.bin"
            path.write_bytes(b"".join(q.to_bytes(64, "little") for q in tables))
            print(f"Row {label}: four disjoint bases of a row space of rank 28, 1536 truth tables.",
                  flush=True)
            subprocess.run([fibers, str(path), *map(str, monomial_masks(terms))], check=True)
        subprocess.run([compile_check("rank55_layers", directory)], check=True)


if __name__ == "__main__":
    main()
