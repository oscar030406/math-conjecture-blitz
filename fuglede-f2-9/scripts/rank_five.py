"""Check the two remaining sheet-weight patterns at cubic contraction rank five."""

from functools import cache
from itertools import combinations, combinations_with_replacement, product

from verify import require, span


def transform(values):
    """Unnormalized Walsh transform, with entries in binary coordinate order."""
    sums = list(values)
    step = 1
    while step < len(sums):
        for start in range(0, len(sums), 2 * step):
            for left in range(start, start + step):
                right = left + step
                sums[left], sums[right] = sums[left] + sums[right], sums[left] - sums[right]
        step *= 2
    return sums


def split_support(first, second):
    """Fourier support on the five sheet and label coordinates, without the free axis."""
    return frozenset(s + 2 * (p + len(first) * r)
                     for p, f in enumerate(first) for r, g in enumerate(second)
                     for s, value in enumerate((f + g, f - g)) if value)


def three_spaces():
    spaces = {frozenset(span(basis) - {0}) for basis in combinations(range(1, 32), 3)}
    return [space for space in spaces if len(space) == 7]


PLANES = three_spaces()


@cache
def base_witness(support):
    return any(space <= support for space in PLANES)


def allowed_cut(size):
    return size >= 0 and size != 4 and size % 4 == 0


def check_weights():
    require(len(PLANES) == 155, "Three-spaces of binary dimension five")
    # The two label planes carry 32 points each. All permutations of four labels are affine.
    profiles = [row for row in combinations_with_replacement(range(17), 4)
                if sum(row) == 32 and row[1] > 0 and
                all(allowed_cut(a + b) for a, b in combinations(row, 2))]
    exceptions = set()
    pairs = 0
    for first, second in combinations_with_replacement(profiles, 2):
        pairs += 1
        if not base_witness(split_support(transform(first), transform(second))):
            exceptions.add((first, second))
    require((len(profiles), pairs) == (10, 55) and
            exceptions == {((8,) * 4, (8,) * 4)}, "Unexpected (2,2) profile")
    print("Equal sheets (2,2): 10 profiles, 55 pairs, only the uniform pair remains.")

    # For (1,3), any nonzero large-sheet coefficient outside these four choices
    # already supplies a translate of the four-point small-label plane.
    exceptions = set()
    total = 0
    for i, j in combinations_with_replacement((8, 12, 16), 2):
        light, heavy = i + j, 64 - i - j
        if light >= heavy:
            continue
        choices = sorted({light, -light, j - i, i - j})
        for tail in product(choices, repeat=7):
            if not all(allowed_cut((heavy + value) // 2) and
                       allowed_cut((heavy - value) // 2) for value in tail):
                continue
            spectrum = (heavy, *tail)
            scaled_masses = transform(spectrum)
            if any(x % 8 or not 0 <= x <= 128 for x in scaled_masses):
                continue
            occupied = [x for x, size in enumerate(scaled_masses) if size]
            if len(span(x ^ occupied[0] for x in occupied)) < 8:
                continue
            total += 1
            if not base_witness(split_support((light, i - j), spectrum)):
                exceptions.add((i, j, tuple(sorted(x // 8 for x in scaled_masses))))
    require(total == 7462 and exceptions == {(8, 8, (0, 0) + (8,) * 6)},
            "Unexpected (1,3) profile")
    print("Unequal sheets (1,3): 7462 arrays, only six cells of mass eight remain.")


if __name__ == "__main__":
    check_weights()
