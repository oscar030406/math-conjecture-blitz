"""Recompute every number in the note on Conjecture 8.1 of arXiv:2607.15503.

Route 1 reads e_1 and e_2 off Theorem 5.9. Route 2 counts the lattice points of
t X_n(b) from the inequalities of Theorem 2.2 for t = 0, ..., n and interpolates.
Python 3.10 or newer, standard library only. With --differences, print the forward
differences of the n = 20 example (Table 2) instead.
"""
import sys
from fractions import Fraction
from functools import cache
from itertools import accumulate, combinations, product
from math import comb, lcm

MU2_20 = Fraction(-260316261282989, 15437822400)
E2_20 = Fraction(-10007742397957, 908107200)
E2_SUM = Fraction(-921733126997069, 15437822400)  # e_2 of I_{13,20} + I_{7,20}
# Table 1 of Chan, aiXiv:2611.03093: (n, {i: b_i}, e_2, mu_2), all other b_i = 1.
CHAN_TABLE = (
    (14, {6: 287, 10: 287}, Fraction(3753767953, 44100), Fraction(-8337823, 11025)),
    (14, {6: 318, 10: 318}, Fraction(-777669659, 3880800), Fraction(-11195736263, 117600)),
    (14, {6: 187, 10: 228}, Fraction(3101451036227, 50450400), Fraction(-10491632153, 50450400)),
    (14, {6: 208, 10: 253}, Fraction(-5255462383, 5605600), Fraction(-35322635893, 509600)),
    (18, {7: 3, 13: 3}, Fraction(22435315633, 6306300), Fraction(-3708081001, 3153150)),
    (20, {8: 2, 14: 2}, E2_20, MU2_20),
)


def vector(n, entries):
    """All entries 1 except entries[i] at the one-based positions i."""
    return tuple(entries.get(i, 1) for i in range(1, n + 1))


# Route 1 ------------------------------------------------------------------

@cache
def harmonic(m):
    return sum((Fraction(1, i) for i in range(1, m + 1)), Fraction(0))


@cache
def kernel(a, c, u):
    """Sum of 1/(ij) over 1 <= i <= a, 1 <= j <= c, i + j <= u."""
    return sum(harmonic(min(c, u - i)) / i for i in range(1, a + 1))


@cache
def forms(n):
    """e_1 = h.w and e_2 = w^T M w, from the draconian sequences on one or two sets."""
    M = [[sum(comb(n, a) * comb(a, h) * comb(n - a, c - h) * kernel(a, c, a + c - h)
              for h in range(max(0, a + c - n), min(a, c) + 1)) / 2
          for c in range(1, n + 1)] for a in range(1, n + 1)]
    return M, [comb(n, a) * harmonic(a) for a in range(1, n + 1)]


def weights(b):
    """w_1, ..., w_n of equation (3) in the original paper."""
    return [b[0] - 1] + [sum((-1)**j * comb(a - 2, j) * b[a - 1 - j] for j in range(a - 1))
                         for a in range(2, len(b) + 1)]


def low_terms(b):
    n, w = len(b), weights(b)
    M, h = forms(n)
    e1 = sum(x * y for x, y in zip(h, w))
    e2 = sum(M[a][c] * w[a] * w[c] for a in range(n) for c in range(n))
    return e1, e2, e2 - (n - 1) * e1 + comb(n, 2)


@cache
def mu2_polynomial(n):
    """mu_2 = c + g.x + x^T Q x in x = b - 1, read off route 1 exactly."""
    ones = vector(n, {})
    base = weights(ones)
    T = [[p - q for p, q in zip(weights(vector(n, {i: 2})), base)] for i in range(1, n + 1)]
    M, h = forms(n)
    MT = [[sum(M[a][c] * T[i][c] for c in range(n)) for a in range(n)] for i in range(n)]
    Q = [[sum(T[j][a] * MT[i][a] for a in range(n)) for j in range(n)] for i in range(n)]
    g = [2 * sum(MT[i][a] * base[a] for a in range(n)) - (n - 1) * sum(T[i][a] * h[a] for a in range(n))
         for i in range(n)]
    return low_terms(ones)[2], g, Q


# Route 2 ------------------------------------------------------------------

def parking_caps(b, t):
    """C_k bounds the sum of the k largest coordinates of y = x - t on t X_n(b)."""
    sums = list(accumulate(b))
    return [0, *accumulate(t * (sums[-k] - 1) for k in range(1, len(b) + 1))]


def count(caps):
    """y >= 0 in Z^n whose k largest coordinates sum to at most caps[k].

    The increments of caps must not increase; then a run of equal values meets every
    bound once it meets the bound at its end. Coordinate values are placed from large
    to small. rows[k] packs, as base-2^bits digits, the labelled partial vectors with
    k coordinates placed, indexed by their sum. A digit never exceeds (caps[1] + 2)^n,
    so digits do not carry.
    """
    n = len(caps) - 1
    bits = ((caps[1] + 2)**n).bit_length() + 1
    masks = [(1 << (bits * (cap + 1))) - 1 for cap in caps]
    rows = [1] + [0] * n
    for value in range(caps[1], -1, -1):
        for k in range(n, 0, -1):
            total = rows[k]
            for r in range(1, k + 1):
                total += (comb(n - k + r, r) * rows[k - r]) << (r * bits * value)
            rows[k] = total & masks[k]
    return rows[n] % ((1 << bits) - 1)


