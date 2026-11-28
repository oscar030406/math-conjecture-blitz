"""Verify the numerical margins and one cutting, donation, and insertion example."""
from fractions import Fraction as F
from itertools import accumulate
from math import comb, factorial


def check_constants():
    # Positive Taylor terms after degree 12 have ratio at most x/14.
    x = F(207, 200)
    exp_upper = sum(x**j / factorial(j) for j in range(13)) + x**13 / factorial(13) / (1-x/14)
    assert exp_upper < F(29, 10)
    a, power, eta = F(1, 1000), F(29, 10000), F(1, 200)
    spectrum = a + power**2 / (1-power)
    assert spectrum < F(1009, 10**6)
    assert spectrum**2 + F(4, 101**9) < eta**2/20
    # The available-edge lower bound and all exclusions are affine in H;
    # their difference increases, so the endpoint H=1024 is sufficient.
    H = 1024
    available = H - 16 - F(H+8, 5)
    exclusions = (F(H, 8)+1) + 23 + F(21, 20)*(F(H, 8)+2)
    assert available > F(77, 100)*H and available > exclusions
    assert F(4, 5) > (1 + F(21, 20))/8
    r = 10**8
    remaining_risk = F(2*1025, comb(r, 2)) + F(6, r) + F(1, 2*101**4)
    assert max(2*42*(eta+F(1, r)), F(2*1025, r)) + remaining_risk < 1
    print(f'spectral, donor and interval estimates pass; low multiplier < {float(spectrum):.9f}')


def vertices(steps, modulus):
    return [0] + [s % modulus for s in accumulate(steps)]


def check_example():
    # At t=2 every short return uses exactly one of the powers in D.
    # This small word illustrates the construction independently of its threshold.
    r = 160
    D = [1000 * 2**j for j in range(r)]
    modulus = 2000 * 2**r + 10000
    x0 = 101
    weak = [2, 1, -3] + [j if j % 2 == 0 else -j for j in range(4, 52)]
    weak_vertices = vertices(weak, modulus)[1:]
    assert len(set(weak_vertices)) == len(weak_vertices) and 0 in weak_vertices[:-1]
    simple = weak[1:]
    assert len(set(vertices(simple, modulus))) == len(simple)+1
    assert (sum(weak) + sum(D)) % modulus  # x0 differs from the sum of A.
    H = len(simple)
    lengths = [H//8 + (i < H % 8) for i in range(8)]
    cuts = [0] + list(accumulate(lengths))
    paths = [simple[lo:hi] for lo, hi in zip(cuts, cuts[1:])]
    positions = [set(vertices(path, modulus)) for path in paths]
    ends = [sum(path) % modulus for path in paths]

    def good(vertex, P):
        # eta=1/200 and r=160, so one hit would exceed the threshold.
        return all((vertex-d) % modulus not in P for d in D)

    available = []
    for i, path in enumerate(paths):
        P = positions[i]
        minus_P = {-z % modulus for z in P}
        visits = vertices(path, modulus)
        for j in range(1, len(path)-1):
            adjacent = visits[j:j+2]
            if all(good(v, P) and good(-v, minus_P) for v in adjacent):
                available.append((i, j))
    marked = {next(edge for edge in available if edge[0] == i) for i in range(8)}
    singles = [paths[i][j] for i, j in sorted(marked)]
    extensions = {}
    for target in range(8):
        for head in (True, False):
            P = positions[target] if head else {(ends[target]-v) % modulus for v in positions[target]}
            for edge in available:
                i, j = edge
                if i == target or edge in marked:
                    continue
                colour = paths[i][j]
                if (-colour) % modulus in P or not good(-colour, P):
                    continue
                marked.add(edge)
                extensions[target, head] = colour
                break
            else:
                raise AssertionError('no donor for toy layout')
    assert len(marked) == 24 and len(extensions) == 16
    blocks = [[x0], [weak[0]]] + [[c] for c in singles]
    piece_count = 0
    for i, path in enumerate(paths):
        pieces, current = [], []
        for j, colour in enumerate(path):
            if (i, j) in marked:
                if current:
                    pieces.append(current)
                    current = []
            else:
                current.append(colour)
        if current:
            pieces.append(current)
        assert len(pieces) >= 2
        pieces[0].insert(0, extensions[i, True])
        pieces[-1].append(extensions[i, False])
        for piece in pieces:
            for ordered in (piece, piece[::-1]):
                V = vertices(ordered, modulus)
                assert len(V) == len(set(V)) and good(0, set(V[1:]))
        blocks.extend(pieces)
        piece_count += len(pieces)

    # Insert a block every t+1=3 positions of a nontrivial permutation of D.
    ordered_D = D[::2] + D[1::2]
    word = []
    for j, step in enumerate(ordered_D):
        if j % 3 == 0 and j//3 < len(blocks):
            word.extend(blocks[j//3])
        word.append(step)
    expected = [x0] + weak + D
    assert sorted(z % modulus for z in word) == sorted(z % modulus for z in expected)
    assert len({z % modulus for z in expected}) == len(word)
    checked = 0
    for start in range(len(word)):
        total = 0
        for stop in range(start, len(word)):
            total = (total + word[stop]) % modulus
            if stop - start + 1 < len(word):
                assert total
                checked += 1
    print(f'weak list length {len(weak)} has an internal zero; {len(paths)} parts, '
          f'{len(singles)} preliminary cuts, {len(extensions)} donors, {piece_count} pieces, '
          f'{len(blocks)} blocks; {checked} proper intervals have nonzero sum')


if __name__ == '__main__':
    check_constants()
    check_example()
