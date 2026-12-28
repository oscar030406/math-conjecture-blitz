"""Check the inequalities and the examples in the section on sets of at least 2^96 elements.

Every comparison uses exact rational numbers.  The numbers pi, e and log 2 enter
through rational bounds.  Quantities that depend on n are evaluated at n = 2^96,
and the paper says why larger n are easier.  Each line shows the label of the
statement in the paper.  The last line is PASS, and the exit code is 0, only if
every check holds.
"""
from fractions import Fraction as Q
from itertools import combinations
import sys

PI_UP = Q(355, 113)
SQRT_PI_UP = Q("1.7725")
E_LOW, E_UP = Q("2.7182"), Q("2.7183")
LOG2_LOW = Q("0.693")

n = 2**96
t = 96                                   # smallest value of t
t_by_n, t2_by_n, t3_by_n = (Q(97**j, n) for j in (1, 2, 3))   # upper bounds for t/N, t^2/N, t^3/N
rho0, rho = Q("0.24391"), Q("0.244")
failed = []


def check(label, what, ok):
    if not ok:
        failed.append(label)
    print(f"{'ok  ' if ok else 'FAIL'} {label:16s} {what}")


def less(label, what, small, large):
    check(label, f"{what}: {float(small):.7g} < {float(large):.7g}", small < large)


def at_most(label, what, small, large):
    check(label, f"{what}: {float(small):.7g} <= {float(large):.7g}", small <= large)


def constants():
    less("constants", "pi < 1.7725^2", PI_UP, SQRT_PI_UP**2)
    less("constants", "derivative of (1+log N)^3/N is negative: 3/97 < log 2", Q(3, 97), LOG2_LOW)
    less("eq:lg-num", "t^3/N < 2e-23", t3_by_n, Q(2, 10**23))
    at_most("eq:lg-num", "(64t+2)b+10 <= 2600t^2", (64 * t + 2) * 40 * t + 10, 2600 * t * t)
    less("eq:lg-num", "2600t^2 < 1e-20 n", 2600 * t2_by_n * Q(n + 1, n), Q(1, 10**20))


def characters():
    m = 2**95                            # a lower bound for M
    at_most("lem:lg-ball", "(64/49)(M+2)/M^2 <= 4/(3M)", Q(64 * (m + 2), 49 * m), Q(4, 3))
    less("lem:lg-ball", "2600t^2 < n/4096", 2600 * t2_by_n * Q(n + 1, n), Q(1, 4096))
    at_most("lem:lg-ball", "(1/46)^2 <= 2n/(4096(n+1))", Q(1, 46**2), Q(2 * n, 4096 * (n + 1)))
    at_most("lem:lg-ball", "3*46*4/3 <= 184", Q(3 * 46 * 4, 3), 184)
    less("lem:lg-ball", "2/46 < 1/2", Q(2, 46), Q(1, 2))
    less("lem:lg-ball", "184 sqrt(pi)/2 < 164", 92 * SQRT_PI_UP, 164)


def gaps():
    ratio = 1 / (1 - Q(1, 10**20))       # an upper bound for N/M
    less("lem:lg-gaps", "32(M+b)/M < 33", 32 * (1 + 40 * t_by_n * ratio), 33)
    less("lem:lg-gaps", "e^33 < 2^48", E_UP**33, 2**48)
    less("lem:lg-gaps", "40t 2^(-16t) < 1/2", Q(40 * t, 2**(16 * t)), Q(1, 2))
    less("lem:lg-gaps", "2 < e", 2, E_LOW)
    less("lem:lg-gaps", "pi(40t+1) < 144t", PI_UP * (40 * t + 1), 144 * t)
    less("lem:lg-gaps", "(N/M)^3 < (329/328)^2", ratio**3, Q(329, 328)**2)
    less("lem:lg-gaps", "(329*12)^2 t/N < 1e-18", (329 * 12)**2 * t_by_n, Q(1, 10**18))
    less("lem:lg-gaps", "1/4.1 < 0.243903", 1 / Q("4.1"), Q("0.243903"))
    less("lem:lg-gaps", "(1+1/n)/4.1 + 1/N + 1e-9 < 0.24391",
         (1 + Q(1, n)) / Q("4.1") + Q(1, n) + Q(1, 10**9), rho0)
    less("lem:lg-gaps", "64tb < M", 2560 * t2_by_n * ratio, 1)
    less("lem:lg-gaps", "128tb/(0.999N) < 1e-19", 5120 * t2_by_n / Q("0.999"), Q(1, 10**19))
    less("lem:lg-gaps", "0.24391 + 1e-19 < 0.244", rho0 + Q(1, 10**19), rho)


