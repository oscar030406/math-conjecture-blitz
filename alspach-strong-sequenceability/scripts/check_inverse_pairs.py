"""Construct cyclic orders and check every proper interval on finite examples."""

from itertools import combinations, product
from math import gcd


def reflected_word(modulus, lengths, involution, orientation=1, bridge_sign=1):
    if involution:
        bridge = modulus // 2
        half = lengths
    elif lengths:
        bridge = bridge_sign * lengths[-1]
        half = lengths[:-1]
    else:
        return ()
    path = [orientation * (-1) ** i * value for i, value in enumerate(half)]
    word = [*path, bridge, *(-value for value in reversed(path))]
    if not involution:
        word.append(-bridge)
    return tuple(value % modulus for value in word)


def order(modulus, items):
    """The inverse-closed completion has at most two missing steps."""
    original = set(items)
    complete = original | {-x % modulus for x in original}
    missing = complete - original
    involution = modulus % 2 == 0 and modulus // 2 in original
    scale = 1
    if len(missing) == 2 or (missing and involution):
        scale = pow(sum(missing), -1, modulus)
    scaled = {scale * x % modulus for x in complete}
    missing = {scale * x % modulus for x in missing}
    lengths = sorted(x for x in scaled if 2 * x < modulus)
    for orientation, bridge_sign in product((1, -1), repeat=2):
        word = reflected_word(modulus, lengths, involution, orientation, bridge_sign)
        if not missing:
            return word
        if involution:
            if word[0] in missing:
                rest = word[1:]
            elif word[-1] in missing:
                rest = word[:-1]
            else:
                continue
        else:
            start = next(i for i, x in enumerate(word) if x in missing)
            if word[start - 1] in missing:
                start = (start - 1) % len(word)
            rotated = word[start:] + word[:start]
            if set(rotated[:len(missing)]) != missing:
                continue
            rest = rotated[len(missing):]
        inverse = pow(scale, -1, modulus)
        return tuple(inverse * x % modulus for x in rest)
    raise AssertionError((modulus, original))


def strong(modulus, word):
    for first in range(len(word)):
        total = 0
        for last in range(first, len(word)):
            total += word[last]
            if total % modulus == 0 and (first > 0 or last + 1 < len(word)):
                return False
    return True


def check(modulus, items):
    word = order(modulus, items)
    assert len(word) == len(items) and set(word) == set(items) and strong(modulus, word)
    return word


def order_with_holes(prime, complete, holes):
    """Cut a reflected cycle, or close a path when the total is zero."""
    if len(holes) <= 2:
        return order(prime, complete - holes)
    if sum(holes) % prime == 0:
        hole = min(holes)
        mate = prime - hole
        return order_with_holes(prime, complete - {hole, mate}, holes - {hole}) + (mate,)
    for left, right in combinations(sorted(holes), 2):
        inverse = (left + right) % prime
        scale = pow(inverse, -1, prime)
        removed = {scale * x % prime for x in holes}
        gap = {scale * x % prime for x in (left, right)}
        other = removed - gap
        if len(other) == 2 and sum(other) % prime != 1:
            continue
        lengths = sorted(x for x in {scale * y % prime for y in complete} if 2 * x < prime)
        for orientation, bridge in product((1, -1), repeat=2):
            word = reflected_word(prime, lengths, False, orientation, bridge)
            if not any({word[i - 1], step} == gap for i, step in enumerate(word)):
                continue
            for i, step in enumerate(word):
                if step not in other or (len(other) == 2 and word[i - 1] not in other):
                    continue
                cut = word[i + 1:] + word[:i + 1]
                result = tuple(inverse * x % prime for x in cut if x not in removed)
                if strong(prime, result):
                    return result
    raise AssertionError((prime, complete, holes))


def check_more_holes():
    counts = [0, 0, 0, 0]
    for prime in (7, 11, 13):
        available = range(1, (prime + 1) // 2)
        for size in range(3, len(available) + 1):
            for lengths in combinations(available, size):
                complete = set(lengths) | {prime - x for x in lengths}
                for hole_count in (3, 4):
                    for distances in combinations(lengths, hole_count):
                        for signs in product((1, -1), repeat=hole_count):
                            holes = {sign * x % prime for sign, x in zip(signs, distances)}
                            items = complete - holes
                            hole_sum = sum(holes)
                            total = -hole_sum % prime
                            if hole_count == 3:
                                progression = any((hole_sum - 3 * x) % prime == 0 for x in holes)
                                eligible = [total not in items, progression]
                            else:
                                equal_sums = any((hole_sum - 2 * (x + y)) % prime == 0
                                                 for x, y in combinations(holes, 2))
                                eligible = [total == 0, equal_sums]
                            if any(eligible):
                                word = order_with_holes(prime, complete, holes)
                                assert len(word) == len(items) and set(word) == items and strong(prime, word)
                                for i, applies in enumerate(eligible):
                                    counts[2 * (hole_count - 3) + i] += applies
    return counts


def main():
    counts = [0, 0, 0, 0]
    for modulus in range(2, 20):
        available = range(1, (modulus + 1) // 2)
        for size in range(len(available) + 1):
            for lengths in combinations(available, size):
                pairs = set(lengths) | {modulus - a for a in lengths}
                for use_half in range(1 + int(modulus % 2 == 0)):
                    items = pairs | ({modulus // 2} if use_half else set())
                    if items:
                        check(modulus, items)
                        counts[0] += 1
                    for x in pairs:
                        if not use_half or gcd(x, modulus) == 1:
                            check(modulus, items - {x})
                            counts[1 + use_half] += 1
                    if not use_half:
                        for x, y in combinations(pairs, 2):
                            if gcd(x + y, modulus) == 1:
                                check(modulus, items - {x, y})
                                counts[3] += 1
    example = {1, 30, 3, 28, 6, 25, 10, 21, 11, 20, 2, 7}
    print("C31:", check(31, example))
    print("PASS: symmetric, one deletion, involution and one deletion, two deletions:", *counts)
    print("PASS: three unpaired with total outside, three in progression, four with zero total, four with equal pair sums:",
          *check_more_holes())


if __name__ == "__main__":
    main()
