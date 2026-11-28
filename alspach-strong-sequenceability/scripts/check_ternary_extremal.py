"""Verify the ternary representation estimates and open/closed two-cut examples."""
from collections import Counter
from itertools import product, permutations, combinations
from math import prod


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def sub(a, b):
    return tuple((x-y) % 3 for x, y in zip(a, b))


def det(a, b):
    return (a[0]*b[1]-a[1]*b[0]) % 3


def lift(base):
    height, points = 0, []
    for _ in range(3):
        for i, u in enumerate(base):
            points.append(u+(height,))
            height = (-height + (i == len(base)-1)) % 3
    assert height == 0 and len(set(points)) == len(points)
    return points


def steps(vertices, closed=False):
    following = vertices[1:] + (vertices[:1] if closed else [])
    return [sub(y, x) for x, y in zip(vertices, following)]


def strong(word):
    zero = (0,) * len(word[0])
    seen = {zero}
    pos = zero
    for k, d in enumerate(word, 1):
        pos = add(pos, d)
        if pos in seen and not (k == len(word) and pos == zero):
            return False
        seen.add(pos)
    return True


def two_cuts(holes):
    all_h = set(product(range(3), repeat=2))
    kernel = all_h - {(0, 0)} - holes
    B = next(word for word in permutations(sorted(kernel)) if strong(word))
    v = (0, 0)
    visited = {v}
    for step in B:
        v = add(v, step)
        visited.add(v)
    z = next(x for x in sorted(all_h-visited) if det(B[0], x))
    cycle = lift(lift([(1,), (2,)]))
    m = len(cycle)
    assert set(steps(cycle, True)) == set(product((1, 2), range(3), range(3)))
    for i in range(0, m, 2):
        p = sub(add(cycle[i-1], cycle[(i+1) % m]), cycle[i])
        for j in range(1, m, 2):
            if (i-j) % m in (1, m-1):
                continue
            q = sub(add(cycle[j-1], cycle[(j+1) % m]), cycle[j])
            for direction in (1, -1):
                w = cycle[(i-direction) % m]
                d = sub(cycle[j], w)[1:]
                s = sub(q, p)[1:]
                if det(d, s):
                    break
            else:
                continue
            break
        else:
            continue
        break
    else:
        raise AssertionError('no separated independent cuts')
    # Only two dimensions are used in the replay, so enumerate GL(2,3).
    matrices = product(range(3), repeat=4)
    def apply(M, v):
        return ((M[0]*v[0]+M[1]*v[1]) % 3, (M[2]*v[0]+M[3]*v[1]) % 3)
    M = next(M for M in matrices if det(M[:2], M[2:]) and apply(M, d) == B[0] and apply(M, s) == z)
    moved = cycle.copy()
    moved[i], moved[j] = p, q
    ring = []
    for k in range(m):
        v = moved[(i+direction*k) % m]
        ring.append((v[0],) + apply(M, sub(v, p)[1:]))
    assert len(set(ring)) == m and ring[0] == (0, 0, 0)
    assert {v for v in ring if v[0] == 0} == {(0, 0, 0), (0,) + z}
    exterior = steps(ring, True)
    word = exterior[:-1] + [(0,) + B[0], exterior[-1]] + [(0,) + x for x in B[1:]]
    expected = {x for x in product(range(3), repeat=3) if x[0] or x[1:] in kernel}
    assert len(word) == len(expected) and set(word) == expected
    checked = 0
    for start in range(len(word)):
        total = (0, 0, 0)
        for stop in range(start, len(word)):
            total = add(total, word[stop])
            if stop-start+1 < len(word):
                assert total != (0, 0, 0)
                checked += 1
    final = (0,) + tuple(sum(x[k] for x in B) % 3 for k in range(2))
    print(f'holes={sorted(holes)}, B={B}, cuts i={i}, j={j}, orientation={direction}, '
          f'd={d}, q-p={s}, z={z}, matrix={M}, final={final}, '
          f'{checked} proper intervals pass')


def circuit_example():
    cycle = lift(lift([(1,), (2,)]))
    m = len(cycle)
    for i in range(0, m, 2):
        j = (i+3) % m
        moved = cycle.copy()
        for k in (i, j):
            moved[k] = sub(add(cycle[k-1], cycle[(k+1) % m]), cycle[k])
        arc = [moved[(i+k) % m] for k in range(4)]
        triple = steps(arc)
        if det(sub(triple[1], triple[0])[1:], sub(triple[2], triple[0])[1:]):
            break
    else:
        raise AssertionError('all consecutive colour triples lie on affine lines')
    p, q = moved[i], moved[j]
    fourth = sub(p, q)
    B = set(product(range(3), repeat=2)) - {(0, 0), fourth[1:]}
    order = next(seq for seq in permutations(sorted(B)) if strong(seq))
    exterior = steps([moved[(j+k) % m] for k in range(m-2)])
    word = exterior + [(0,) + x for x in order]
    holes = set(triple + [fourth])
    expected = set(product(range(3), repeat=3)) - {(0, 0, 0)} - holes
    assert set(word) == expected and len(word) == len(expected) and strong(word)
    assert tuple(sum(x[k] for x in word) % 3 for k in range(3)) == (0, 0, 0)
    print(f'zero-sum circuit: removed {sorted(holes)}, two cuts at {i},{j}, '
          f'closed ordering of {len(word)} remaining colours')


def check_counts():
    alphabet = (-1, 0, 1)
    checked = 0
    for r in range(2, 5):
        words = list(product(alphabet, repeat=r))
        support = set(words)
        for shift in product(range(-2, 3), repeat=r):
            if 2 not in map(abs, shift):
                continue
            pairs = [(x, tuple(a+b for a, b in zip(x, shift))) for x in words]
            pairs = [(x,y) for x,y in pairs if y in support]
            assert len(pairs) == prod(3-abs(a) for a in shift)
            assert len({x for pair in pairs for x in pair}) == 2*len(pairs)
            checked += 1
    for U in combinations(product(alphabet, repeat=3), 3):
        hits = [sum(abs(a-b) < 2 for a, b in zip(x,y)) for x,y in combinations(U,2)]
        assert max(hits) >= 1
    # Counts of coefficient patterns in the three-colour replacement.
    totals = Counter()
    for a,b,c in product(alphabet, repeat=3):
        i,j = a+b+c, b-c
        if not (a or b or c):
            continue
        assert (i,j) != (0,0)
        assert abs(i) == 3 and j == 0 or abs(i) <= 2 and sum(abs(v)==2 for v in (i,j)) <= 1
        totals[abs(i)==3] += 1
    print(f'{checked} disjoint-pair counts; replacement patterns {totals[False]} ordinary, {totals[True]} with coefficient 3')


if __name__ == '__main__':
    check_counts()
    two_cuts({(1, 0), (2, 0)})
    two_cuts({(0, 1), (1, 0)})
    circuit_example()
