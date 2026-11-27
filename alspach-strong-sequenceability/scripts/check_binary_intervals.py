"""Verify the five exact bounds in docs/binary-intervals.md (standard Python)."""

from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import comb


@cache
def krawtchouk(degree, weight):
    lower = max(0, degree - (21 - weight))
    upper = min(degree, weight)
    return sum((-1)**t * comb(weight, t) * comb(21 - weight, degree - t)
               for t in range(lower, upper + 1))


@dataclass(frozen=True)
class Polynomial:
    denominator: int
    constant: int
    linear: int
    quadratic: int
    odd: int
    subtract: dict

    def value(self, weight):
        total = self.constant + self.odd * (weight % 2)
        total += self.linear * krawtchouk(1, weight) + self.quadratic * krawtchouk(2, weight)
        total -= sum(coeff * krawtchouk(degree, weight) for degree, coeff in self.subtract.items())
        return Fraction(total, self.denominator)


SHORT = Polynomial(260000, 226, 28, 20, 0, {17: 1})
MIXED_ZERO = Polynomial(10**7, 2030, 193, 193, -852,
                        {5: 13, 6: 13, 7: 3, 8: 3, 13: 6, 14: 6, 15: 30,
                         16: 30, 17: 60, 18: 60})
EVEN = Polynomial(10**7, 1087, 87, 87, 773283, {5: 10, 6: 10, 7: 5, 8: 5})
MIXED_ONE = Polynomial(10**8, 24054, 1843, 2160, -11768,
                       {5: 300, 6: 55, 7: 149, 9: 32, 14: 100, 15: 138,
                        16: 361, 17: 486, 18: 511})


def interval_bound(poly, max_words, odd_words, weight20):
    if poly.constant < 0 or poly.denominator <= 0:
        raise ValueError("the bound on the number of words requires a nonnegative constant")
    if any(coeff < 0 or not 3 <= degree <= 21 for degree, coeff in poly.subtract.items()):
        raise ValueError("subtracted character sums require nonnegative coefficients")
    if odd_words is None and poly.odd:
        raise ValueError("the parity term requires an exact odd-word count")
    bound = Fraction(poly.constant * max_words + poly.odd * (odd_words or 0), poly.denominator)

    # The empty word has count one. Weights 1 and 2 have count zero.
    bound -= poly.value(0)
    for j in range(3, 21):
        gap = Fraction(22, comb(22, j)) - poly.value(j)
        if j == 19:
            # The complements are disjoint pairs of coordinates.
            bound += 10 * max(0, gap)
        elif j == 20:
            bound += max(0, gap) if weight20 is None else weight20 * gap
        elif gap > 0:
            raise ValueError(f"interval probability exceeds the polynomial at weight {j}")
    # The full word never makes a proper interval. Its count is at most one.
    if weight20 != 1:
        bound += max(0, -poly.value(21))
    return bound


def main():
    cases = [
        ("d<=10", SHORT, 1024, None, None, Fraction(2706563, 2730000)),
        ("d=11, A20=0, mixed", MIXED_ZERO, 2048, 1024, 0, Fraction(610223, 625000)),
        ("d=11, A20=0, even", EVEN, 2048, 0, 0, Fraction(1137493, 2500000)),
        ("d=11, A20=1, mixed", MIXED_ONE, 2048, 1024, 1, Fraction(522591089, 525000000)),
        ("d=11, A20=1, even", EVEN, 2048, 0, 1, Fraction(14864191, 26250000)),
    ]
    for label, polynomial, max_words, odd_words, weight20, expected in cases:
        bound = interval_bound(polynomial, max_words, odd_words, weight20)
        if bound != expected or bound >= 1:
            raise ValueError(f"{label}: obtained {bound}, expected {expected} < 1")
        print(f"{label}: {bound} < 1")
    print("PASS: all five binary interval bounds")


if __name__ == "__main__":
    main()
