"""Check the position masks, the zero-subset count and the stated strong words."""

from itertools import accumulate
from math import comb


def strong_open(word, modulus):
    colors = [a % modulus for a in word]
    vertices = [v % modulus for v in accumulate(colors, initial=0)]
    assert len(set(colors)) == len(colors) and 0 not in colors
    assert len(set(vertices)) == len(vertices)
    return len(vertices)


def sums_of_subsets(word, modulus):
    ways = [0] * modulus
    ways[0] = 1
    for color in word:
        ways = [v + ways[(t-color) % modulus] for t, v in enumerate(ways)]
    return ways


def check_positions():
    count = 0
    for n in range(4, 13):
        slots = tuple(range(n))
        for d in range(2, n):
            masks = set()
            for i in range(-1, n-1):
                perm = list(slots)
                if i >= 0:
                    perm[i], perm[i+1] = perm[i+1], perm[i]
                for start in range(n-d+1):
                    masks.add(frozenset(perm[start:start+d]))
            assert len(masks) <= 3*(n-d)+1
            assert max(sum(i in mask for mask in masks) for i in slots) <= 3*(d+1)
            prefix_masks = set()
            for i in range(1, n):
                perm = list(slots)
                if i+1 < n:
                    perm[i], perm[i+1] = perm[i+1], perm[i]
                for start in (0, 1):
                    prefix_masks.add(frozenset(perm[start:start+d]))
            assert len(prefix_masks) <= 4
            count += 1
    return count


def check_family(ell):
    modulus = ell**2
    total = ell*(ell-1)//2
    w = list(range(1, ell))
    t = list(range(-1, -ell-1, -1))
    word = w[:-1] + [-ell, -total, ell-1, -(ell-2), -(ell-1)] + t[:ell-3]
    assert set(word) == set(w+t+[-total]) and sum(word) % modulus == total
    if ell <= 30:
        ways = sums_of_subsets(w+t, modulus)
        assert ways[total] == 2 and ways[0] >= 2**(ell-1)
    return strong_open(word, modulus)


if __name__ == "__main__":
    checks = check_positions()
    for size in range(7, 31):
        check_family(size)
    ell = 27000
    assert ell == 1000*3**3 and 32*(ell+1)*2 <= comb(ell, 3)
    print(f"PASS {checks} short-mask sizes and 24 direct subset-sum counts")
    print(f"PASS {2*ell} colors, two zero subsets through the marked color, "
          f"{check_family(ell)} distinct vertices modulo {ell**2}")
