"""Recompute the index-two mixed coefficient certificates for k=10,11,12.

Columns give the binary quotient word, fixed positions, monomial multiplier
positions (with repetition), and the signed coefficient. Positions are
zero-based, a=10, b=11. A dash denotes an empty list. The target monomial
has exponent b-1 at every free slot of a fiber with b free elements.
"""

import itertools
import math
from collections import defaultdict

DATA = """
0010010001 2 16 -34
0001011000 2 - -225
0010011100 - 3 -144
0110010001 1 - -263
0110010011 - - 24685
0010011101 - - -9974
1010100111 - 7 -38785
1111010001 - 2 -497
1111101100 - - 4556
1101111010 2 - -2079
1101101111 5 1189 2848
1111010111 2 - 6461
1101111111 27 4669 2676
1111111011 8 0115 -797
1111111111 58 0234 -366
1111111111 08 1359 -703
01000011000 - - -5105416
10010001000 8 9 6181
01001001001 17 - 37868
10010010100 8 4 333745
11001000101 - 9 -54406
11001000110 - - -524386
10010110110 - - 1871040
10011010011 - 6 -2366084
10101111100 - - -468444
11010011011 - - -695182
11111001011 6 002 -64384
11111011001 8 34 54524
01111111110 08a - 15272
11111101110 3a - -35378
11111110111 09 - 11392
11111111011 18 0334467 65427
11111111111 57 026699 5035
11111111111 24 33669a -38454
010000100100 14 - 286246
000110010000 14 29 -1131
000010011010 7a - 28550
010010000101 4b - -521876
010000101011 - - -157731478
100010010101 - 26 151200152
001000101111 - 1 2941760
100111000101 - 9 -3435098
111010001110 - - -73637476
100100101111 - - 51069718
111001110110 8 - -885744
101111101001 9 - -20536664
110111110110 28b 004 -4386257
111110101110 57b 2aa 1245467
111101101111 37 8 4986477
111111110101 89a 166 -798358
101111111111 12a 6 -869266
111111111101 37a 8 -153534
111111111111 68a 5 -1626292
111111111111 159 3 672726
"""


def slots(s):
    return [] if s == "-" else [int(c, 12) for c in s]


def coefficient(word, fixed, multiplier, quotient_prefixes=None):
    """Extract the top coefficient on the grids within each quotient fiber."""
    n = len(word)
    free = [i for i in range(n) if i not in fixed]
    fiber = [[i for i in free if word[i] == h] for h in range(max(word) + 1)]
    if quotient_prefixes is None:
        quotient_prefixes = [s % 2 for s in itertools.accumulate(word, initial=0)]
    if len(set(fixed)) != len(fixed) or any(i not in range(n) for i in fixed):
        raise ValueError("invalid fixed position")
    if any(i not in free for i in multiplier):
        raise ValueError("the multiplier refers to a fixed position")
    groups = [[x - len(f) // 2 for x in range(len(f))] for f in fiber]
    left = [(1 << len(f)) - 1 for f in fiber]
    denominator = math.prod(
        (-1) ** (len(f) * (len(f) - 1) // 2)
        * math.prod(math.factorial(j) for j in range(1, len(f)))
        for f in fiber
    )
    ends = [[] for _ in range(n + 1)]
    for j in range(2, n + 1):
        for i in range(j - 1):
            if j - i < n and quotient_prefixes[i] == quotient_prefixes[j]:
                if not any(i <= z < j for z in free):
                    raise ValueError("a zero-label interval was entirely fixed")
                ends[j].append(i)
    if sum(map(len, ends)) + len(multiplier) != sum(
        len(f) * (len(f) - 1) // 2 for f in fiber
    ):
        raise ValueError("the multiplier does not complete the top degree")
    factors = [[x ** multiplier.count(i) for x in groups[word[i]]] for i in range(n)]
    prefix = [0] * (n + 1)

    def visit(i, term):
        if i == n:
            return term
        h = word[i]
        fixed_here = i in fixed
        previous = left[h]
        choices = 1 if fixed_here else previous
        result = 0
        while choices:
            bit = choices & -choices
            choices -= bit
            j = bit.bit_length() - 1
            weight = term
            if fixed_here:
                x = 0
            else:
                x = groups[h][j]
                weight *= factors[i][j]
                if (previous & (bit - 1)).bit_count() % 2:
                    weight = -weight
            prefix[i + 1] = prefix[i] + x
            for start in ends[i + 1]:
                weight *= prefix[i + 1] - prefix[start]
                if not weight:
                    break
            if weight:
                if not fixed_here:
                    left[h] = previous ^ bit
                result += visit(i + 1, weight)
                left[h] = previous
        return result

    quotient, remainder = divmod(visit(0, 1), denominator)
    if remainder:
        raise ArithmeticError("inexact Vandermonde division")
    return quotient


def direct_example():
    # Multiply the linear factors in the truncated polynomial ring. Each state
    # encodes a multidegree in base 8. This uses no permutation/grid formula.
    word = (0, 1, 1, 0, 0, 1, 0, 0, 0, 1)
    free = (0, 2, 3, 4, 5, 6, 7, 8, 9)
    bounds = [sum(word[j] == word[i] for j in free) - 1 for i in free]
    base = {i: 8**i for i in free}
    cap = dict(zip(free, bounds))
    fac = [
        [(i, -1), (j, 1)]
        for i, j in itertools.combinations(free, 2)
        if word[i] == word[j]
    ]
    for a, b in itertools.combinations(range(11), 2):
        if 2 <= b - a < 10 and sum(word[a:b]) % 2 == 0:
            fac.append([(i, 1) for i in free if a <= i < b])
    poly = {0: 1}
    for f in sorted(fac, key=len):
        nxt = defaultdict(int)
        for exponent, c in poly.items():
            for i, sign in f:
                if (exponent // base[i]) % 8 < cap[i]:
                    nxt[exponent + base[i]] += c * sign
        poly = {e: c for e, c in nxt.items() if c}
    target = sum(base[i] * cap[i] for i in free)
    if poly.get(target, 0) != -263:
        raise ArithmeticError("direct coefficient mismatch")
    return -263


if __name__ == "__main__":
    coefficients = defaultdict(list)
    for line in DATA.strip().splitlines():
        labels, fixed, multiplier, expected = line.split()
        word = tuple(map(int, labels))
        if any(h not in (0, 1) for h in word):
            raise ValueError(f"invalid binary word {labels}")
        value = coefficient(word, slots(fixed), slots(multiplier))
        if value != int(expected) or value == 0:
            raise ArithmeticError(f"{line}: computed {value}")
        coefficients[len(word), sum(word)].append(value)
    expected_rows = {(k, w) for k in (10, 11, 12) for w in range(3, k + 1)}
    if set(coefficients) != expected_rows:
        raise ArithmeticError("missing or unexpected profile")
    for k in (10, 11, 12):
        divisors = []
        for w in range(3, k + 1):
            pair = coefficients[k, w]
            divisor = math.gcd(*pair)
            if len(pair) != 2 or divisor & (divisor - 1):
                raise ArithmeticError(f"k={k} w={w}: {pair}")
            divisors.append(divisor)
        print(f"k={k} gcds={divisors}")
    print(f"Direct product coefficient = {direct_example()}")
    print("PASS: 54 coefficients in 27 profiles")
