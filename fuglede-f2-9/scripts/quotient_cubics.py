"""Classify the half-density, triply even images with no complementary line in seven dimensions."""

from collections import Counter
from functools import cache
from itertools import combinations

from cubic_orbits import HERE, compare_source, insert, monomial_masks, natural_coordinates
from rank_five import transform
from verify import dot, require

UNITS = [1 << i for i in range(7)]
PAIRS = [m for m in range(128) if m.bit_count() == 2]
PAIR_VALUES = [sum((x & m == m) << i for i, m in enumerate(PAIRS)) for x in range(128)]
SECTIONS = [sum((x & m == m) << x for x in range(128)) for m in PAIRS]


def linear_value(images, word):
    value = 0
    while word:
        bit = word & -word
        value ^= images[bit.bit_length() - 1]
        word ^= bit
    return value


def reduce_word(word, pivots):
    for j in sorted(pivots, reverse=True):
        if word >> j & 1:
            word ^= pivots[j]
    return word


def orthogonal_basis(pivots, length):
    """Basis of the nullspace of the binary equations in row echelon form."""
    result = []
    for j in range(length):
        if j in pivots:
            continue
        x = 1 << j
        for k in sorted(pivots):
            x |= dot(x, pivots[k]) << k
        result.append(x)
    return result


def linear_solutions(equations, n):
    """Solve affine binary equations; encode the constant in bit zero."""
    rows = {}
    for coeffs, constant in equations:
        insert(rows, 2 * coeffs + constant)
    if 0 in rows:
        return []
    values = [1]
    for j in range(1, n + 1):
        if j in rows:
            values = [x | (dot(x, rows[j]) << j) for x in values]
        else:
            values += [x | (1 << j) for x in values]
    return [x >> 1 for x in values]


