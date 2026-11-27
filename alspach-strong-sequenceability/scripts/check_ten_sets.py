"""Check quotient coverage and residual coefficients at sizes ten through twelve."""

import argparse
import math
import re
import subprocess
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

from index_two_coefficients import coefficient, slots
from primary_coefficients import coefficients as primary_coefficients

SMALL = ((2,), (3,), (4,), (2, 2), (6,), (8,), (2, 4), (2, 2, 2))
PRIME_KERNEL_QUOTIENTS = {10: SMALL[:5], 11: SMALL[1:], 12: SMALL[1:]}
COMMON = ((5,), (7,), (9,), (3, 3), (11,), (12,), (2, 6), (13,), (17,), (19,))
LARGER = ((16,), (2, 8), (4, 4), (2, 2, 4), (2, 2, 2, 2), (23,), (29,), (31,))
EXTRA = {10: SMALL[5:], 11: LARGER, 12: LARGER}
CERTIFICATES = Path(__file__).resolve().parents[1] / "certificates"
uncolored = cache(primary_coefficients)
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


def generating_count(group, size):
    """Count multisets generating H before identifying automorphism orbits."""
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
        counts[subgroup] = math.comb(len(subgroup) + size - 1, size) - sum(
            n for smaller, n in counts.items() if smaller < subgroup
        )
    return counts[frozenset(range(len(add)))]


def scan(binary, size):
    run = subprocess.run(
        [str(binary.resolve())], check=True, stdout=subprocess.PIPE, text=True
    )
    quotients = PRIME_KERNEL_QUOTIENTS[size] + COMMON + EXTRA[size]
    open_profiles = set()
    covered = {}
    for line in run.stdout.splitlines():
        if match := OPEN.fullmatch(line):
            group, profile = map(integers, match.groups())
            key = group, profile
            if (
                group not in PRIME_KERNEL_QUOTIENTS[size]
                or len(profile) != math.prod(group)
                or sum(profile) != size
                or key in open_profiles
            ):
                raise ValueError(f"invalid or duplicate OPEN line: {line}")
            open_profiles.add(key)
        elif match := COVERED.fullmatch(line):
            group = integers(match[1])
            representatives, weight, *categories = map(int, match.groups()[1:])
            if (
                group not in quotients
                or group in covered
                or representatives != sum(categories)
                or not 0 < representatives <= weight
                or weight != generating_count(group, size)
            ):
                raise ValueError(f"invalid quotient coverage: {line}")
            covered[group] = categories[-1]
            print(line)
        else:
            raise ValueError(f"unrecognized scanner output: {line}")
    residual_counts = Counter(group for group, _ in open_profiles)
    if set(covered) != set(quotients) or any(
        n != residual_counts[h] for h, n in covered.items()
    ):
        raise ValueError("incomplete COVERED summaries or inconsistent OPEN counts")
    return open_profiles


def check_coefficients(open_profiles, size):
    if size == 10:
        name, least_prime, group_bound = "ten", 23, 521
    elif size == 11:
        name, least_prime, group_bound = "eleven", 37, 1458
    else:
        name, least_prime, group_bound = "twelve", 47, 3645
    values = defaultdict(list)
    data = CERTIFICATES / f"{name}-fiber-coefficients.txt"
    for line in data.read_text(encoding="utf8").splitlines():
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
            or any(i >= size for i in fixed + multiplier)
            or set(fixed).intersection(multiplier)
        ):
            raise ValueError(f"invalid fixed slots or multiplier: {line}")
        if word_text == "uncolored":
            if max(counts) != size or fixed or len(multiplier) != 1:
                raise ValueError(f"invalid one-fiber certificate: {line}")
            value = uncolored(size)[multiplier[0]]
        else:
            word = tuple(map(int, word_text))
            if (
                len(word) != size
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
    if set(values) != open_profiles:
        raise ValueError("the coefficient table does not cover the scanner residuals")
    for (group, counts), row in values.items():
        divisor = math.gcd(*row)
        for p in range(least_prime, group_bound // math.prod(group) + 1):
            if all(p % q for q in range(2, math.isqrt(p) + 1)) and divisor % p == 0:
                raise ArithmeticError(f"H={group}, counts={counts}, no unit modulo {p}")
    return sum(map(len, values.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, choices=(10, 11, 12), default=10)
    parser.add_argument(
        "--binary",
        type=Path,
        required=True,
        help="compiled ten_quotient_profiles executable",
    )
    args = parser.parse_args()
    residuals = scan(args.binary, args.size)
    n = check_coefficients(residuals, args.size)
    expected = {10: (43, 51), 11: (70, 72), 12: (110, 117)}
    if (len(residuals), n) != expected[args.size]:
        raise ValueError("unexpected number of residuals or coefficient certificates")
    q = len(PRIME_KERNEL_QUOTIENTS[args.size] + COMMON + EXTRA[args.size])
    print(f"PASS: {q} quotients, {len(residuals)} residual profiles, "
          f"{n} integer coefficients")
