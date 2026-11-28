"""Check quotient block expansions and a fixed-path obstruction by interval sums."""
from itertools import combinations, permutations, product


def add(a, b, moduli):
    return tuple((x+y) % m for x, y, m in zip(a, b, moduli))


def subtract(a, b, moduli):
    return add(a, tuple(-y for y in b), moduli)


def strong(word, moduli):
    zero = (0,) * len(moduli)
    for i in range(len(word)):
        value = zero
        for j in range(i, len(word)):
            value = add(value, word[j], moduli)
            if value == zero and (i or j+1 != len(word)):
                return False
    return True


def steps(vertices, moduli):
    return [subtract(v, u, moduli) for u, v in zip(vertices, vertices[1:])]


def insert_positive(carriers, other, forbidden, height_modulus):
    """Equal positive weights have value (1,h). The other steps have weight > 0."""
    left, extra = list(carriers), iter(other)
    word, weight, height = [], 0, 0
    while len(left) >= 2:
        chunk = []
        for _ in range(len(left)-2):
            step = next(extra, None)
            if step is None:
                break
            chunk.append(step)
        for carrier in left:
            w, h = weight, height
            for dw, dh in [carrier, *chunk]:
                w, h = w+dw, (h+dh) % height_modulus
                if forbidden.get(w) == h:
                    break
            else:
                left.remove(carrier)
                word.extend([carrier, *chunk])
                weight, height = w, h
                break
        else:
            raise ValueError("no permitted carrier")
    assert next(extra, None) is None
    return word+left


def positive_example():
    carriers = [(1, i) for i in range(5)]
    other = [(w, (2*w) % 7) for w in (2, 3, 4, 5, 6, 7)]
    weight = sum(x for x, _ in carriers+other)
    height = sum(y for _, y in carriers+other) % 7
    # These old vertices place one forbidden value at every intermediate weight.
    blockers = {i: (3*i+1) % 7 for i in range(1, weight)}
    block = insert_positive(carriers, other, blockers, 7)
    assert sorted(block) == sorted(carriers+other)
    w = h = 0
    for dw, dh in block:
        w, h = w+dw, (h+dh) % 7
        assert w == weight or blockers[w] != h
    assert (w, h) == (weight, height)
    # Exhaust every possible old height profile for the three-carrier boundary case.
    count = 0
    for profile in product(range(3), repeat=4):
        forbidden = dict(enumerate(profile, 1))
        trial = insert_positive([(1, h) for h in range(3)], [(2, 0)], forbidden, 3)
        w = h = 0
        for dw, dh in trial:
            w, h = w+dw, (h+dh) % 3
            assert w == 5 or forbidden[w] != h
        count += 1
    print(f"PASS {count} height profiles and {len(block)} positive steps, total weight {weight}")

    x, y, z = (1, 0), (1, 1), (2, 1)
    vertices = [(0, 0), (4, 2), (1, 0), (12, 0), (2, 1), (25, 0), (3, 2)]
    outer = steps(vertices, (101, 5))[1:]
    assert len({u for u, _ in vertices}) == len(vertices)
    assert len({u for u, _ in steps(vertices, (101, 5))}) == len(vertices)-1
    assert all(not strong([*order, *outer], (101, 5)) for order in permutations([x,y,z]))
    witness = next(w for w in permutations([x,y,z,*outer]) if strong(w, (101, 5)))
    print(f"PASS all six expansions of the fixed edge fail; an ordering of its full set is {witness}")


def inverse_examples():
    moduli = (101, 4)
    twin = (0, 1)
    inverse = (0, 3)
    # 0,1,4,13 have distinct nonzero ordered differences modulo 101.
    coordinates = (0, 1, 4, 13)
    labels = (0, 1, 2, 0, 3, 2, 1, 3)
    vertices = [(coordinates[k], i % 2) for i, k in enumerate(labels)]
    base = steps(vertices, moduli)
    assert len(set((x,h%2) for x,h in vertices)) == len(vertices)
    assert len(set((x,h%2) for x,h in base)) == len(base)
    def detours(word):
        for i, b in enumerate(word):
            for v, w in ((twin,inverse), (inverse,twin)):
                yield [*word[:i], v, b, w, *word[i+1:]]
    assert all(not strong(word, moduli) for word in detours(base))
    successful = [word for word in detours(base[:-1]) if strong(word, moduli)]
    assert successful
    print(f"PASS all 14 detours of the alternating path fail; {len(successful)} detours work after truncation")

    # In C7 x C4 each projected vertex (x,h mod 2) may occur at most once.
    tested = good = 0
    for xs in combinations(range(7), 3):
        for heights in product(range(4), repeat=3):
            p = list(zip(xs, heights))
            paths = list(permutations(p))
            for path in paths:
                word = steps(path, (7, 4))
                if len(set(word)) < 2:
                    continue
                tested += 1
                good += any(strong(candidate, (7,4)) for candidate in detours(word))
    assert tested == good
    print(f"PASS {tested} three-vertex paths with distinct colors")


if __name__ == "__main__":
    positive_example()
    inverse_examples()
