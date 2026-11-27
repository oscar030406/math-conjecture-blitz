"""Check the quotient coverage and all remaining integer coefficients for ten elements."""

import argparse
import math
import re
import subprocess
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

from index_two_coefficients import coefficient, slots
from primary_coefficients import coefficients as primary_coefficients

QUOTIENTS = (
    (2,),
    (3,),
    (4,),
    (2, 2),
    (5,),
    (6,),
    (7,),
    (8,),
    (2, 4),
    (2, 2, 2),
    (9,),
    (3, 3),
    (11,),
    (12,),
    (2, 6),
    (13,),
    (17,),
    (19,),
)
DATA = (
    Path(__file__).resolve().parents[1] / "certificates" / "ten-fiber-coefficients.txt"
)
GROUP = r"([1-9]\d*(?:,[1-9]\d*)*)"
OPEN = re.compile(rf"OPEN H={GROUP} counts=(\d+(?:,\d+)*)")
COVERED = re.compile(
    rf"COVERED H={GROUP} representatives=(\d+) weight=(\d+) small=(\d+) "
    r"path=(\d+) greedy=(\d+) deep_path=(\d+) fibers=(\d+) open=(\d+)"
)


def integers(csv):
    return tuple(map(int, csv.split(",")))


@cache
def addition_table(group):
    def add(a, b):
        total, place = 0, 1
        for radix in group:
            a, x = divmod(a, radix)
            b, y = divmod(b, radix)
            total += ((x + y) % radix) * place
            place *= radix
        return total

    points = range(math.prod(group))
    return tuple(tuple(add(a, b) for b in points) for a in points)


def generating_count(group):
    """Count size-ten multisets generating H, before identifying automorphism orbits."""
    add = addition_table(group)
    subgroups = {frozenset({0})}
    for generator in range(1, len(add)):
        cyclic = {0}
        x = generator
        while x != 0:
            cyclic.add(x)
            x = add[x][generator]
        subgroups.update(
            frozenset(add[a][b] for a in subgroup for b in cyclic)
            for subgroup in tuple(subgroups)
        )
    counts = {}
    for subgroup in sorted(subgroups, key=len):
        counts[subgroup] = math.comb(len(subgroup) + 9, 10) - sum(
            n for smaller, n in counts.items() if smaller < subgroup
        )
    return counts[frozenset(range(len(add)))]


def scan(binary):
    run = subprocess.run(
        [str(binary.resolve())], check=True, stdout=subprocess.PIPE, text=True
    )
    open_profiles = set()
    covered = {}
    for line in run.stdout.splitlines():
        if match := OPEN.fullmatch(line):
            group, profile = map(integers, match.groups())
            key = group, profile
            if (
                group not in QUOTIENTS
                or len(profile) != math.prod(group)
                or sum(profile) != 10
                or key in open_profiles
            ):
                raise ValueError(f"invalid or duplicate OPEN line: {line}")
            open_profiles.add(key)
        elif match := COVERED.fullmatch(line):
            group = integers(match[1])
            representatives, weight, *categories = map(int, match.groups()[1:])
            if (
                group not in QUOTIENTS
                or group in covered
                or representatives != sum(categories)
                or not 0 < representatives <= weight
                or weight != generating_count(group)
            ):
                raise ValueError(f"invalid quotient coverage: {line}")
            covered[group] = categories[-1]
            print(line)
        else:
            raise ValueError(f"unrecognized scanner output: {line}")
    residual_counts = Counter(group for group, _ in open_profiles)
    if set(covered) != set(QUOTIENTS) or any(
        n != residual_counts[h] for h, n in covered.items()
    ):
        raise ValueError("incomplete COVERED summaries or inconsistent OPEN counts")
    return open_profiles


@cache
def uncolored_ten():
    return primary_coefficients(10)


def check_coefficients(open_profiles):
    values = defaultdict(list)
    for line in DATA.read_text(encoding="utf8").splitlines():
        if not line or line.startswith("#"):
            continue
        (
            group_text,
            counts_text,
            word_text,
            fixed_text,
            multiplier_text,
            coefficient_text,
        ) = line.split()
        group, counts = integers(group_text), integers(counts_text)
        if (group, counts) not in open_profiles:
            raise ValueError(f"coefficient row outside the scanner residuals: {line}")
        fixed, multiplier = slots(fixed_text), slots(multiplier_text)
        if (
            len(set(fixed)) != len(fixed)
            or any(i >= 10 for i in fixed + multiplier)
            or set(fixed).intersection(multiplier)
        ):
            raise ValueError(f"invalid fixed slots or multiplier: {line}")
        if word_text == "uncolored":
            if max(counts) != 10 or fixed or len(multiplier) != 1:
                raise ValueError(f"invalid one-fiber certificate: {line}")
            value = uncolored_ten()[multiplier[0]]
        else:
            word = tuple(map(int, word_text))
            if (
                len(word) != 10
                or tuple(word.count(h) for h in range(len(counts))) != counts
            ):
                raise ValueError(f"word has the wrong multiplicities: {line}")
            add = addition_table(group)
            prefixes = [0]
            for h in word:
                prefixes.append(add[prefixes[-1]][h])
            value = coefficient(word, fixed, multiplier, prefixes)
        if value == 0 or value != int(coefficient_text):
            raise ArithmeticError(f"computed {value} for {line}")
        values[group, counts].append(value)
    if (
        set(values) != open_profiles
        or len(values) != 43
        or sum(len(row) for row in values.values()) != 51
    ):
        raise ValueError(
            "the table must cover all 43 residual profiles with 51 coefficients"
        )
    for (group, counts), row in values.items():
        divisor = math.gcd(*row)
        for p in range(23, 521 // math.prod(group) + 1):
            if all(p % q for q in range(2, math.isqrt(p) + 1)) and divisor % p == 0:
                raise ArithmeticError(f"H={group}, counts={counts}, no unit modulo {p}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--binary",
        type=Path,
        required=True,
        help="compiled ten_quotient_profiles executable",
    )
    args = parser.parse_args()
    check_coefficients(scan(args.binary))
    print("PASS: 18 quotients, 43 residual profiles, 51 integer coefficients")
