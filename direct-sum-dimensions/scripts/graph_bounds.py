"""The two constants for the graph dimension of a product, R(a, b) = largest m such that unions of a class
of VC dimension a and a class of VC dimension b cut out every subset of m points (Dudley's S(a, b)).

Lower bound (cluster codes). A = all sets of size <= alpha m. B = {S \\ D : |D| <= delta m}, where S runs over a
random codebook that, for every density u of U, contains about 2^(I m) sets of density s = u - a' + d' with
I = H(s) - u H(a'/u) - (1 - u) H(d'/(1 - u)) (a' <= alpha, d' <= delta). Every U then has a codeword with
|U \\ S| <= alpha m and |S \\ U| <= delta m, and VC(B) <= (delta + max_u I/log2(1/s) + o(1)) m. The script
minimises alpha + delta + max_u min I/log2(1/s) and prints m / (a + b).

Upper bound (counting). Route each U with |U| = u m through the larger of A and B; U is fixed by that set and
the trace of the other class on its complement, so C(m, u m) <= 2 m Phi_a(m) Phi_b((1 - u/2) m). For a = b
this gives H(u) <= H(alpha) + (1 - u/2) H(min(1/2, alpha/(1 - u/2))) for every u. The script prints the
least admissible alpha and the bound m <= (a + b)/(2 alpha)."""
import numpy as np
from math import log2


def H(*p):
    r = 0.0
    for x in p:
        x = np.clip(x, 1e-300, 1.0)
        r = r - x * np.log2(x)
    return r


US = np.linspace(0.01, 0.99, 99)


def pin(al, de, grid=60):
    """max over u of the cheapest I / log2(1/s), and the worst u."""
    worst, wu = 0.0, None
    for u in US:
        if u <= al or 1 - u <= de:
            continue
        a = np.linspace(0, min(al, u), grid)[:, None]
        d = np.linspace(0, min(de, 1 - u), grid)[None, :]
        s = u - a + d
        info = np.maximum(H(u, 1 - u) + H(s, 1 - s) - H(u - a, a + 0 * d, d + 0 * a, 1 - u - d), 0)
        cost = np.where(s >= 1 - 1e-9, 0, info / np.log2(1 / np.clip(s, 1e-12, 1 - 1e-12)))
        if cost.min() > worst:
            worst, wu = cost.min(), u
    return worst, wu


def lower():
    best = None
    for al in np.arange(0.06, 0.30, 0.02):
        for de in np.arange(0.06, 0.30, 0.02):
            t = al + de + pin(al, de, 25)[0]
            if best is None or t < best[0]:
                best = (t, al, de)
    _, a0, d0 = best
    for al in np.arange(a0 - 0.02, a0 + 0.021, 0.004):
        for de in np.arange(d0 - 0.02, d0 + 0.021, 0.004):
            t = al + de + pin(al, de)[0]
            if t < best[0]:
                best = (t, al, de)
    t, al, de = best
    p, wu = pin(al, de)
    print(f"lower bound: alpha = {al:.3f}, delta = {de:.3f}, max pinning cost {p:.4f} at u = {wu:.2f}, "
          f"(a + b)/m = {t:.5f}, so R(a, b) >= {1 / t:.4f} (a + b) - o(m)")


def h(x):
    return 0.0 if x <= 0 or x >= 1 else -(x * log2(x) + (1 - x) * log2(1 - x))


def upper():
    def ok(al):
        return all(h(u) <= h(al) + (1 - u / 2) * h(min(0.5, al / (1 - u / 2))) + 1e-15
                   for u in (i / 4000 for i in range(1, 4000)))
    lo, hi = 0.05, 0.2
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    print(f"upper bound: alpha >= {hi:.6f}, so R(a, a) <= {1 / (2 * hi):.4f} (a + a) + o(m)")


if __name__ == "__main__":
    lower()
    upper()
