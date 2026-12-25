"""Exact checks for the continued fractions of the GKP families 9a and 9b.

The Graham-Knuth-Patashnik recurrence with parameters mu = (a, b, c, a1, b1, c1) is
    T(n, k) = (a n + b k + c) T(n-1, k) + (a1 n + b1 k + c1) T(n-1, k-1),   T(0, k) = [k = 0],
with row polynomials P_n(x) = sum_k T(n, k) x^k. Family 9a is mu = (0, beta, (kappa+1) beta,
-h, 2h, kappa h), where h stands for the parameter alpha-hat' of Salas and Sokal, and family 9b
is its dual mu = (alpha, -2 alpha, kappa alpha, alpha', -alpha', (kappa+1) alpha').
Z(n, j) = (2j + kappa + 1) Z(n-1, j) + (n - 2j + 1) Z(n-1, j-1) is the triangle of Zhu's J-fraction.

For all rows n <= N the script checks, in exact arithmetic,
  1. P_n(x; 9a) = sum_j Z(n, j) (h x)^(2j) (beta + h x)^(n-2j), and Zhu's J-fraction for Z;
  2. the closed form W^(-(kappa+1)) of the exponential generating function of family 9a;
  3. the J-fractions and the T-fractions of families 9a and 9b;
  4. the duality P_n(x; 9b) = x^n P_n(1/x; 9a).
With beta = h = 1, each identity in 1-4 compares two polynomials of degree at most n in kappa,
so the N + 1 integer values of kappa used below prove it for every kappa and every n <= N.
Random values of (beta, h, kappa) test the general coefficients. For the plane alpha = 0,
beta' = -2 alpha' (scaled to beta = 1, alpha' = 1/2) and its dual, the script checks the
J-fractions on the three lines and the substitution between two of them, the formula
e_1 = P_1 + 2 l + q G'/G at random points mu, and that e_1 is a polynomial on the lines and
not one off them.
"""
import argparse
import random
import sys
import time
from fractions import Fraction
from math import factorial


# Polynomials in x are lists of coefficients, lowest degree first.

def add(p, q):
    if len(p) < len(q):
        p, q = q, p
    r = list(p)
    for i, v in enumerate(q):
        r[i] += v
    return r


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1) if p and q else []
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                r[i + j] += u * v
    return r


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def same(ps, qs):
    return len(ps) == len(qs) and all(trim(p) == trim(q) for p, q in zip(ps, qs))


def derivative(p):
    return [k * u for k, u in enumerate(p)][1:]


def value(p, x):
    return sum(u * x ** k for k, u in enumerate(p))


def remainder(p, d):
    """Remainder of the polynomial p modulo the nonzero polynomial d, over the rationals."""
    p, d = [Fraction(u) for u in trim(p)], trim(d)
    while len(p) >= len(d):
        c, shift = p[-1] / d[-1], len(p) - len(d)
        for i, v in enumerate(d):
            p[shift + i] -= c * v
        p = trim(p)
    return p


def rows(mu, n_max):
    """Row polynomials P_0, ..., P_n_max of the recurrence with parameters mu."""
    a, b, c, a1, b1, c1 = mu
    P = [[1]]
    for n in range(1, n_max + 1):
        prev = P[-1] + [0]
        P.append([(a * n + b * k + c) * prev[k] + ((a1 * n + b1 * k + c1) * prev[k - 1] if k else 0)
                  for k in range(n + 1)])
    return P


def j_fraction(e, f, n_max):
    """Coefficients of t^0, ..., t^n_max of 1/(1 - e(0) t - f(1) t^2/(1 - e(1) t - f(2) t^2/(1 - ...))).

    By Flajolet's theorem these are the total weights of Motzkin paths from height 0 to height 0,
    where a rise has weight 1, a level step at height k has weight e(k) and a fall from height k
    has weight f(k). L[k] is the total weight of the paths of the current length that end at height k.
    """
    L, coefficients = [[1]], [[1]]
    for n in range(n_max):
        new = []
        for k in range(n + 2):
            v = L[k - 1] if k else []
            if k <= n:
                v = add(v, mul(e(k), L[k]))
            if k < n:
                v = add(v, mul(f(k + 1), L[k + 1]))
            new.append(v)
        L = new
        coefficients.append(L[0])
    return coefficients


def inverse_one_minus_t(v, n_max):
    """Coefficients of t^0, ..., t^n_max of 1/(1 - t V(t)), where v lists the coefficients of V."""
    r = [[1]]
    for n in range(1, n_max + 1):
        s = []
        for j in range(1, min(n, len(v)) + 1):
            s = add(s, mul(v[j - 1], r[n - j]))
        r.append(s)
    return r


