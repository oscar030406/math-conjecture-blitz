"""Check the finite prime-field cases for unions of multiplicative cosets of index at most seven."""

from itertools import combinations, product
from math import comb, isqrt


def primes_up_to(limit):
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[:2] = bytes(2)
    for prime in range(2, isqrt(limit) + 1):
        if is_prime[prime]:
            start = prime * prime
            is_prime[start::prime] = bytes(1 + (limit - start) // prime)
    return [number for number, prime in enumerate(is_prime) if prime]


def prime_divisors(number):
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            yield divisor
            while number % divisor == 0:
                number //= divisor
        divisor += 1
    if number > 1:
        yield number


def primitive_root(prime):
    factors = tuple(prime_divisors(prime - 1))
    return next(g for g in range(2, prime)
                if all(pow(g, (prime - 1) // q, prime) != 1 for q in factors))


def patterns(index, size):
    """Partition the subsets of exponent classes by translation modulo the index."""
    remaining = set(combinations(range(index), size))
    representatives = []
    covered = 0
    while remaining:
        pattern = min(remaining)
        orbit = {tuple(sorted((i + shift) % index for i in pattern))
                 for shift in range(index)}
        if not orbit <= remaining:
            raise ValueError("overlapping translation orbits")
        remaining.difference_update(orbit)
        covered += len(orbit)
        representatives.append(pattern)
    if covered != comb(index, size):
        raise ValueError("missing exponent patterns")
    return representatives


def fourier_bound_suffices(prime, index, size):
    # Round the intersection size DOWN and the square-root error UP.
    upper = isqrt(prime - 1) + 1
    lower = (prime - 2 - 3 * (index - 1)
             - (index - 1) * (index - 2) * upper) // (index * index)
    order = (prime - 1) // index
    return (order > 1 and lower > 0
            and lower ** (size - 1) > order * upper ** (size - 2))


def proposals(prime, index, base, multiplier):
    """Generate the representatives used by the finite certificates."""
    yield base
    # Each nonzero index-th power is in the subgroup.
    for shift in range(1, min(prime - len(base), 256)):
        yield (base[0], *(value * pow(shift + i, index, prime) % prime
                          for i, value in enumerate(base[1:])))
    for factors in product((1, multiplier), repeat=len(base) - 1):
        yield (base[0], *(value * factor % prime for value, factor in zip(base[1:], factors)))


def distinct_seeds(prime, order, multiplier, steps):
    """The affine image of the first row starts at its step sum."""
    seed = sum(steps) % prime
    labels = set()
    for step in steps:
        label = pow(seed, order, prime)
        if label == 0 or label in labels:
            return False
        labels.add(label)
        seed = (seed + (multiplier - 1) * step) % prime
    return True


def verify_polygon(prime, order, root, multiplier, pattern, steps):
    # Reconstruct the actual polygon vertices from edge differences.  Its first
    # vertex is forced by final = multiplier * first and the sum of its edges.
    if len(steps) != len(pattern):
        raise ValueError("wrong number of edges")
    if any(pow(x, order, prime) != pow(root, i * order, prime)
           for x, i in zip(steps, pattern)):
        raise ValueError("edge in the wrong coset")
    first = sum(steps) * pow(multiplier - 1, -1, prime) % prime
    point = first
    vertex_labels = set()
    for step in steps:
        vertex_labels.add(pow(point, order, prime))
        point = (point + step) % prime
    if (point != multiplier * first % prime or 0 in vertex_labels
            or len(vertex_labels) != len(steps)):
        raise ValueError("polygon certificate failed")


def verify_trivial_subgroup(prime, steps):
    # In the four cases in F_7, exponent order itself is a strong word.
    visited = {0}
    total = 0
    for position, step in enumerate(steps, 1):
        total = (total + step) % prime
        if total in visited and not (position == len(steps) and total == 0):
            raise ValueError("repeated prefix in the direct word")
        visited.add(total)


def main():
    # At smaller indices every proper pattern has at most three cosets.
    # The whole multiplicative group has the ordering by primitive powers.
    primes = primes_up_to(8 * 7 ** 5)
    polygon_count = direct_count = 0
    for index in (5, 6, 7):
        for size in range(4, index):
            representatives = patterns(index, size)
            prime_count = polygons = direct = 0
            for prime in primes:
                if prime >= 8 * index ** 5:
                    break
                if (prime - 1) % index or fourier_bound_suffices(prime, index, size):
                    continue
                prime_count += 1
                root = primitive_root(prime)
                order = (prime - 1) // index
                multiplier = pow(root, index, prime)
                for pattern in representatives:
                    base = tuple(pow(root, i, prime) for i in pattern)
                    if order == 1:
                        verify_trivial_subgroup(prime, base)
                        direct += 1
                        continue
                    candidates = proposals(prime, index, base, multiplier)
                    for steps in candidates:
                        if distinct_seeds(prime, order, multiplier, steps):
                            verify_polygon(prime, order, root, multiplier, pattern, steps)
                            polygons += 1
                            break
                    else:
                        raise ValueError(f"no polygon for p={prime}, d={index}, pattern={pattern}")
            print(f"d={index} t={size}: {prime_count} primes, "
                  f"{polygons} polygons, {direct} direct words", flush=True)
            polygon_count += polygons
            direct_count += direct
    print(f"PASS {polygon_count} polygons and {direct_count} direct words")


if __name__ == "__main__":
    main()