def admissible_quadratics(cubic, pivots):
    # Coordinate translations add the contractions of the top cubic to the quadratic part.
    free = [j for j in range(21) if j not in pivots]
    tables = [SECTIONS[j] for j in free]
    equations = []
    for section in SECTIONS:
        base = (cubic & section).bit_count() // 2
        coeffs = sum(((((cubic ^ table) & section).bit_count() // 2 - base) % 2) << i
                     for i, table in enumerate(tables))
        equations.append((coeffs, base % 2))
    accepted = set()
    profiles = Counter()
    for value in linear_solutions(equations, len(free)):
        table = cubic ^ linear_value(tables, value)
        walsh = transform([1 - 2 * (table >> x & 1) for x in range(128)])
        if all(w % 32 == 0 for w in walsh):
            accepted.add(linear_value([1 << j for j in free], value))
            active = [a for a, w in enumerate(walsh) if w]
            directions = {}
            for a in active:
                insert(directions, a ^ active[0])
            profiles[len(active), len(directions)] += 1
    return accepted, profiles


def quadratic_part(values):
    linear = sum(values[e] << j for j, e in enumerate(UNITS))
    coeffs = sum((values[m] ^ dot(linear, m)) << j for j, m in enumerate(PAIRS))
    return linear, coeffs


def orbit_representatives(terms, cubic, pivots, members):
    # Only use elementary linear substitutions preserving the cubic modulo quadratics.
    generators = []
    for i in range(7):
        for j in range(7):
            if i == j:
                continue
            change = [x ^ ((x >> i & 1) << j) for x in range(128)]
            difference = [(cubic >> x ^ cubic >> change[x]) & 1 for x in range(128)]
            lin, offset = quadratic_part(difference)
            if any(difference[x] != (dot(x, lin) ^ dot(PAIR_VALUES[x], offset))
                   for x in range(128)):
                continue
            images = []
            for m in PAIRS:
                _, q = quadratic_part([int(x & m == m) for x in change])
                images.append(reduce_word(q, pivots))
            generators.append((reduce_word(offset, pivots), images))
    remaining = set(members)
    while remaining:
        root = min(remaining)
        todo = [root]
        remaining.remove(root)
        for x in todo:
            for offset, images in generators:
                y = offset ^ linear_value(images, x)
                require(y in members, f"Substitution left the allowed quadratic parts of {terms}")
                if y in remaining:
                    remaining.remove(y)
                    todo.append(y)
        yield root


def support_profile(values):
    active = {i for i, w in enumerate(values) if i and w}
    triangles = sum(a ^ b in active for a, b in combinations(active, 2)) // 3
    return len(values), len(active), triangles


@cache
def affine_equivalent(first, second):
    """Extend a dual basis map; check every Fourier value, including its translation sign."""
    if sorted(map(abs, first)) != sorted(map(abs, second)):
        return False
    pivots = {}
    basis = [x for x in range(1, len(first)) if first[x] and insert(pivots, x)]
    require(1 << len(basis) == len(first), "A quotient by all periods has full Fourier span")

    def extend(i, left, right, signs):
        if i == len(basis):
            return True
        a = basis[i]
        for b, val in enumerate(second):
            if b in right or abs(val) != abs(first[a]):
                continue
            sign = 1 if val == first[a] else -1
            ll, rr, ss = [x ^ a for x in left], [x ^ b for x in right], [v * sign for v in signs]
            if all(first[x] == e * second[y] for x, y, e in zip(ll, rr, ss)):
                if extend(i + 1, left + ll, right + rr, signs + ss):
                    return True
        return False

    return extend(0, [0], [0], [1])


def check_linear_phases(cubic, q, row, targets):
    truth = [(cubic >> x & 1) ^ dot(PAIR_VALUES[x], q) for x in range(128)]
    support = [x for x, w in enumerate(transform([1 - 2 * v for v in truth])) if w]
    anchor = support[0]
    pivots = {}
    for x in support:
        insert(pivots, x ^ anchor)
    basis = list(pivots.values())
    # A balanced phase with no antiperiod is exactly an element of aff(support) outside support.
    quotient = [sum(dot(x, b) << j for j, b in enumerate(basis)) for x in range(128)]
    fibers = {}
    for x, z in enumerate(quotient):
        fibers.setdefault(z, []).append(x)
    found = set()
    for i in range(1 << len(basis)):
        linear = anchor ^ linear_value(basis, i)
        if linear in support:
            continue
        values = [1 - 2 * (truth[x] ^ dot(x, linear)) for x in range(128)]
        folded = []
        for z in range(len(fibers)):
            points = fibers[z]
            require(all(values[x] == values[points[0]] for x in points), "False period of a phase")
            folded.append(values[points[0]])
        walsh = tuple(transform(folded))
        for signed in (walsh, tuple(-v for v in walsh)):
            key = (row, *support_profile(signed))
            require(key in targets and affine_equivalent(signed, targets[key]), "Unknown affine core")
            found.add(key)
    return found


def classify(models, source):
    targets = {}
    for m in models:
        d, mask = m["dimension"], int(m["points"], 16)
        signs = [1 - 2 * (mask >> x & 1) for x in range(1 << d)]
        walsh = tuple(transform(signs))
        key = (m["row"], *support_profile(walsh))
        require(key not in targets, "Duplicate core invariant")
        targets[key] = walsh
    words = [int(line, 16) for line in (HERE / "cubic_catalogue.txt").read_text().splitlines()
             if line and not line.startswith("#")]
    require(len(words) == 348, "Trilinear catalogue length")
    if source:
        compare_source(source, words)
    triples = list(combinations(range(10), 3))
    seen, rows, profiles = set(), set(), {}
    for row, word in enumerate(words, 1):
        d, triples_d = natural_coordinates([t for i, t in enumerate(triples) if word >> i & 1])
        if d > 7:
            continue
        terms = monomial_masks(triples_d)
        cubic = sum((sum(x & m == m for m in terms) % 2) << x for x in range(128))
        pivots = {}
        for e in UNITS:
            insert(pivots, sum(1 << PAIRS.index(t ^ e) for t in terms if t & e))
        rows.add(row)
        valid, counts = admissible_quadratics(cubic, pivots)
        if valid:
            profiles[row] = counts
            for q in orbit_representatives(terms, cubic, pivots, valid):
                seen.update(check_linear_phases(cubic, q, row, targets))
    expected = {1: {(8, 3): 1, (10, 4): 105, (16, 5): 1470},
                2: {(13, 5): 10, (16, 5): 6, (16, 6): 30}, 5: {(16, 6): 7}}
    require(rows == set(range(1, 12)) and profiles == expected and seen == targets.keys(),
            "Cubic enumeration or affine core coverage")
    print("Table 2: 1576, 46 and 7 cubic phases in rows 1, 2 and 5. Table 3: eight images B_0.")