def t_fraction(c, d, n_max):
    """Coefficients of t^0, ..., t^n_max of 1/(1 - d(1) t - c(1) t/(1 - d(2) t - c(2) t/(1 - ...))).

    The tail that starts at level i enters only through t^(i-1) times its own coefficients, so
    it is needed to order n_max - i + 1, and the tail below level n_max only through its constant
    term 1.
    """
    tail = [[1]]
    for i in range(n_max, 0, -1):
        v = [add(d(i), mul(c(i), tail[0]))] + [mul(c(i), s) for s in tail[1:]]
        tail = inverse_one_minus_t(v, n_max - i + 1)
    return tail


def closed_form(beta, h, kappa, n_max):
    """n! [t^n] W^(-(kappa+1)) for n <= n_max, where W = C - (beta + h x) S,
    C = sum_m s^m t^(2m)/(2m)!, S = sum_m s^m t^(2m+1)/(2m+1)! and s = beta^2 + 2 beta h x."""
    s, power, w = [beta * beta, 2 * beta * h], [1], []
    for n in range(n_max + 1):
        term = [Fraction(u, factorial(n)) for u in power]
        if n % 2 == 0:
            w.append(term)
        else:
            w.append([-u for u in mul([beta, h], term)])
            power = mul(power, s)
    # G = W^r with W(0) = 1 satisfies n G_n = sum_{k=1}^{n} ((r+1) k - n) W_k G_{n-k}.
    r = -(kappa + 1)
    g = [[Fraction(1)]]
    for n in range(1, n_max + 1):
        total = []
        for k in range(1, n + 1):
            total = add(total, [((r + 1) * k - n) * u for u in mul(w[k], g[n - k])])
        g.append([u / n for u in total])
    return [[u * factorial(n) for u in g[n]] for n in range(n_max + 1)]


def family_9a(beta, h, kappa):
    return (0, beta, (kappa + 1) * beta, -h, 2 * h, kappa * h)


def family_9b(alpha, alpha1, kappa):
    return (alpha, -2 * alpha, kappa * alpha, alpha1, -alpha1, (kappa + 1) * alpha1)


def zhu_triangle(a1, a2, b0):
    """Z(n, j) = (a1 j + a2) Z(n-1, j) + b0 (n - 2j + 1) Z(n-1, j-1) as a GKP recurrence."""
    return (0, a1, a2, b0, -2 * b0, b0)


def zhu_j_fraction(a1, a2, b0, n_max):
    """Zhu's J-fraction e_n = a1 n + a2, f_n = b0 (a1 (n-1) + 2 a2) n y / 2, in the variable y."""
    return j_fraction(lambda n: [a1 * n + a2],
                      lambda n: [0, Fraction(b0 * (a1 * (n - 1) + 2 * a2) * n, 2)], n_max)


