"""Recompute the content of the strong-ordering polynomial on the three grids of Table 3 of the paper."""

from math import gcd, prod


def coefficients(k):
    grid = tuple(i - k // 2 for i in range(k))
    numerators = [0] * k
    order = [0] * k
    prefixes = [0] * (k + 1)

    def visit(pos, remaining, signed_product):
        if not remaining:
            for j, value in enumerate(order):
                numerators[j] += signed_product * (value - grid[-1])
            return
        choices = remaining
        while choices:
            bit = choices & -choices
            choices ^= bit
            value = grid[bit.bit_length() - 1]
            end = prefixes[pos] + value
            # Each remaining lower-valued step will give one new inversion.
            lower = (remaining & (bit - 1)).bit_count()
            factor = -signed_product if lower % 2 else signed_product
            # Exclude the singleton, and at the last position exclude the full word.
            for i in range(int(pos + 1 == k), pos):
                difference = end - prefixes[i]
                if difference == 0:
                    break
                factor *= difference
            else:
                prefixes[pos + 1] = end
                order[pos] = value
                visit(pos + 1, remaining ^ bit, factor)

    visit(0, (1 << k) - 1, 1)
    vandermonde = prod(grid[j] - grid[i] for j in range(k) for i in range(j))
    denominator = (-1) ** (k * (k - 1) // 2) * vandermonde
    if any(value % denominator for value in numerators):
        raise ValueError("nonintegral alternating grid sum")
    return [value // denominator for value in numerators]


if __name__ == "__main__":
    for length, expected in [(10, 1), (11, 4), (12, 8)]:
        row = coefficients(length)
        divisor = gcd(*row)
        print(f"k={length} coefficients={row} gcd={divisor}", flush=True)
        if divisor != expected:
            raise ValueError(f"expected gcd {expected}")
    print("PASS: coefficient gcds 1, 4, 8")
