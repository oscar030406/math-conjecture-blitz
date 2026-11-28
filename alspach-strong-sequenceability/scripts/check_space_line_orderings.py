"""Audit small finite field line cycles and the plane-arc count, using only Python."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


class Field:
    def __init__(self, q):
        self.q = q

    def add(self, a, b):
        return a ^ b if self.q == 4 else (a + b) % self.q

    def mul(self, a, b):
        if self.q != 4:
            return a * b % self.q
        product = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return product ^ (7 if product & 4 else 0)

    def plus(self, x, y):
        return tuple(self.add(a, b) for a, b in zip(x, y))

    def times(self, a, x):
        return tuple(self.mul(a, b) for b in x)


def plane_masks(field, lines):
    masks = set()
    for x, y in combinations(lines, 2):
        plane = {field.plus(field.times(a, x), field.times(b, y))
                 for a, b in product(range(field.q), repeat=2)}
        masks.add(sum(1 << i for i, z in enumerate(lines) if z in plane))
    return masks


def check_arc_average(field, lines):
    t = len(lines)
    planes = plane_masks(field, lines)
    sizes = [p.bit_count() for p in planes]
    expected = sum(Fraction(t * comb(g, 2) * (g - 2), comb(t, 2) * (t - g + 1))
                   for g in sizes)
    bad = {mask for mask in range(1 << t)
           if mask.bit_count() >= 3 and any(mask & p == mask for p in planes)}
    total = count = 0
    for tail in permutations(range(1, t)):
        circle = (0,) + tail
        for start in range(t):
            mask = 0
            for length in range(1, t):
                mask |= 1 << circle[(start + length - 1) % t]
                total += mask in bad
        count += 1
    assert Fraction(total, count) == expected
    return expected


def verify_cycle(field, lam, lines, multipliers):
    q = field.q
    required = {field.times(a, x) for x in lines for a in range(1, q)}
    assert len(required) == len(lines) * (q - 1)
    steps = [field.times(a, x) for a, x in zip(multipliers, lines)]
    zero = (0,) * len(lines[0])
    full = []
    power = 1
    for _ in range(q - 1):
        full.extend(field.times(power, x) for x in steps)
        power = field.mul(power, lam)
    assert len(full) == len(required) and set(full) == required and power == 1
    seen = {zero}
    position = zero
    for step in full[:-1]:
        position = field.plus(position, step)
        if position in seen:
            return False
        seen.add(position)
    assert field.plus(position, full[-1]) == zero
    return True


def check_fixed_block():
    field = Field(3)
    lines = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
             (1, 1, 0, 0), (1, 2, 0, 0), (1, 0, 1, 0), (1, 0, 2, 0),
             (1, 0, 0, 1))
    t, n, u = len(lines), field.q - 1, len(lines) - 4
    planes = plane_masks(field, lines)
    bad = {mask for mask in range(1 << t)
           if mask.bit_count() >= 3 and any(mask & p == mask for p in planes)}
    total = count = 0
    for tail in permutations(range(4, t)):
        circle = (0, 1, 2, 3) + tail
        complete = 0
        for start in range(t):
            mask = 0
            for length in range(1, t):
                mask |= 1 << circle[(start + length - 1) % t]
                total += mask in bad
                complete += mask & 15 == 15
        assert complete == comb(u + 1, 2)
        count += 1
    mean = Fraction(total, count)
    assert mean <= Fraction(t*n, u-field.q)
    print(f'four independent directions first: {count} orders, mean H={mean}, '
          f'{complete} arcs contain the block')


def bound(n, t, rank, h):
    return Fraction(t + (n-2)*comb(t, 2), n**rank) + (t*(t-3) + (n-1)*h) / n**3


def main():
    a, b, c = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    examples = [
        (3, 2, (a, b, c, (1, 1, 1))),
        (4, 2, (a, b, c, (1, 1, 0), (1, 0, 1))),
        (5, 2, (a, b, (1, 1, 0), (1, 2, 0), c, (1, 0, 1))),
    ]
    for q, lam, lines in examples:
        field = Field(q)
        h = check_arc_average(field, lines)
        witness = next(s for s in product(range(1, q), repeat=len(lines))
                       if verify_cycle(field, lam, lines, s))
        print(f'q={q}, t={len(lines)}, average H={h}, multipliers={witness}, '
              f'cycle length={len(lines)*(q-1)}')
    check_fixed_block()
    q = 101
    n = q - 1
    for rank in (3, 4, 5):
        for t in range(q + 2, q*q):
            h = min(Fraction(t*(t-4), 3), Fraction(t*n, t-q))
            best = bound(n, t, rank, h)
            u = t - 4
            if rank >= 4 and u > q + 1:
                block_h = Fraction(t*n, u-q)
                gain = Fraction(comb(u+1, 2)*(n-1), n**4)
                best = min(best, bound(n, t, rank, block_h) - gain)
            if best >= 1:
                print(f'q={q}, rank >= {rank}, all t up to {t-1} pass')
                break


if __name__ == '__main__':
    main()
