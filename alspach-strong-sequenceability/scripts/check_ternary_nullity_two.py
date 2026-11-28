"""Rebuild three cut-and-splice words, and sum each proper interval in F3."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product

from check_ternary_extremal import add, sub, lift, steps, strong


def vertices(word):
    walk = [(0,) * len(word[0])]
    for colour in word:
        walk.append(add(walk[-1], colour))
    return walk


def check_column_supports():
    zero = (0, 0)
    points = set(product(range(3), repeat=2)) - {zero}
    lines = [{v for v in points if (a*v[0]+b*v[1]) % 3 == 1} for a, b in points]
    counts = Counter()
    for size in range(2, 9):
        for choice in combinations(sorted(points), size):
            support = set(choice)
            if all((choice[0][0]*b-choice[0][1]*a) % 3 == 0 for a, b in choice):
                continue
            if any(sub(zero, x) in support for x in support):
                counts['opposites'] += 1
            elif any(support <= line for line in lines):
                counts['all ones'] += 1
            elif any(line <= support for line in lines):
                line, = [line for line in lines if line <= support]
                assert len(support-line) == 1
                outside, = support-line
                assert add(next(iter(line)), outside) in line
                counts['line plus fourth'] += 1
            else:
                assert size == 3 and any(add(a, b) in support for a, b in combinations(choice, 2))
                counts['mixed triple'] += 1
    assert counts == {'opposites': 171, 'all ones': 32, 'line plus fourth': 16, 'mixed triple': 24}
    print('243 rank-two supports', dict(counts))


def swap_at(cycle, *indices):
    changed = list(cycle)
    for i in indices:
        changed[i] = sub(add(cycle[i-1], cycle[(i+1) % len(cycle)]), cycle[i])
    return changed


def arc(cycle, start, length):
    return [cycle[(start+j) % len(cycle)] for j in range(length+1)]


def verify(word, holes):
    dimension = len(word[0])
    zero = (0,) * dimension
    wanted = set(product(range(3), repeat=dimension)) - set(holes) - {zero}
    assert len(wanted) == len(word) and wanted == set(word)
    count = 0
    for first in range(len(word)):
        subtotal = [0] * dimension
        for last in range(first, len(word)):
            for k, entry in enumerate(word[last]):
                subtotal[k] += entry
            if first > 0 or last < len(word)-1:
                assert any(entry % 3 for entry in subtotal)
                count += 1
    return count


def splice(exterior, core):
    inside = [(0,) + colour for colour in core]
    return exterior[:-1] + inside[:1] + exterior[-1:] + inside[1:]


def example_closed_kernel():
    cycle = lift(lift([(1,), (2,)]))
    changed = swap_at(cycle, 4)
    removed = steps(arc(changed, 4, 2))
    exterior = steps(arc(changed, 6, len(cycle)-2))
    holes = {(0, 1), (0, 2)}
    core = [(2, 0), (1, 1), (1, 0), (2, 1), (2, 2), (1, 2)]
    assert strong(core)
    assert vertices(core)[-1] == (0, 0)
    assert not strong(exterior + [(0,) + c for c in core])
    word = splice(exterior, core)
    all_holes = removed + [(0,) + c for c in holes]
    assert sorted(all_holes) == sorted([(2, 0, 0), (2, 2, 1), (0, 0, 1), (0, 0, 2)])  # as stated in the note
    count = verify(word, all_holes)
    print('same-layer pair', removed, 'kernel', core, 'proper intervals', count)


def example_target():
    # A positive circuit with W={10}. Start with a bad root, then rotate.
    circuit = {(1, 0), (0, 1), (2, 2)}
    w = (2, 0)
    rooted = [(0, 2), (2, 1), (1, 1), (1, 2), (2, 0)]
    core = rooted[1:] + rooted[:1]
    assert strong(core) and w in vertices(rooted) and w not in vertices(core)
    print('positive circuit', sorted(circuit), 'rooted', rooted, 'rotated', core)
    # The cut at positions 0,3 has differences (1,2),(0,2).
    cycle = lift(lift([(1,), (2,)]))
    changed = swap_at(cycle, 0, 3)
    p, q = changed[0], changed[3]
    delta = sub(cycle[3], cycle[-1])[1:]
    gap = sub(q, p)[1:]
    assert (delta, gap) == ((1, 2), (0, 2))
    def image(x):
        return (x[1], (2*x[0] + x[1]) % 3)
    z = image(gap)
    assert image(delta) == core[0] and z not in set(vertices(core)) | {w}
    ring = [(u[0],) + image(sub(u, p)[1:]) for u in changed]
    exterior = steps(ring, True)
    y = exterior[0]
    order = splice(exterior[1:], core)
    new_target = sub((0,) + w, y)
    assert new_target not in vertices(order)
    core_holes = [(0,) + c for c in circuit] + [y]
    assert verify(order, core_holes) == 252
    print('coloop', y, 'second cut', z, 'new target', new_target)
    # An invertible change of basis matches the opposite pair sum to this target.
    cycle = lift(cycle)
    i = 0
    changed = swap_at(cycle, i, i+2)
    def map_height(u):
        a, b, c = u
        return (2*b % 3, a, (c-b) % 3)
    source = sub(changed[i+2], changed[i])[1:]
    assert source == (0, 2, 2) and map_height(source) == new_target
    changed = [(u[0],) + map_height(u[1:]) for u in changed]
    pair = steps(arc(changed, i, 2))
    assert add(*pair) == (0,) + new_target
    outside = steps(arc(changed, i+2, len(cycle)-2))
    word = outside + [(0,) + c for c in order]
    assert any(vertices(word)[-1]) and len(word) == 74
    all_holes = pair + [(0,) + c for c in core_holes]
    assert sorted(all_holes) == [(0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 2, 2), (0, 2, 2, 0), (1, 0, 1, 0), (2, 1, 2, 0)]
    count = verify(word, all_holes)
    print('opposite pair', pair, 'cuts', (i, i+2), 'missing', sorted(all_holes),
          'endpoint', vertices(word)[-1], 'proper intervals', count)


def exterior_cycle(dimension):
    cycle = [(1,), (2,)]
    for _ in range(dimension - 1):
        cycle = lift(cycle)
    return cycle


def span(vectors):
    points = {(0,) * len(vectors[0])}
    for v in vectors:
        points |= {add(p, v) for p in points} | {sub(p, v) for p in points}
    return points


def extend(vectors):
    basis = list(vectors)
    for e in product(range(3), repeat=len(vectors[0])):
        if e not in span(basis):
            basis.append(e)
    assert len(basis) == len(vectors[0]), 'dependent vectors'
    return basis


def linear_map(sources, targets):
    """Table of an invertible linear map taking the independent sources to the independent targets."""
    n = len(sources[0])
    table = {}
    for x in product(range(3), repeat=n):
        preimage = image = (0,) * n
        for times, s, t in zip(x, extend(sources), extend(targets)):
            for _ in range(times):
                preimage, image = add(preimage, s), add(image, t)
        table[preimage] = image
    assert len(set(table.values())) == 3**n
    return table


def cut(cycle, i):
    """Construction 1: swap the centres at i and i+2; return the cycle and the kernel difference q-p."""
    changed = swap_at(cycle, i, (i+2) % len(cycle))
    return changed, sub(changed[(i+2) % len(cycle)], changed[i])


def first_strong(colours):
    return list(next(word for word in permutations(sorted(colours)) if strong(word)))


def example_two_pairs(k=2, inner=first_strong):
    """|U| = |V'| = 2 and |W| = k: the kernel word is closed, so the join at p is exchanged."""
    n = k + 1
    zero = (0,) * n
    # The positive circuit C = V' + W spans the kernel; construction 1 inside it gives a closed word.
    ring = exterior_cycle(n)
    inner_cut = next(i for i in range(0, len(ring), 2) if any(cut(ring, i)[1]))
    changed, _ = cut(ring, inner_cut)
    v1, w1 = steps(arc(changed, inner_cut, 2))
    target = sub(zero, add(v1, w1))
    rest = [(0,) + f for f in extend([target[1:]])[1:]]
    xs = rest + [sub(target, reduce(add, rest, zero))]
    V1, W = [v1, xs[-1]], [w1] + xs[:-1]
    circuit = V1 + W
    assert reduce(add, circuit) == zero and len(span(circuit)) == 3**n
    core = inner([c for c in product(range(3), repeat=k) if any(c) and (0,) + c not in xs])
    closed = steps(arc(changed, (inner_cut+2) % len(ring), len(ring)-2)) + [(0,) + c for c in core]
    assert strong(closed) and vertices(closed)[-1] == zero
    # Start where theta stays unvisited and the first step lies outside <theta>.
    theta = sub(zero, reduce(add, W))
    walk = vertices(closed)[:-1]
    unseen = set(product(range(3), repeat=n)) - set(walk)
    cosets = {frozenset({x, add(x, theta), sub(x, theta)}) for x in unseen}
    assert theta[0] and len(unseen) == len(circuit)+1 and sum(c <= unseen for c in cosets) <= 1
    start = next(j for j, v in enumerate(walk)
                 if add(v, theta) in unseen and walk[(j+1) % len(walk)] != sub(v, theta))
    kernel = closed[start:] + closed[:start]
    b = kernel[0]
    assert strong(kernel) and theta not in vertices(kernel) and b not in (theta, sub(zero, theta))
    # Outer construction 1 at a cut with d and delta independent; L sends them to b and theta.
    outer = exterior_cycle(n+1)
    m = len(outer)
    def d_at(i):
        return sub(outer[i+1], outer[i-1])[1:]
    outer_cut = next(i for i in range(0, m, 2) if len(span([cut(outer, i)[1][1:], d_at(i)])) == 9)
    changed, delta = cut(outer, outer_cut)
    table = linear_map([d_at(outer_cut), delta[1:]], [b, theta])
    image = lambda colour: colour[:1] + table[colour[1:]]
    pair = [image(c) for c in steps(arc(changed, outer_cut, 2))]
    outside = [image(c) for c in steps(arc(changed, (outer_cut+2) % m, m-2))]
    inside = [(0,) + c for c in kernel]
    holes = pair + [(0,) + c for c in circuit]
    total = reduce(add, holes)
    assert reduce(add, pair) == reduce(add, holes[2:4]) == total == sub(zero + (0,), reduce(add, holes[4:]))
    assert any(total) and len(span(holes)) == 3**(n+1) and all(sub(zero + (0,), y) not in holes for y in holes)
    assert not strong(outside + inside)
    word = outside[:-1] + inside[:1] + outside[-1:] + inside[1:]
    count = verify(word, holes)
    print(f"two pairs and |W|={k}: U", pair, "V'", holes[2:4], 'W', holes[4:], 'cuts', (inner_cut, outer_cut),
          'kernel start', start, 'first step', b, 'theta', theta, 'proper intervals', count)
    return count, [set(holes[:2]), set(holes[2:4]), set(holes[4:])]


if __name__ == '__main__':
    check_column_supports()
    example_closed_kernel()
    example_target()
    count, classes = example_two_pairs()
    # U, V' and W as stated in the note.
    assert count == 74*75//2 - 1 and classes == [{(2, 2, 0, 0), (1, 0, 1, 0)}, {(0, 2, 2, 2), (0, 0, 2, 1)},
                                                 {(0, 1, 1, 0), (0, 0, 1, 0)}]
