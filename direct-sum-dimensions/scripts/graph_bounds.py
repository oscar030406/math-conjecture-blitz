"""The two constants of Section 4 for Dudley's function S(a, b): the largest m such that the unions A u B,
with A from a family of VC dimension at most a and B from a family of VC dimension at most b, give every
subset of an m-point set. Standard library only; runs in a few seconds.

Lower bound (Theorem 4.3). With alpha = 0.212, delta = 0.136 and eta = 1e-4, every grid density u = j eta in
(alpha - eta, 1 - delta) gets the cheapest pair (a, d) with 0 <= a <= alpha - eta and
0 <= d <= min(delta, 1 - u), where the cost of (a, d) is I / log2(1/s) with s = u - a + d and
I = H(s) - u H(a/u) - (1 - u) H(d/(1 - u)). The script prints the largest of these costs, c, and the ratio
the bound sigma >= 2 / (alpha + delta + c). Every pair (a, d) is admissible in the proof, so the search only has to find good
pairs; the maximum over the finitely many grid densities is exact.

Upper bound (Theorem 4.4). The script finds by bisection the least theta with
H(u) <= H(theta) + (1 - u/2) H(min(1/2, theta / (1 - u/2))) at every u = i/20000, and prints a density u at
which the inequality fails for theta = 1/8.3826, with the size of the failure."""
from math import log2

ALPHA, DELTA, ETA = 0.212, 0.136, 1e-4
GOLDEN = (5 ** 0.5 - 1) / 2


def H(x):
    """Binary entropy in bits, 0 at the end points."""
    if x <= 0 or x >= 1:
        return 0.0
    return -(x * log2(x) + (1 - x) * log2(1 - x))


def cost(u, a, d):
    s = u - a + d
    return max(H(s) - u * H(a / u) - (1 - u) * H(d / (1 - u)), 0.0) / log2(1 / s)


def golden(f, lo, hi, steps=40):
    """Minimum of f on [lo, hi] by golden-section search; returns (value, point)."""
    x1, x2 = hi - GOLDEN * (hi - lo), lo + GOLDEN * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(steps):
        if f1 <= f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - GOLDEN * (hi - lo)
            f1 = f(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + GOLDEN * (hi - lo)
            f2 = f(x2)
    return min((f1, x1), (f2, x2), (f(lo), lo), (f(hi), hi))


def cheapest(u, amax, dmax, start):
    """Smallest cost over the rectangle: the best of a 9 x 9 grid and the previous optimum, then
    alternating golden-section searches in a and in d."""
    points = [(amax * i / 8, dmax * j / 8) for i in range(9) for j in range(9)]
    if start is not None:
        points.append((min(start[0], amax), min(start[1], dmax)))
    best, a, d = min((cost(u, a, d), a, d) for a, d in points)
    for _ in range(6):
        best, a = golden(lambda x: cost(u, x, d), 0.0, amax)
        best, d = golden(lambda y: cost(u, a, y), 0.0, dmax)
    return best, (a, d)


def lower(alpha=ALPHA, delta=DELTA, eta=ETA):
    worst, where, start, count = 0.0, None, None, 0
    j = 1
    while j * eta < 1 - delta:
        u = j * eta
        j += 1
        if u <= alpha - eta:
            continue
        count += 1
        c, start = cheapest(u, alpha - eta, min(delta, 1 - u), start)
        if c > worst:
            worst, where = c, u
    total = alpha + delta + worst
    print(f"lower bound: alpha = {alpha}, delta = {delta}, eta = {eta}, {count} grid densities, "
          f"largest cost c = {worst:.5f} at u = {where:.4f}, alpha + delta + c = {total:.5f}, "
          f"so sigma >= {2 / total:.4f}")


def gap(theta, u):
    return H(u) - H(theta) - (1 - u / 2) * H(min(0.5, theta / (1 - u / 2)))


def upper():
    grid = [i / 20000 for i in range(1, 20000)]
    lo, hi = 0.05, 0.2
    for _ in range(60):
        mid = (lo + hi) / 2
        if max(gap(mid, u) for u in grid) <= 0:
            hi = mid
        else:
            lo = mid
    theta = 1 / 8.3826
    g, u = max((gap(theta, u), u) for u in grid)
    print(f"upper bound: least theta = {hi:.7f}, so S(k, k) <= {1 / hi:.4f} k; "
          f"at theta = 1/8.3826 the inequality fails at u = {u:.4f} by {g:.2e}")


if __name__ == "__main__":
    lower()
    upper()
