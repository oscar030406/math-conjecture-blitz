"""Check the numerical inequalities in the section "Two density lemmas" of the paper.

Usage: python check_dense_sets.py

Every comparison uses exact rational numbers.  Values of exp, log 2 and square
roots enter as rational lower or upper bounds.  The inequalities are evaluated at
|G| = 2^95, and the paper says why larger groups are easier.  Each line shows the
label of the statement in the paper and the two sides of one inequality, or the
result for one of the worked examples.
The last line is PASS, and the exit code is 0, only if everything holds.
"""
from fractions import Fraction as Q
from math import isqrt
import sys

failed = []


def q(text):
    return Q(text)


def report(ok, label, text):
    if not ok:
        failed.append((label, text))
    print(f"{'ok  ' if ok else 'FAIL'} {label:12s} {text}")


def less(label, what, small, large):
    """Report the claim small < large for rational numbers."""
    report(small < large, label, f"{what}: {float(small):.6g} < {float(large):.6g}")


def at_most(label, what, small, large):
    """Report the claim small <= large for rational numbers."""
    report(small <= large, label, f"{what}: {float(small):.6g} <= {float(large):.6g}")


def exp_bounds(x):
    """Rational bounds (lower, upper) for exp(x)."""
    x = Q(x)
    if x < 0:
        low, high = exp_bounds(-x)
        return 1 / high, 1 / low
    halvings = 0
    while x > 1:
        x /= 2
        halvings += 1
    term = total = Q(1)
    for i in range(1, 25):
        term = term * x / i
        total += term
    low, high = total, total + term          # the omitted terms add up to less than the last one
    scale = 10 ** 60
    for _ in range(halvings):
        low, high = low * low, high * high
        low = Q(low.numerator * scale // low.denominator, scale)
        high = Q(-(-high.numerator * scale // high.denominator), scale)
    return low, high


def exp_low(x):
    return exp_bounds(x)[0]


def exp_up(x):
    return exp_bounds(x)[1]


def sqrt_up(x):
    scale = 10 ** 30
    return Q(isqrt(int(Q(x) * scale * scale)) + 1, scale)


ln2_low = sum(Q(1, i * 2 ** i) for i in range(1, 120))
ln2_up = ln2_low + Q(1, 2 ** 119)

d = 95
g = Q(2) ** d
small = Q(1, 2 ** 35)                        # upper bound for ell / g


def tools():
    less("ds-ell", "(6d)^2 d g, squares of 6d sqrt(dg) and 2^60 - 1", Q((6 * d) ** 2 * d) * g, (Q(2) ** 60 - 1) ** 2)
    less("ds-ell", "3/d and log 2, so ell/g decreases", Q(3, d), ln2_low)
    less("ds-conc", "(exp(0.4) - 1)/0.4", (exp_up(q("0.4")) - 1) / q("0.4"), q("1.25"))
    less("ds-choice", "exponent per d", 4096 * (q("0.38") * (exp_up(q("0.3")) - 1) - q("0.15")), Q(-69))
    less("ds-choice", "50 log 2", 50 * ln2_up, Q(69))
    e = exp_up(1)
    less("ds-order", "exponent at d = 95", (e - 1) * (1 + d * ln2_up) - 10 * d + d * ln2_up, Q(0))
    less("ds-order", "slope in d", e * ln2_up, Q(10))


def packing():
    delta = q("0.18")
    less("ds-pack", "(a) 5 delta + 3 delta^2", 5 * delta + 3 * delta ** 2, Q(1))
    less("ds-pack", "(a) 1 and 2(1+delta)(1-3 delta)", Q(1), 2 * (1 + delta) * (1 - 3 * delta))
    f = q("0.0016")
    eps = 4 * f / (1 - 4 * f)
    less("ds-pack", "(b) relative error of the weights", eps, q("0.0065"))
    less("ds-pack", "(b) 0.99 and the lower bound for pi", q("0.99"), (1 - f) * (1 - eps))
    less("ds-pack", "(b) weight after division", (1 + eps) / q("0.99") ** 2, Q(2))
    rate = q("0.52") ** 2 * 25 / 6
    less("ds-pack", "(b) 1.5 log 2 and the exponent of the degrees", ln2_up * 3 / 2, rate)
    less("ds-pack", "(b) both failure terms over Pr(|V|=M)",
         18 * exp_up(-(rate - ln2_up * 3 / 2) * d) + q("0.375") / g, q("0.01"))
    less("ds-pack", "early rounds: 80 sqrt(2dg) + 1 and g/6", (80 * sqrt_up(2 * d * g) + 1), g / 6)
    shrink = 1 / (1 - Q(1, 100))
    less("ds-pack", "drift constant", 2 * (1 + Q(1, 16)) * shrink ** 2, Q(3))
    less("ds-pack", "variance constant", 4 * (1 + Q(1, 16)) * shrink ** 4, Q(5))
    less("ds-pack", "increment constant", 2 * shrink ** 2, Q(3))
    less("ds-pack", "|eta D|", 1 / (16 * q("1.4") * q("0.1")), q("0.45"))
    x = q("0.45")
    less("ds-pack", "(e^x - 1 - x)/x^2 at 0.45", (exp_up(x) - 1 - x) / x ** 2, q("0.7"))
    tail = Q(25) / (q("2.8") * 3) * (q("0.99") ** 2 - q("0.52") ** 2 / q("0.9"))
    less("ds-pack", "2.02 and the tail exponent per d", q("2.02"), tail)
    less("ds-pack", "probability of an early stop", 6 * exp_up((2 * ln2_up - q("2.02")) * d), q("0.01"))
    less("ds-pack", "e^7 and 80 sqrt(190), squared", exp_up(14), Q(80 ** 2 * 190))
    less("ds-pack", "idle rounds and closed paths over lambda M, d = 95",
         16 + Q(9, 4) * (d * ln2_up / 2 - 7) + q("0.01"), q("0.81") * d)
    less("ds-pack", "slope of the last bound", Q(9, 8) * ln2_up, q("0.81"))
    less("ds-pack", "(0.81*5*sqrt 2/6)^2", (q("0.81") * 5 / 6) ** 2 * 2, q("0.96") ** 2)


def insertions():
    less("ds-overlap", "4g^88 * 32g^2 * e^(-80d), exponent", 80 * -d + 90 * d * ln2_up + 7 * ln2_up, Q(0))


def short_paths():
    less("ds-short", "colours on many fixed paths", 11 * 1000 / q("0.24"), Q(2 ** 16))
    less("ds-short", "2 * 0.317 and 0.998 - 0.3161", 2 * q("0.317"), q("0.998") - q("0.3161"))
    less("ds-short", "complement of the reached set over n",
         q("0.317") * q("0.998") / (q("0.998") - q("0.6331")), q("0.92"))
    less("ds-short", "1/0.315", 1 / q("0.315"), q("3.2"))
    less("ds-short", "4 - 1.918/0.315", 4 - q("1.918") / q("0.315"), Q(-2))
    less("ds-short", "three steps: 1/0.522 - 0.998", 1 / q("0.522") - q("0.998"), q("0.92"))
    less("ds-short", "two steps: 1.5 + 0.001 and 2*0.999*0.76", q("1.501"), 2 * q("0.999") * q("0.76"))


# (K, left end, right end) of the ranges of alpha in Lemma ds-short
RANGES = [(2, q("0.76"), q("0.87")), (3, q("0.522"), q("0.76")), (4, q("3.2") / 7, q("0.522"))]
RANGES += [(K, q("3.2") / (K + 3), q("3.2") / (K + 2)) for K in range(5, 11)]
RANGES += [(11, q("0.24"), q("3.2") / 13)]


def keep_largest(worst, bound, name, value, K):
    """Remember the value of K for which value / bound is largest."""
    if name not in worst or value / bound > worst[name][0] / worst[name][1]:
        worst[name] = (value, bound, K)


def report_largest(worst, label):
    for name, (value, bound, K) in worst.items():
        less(label, f"{name} (tightest for K={K})", value, bound)


def tokens():
    share = q("1.1") * (Q(1, 5000) + Q(1, 30000))
    less("ds-tokens", "token steps over n", share, q("0.000257"))
    less("ds-tokens", "2^28 and unused elements outside a subgroup", Q(2 ** 28),
         (Q(1, 2048) - q("0.000257")) * q("0.24") * g)
    worst = {}
    for K, a, _ in RANGES:
        beta, zeta = a / (5000 * (4 * K + 2)), a / (60000 * K)
        keep_largest(worst, beta, "10^-6 and beta", q("0.000001"), K)
        keep_largest(worst, zeta, "3*10^-7 and zeta", q("0.0000003"), K)
        keep_largest(worst, q("0.001"), "forbidden vertices 2.2K beta/alpha", q("2.2") * K * beta / a, K)
        keep_largest(worst, q("0.95") - 1 / (a ** 2 * beta * g) - 2 * share * q("1.1") / a,
                     "0.94 and the share of triples", q("0.94"), K)
        keep_largest(worst, Q(1), "inner vertices 1.1K beta/alpha^2", q("1.1") * K * beta / a ** 2, K)
        keep_largest(worst, zeta ** 3 * g / 100, "10^7 and the exponent for zeta^3 g", Q(10 ** 7), K)
    report_largest(worst, "ds-tokens")
    less("ds-tokens", "0.85 and 0.94*0.92 - 12/(beta g)", q("0.85"), q("0.94") * q("0.92") - 12 / (q("0.000001") * g))


def base_path():
    h, p = q("0.000257"), q("0.0005")
    less("ds-base", "|F|/n", 2 * h + 2 * p + 2 / (q("0.24") * g), q("0.00152"))
    less("ds-base", "0.9984 and M/n", q("0.9984"), 1 - 2 * h - 2 * p)
    less("ds-base", "0.96 and the share of admissible steps", q("0.96"), 1 - q("0.00152") * 23)
    less("ds-base", "0.99 and the share in the last steps", q("0.99"), 1 - q("0.00152") * 2)
    less("ds-base", "triples with an inner vertex in F", q("0.00152") * 12 / q("0.96"), q("0.02"))
    less("ds-base", "480*11*d*beta^2 g + 12 beta^2 g over beta^3 g^2",
         (480 * 11 * d + 12) / (q("0.000001") * g), q("0.075") * q("0.85"))
    less("ds-base", "ends whose translate meets F, over p", (q("0.00152") + 2 * p) / q("0.99"), q("0.0026"))
    less("ds-base", "80d and 0.00075p", Q(80 * d), q("0.00075") * (p * q("0.24") * g - 1))
    less("ds-base", "pairs of shifted edges, expected number", 2 * p ** 2 / q("0.99") ** 2, Q(1))


# Stated bounds in the table of the paper: connection, splitting, insertion/connection, insertion/insertion
TABLE = {2: "0.0365 0.0008 0.0077 0.0345", 3: "0.0603 0.0025 0.0094 0.0586", 4: "0.0135 0.0048 0.0015 0.0030",
         5: "0.0215 0.0084 0.0023 0.0052", 6: "0.0299 0.0135 0.0033 0.0069", 7: "0.0406 0.0202 0.0044 0.0091",
         8: "0.0538 0.0289 0.0059 0.0117", 9: "0.0699 0.0397 0.0077 0.0146", 10: "0.0890 0.0528 0.0098 0.0181",
         11: "0.1056 0.0654 0.0117 0.0209"}


def moderate():
    less("ds-moderate", "|F|/M", q("0.00152") / q("0.9984"), q("0.0016"))
    less("ds-moderate", "0.987 and 0.99*0.9984", q("0.987"), q("0.99") * q("0.9984"))
    less("ds-moderate", "0.81 and the share of rows outside F", q("0.81"), 1 - 45 * q("0.004") - 45 / (q("0.0001") * g))
    worst = {}
    for K, a, b in RANGES:
        J, K_plus = 4 * K + 1, 3 * K + 1
        beta, zeta, p = a / (5000 * (4 * K + 2)), a / (60000 * K), q("0.000499") * a      # p stands for p/g
        low, high = 1 - q("1.007") * b, 1 - q("0.987") * b          # rho_- and rho_+ at the right end
        left = 1 - q("0.987") * a                                    # rho_+ at the left end
        ratio = high / low
        keep_largest(worst, Q(1), "2^-28/rho_-^J", Q(1, 2 ** 28) / low ** J, K)
        keep_largest(worst, Q(1), "2^-26/(beta rho_-^(K+1))", Q(1, 2 ** 26) / (beta * low ** (K + 1)), K)
        keep_largest(worst, Q(1), "2^-40/(0.75(p/g) rho_-^J)", Q(1, 2 ** 40) / (q("0.75") * p * low ** J), K)
        keep_largest(worst, Q(1, 10 ** 8), "last term in (V4) over its bound",
             1200 * d * J / (q("0.0425") * beta * g * (K + 1) * low ** J), K)
        rows = [q("0.68") * beta ** 3 * g ** 2 * low ** (K + 1) / ((6 + 2 / a) * beta ** 2 * g),
                Q(1, 2 ** 40) * g / J, q("0.48") * zeta ** 2 * g / 2]
        keep_largest(worst, Q(1, 10 ** 7), "46*4096d times the share blocked by one resource",
                     46 * 4096 * d / min(rows), K)
        keep_largest(worst, Q(1), "100d over the exponents for (V1) and (V2)",
             100 * d / min(q("0.9") * q("0.85") * beta * g * low ** (K + 1) / 6 / 243,
                           q("0.81") * p * g * low ** J / J * q("0.0054") / 3), K)
        keep_largest(worst, Q(1, 10 ** 6), "blocks that are not compatible",
             (1 + (J - 1) * (J - 2)) * (1 + J * J) * Q(2) ** 40 / g, K)
        keep_largest(worst, q("0.012"), "second terms for insertions",
             J * K_plus * small * d / (2 * g) * 2 ** 80 * (33 * J ** 4 + 400 * J * (1 + J ** 2)), K)
        main = Q(0)
        for k in range(2, J + 1):
            half = k // 2
            overlap = 1 + q("0.004") * J * k * max(left ** (half - 1), Q(1, half))
            main = max(main, ratio ** (J + k) / (k * high ** half) * overlap)
        values = [small * (4 + 2 / a + 6 * (K + 1)) / (q("0.68") * beta * low ** (K + 1)),
                  24 * K_plus * small / zeta + 40 * d / (q("0.48") * zeta ** 2 * g),
                  q("1.3") * (K + 1) * J * small * ratio ** J / (q("0.6") * p * low ** (K + 1)),
                  q("1.25") * J * K_plus * small / (q("0.75") ** 2 * p) * main]
        for name, value, bound in zip(("connection", "splitting", "insertion/connection", "insertion/insertion"),
                                      values, TABLE[K].split()):
            less("ds-moderate", f"table entry K={K} {name}", value, q(bound))
    report_largest(worst, "ds-moderate")


def dense_reserve():
    beta, gamma, rho = Q(1, 90000), q("0.004"), q("0.021")
    tok = q("1.01") * beta
    at_most("ds-reserve", "0.97 and the share of starts", q("0.97"), 1 - q("0.022") - 2 * gamma)
    less("ds-reserve", "0.83 and the share of colours", q("0.83"), q("0.869") - gamma - q("0.022") - 2 * gamma)
    less("ds-reserve", "theta: p/(0.83g) in two directions", q("1.25") * 2 * gamma / q("0.83") + q("0.001"), q("0.05"))
    less("ds-reserve", "0.81 and Pr(row of a block)", q("0.81"),
         1 - q("0.022") / q("0.97") - 6 * q("0.022") / q("0.83") - 12 / (q("0.83") * g))
    less("ds-reserve", "0.83 and Pr(edge good for a)", q("0.83"),
         1 - q("0.131") / q("0.97") - (q("0.022") + 1 / g) / q("0.83"))
    less("ds-reserve", "colour clashes", q("1.25") * gamma * (1 / q("0.97") + 1 / q("0.83")) + q("0.001"), q("0.02"))
    less("ds-reserve", "0.79 and 0.83*0.99 - 0.02", q("0.79"), q("0.83") * q("0.99") - q("0.02"))
    less("ds-reserve", "0.207 and the share of ordered pairs", q("0.207"),
         2 * (q("0.869") - gamma) - q("1.5") - q("0.022"))
    less("ds-reserve", "100d and exponent for beta^4 g", Q(100 * d), beta ** 4 * g / 4 / 300)
    less("ds-reserve", "0.864 and unused colours for partners", q("0.864"), q("0.869") - gamma - 3 * tok)
    less("ds-reserve", "Pr(row lost to its second spare vertex)",
         (q("0.022") + q("2.2") * beta * gamma + 3 / g) / q("0.22"), q("0.11"))
    less("ds-reserve", "0.58 and 0.75*0.89*0.99", q("0.58"), q("0.75") * q("0.89") * q("0.99"))
    less("ds-reserve", "conflicts of the vertices w+x+y_x", q("1.25") * q("1.1") * q("1.1") / q("0.22"), Q(7))
    less("ds-reserve", "pair/fill conflicts", q("2.2") + q("1.1") * beta + 7 * beta, Q(4))
    less("ds-reserve", "fill/fill conflicts", q("2.2") + 28 * gamma, Q(3))
    keep = (1 - rho) ** 2 * q("0.98")
    less("ds-reserve", "0.020 and |W|/g", q("0.020"), q("0.978") * rho * q("0.997"))
    less("ds-reserve", "|W|/g", rho * q("1.003"), q("0.0211"))
    less("ds-reserve", "pair rows", q("0.18") * q("1.01"), q("0.20") * q("0.98"))
    less("ds-reserve", "fill rows", q("0.44") * q("1.01"), q("0.58") * keep)
    less("ds-reserve", "insertion rows", q("0.70") * q("1.01"), q("0.80") * keep)
    less("ds-reserve", "largest table over g", q("1.1") * gamma * rho ** 2, Q(1, 10 ** 5))
    less("ds-reserve", "additive conflicts over d", Q(33 * 7 ** 4 + 200 * 14 * 50 + 32), Q(220000))
    less("ds-reserve", "additive conflicts over d, other pairs", Q(200 * 14 * 54 + 32), Q(220000))
    less("ds-cells", "1.02e/7", q("1.02") * exp_up(1) / 7, q("0.4"))
    less("ds-cells", "exponent per d", 16 * ln2_up, 14 * q("0.9"))
    less("ds-cells", "e^(-0.9), so log 0.4 < -0.9", q("0.4"), exp_low(q("-0.9")))
    less("ds-cells", "constant e^12", Q(1023 * 100), exp_low(12))
    less("ds-cells", "12 and slack at d = 95", Q(12), (14 * q("0.9") - 16 * ln2_up) * d)
    less("ds-cells", "2i over |W|", (14 * Q(1, 10 ** 10) / q("0.02") + (28 * d + 2) / g) / q("0.02"), q("0.01"))
    less("ds-reserve", "share of rows with two vertices in a cell", 21 * 1024 * 30 * d * Q(2) ** 48 / g, Q(1, 1000))

    less("ds-reserve", "14*1.01/0.020", 14 * q("1.01") / q("0.020"), Q(750))

    kinds = ["split", "connect", "fill"] + list(range(2, 8))

    def spare(t):
        return {"split": 0, "connect": 1, "fill": 2}.get(t, t)

    def size(t):
        if t in ("split", "connect"):
            return q("0.18") * beta ** 2 * rho ** spare(t)
        return (q("0.44") * beta if t == "fill" else q("0.70")) * gamma * rho ** spare(t)

    def conflicts(t, u):
        a, b = spare(t), spare(u)
        pair = ("split", "connect")
        if t in pair and u in pair:
            return q("7.5") * beta ** 3 * rho ** max(a, b)
        if {t, u} & set(pair) and "fill" in (t, u):
            return 5 * beta ** 2 * gamma * rho ** 2
        if t == u == "fill":
            return q("1.4") * beta * gamma * rho ** 4 + q("3.8") * beta ** 2 * gamma * rho ** 2
        if isinstance(t, int) and isinstance(u, int):
            half = u // 2
            overlap = 1 + q("0.05") * t * u * max(rho ** (half - 1), Q(1, half))
            return q("1.25") * gamma * rho ** (t + u - half) * overlap
        other, block = (u, t) if isinstance(t, int) else (t, u)
        if other in pair:
            return q("1.4") * spare(other) * block * beta ** 2 * rho ** block
        return q("1.4") * (1 + 2 * block) * beta * gamma * rho ** block

    def density(t, u):
        a, b = spare(t), spare(u)
        return (conflicts(t, u) + (220000 + 30720 * a * b) * d / g) / (size(t) * size(u)) + 768000 * a * b

    less("ds-reserve", "2^-48 and the smallest table over g", Q(1, 2 ** 48), min(size(t) for t in kinds))
    less("ds-reserve", "one row blocks, times 4096d", Q(5 + 49 * 1024) * 2 ** 48 / g * 4096 * d, Q(1))
    less("ds-reserve", "exceptional tasks", (21 * d + 32) * Q(5 + 49 * 1024) * 2 ** 48 / g, q("0.001"))
    stated = {"split": "0.0031 0.0007 0.0002 0.0001", "connect": "0.0031 0.0290 0.0080 0.0010",
              "fill": "0.0009 0.0080 0.0052 0.0082", "insert": "0.0001 0.0002 0.0015 0.0474"}
    rows = {}
    for t in kinds:
        values = [5 * density(t, "split"), density(t, "connect"), density(t, "fill"),
                  max(35 * density(t, k) / k for k in range(2, 8))]
        key = "insert" if isinstance(t, int) else t
        rows[key] = [max(x) for x in zip(rows.get(key, [Q(0)] * 4), (v * small for v in values))]
    for key, values in rows.items():
        for name, value, bound in zip(("split", "connect", "fill", "insert"), values, stated[key].split()):
            less("ds-reserve", f"table entry {key}/{name}", value, q(bound))
        less("ds-reserve", f"table row {key}, sum of the stated bounds", sum(map(q, stated[key].split())), q("0.06"))


def leftover_vertices():
    m = q("0.0000544")
    e2 = exp_up(2)
    first = 2 * e2 / 64
    second = 2 * e2 * (1 - q("0.5") / q("1.45")) ** 8
    less("ds-fill", "failure of the lists", first / (1 - first) + second ** 2 / (1 - second), q("0.81"))
    less("ds-fill", "length of the lists over m", 8 * q("1.45") + 20, Q(32))
    vertices = q("0.030") + q("0.0211") + (34 + 13 * 32) * m
    colours = q("0.026") + 1 / g + 320 * m
    less("ds-fill", "vertices to avoid", vertices, q("0.076"))
    less("ds-fill", "colours to avoid", colours, q("0.044"))
    less("ds-fill", "selector fails", 7 * q("0.076") + 4 * q("0.044") + 27 / g, Q(1))
    less("ds-fill", "switch fails", 2 * (q("0.076") + q("0.044") + 4 * q("0.0211")) + q("0.5"), Q(1))


def dense():
    beta, gamma, w = Q(1, 90000), q("0.004"), q("0.0211")
    tok = q("1.01") * beta
    less("ds-dense", "|F|/g", w + 2 / g, q("0.0212"))
    less("ds-dense", "vertices to avoid for home edges", q("0.0212") + w + 2 * gamma + 5 * tok, q("0.051"))
    less("ds-dense", "0.864 and colours for home edges", q("0.864"), q("0.869") - gamma - 4 * tok)
    cells = w / 1024 + 1 / g
    less("ds-dense", "f + h over g", cells + 3 * tok, q("0.0000544"))
    less("ds-dense", "f/(f+h)", cells / (cells + q("2.4") * beta), q("0.45"))
    less("ds-dense", "forbidden vertices for ds-fill", q("0.0212") + 2 * gamma + 2 * tok, q("0.030"))
    less("ds-dense", "forbidden colours for ds-fill", w + 1 / g + gamma + 4 * tok, q("0.026"))
    tight = w + 3 / g + 3 * gamma + 6 * tok + 4 * w + 576 * q("0.0000544")
    loose = q("0.13") + 3 / g + 3 * gamma + 6 * tok
    less("ds-dense", "(g-M)/g, tight case", tight, q("0.149"))
    less("ds-dense", "(g-M)/g, loose case", loose, q("0.143"))
    less("ds-dense", "(g - M + 1)/(M - 1)", (q("0.149") + 1 / g) / (q("0.851") - 1 / g), q("0.18"))
    less("ds-dense", "vertices to avoid and free pairs for connections",
         q("0.149") + 1 / g + w, 2 * q("0.851") - q("1.5"))


def distinct(items):
    return len(set(items)) == len(items)


def is_zero_block(block, modulus):
    sums = [sum(x for i, x in enumerate(block) if mask >> i & 1) % modulus for mask in range(1, 2 ** len(block))]
    return sums[-1] == 0 and all(sums[:-1])


def examples():
    v, w, block = 5, 9, (3, 10, 18)
    walk = [v]
    for step in (block[0], w - v) + block[1:]:
        walk.append((walk[-1] + step) % 31)
    report(is_zero_block(block, 31) and walk == [5, 8, 12, 22, 9], "ds-insert", f"insertion in Z_31: {walk}")
    missing = (10, 30, 61)
    tokens = {1: (((50,), (20, 31)), ((41,), (24, 36))), 2: (((35,), (7, 59)), ((26,), (33, 42)))}
    lists = []
    for i, a in enumerate(missing, 1):
        backward = [x for token in tokens.get(i - 1, ()) for x in token[1]]
        forward = [x for token in tokens.get(i, ()) for x in token[0]]
        lists.append([a] + backward + forward)
    good = distinct([x for one in lists for x in one]) and [sum(one) for one in lists] == [101, 202, 202]
    good = good and all(sum(f + b) % 101 == 0 for pair in tokens.values() for f, b in pair)
    report(good, "ds-split", f"lists in Z_101: {lists}")


for part in (examples, tools, packing, insertions, short_paths, tokens, base_path, moderate, dense_reserve,
             leftover_vertices, dense):
    part()
if failed:
    print("FAIL", len(failed), failed[0])
    sys.exit(1)
print("PASS")
