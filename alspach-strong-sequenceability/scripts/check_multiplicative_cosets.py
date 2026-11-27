"""Small-order arithmetic certificate for nonzero three-coset seed grids."""
from functools import cache
from math import comb, gcd


def divide_monic(f, g):
    f = list(f)
    n = len(g) - 1
    q = [0] * (len(f) - n)
    for i in range(len(f) - 1, n - 1, -1):
        v = f[i]
        q[i - n] = v
        for j in range(n):
            f[i - n + j] -= v * g[j]
    return q, f[:n]


@cache
def cyclotomic(m):
    f = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            f, r = divide_monic(f, cyclotomic(d))
            assert not any(r)
    return tuple(f)


def nontrivial_part(x, m):
    x = abs(x)
    if x:
        for k in range(2, 3 * m + 1):
            while x % k == 0:
                x //= k
    return x


def coefficient_vectors(m):
    phi = cyclotomic(m)
    k = [0] + [comb(m, j) * (comb(2 * m, m - j) - comb(2 * m, j))
               for j in range(1, m)]
    _, k = divide_monic(k, phi)
    if m % 2 == 0:
        return k, []
    t = [0] * m
    for i in range(3 * m + 1):
        t[i % m] += (-1) ** (3 * m - i) * comb(3 * m, i)
    _, t = divide_monic(t, phi)
    return k, t


def residual(m):
    k, t = coefficient_vectors(m)
    if not t:
        return nontrivial_part(gcd(*k), m)
    res = 0
    for j in range(len(k)):
        for i in range(j):
            res = gcd(res, k[i] * t[j] - k[j] * t[i])
        if res:
            res = nontrivial_part(res, m)
        if res == 1:
            return 1
    return res


if __name__ == "__main__":
    assert coefficient_vectors(5) == ([1000, 2000, 1750, 250], [-3625, -7250, 2250, -9500])
    exceptional = [(m, value) for m in range(2, 288) if (value := residual(m)) != 1]
    assert exceptional == [(2, 0), (3, 0), (6, 19), (12, 61)]
    print("Exceptional (order, remaining gcd):", exceptional)
    for c, expected in [(4, [34, 20, 9]), (8, [1, 9, 58])]:
        seeds = [1 + 2 + c, 32 + 2 + c, 32 * (1 + 2) + c]
        assert [pow(x, 12, 61) for x in seeds] == expected
        print("C61 representatives", (1, 2, c), "give seed powers", expected)
    print("PASS: 286 subgroup orders and both C61 classes")
