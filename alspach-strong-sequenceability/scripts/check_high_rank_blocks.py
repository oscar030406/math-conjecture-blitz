"""Check the separated-halves characterization and the finite density obstruction."""
from fractions import Fraction
from itertools import combinations
from math import comb


def check_layout(sizes):
    k = len(sizes)
    half_sizes = [s // 2 for s in sizes] + [(s + 1) // 2 for s in sizes]
    bounds = [0]
    for size in half_sizes:
        bounds.append(bounds[-1] + size)
    b = bounds[-1]
    examined = 0
    for start, stop in combinations(range(b + 1), 2):
        if start == 0 and stop == b:
            continue
        overlaps = [max(0, min(stop, hi) - max(start, lo))
                    for lo, hi in zip(bounds, bounds[1:])]
        inside = {i % k for i, value in enumerate(overlaps) if value == half_sizes[i]}
        outside = {i % k for i, value in enumerate(overlaps) if value == 0}
        if inside and outside:
            assert inside & outside
        elif not inside:
            touched = [i for i, value in enumerate(overlaps) if value]
            assert len(touched) == 1 or (len(touched) == 2 and touched[1] == touched[0] + 1)
        else:
            touched = {i for i, value in enumerate(overlaps) if value < half_sizes[i]}
            assert touched and touched <= {0, 2*k-1}
        examined += 1
    return examined


def main():
    count = sum(check_layout([4 + (i % 3 == 0) for i in range(k)])
                for k in range(3, 11))
    print(f'{count} proper intervals classified for k=3..10')
    for v in range(8, 100):
        s = sum(Fraction(1, comb(v, r)) for r in range(1, v))
        half_sum = sum(Fraction(1, comb(v, r)) for r in range(1, (v+1)//2))
        assert half_sum <= s/2 <= Fraction(3, 2*v)
    assert Fraction(5, 36) < Fraction(9, 64)
    jmax = 10
    n = (jmax-1)*2**(jmax+1) + 3
    for k in range(3, n+2):
        b = 1 + sum(j*2**j for j in range(1, jmax+1) if 2**j <= k)
        m = b // k
        assert m == 0 or comb(m, m//2) < k*k
    print(f'connected example: rank {jmax*(jmax+1)//2}, n={n}, all integer k checked')


if __name__ == '__main__':
    main()