def first_subgroup():
    less("lem:lg-first", "10b < N", 400 * t_by_n, 1)
    at_most("eq:lg-long-route", "8/0.976 <= 8.2", 8 / (4 * rho), Q("8.2"))
    less("eq:lg-long-route", "2*0.976^40 < 0.76", 2 * (4 * rho)**40, Q("0.76"))
    less("eq:lg-long-route", "8.2*0.76^96 < 1e-10", Q("8.2") * Q("0.76")**96, Q(1, 10**10))
    at_most("lem:lg-first", "2N^2/(0.999N(0.999N-1)) <= 2.01",
            2 / (Q("0.999") * (Q("0.999") - Q(1, n))), Q("2.01"))
    at_most("lem:lg-first", "396*4.02*36/3 <= 20000", 396 * Q("4.02") * 36 / 3, 20000)
    less("lem:lg-first", "20000 b^3/N < 1e-13", 20000 * 40**3 * t3_by_n, Q(1, 10**13))
    less("lem:lg-first", "2/(N-1) + 1e-10 + 1e-13 < 1",
         Q(2, n - 1) + Q(1, 10**10) + Q(1, 10**13), 1)


def subgroup_with_few_exceptions():
    size = 2**30
    share = Q(1, 2048)                   # R/n
    kept = {1: "0.996", 2: "0.97", 3: "0.99", 4: "0.92"}
    for index, f, w in ((1, 1, 12), (2, 8, 12), (3, 8, 3), (4, 64, 3)):
        at_most("eq:lg-kept", f"index {index}: {kept[index]} <= 1-(1+w/2)f/2048",
                Q(kept[index]), 1 - (1 + Q(w, 2)) * f * share)
        room = ((w + 3) * (1 + Q(w, 2)) + Q(1, 2)) * f
        less("lem:lg-return", f"index {index}: (2w+2)/n + {float(room)}/2048 < 1",
             Q(2 * w + 2, size) + room * share, 1)
    less("lem:lg-return", "4.1/6 < 0.69", Q("4.1") / 6, Q("0.69"))
    less("lem:lg-return", "|H|/n + 1/n < 2*0.92 for index at least 3",
         Q("4.1") / 3 + Q(1, size), 2 * Q("0.92"))
    less("lem:lg-return", "1/2048 < 0.97-4.1/5", share, Q("0.97") - Q("4.1") / 5)
    less("lem:lg-return", "9*4.1/0.01 < n/2048", 9 * Q("4.1") * 100, size * share)
    less("lem:lg-return", "3690 < 0.01n", 3690, size * Q("0.01"))
    less("lem:lg-return", "2*0.28 < 0.96-0.28", 2 * Q("0.28"), Q("0.96") - Q("0.28"))
    less("eq:lg-step", "0.28*0.96/0.40 < 0.68", Q("0.28") * Q("0.96") / Q("0.40"), Q("0.68"))
    less("lem:lg-return", "4.1-(0.97+9*0.27) < 0.75",
         Q("4.1") - Q("0.97") - 9 * Q("0.27"), Q("0.75"))
    less("lem:lg-return", "0.21 < 0.97*0.22", Q("0.21"), Q("0.97") * Q("0.22"))
    less("lem:lg-return", "83/n < 0.21", Q(83, size), Q("0.21"))


