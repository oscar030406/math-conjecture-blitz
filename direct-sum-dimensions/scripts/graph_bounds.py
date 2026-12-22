"""The two constants of Section 4 for Dudley's function S(a, b): the largest m such that the unions A u B,
with A from a family of VC dimension at most a and B from a family of VC dimension at most b, give every
subset of an m-point set. Standard library only; runs in a few seconds.

Lower bound (Theorem 4.3). With alpha = 0.212, delta = 0.136 and eta = 1e-4, every grid density u = j eta in
(alpha - eta, 1 - delta) gets the pair a = alpha - eta, d = min(delta, (1 - u)(1 - a/u)) of (4.1), with
s = u - a + d, I = H(s) - u H(a/u) - (1 - u) H(d/(1 - u)) and cost I / log2(1/s). The script prints the largest
cost c, the values of I and s where it is attained, and the bound sigma >= 2 / (alpha + delta + c).

Upper bound (Theorem 4.4). The script finds by bisection the least theta with
H(u) <= H(theta) + (1 - u/2) H(min(1/2, theta / (1 - u/2))) at every u = i/20000, and prints a density u at
which the inequality fails for theta = 1/8.3826, with the size of the failure."""
from math import log2

ALPHA, DELTA, ETA = 0.212, 0.136, 1e-4


def H(x):
    """Binary entropy in bits, 0 at the end points."""
    if x <= 0 or x >= 1:
        return 0.0
    return -(x * log2(x) + (1 - x) * log2(1 - x))


def lower(alpha=ALPHA, delta=DELTA, eta=ETA):
    worst, count = None, 0
    j = 1
    while j * eta < 1 - delta:
        u = j * eta
        j += 1
        if u <= alpha - eta:
            continue
        count += 1
        a = alpha - eta
        d = min(delta, (1 - u) * (1 - a / u))
        s = u - a + d
        info = H(s) - u * H(a / u) - (1 - u) * H(d / (1 - u))
        cost = info / log2(1 / s)
        if worst is None or cost > worst[0]:
            worst = (cost, u, info, s)
    c, u, info, s = worst
    total = alpha + delta + c
    print(f"lower bound: alpha = {alpha}, delta = {delta}, eta = {eta}, {count} grid densities, "
          f"largest cost c = {c:.7f} at u = {u:.4f} (I = {info:.6f}, s = {s:.5f}), "
          f"alpha + delta + c = {total:.7f}, so sigma >= {2 / total:.4f}")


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
