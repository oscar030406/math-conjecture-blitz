"""Rebuild two cut-and-splice words, and sum each proper interval in F3."""
from collections import Counter
from itertools import combinations, product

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
    count = verify(word, all_holes)
    print('opposite pair', pair, 'cuts', (i, i+2), 'missing', sorted(all_holes),
          'endpoint', vertices(word)[-1], 'proper intervals', count)


if __name__ == '__main__':
    check_column_supports()
    example_closed_kernel()
    example_target()