def brute_count(b, t):
    """Every integer point of the box, tested against every subset inequality of Theorem 2.2."""
    n = len(b)
    sums = list(accumulate(b))
    return sum(all(sum(p[i] for i in subset) <= t * sum(sums[n - len(subset):])
                   for k in range(1, n + 1) for subset in combinations(range(n), k))
               for p in product(range(t, t * sums[-1] + 1), repeat=n))


def interpolate(values):
    """Coefficients of t^j and of t^j (1+t)^(n-j), from the values at t = 0, ..., n."""
    n = len(values) - 1
    power, differences, basis = [Fraction(0)] * (n + 1), list(values), [Fraction(1)]
    for k in range(n + 1):  # Newton form: sum_k binom(t, k) Delta^k L(0)
        for j, coefficient in enumerate(basis):
            power[j] += differences[0] * coefficient
        differences = [y - x for x, y in zip(differences, differences[1:])]
        basis = [(x - k * y) / (k + 1) for x, y in zip([0] + basis, basis + [0])]
    residual, mu = list(power), []
    for j in range(n + 1):
        mu.append(residual[j])
        for i in range(j, n + 1):
            residual[i] -= mu[j] * comb(n - j, i - j)
    assert not any(residual)
    return power, mu


def parking(b):
    return interpolate([count(parking_caps(b, t)) for t in range(len(b) + 1)])


def counted_block(n, i, j):
    """Route 2 for mu_2 restricted to x_i, x_j: (c, g_i, g_j, Q_ii, Q_jj, 2 Q_ij).

    mu_2 is quadratic in (x_i, x_j), so six counted polytopes with entries <= 3 fix it.
    """
    f = {(u, v): parking(vector(n, {i: 1 + u, j: 1 + v}))[1][2]
         for u, v in ((0, 0), (1, 0), (2, 0), (0, 1), (0, 2), (1, 1))}
    qi = (f[2, 0] - 2 * f[1, 0] + f[0, 0]) / 2
    qj = (f[0, 2] - 2 * f[0, 1] + f[0, 0]) / 2
    return (f[0, 0], f[1, 0] - f[0, 0] - qi, f[0, 1] - f[0, 0] - qj, qi, qj,
            f[1, 1] - f[1, 0] - f[0, 1] + f[0, 0])


def block(n, i, j):
    c, g, Q = mu2_polynomial(n)
    return c, g[i - 1], g[j - 1], Q[i - 1][i - 1], Q[j - 1][j - 1], 2 * Q[i - 1][j - 1]


def min_over_ones_and_twos(n):
    """Exact minimum of mu_2 over b in {1, 2}^n, by a Gray-code walk over x in {0, 1}^n."""
    c, g, Q = mu2_polynomial(n)
    scale = lcm(c.denominator, *(v.denominator for v in g), *(v.denominator for row in Q for v in row))
    G = [int(v * scale) for v in g]
    A = [[int(v * scale) for v in row] for row in Q]
    value = best = int(c * scale)
    inside, row = [False] * n, [0] * n  # row[i] = sum of A[i][j] over j inside
    for step in range(1, 1 << n):
        i = (step & -step).bit_length() - 1
        if inside[i]:
            inside[i] = False
            for k in range(n):
                row[k] -= A[k][i]
            value -= G[i] + A[i][i] + 2 * row[i]
        else:
            value += G[i] + A[i][i] + 2 * row[i]
            inside[i] = True
            for k in range(n):
                row[k] += A[k][i]
        best = min(best, value)
    return Fraction(best, scale)


