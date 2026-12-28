"""Check the numerical inequalities and examples of the section on dissociated subsets."""

import sys
from fractions import Fraction as Q
from math import comb

failed = []


def check(name, holds):
    print(f"{'ok  ' if holds else 'FAIL'} {name}")
    if not holds:
        failed.append(name)


def catalan(m):
    return comb(2 * m, m) // (m + 1)


def f(j):
    return Q(catalan(j + 1), 4**j)


def g(j):
    return Q(catalan(j + 2) - catalan(j + 1), 4**j)


def h(j):
    return sum(comb(j, i) * g(i) * f(j - i) for i in range(j + 1)) / 2**j


def stack_walk(inputs):
    vertices, stack, steps = [0], [], []
    for y in inputs:
        proposed = [y] + stack[-1:]
        reached = [vertices[-1] + sum(proposed[:i + 1]) for i in range(len(proposed))]
        if set(reached) & set(vertices):
            stack.append(y)
        else:
            stack = stack[:-1]
            steps += proposed
            vertices += reached
    return steps, vertices, stack


def partial_sums(terms):
    return [sum(terms[:i]) for i in range(len(terms) + 1)]


def stack():
    def q(j):
        return Q(1, 37 * 19**(j - 1))
    # For j >= 2 both sides scale by 1/19 when j grows by one, so j = 2 suffices.
    check("height bound is fixed, j = 1", Q(1, 40) + q(1) / 40 + Q(19, 20) * q(2) == q(1))
    check("height bound is fixed, j >= 2", q(1) / 20 + Q(19, 20) * q(3) == q(2))
    check("two elements left: 779/1332 < 0.585",
          Q(41, 2) * Q(19, 37 * 18) == Q(779, 1332) < Q(585, 1000))


def links():
    x = Q(8, 39)
    segment = Q(84, 1000)
    check("h_7 = 84639/1048576 < 0.081", h(7) == Q(84639, 1048576) < Q(81, 1000))
    check("g_6 = 1001/4096 < 0.245", g(6) == Q(1001, 4096) < Q(245, 1000))
    check("f_6 = 429/4096 < 0.105", f(6) == Q(429, 4096) < Q(105, 1000))
    check("segment: (8/39 + 0.084)^2 < 0.0836", (x + segment)**2 < Q(836, 10000) < segment)
    route = 2 * x + (2 * x + 2 * (2 * x**3 + 3 * x**4) + segment)**2
    check("route: weight < 0.7013", route < Q(7013, 10000))
    coarse = 2 * x + (2 * x + 3 * segment)**2
    check("two stack walks: 0.084 for triples gives 40 links > 1",
          40 * Q(40, 39) * h(7) * coarse**7 > 1)
    check("two stack walks: < 0.00699",
          Q(40, 39) * Q(81, 1000) * Q(702, 1000)**7 < Q(699, 100000))
    check("one stack walk: < 0.0047",
          7 * (Q(40, 39) * Q(245, 1000) + Q(105, 1000)) * Q(351, 1000)**6 < Q(47, 10000))


def cycle():
    b = 13
    check("consecutive links: 392/7254 < 0.055",
          Q(2 * (b + 1)**2, b * (43 * b - 1)) == Q(392, 7254) < Q(55, 1000))
    check("binom(559, 13) > 7.2e25 > 3.9e25 > 2^85",
          comb(559, 13) > 72 * 10**24 > 39 * 10**24 > 2**85)
    check("step b -> b + 1: factor > 64", 43 + Q(903 * b, 42 * b + 1) > 64)
    check("43 * 2^(6b+8) / (41^2 * 2^(6b+7)) = 86/1681 < 0.05117",
          Q(43 * 2, 41**2) == Q(86, 1681) < Q(5117, 100000))
    small = Q(1720, 1681 * 20**b) + Q(43, 2**(2 * b + 2)) + Q(860, 2**(4 * b + 5))
    check("other pairs: remaining terms < 10^-6", small < Q(1, 10**6))
    check("other pairs: < 0.052", Q(86, 1681) + small < Q(52, 1000))
    check("other pairs: one whole link for all 903 pairs of lists gives > 1",
          Q(2 * 903, 41**2) > 1)
    check("consecutive links: two elements in the union give a total > 1",
          Q(585 + 285 + 52, 1000) + Q((2 * b + 2) * (2 * b + 1), b * (43 * b - 1)) > 1)
    check("all failures: 0.977 < 1", 585 + 40 * 7 + 5 + 55 + 52 == 977 < 1000)
    check("theorem: 599 = 43 * 13 + 40 and (43b + 82)/15 <= 3b + 4 at b = 11",
          599 == 43 * 13 + 40 and 43 * 11 + 82 == 15 * (3 * 11 + 4))


def examples():
    check("example: stack walk on (1, -1, 2, 3)",
          stack_walk([1, -1, 2, 3]) == ([1, 2, -1, 3], [0, 1, 3, 2, 5], []))
    closed = partial_sums([3, 5, 8, 16, -128, 32, 64])
    check("example: cycle", closed == [0, 3, 8, 16, 32, -96, -64, 0])
    check("example: ordering",
          partial_sums([32, 64, 3, 5, 8, 16]) == [0, 32, 96, 99, 104, 112, 128])


if __name__ == "__main__":
    stack()
    links()
    cycle()
    examples()
    if failed:
        sys.exit(f"{len(failed)} checks failed")
    print("PASS")