def substitution(beta, h, kappa, n_max):
    """sum_j Z(n, j) (h x)^(2j) (beta + h x)^(n-2j) for n <= n_max, or None if some Z(n, j) with
    2j > n is nonzero."""
    z = rows(zhu_triangle(2, kappa + 1, 1), n_max)
    powers = [[1]]
    for _ in range(n_max):
        powers.append(mul(powers[-1], [beta, h]))
    result = []
    for n, row in enumerate(z):
        if any(v for j, v in enumerate(row) if 2 * j > n):
            return None
        total = []
        for j, v in enumerate(row[:n // 2 + 1]):
            total = add(total, [0] * (2 * j) + [v * h ** (2 * j) * u for u in powers[n - 2 * j]])
        result.append(total)
    return result


def level(i):
    """k for the levels i = 2k - 1 and i = 2k of a T-fraction."""
    return (i + 1) // 2


def checks_9a_9b(beta, h, kappa, n_max):
    """Checks 1-3 for family 9a with (beta, h) and family 9b with (alpha, alpha') = (h, beta)."""
    pa = rows(family_9a(beta, h, kappa), n_max)
    pb = rows(family_9b(h, beta, kappa), n_max)
    odd_c = lambda i: kappa + level(i) if i % 2 else level(i)
    sub = substitution(beta, h, kappa, n_max)
    return {
        "family 9a through the triangle Z": sub is not None and same(sub, pa),
        "Zhu's J-fraction for Z": same(zhu_j_fraction(2, kappa + 1, 1, n_max),
                                       rows(zhu_triangle(2, kappa + 1, 1), n_max)),
        "closed form of the egf, family 9a": same(closed_form(beta, h, kappa, n_max), pa),
        "J-fraction, family 9a": same(j_fraction(
            lambda n: [(kappa + 2 * n + 1) * beta, (kappa + 2 * n + 1) * h],
            lambda n: [0, 0, n * (kappa + n) * h * h], n_max), pa),
        "T-fraction, family 9a": same(t_fraction(
            lambda i: [0, odd_c(i) * h],
            lambda i: [(kappa + i) * beta if i % 2 else 0], n_max), pa),
        "duality between families 9a and 9b": all(pb[n] == pa[n][::-1] for n in range(n_max + 1)),
        "J-fraction, family 9b": same(j_fraction(
            lambda n: [(kappa + 2 * n + 1) * h, (kappa + 2 * n + 1) * beta],
            lambda n: [n * (kappa + n) * h * h], n_max), pb),
        "T-fraction, family 9b": same(t_fraction(
            lambda i: [odd_c(i) * h],
            lambda i: [0, (kappa + i) * beta if i % 2 else 0], n_max), pb),
    }


def plane(gamma, gamma1):
    """The plane alpha = 0, beta' = -2 alpha', scaled to beta = 1 and alpha' = 1/2."""
    return (0, 1, gamma, Fraction(1, 2), -1, gamma1)


def plane_lines(g):
    """(name, gamma', e, f) for the point with gamma = g on each of the three lines."""
    q = Fraction(1, 4)
    return [
        ("Lambda_1: gamma' = 1/2", Fraction(1, 2),
         lambda n: [n + g],
         lambda n: [0, q * n * (n + 2 * g - 1)]),
        ("Lambda_2: gamma + gamma' = 1/2", Fraction(1, 2) - g,
         lambda n: [n + g, -(n + g)],
         lambda n: [0, -q * n * (n + 2 * g - 1), q * n * (n + 2 * g - 1)]),
        ("Lambda_3: gamma + 2 gamma' = 1", (1 - g) / 2,
         lambda n: [2 * n + g, -Fraction(2 * n + g, 2)],
         lambda n: [0, 0, q * n * (n + g - 1)]),
    ]


def second_line_from_first(g, n_max):
    """Whether P_n(x) on Lambda_2 equals (1-x)^n P_n(x/(x-1)) = sum_k T(n, k) (-x)^k (1-x)^(n-k)
    on Lambda_1, both with gamma = g, for n <= n_max."""
    first, second = rows(plane(g, Fraction(1, 2)), n_max), rows(plane(g, Fraction(1, 2) - g), n_max)
    powers = [[1]]
    for _ in range(n_max):
        powers.append(mul(powers[-1], [1, -1]))
    for n in range(n_max + 1):
        image = []
        for k, v in enumerate(first[n]):
            image = add(image, [0] * k + [v * (-1) ** k * u for u in powers[n - k]])
        if trim(image) != trim(second[n]):
            return False
    return True


def j_coefficients(m, count):
    """e_0, ..., e_(count-1) and f_1, ..., f_count of the J-fraction with moments m_0, ..., m_(2 count),
    from the three-term recurrence of the orthogonal polynomials, or None if a norm vanishes."""
    functional = lambda p: sum(u * m[i] for i, u in enumerate(p))
    previous, p, norm_previous = [], [Fraction(1)], None
    e, f = [], []
    for n in range(count + 1):
        norm = functional(mul(p, p))
        if norm == 0:
            return None
        if n:
            f.append(norm / norm_previous)
        if n == count:
            return e, f
        e.append(functional(mul([0, 1], mul(p, p))) / norm)
        step = add(mul([-e[-1], 1], p), [-f[-1] * u for u in previous] if n else [])
        previous, p, norm_previous = p, step, norm


def dual(mu):
    a, b, c, a1, b1, c1 = mu
    return (a1 + b1, -b1, c1, a + b, -b, c)


def reverse(p, degree):
    """x^degree p(1/x) for a polynomial p of degree at most degree."""
    return (list(p) + [0] * (degree + 1 - len(p)))[::-1]


def l_q_p1_g(mu):
    """The polynomials l, q, P_1 and G = P_2 - P_1^2 = l P_1 + q P_1' of the parameters mu."""
    a, b, c, a1, b1, c1 = mu
    l, q, p1 = [a, a1], [0, b, b1], [a + c, a1 + b1 + c1]
    return l, q, p1, add(mul(l, p1), mul(q, derivative(p1)))


def e1_check(mu, x):
    """Whether e_0 = P_1, f_1 = G and e_1 = P_1 + 2 l + q G'/G at x, or None if G(x) = 0."""
    coefficients = j_coefficients([value(p, x) for p in rows(mu, 4)], 2)
    if coefficients is None:
        return None
    (e0, e1), (f1, _) = coefficients
    l, q, p1, g = l_q_p1_g(mu)
    return e0 == value(p1, x) and f1 == value(g, x) and \
        e1 == value(p1, x) + 2 * value(l, x) + value(q, x) * value(derivative(g), x) / value(g, x)


def e1_is_polynomial(mu):
    """Whether q G'/G, and hence e_1, is a polynomial in x (G is assumed nonzero)."""
    _, q, _, g = l_q_p1_g(mu)
    return not remainder(mul(q, derivative(g)), g)


def random_fraction(rng):
    return Fraction(rng.randint(-20, 20), rng.randint(1, 9))


def report(name, ok, failures):
    print(f"  {name:<60} {'ok' if ok else 'FAILED'}")
    if not ok:
        failures.append(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--rows", type=int, default=30, help="largest row n checked (default 30)")
    parser.add_argument("--samples", type=int, default=20, help="random parameter points (default 20)")
    parser.add_argument("--seed", type=int, default=1, help="seed of the random points (default 1)")
    args = parser.parse_args()
    start, failures, rng = time.time(), [], random.Random(args.seed)
    n_max = args.rows

    kappas = range(-3, n_max - 2)
    print(f"Families 9a and 9b, rows n <= {n_max}, beta = h = 1, kappa = {kappas[0]}..{kappas[-1]}:")
    results = [checks_9a_9b(1, 1, kappa, n_max) for kappa in kappas]
    for name in results[0]:
        report(name, all(r[name] for r in results), failures)

    small = min(n_max, 14)
    print(f"Families 9a and 9b, rows n <= {small}, {args.samples} random integer points (beta, h, kappa):")
    points = [(rng.choice([-1, 1]) * rng.randint(1, 6), rng.choice([-1, 1]) * rng.randint(1, 6), rng.randint(-6, 6))
              for _ in range(args.samples)]
    results = [checks_9a_9b(beta, h, kappa, small) for beta, h, kappa in points]
    for name in results[0]:
        report(name, all(r[name] for r in results), failures)

    print(f"Zhu's triangle, rows n <= {small}, {args.samples} random integer points (a1, a2, b0):")
    triples = [(rng.randint(-6, 6), rng.randint(-6, 6), rng.randint(-6, 6)) for _ in range(args.samples)]
    report("Zhu's J-fraction", all(same(zhu_j_fraction(a1, a2, b0, small), rows(zhu_triangle(a1, a2, b0), small))
                                   for a1, a2, b0 in triples), failures)

    gammas = [Fraction(k, 2) for k in range(-5, 8)]
    print(f"Plane (0, 1, gamma, 1/2, -1, gamma') and its dual, rows n <= {small}, {len(gammas)} values of gamma:")
    for index in range(3):
        ok = ok_dual = True
        for g in gammas:
            name, gamma1, e, f = plane_lines(g)[index]
            ok = ok and same(j_fraction(e, f, small), rows(plane(g, gamma1), small))
            ok_dual = ok_dual and same(j_fraction(lambda n: reverse(e(n), 1), lambda n: reverse(f(n), 2), small),
                                       rows(dual(plane(g, gamma1)), small))
        report(f"J-fraction on {name}", ok, failures)
        report(f"J-fraction on the dual of {name.split(':')[0]}", ok_dual, failures)
    report("P_n on Lambda_2 from P_n on Lambda_1", all(second_line_from_first(g, small) for g in gammas), failures)

    print("The coefficient e_1:")
    results = []
    while len(results) < args.samples:
        result = e1_check(tuple(random_fraction(rng) for _ in range(6)), random_fraction(rng))
        if result is not None:
            results.append(result)
    report(f"e_0 = P_1, f_1 = G, e_1 = P_1+2l+qG'/G at {args.samples} random (mu, x)", all(results), failures)
    on = [plane(g, line[1]) for g in gammas if g for line in plane_lines(g)]
    report(f"polynomial at the {len(on)} points with gamma != 0 above",
           all(e1_is_polynomial(mu) and e1_is_polynomial(dual(mu)) for mu in on), failures)
    off = []
    while len(off) < args.samples:
        gamma, gamma1 = random_fraction(rng), random_fraction(rng)
        if gamma1 != Fraction(1, 2) and gamma + gamma1 != Fraction(1, 2) and gamma + 2 * gamma1 != 1:
            off.append(plane(gamma, gamma1))
    report(f"not polynomial at {args.samples} random points off the lines",
           not any(e1_is_polynomial(mu) or e1_is_polynomial(dual(mu)) for mu in off), failures)

    print(f"{'All checks passed' if not failures else 'FAILED: ' + '; '.join(failures)} "
          f"({time.time() - start:.1f} s).")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