def main():
    for b in ((1, 1), (2, 3, 1), (3, 2, 2), (1, 2, 1, 1)):
        for t in range(3):
            assert count(parking_caps(b, t)) == brute_count(b, t), (b, t)
    assert parking((1, 1))[1] == [1, Fraction(-1, 2), 0]                     # Theorem 7.2
    assert parking((2, 3, 1))[1] == [1, Fraction(59, 6), Fraction(115, 3), 54]  # Section 8
    assert low_terms((3, 2, 2))[:2] == (15, 84)                                 # Example 5.12
    print('controls: Theorem 2.2 by brute force, Theorem 7.2, Example 5.12, Section 8')

    b20 = vector(20, {8: 2, 14: 2})
    values = [count(parking_caps(b20, t)) for t in range(21)]
    if '--differences' in sys.argv:  # Table 2 of the note
        for j in range(21):
            print(j, values[0])
            values = [y - x for x, y in zip(values, values[1:])]
        return
    power, mu = interpolate(values)
    e1, e2, mu2 = low_terms(b20)
    assert power[1] == e1 and power[2] == e2 == E2_20 < 0 and mu[2] == mu2 == MU2_20 < 0
    print(f'n=20, b_8=b_14=2: mu_2 = {mu2}, [t^2] ehr = {e2}, by both routes')

    # X_20(b) - 1 = (PF_20 - 1) + k (I_{13,20} + I_{7,20}), so the k^2 term of mu_2 is e_2 of the sum.
    e2_sum = interpolate([count([t * (min(j, 13) + min(j, 7)) for j in range(21)])
                          for t in range(21)])[0][2]
    line = [low_terms(vector(20, {8: 1 + k, 14: 1 + k})) for k in range(3)]
    m0, m1, m2 = (terms[2] for terms in line)
    f0, f1, f2 = (terms[1] for terms in line)
    assert e2_sum == (m2 - 2 * m1 + m0) / 2 == (f2 - 2 * f1 + f0) / 2 == E2_SUM < 0
    assert m0 > 0 > m1 and f0 > 0 > f1
    print(f'e_2(I_13,20 + I_7,20) = {e2_sum}; for b_8 = b_14 = 1 + k, mu_2 and [t^2] ehr '
          f'are negative for every k >= 1 (k = 0: mu_2 = {m0}, [t^2] ehr = {f0})')

    # Theorem 2: every coefficient of mu_2 in x is positive or zero, except Q_{6,10} for n = 13,
    # which the positive definite block on x_6, x_10 absorbs.
    print('n, c, min g_i, min Q_ij (n=13: without Q_6,10)')
    for n in range(3, 14):
        c, g, Q = mu2_polynomial(n)
        negative = [(i + 1, j + 1) for i in range(n) for j in range(i, n) if Q[i][j] < 0]
        assert c > 0 and min(g) > 0 and negative == ([(6, 10)] if n == 13 else [])
        rest = [Q[i][j] for i in range(n) for j in range(i, n) if (i + 1, j + 1) not in negative]
        print(f'  {n}, {c}, {min(g)}, {min(rest)}')
    _, _, Q13 = mu2_polynomial(13)
    assert Q13[5][9] ** 2 < Q13[5][5] * Q13[9][9]
    assert counted_block(13, 6, 10) == block(13, 6, 10)
    print(f'n=13 block: Q_6,6 = {Q13[5][5]}, Q_6,10 = {Q13[5][9]}, Q_10,10 = {Q13[9][9]}; '
          f'determinant {Q13[5][5] * Q13[9][9] - Q13[5][9] ** 2}; by both routes')

    b14 = vector(14, {6: 182, 10: 230})
    plane = counted_block(14, 6, 10)
    assert plane == block(14, 6, 10)
    c, gi, gj, qi, qj, qij = plane
    counted = c + gi * 181 + gj * 229 + qi * 181**2 + qj * 229**2 + qij * 181 * 229
    assert counted == low_terms(b14)[2] < 0
    print(f'n=14 plane x_6, x_10: c = {c}, g = ({gi}, {gj}), Q_6,6 = {qi}, Q_10,10 = {qj}, '
          f'Q_6,10 = {qij / 2}; at (181, 229) mu_2 = {counted}, by both routes')

    minima = {n: min_over_ones_and_twos(n) for n in range(14, 19)}
    assert all(m > 0 for m in minima.values())
    twos = lambda n, S: low_terms(vector(n, dict.fromkeys(S, 2)))[2]
    small = min(twos(19, S) for k in range(4) for S in combinations(range(1, 20), k))
    assert small > 0 > twos(19, (7, 9, 13, 15))
    assert all(twos(20, (i,)) > 0 for i in range(1, 21))
    print('b in {1,2}^n, minimum of mu_2 for n = 14..18: ' + ', '.join(map(str, minima.values())))
    print(f'n=19: minimum over at most three 2s is {small}; b_7=b_9=b_13=b_15=2 gives '
          f'{twos(19, (7, 9, 13, 15))}')

    assert all(low_terms(vector(n, e))[1:] == (e2, mu2) for n, e, e2, mu2 in CHAN_TABLE)
    print('aiXiv:2611.03093, Table 1: all six rows of e_2 and mu_2 agree with Route 1')

    # Schubr, Theorem 1.2: the two witnesses for the dimension-14 thresholds.
    mu2 = low_terms(vector(14, {6: 188, 10: 228}))[2]
    e2 = low_terms(vector(14, {6: 209, 10: 253}))[1]
    assert mu2 == Fraction(-15899536567, 50450400)
    assert e2 == Fraction(-516371122, 525525)
    print(f'Schubr, Route 1: (b_6, b_10) = (188, 228), mu_2 = {mu2}')
    print(f'Schubr, Route 1: (b_6, b_10) = (209, 253), e_2 = {e2}')


if __name__ == '__main__':
    main()
