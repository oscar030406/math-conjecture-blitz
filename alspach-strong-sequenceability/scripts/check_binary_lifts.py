"""Check the pair insertions for sizes 26 through 43 in the six-dimensional binary group."""

import argparse
from functools import reduce
from itertools import accumulate
import json
from math import comb
from operator import xor
from pathlib import Path
import subprocess

from binary_five_verify import POINTS, verify


def mask(points):
    return sum(1 << point for point in points)


def open_paths(layers):
    """Each entry is a representative step set and the vertices of its certified open path."""
    paths = [[] for _ in range(32)]
    for rows, _ in layers:
        for points, order, complement_order in rows:
            singles = frozenset(points)
            for steps, path in ((singles, order), (POINTS - singles, complement_order)):
                if reduce(xor, steps, 0):
                    vertices = tuple(accumulate(path, xor, initial=0))
                    if len(set(vertices)) != len(steps) + 1:
                        raise ValueError("repeated vertex in a certified open path")
                    paths[len(steps)].append((mask(steps), mask(vertices)))
    return paths


def run(executable):
    certificate = Path(__file__).resolve().parents[1] / "certificates" / "binary_five.json"
    layers = json.loads(certificate.read_text(encoding="ascii"))
    verify(layers)
    paths = open_paths(layers)
    grand_total = explicit = 0
    for n in range(26, 44):
        total = matched = 0
        for delta in (0, 1):
            # There are 62 choices other than zero and the nonzero total.
            for t in range(comb(n, 2) // 62 + 1):
                length = n - 2*t - delta
                if not 0 <= length <= 31 or t > 31 - length:
                    continue
                rows = paths[length]
                expected = len(rows) * comb(31 - length, t)
                total += expected
                vertices = length + 1
                if vertices > 4*(t-1) and (delta == 0 or vertices > 2*t):
                    continue
                data = "".join(f"{steps} {visited}\n" for steps, visited in rows)
                result = subprocess.run([str(executable), str(length), str(delta), str(t)],
                                        input=data, text=True, stdout=subprocess.PIPE, check=True)
                count = int(result.stdout)
                if count != expected:
                    raise ValueError(f"size {n}, delta {delta}, pairs {t}: {count} != {expected}")
                matched += count
        print(f"size={n} cases={total} explicit={matched}", flush=True)
        grand_total += total
        explicit += matched
    print(f"PASS: {grand_total} cases, {explicit} explicit matchings, "
          f"{grand_total - explicit} covered by the greedy bound.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, required=True, help="compiled check_binary_lifts.cpp")
    run(parser.parse_args().exe.resolve())