def last_step():
    less("eq:lg-density", "0.24 < 0.996/4.1", Q("0.24"), Q("0.996") / Q("4.1"))
    less("eq:lg-density", "0.24 < 0.92/2.05", Q("0.24"), Q("0.92") / Q("2.05"))
    less("eq:lg-density", "2^95 < 0.92^3 * 2^96", 2**95, Q("0.92")**3 * n)
    less("eq:lg-density", "1/0.48 < 4.1", 1 / Q("0.48"), Q("4.1"))
    less("eq:lg-density", "1.49 < 0.24*1.84^3", Q("1.49"), Q("0.24") * Q("1.84")**3)


def index_set(kind, position, first):
    if kind == "v":
        return set(range(first, position + 1))
    return set(range(first, position)) | {position + 1}


def table():
    c, four = 0, {-1, 0, 1, 2}
    expected = {("v", -1): {-1}, ("u", -1): {0}, ("v", 0): {-1, 0}, ("u", 0): {-1, 1},
                ("v", 1): {-1, 0, 1}, ("u", 1): {-1, 0, 2}, ("u", -2): {-1}, ("u", 2): {-1, 0, 1}}
    options = [(kind, p) for kind in "uv" for p in range(c - 6, c + 7)]
    parts = {o: index_set(*o, c - 8) & four for o in options}
    check("tab:lg-index", "the ten rows",
          all(parts[o] == expected.get(o, set() if o[1] < 0 else four) for o in options))
    check("tab:lg-index", "distance of positions <= size of the support",
          all(abs(x[1] - y[1]) <= len(index_set(*x, c - 8) ^ index_set(*y, c - 8)) > 0
              for x, y in combinations(options, 2)))


def partial_sums(steps, modulus):
    sums = [0]
    for step in steps:
        sums.append((sums[-1] + step) % modulus)
    return sums


def is_sequencing(steps, modulus):
    sums = partial_sums(steps, modulus)
    return len(set(sums[1:])) == len(steps) and 0 not in sums[1:-1]


def examples():
    before, after = [1, 2, 3, 5, 9, 2], [1, 2, 3, 9, 5, 2]
    check("ex:lg-circle", "vertices before and after the exchange",
          partial_sums(before, 11)[1:] == [1, 3, 6, 0, 9, 0]
          and partial_sums(after, 11)[1:] == [1, 3, 6, 4, 9, 0])
    check("ex:lg-circle", "(1,2,3,9,5) is a sequencing", is_sequencing(after[:-1], 11))

    def form(plus, minus):
        return {i: (i in plus) - (i in minus) for i in range(-8, 8)}
    first = form(index_set("v", 3, -8), index_set("v", 0, -8))
    second = form(index_set("u", 0, -8), index_set("v", -2, -8))
    check("ex:lg-two", "the two equations and the determinant -1",
          {i for i in first if first[i]} == {1, 2, 3} and {i for i in second if second[i]} == {-1, 1}
          and first[-1] * second[2] - first[2] * second[-1] == -1)

    segment = {i for p in range(10, 14) for i in (p, p + 1)}
    other = {i for p in range(14, 18) for i in (p, p + 1)}
    check("ex:lg-joined", "the segments share the index 14",
          13 - 10 < 17 - 13 and 17 - 14 < 14 - 10
          and segment & other == {14} and segment | other == set(range(10, 19)))

    steps = [2, 1, 34, 4, 5, 8]
    sums = partial_sums(steps, 40)
    check("ex:lg-insert", "the insertion into (2,4,8)",
          is_sequencing([2, 4, 8], 40) and is_sequencing(steps, 40)
          and sums == [0, 2, 3, 37, 1, 6, 14] and (1 + 5 + 34) % 40 == 0)


def main():
    constants()
    characters()
    gaps()
    first_subgroup()
    subgroup_with_few_exceptions()
    last_step()
    table()
    examples()
    if failed:
        print("FAIL:", ", ".join(failed))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
