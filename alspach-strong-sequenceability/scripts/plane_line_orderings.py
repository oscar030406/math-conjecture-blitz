"""Verify strong orderings of all unions of punctured lines in a finite plane."""
from collections import Counter
from fractions import Fraction
from math import factorial, gcd, isqrt, prod


def prime_factors(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def field(q, p):
    # An element is the integer encoding its polynomial coefficients in base p.
    # A full orbit of length q-1 proves all nonzero residues of this polynomial
    # quotient ring are units, so it also proves that the modulus is irreducible.
    n = q - 1
    if q == p:
        g = next(a for a in range(2, q)
                 if all(pow(a, n // s, q) != 1 for s in prime_factors(n)))
        powers = [1]
        for _ in range(1, n):
            powers.append(powers[-1] * g % q)
        return 0, powers, lambda a, b: (a - b) % q

    def subtract(a, b):
        value = 0
        place = 1
        while a or b:
            value += (a % p - b % p) % p * place
            place *= p
            a //= p
            b //= p
        return value

    for low in range(1, q):
        if low % p == 0:
            continue
        # Reject reducible moduli cheaply by trying their possible monic
        # divisors of degree at most half the degree of the candidate.
        scale = p
        reducible = False
        while scale * scale <= q and not reducible:
            for divisor in range(scale + 1, 2 * scale):
                if divisor % p == 0:
                    continue
                remainder = q + low
                place = q // scale
                while place:
                    digit = remainder // (place * scale)
                    for _ in range(digit):
                        remainder = subtract(remainder, divisor * place)
                    place //= p
                if remainder == 0:
                    reducible = True
                    break
            scale *= p
        if reducible:
            continue

        def product(a, b):
            value = 0
            while b:
                for _ in range(b % p):
                    value = subtract(value, subtract(0, a))
                a *= p
                if a >= q:
                    quotient, a = divmod(a, q)
                    for _ in range(quotient):
                        a = subtract(a, low)
                b //= p
            return value

        for g in range(p, q):
            powers = [1]
            value = product(1, g)
            while value != 1 and value:
                powers.append(value)
                value = product(value, g)
            if len(powers) == n and value == 1:
                return q + low, powers, subtract
    raise ValueError(q)


def partitions(total, least=1):
    if total == 0:
        yield ()
    for part in range(least, total + 1):
        for suffix in partitions(total - part, part):
            yield (part,) + suffix


def cosine_lower(n, i):
    # 3.1415 < pi < 3.1416. On [0,pi], the error from the lower endpoint
    # is at most 1/10000 by the Lipschitz bound. The Taylor sum through
    # the negative degree-14 term is a lower bound at this endpoint.
    x = Fraction(6283 * min(i, n-i), 1000*n)
    term = approximation = Fraction(1)
    for k in range(1, 8):
        term *= -x*x / ((2*k-1)*(2*k))
        approximation += term
    return (10000*approximation).__floor__()-1


def field_bounds(q, p, prime_divisors):
    _, powers, subtract = field(q, p)
    n = q-1
    log = {x: i for i, x in enumerate(powers)}
    primitive = [gcd(i, n) == 1 for i in range(n)]
    prim_exps = [i for i in range(n) if primitive[i]]
    prim_values = [powers[i] for i in prim_exps]
    rad = prod(prime_divisors)
    min_cos = [cosine_lower(n, i) for i in range(n)]
    cos_rows = [[min_cos[(i*j) % n] for j in range(n)]
                for i in range(1, n//2+1)]
    lower = intersection = 0
    k = powers[1]
    for a in range(rad):
        # Maximum intersection of primitive copies with distinct centers.
        counts = [0]*q
        scaled = [powers[(a+j) % n] for j in prim_exps]
        for x in prim_values:
            for y in scaled:
                counts[subtract(x, y)] += 1
        intersection = max(intersection, max(counts[1:]))
        # Lowest real Fourier coefficient of the allowed ratio graph.
        D = []
        for j, b in enumerate(powers):
            diff = subtract(k, b)
            if diff and primitive[(a+log[diff]) % n]:
                D.append(j)
        assert len(D) >= len(prim_values)-1
        lower = min(lower, min(sum(row[j] for j in D) for row in cos_rows))
    return powers, log, subtract, intersection, lower//10000, rad


def gap_check(q, m, powers, log, subtract):
    n = q-1
    h = n-m
    assert h > 0
    # Divide all nonzero field quantities by using exponents. A gap j
    # contributes log(k*g^j-1); -1 here denotes a zero field factor.
    diff = [[log.get(subtract(powers[(i+j) % n], 1), -1)
             for j in range(h+2)] for i in range(n)]
    units = [gcd(i, n) == 1 for i in range(n)]
    def accepted(counts):
        entries = list(counts.items())
        for i in range(1, n):
            row = diff[i]
            ordinary = m*row[0]-i
            zero_gap = 0
            for j, count in entries:
                if row[j] == -1:
                    zero_gap = j
                    if count > 1:
                        break
                else:
                    ordinary -= count * row[j]
            else:
                if zero_gap:
                    if units[(ordinary-zero_gap) % n]:
                        return True
                elif any(units[(ordinary+row[b]-b) % n] for b, _ in entries):
                    return True
        return False
    number = 0
    for parts in partitions(h):
        if len(parts) > m:
            continue
        counts = Counter(i+1 for i in parts)
        if len(parts) < m:
            counts[1] = m-len(parts)
        assert sum(j*c for j, c in counts.items()) == n
        if not accepted(counts):
            raise ValueError(("OPEN", q, m+1, sorted(counts.items())))
        number += 1
    return number


def cover_field(q, p, phi, factors, remaining):
    powers, log, subtract, overlap, eigen, rad = field_bounds(q, p, factors)
    counts = [0, 0, 0]
    profiles = 0
    for t in remaining:
        m = t-1
        if phi*phi > phi + (m-1)*overlap:
            counts[0] += 1
            continue
        n = q-1
        degree = ((phi-1)*m+eigen*(n-m))//n
        r = m-degree
        if (m >= 6 and 0 < r < m and
                5*rad*m*(r+1)**(m-r)*factorial(r) <
                2**(m-r)*factorial(m)):
            counts[1] += 1
            continue
        profiles += gap_check(q, m, powers, log, subtract)
        counts[2] += 1
    print("q", q, "t", len(remaining), "intersection/permanent/gap", *counts,
          "gap_profiles", profiles)
    return profiles


def main():
    bound = 65535
    primes = [[] for _ in range(bound+1)]
    characteristic = [0]*(bound+1)
    phi = list(range(bound+1))
    for p in range(2, bound+1):
        if primes[p]:
            continue
        for k in range(p, bound+1, p):
            primes[k].append(p)
            phi[k] -= phi[k] // p
        k = p
        while k <= bound:
            characteristic[k] = p
            k *= p

    exceptions = []
    profile_total = 0
    case_total = 0
    for q in range(4, bound+1):
        if not characteristic[q]:
            continue
        n = q-1
        start, end = phi[n]+3, q-2
        if start > end:
            continue
        factors = primes[n]
        sigma = Fraction(2**len(factors)-1)
        delta = Fraction(1)
        for i in reversed(range(len(factors))):
            delta -= Fraction(1, factors[i])
            if delta > 0:
                l = len(factors)-i
                sigma = min(sigma, 2**i * (2+(l-1)/delta)-1)
        u, v = sigma.numerator**2, sigma.denominator**2
        join = isqrt(2*n)+2

        def chain(j, e_upper):
            L = q-e_upper-2
            return L > 0 and j*L*v > u*(L+2)

        j = (start-1)//2
        if chain(j, j+join):
            continue
        remaining = []
        for t in range(start, end+1):
            m = t-1
            s = q-m
            if (s-1)**2*v > u*s:
                continue
            j = m//2
            if chain(j, min(m, j+join)):
                continue
            remaining.append(t)
        if remaining:
            exceptions.append(q)
            case_total += len(remaining)
            profile_total += cover_field(q, characteristic[q], phi[n], factors, remaining)
    print("PASS", len(exceptions), "fields,", case_total, "(q,t) pairs,", profile_total, "gap profiles")


if __name__ == "__main__":
    main()
