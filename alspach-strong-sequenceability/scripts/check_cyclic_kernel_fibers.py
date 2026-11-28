"""Check cyclic cuts and reconstruct paths under the relation N*g = carry*e."""

from itertools import accumulate, combinations


def cuts(heights, h):
    ordered = sorted(heights)
    for start in range(len(ordered)):
        yield ordered[start:] + [k + h for k in ordered[:start]]


def spans(run):
    gaps = [y - x for x, y in zip(run, run[1:])]
    return [0, *accumulate(gaps[::2])], [0, *accumulate(gaps[1::2])]


def forbidden(top, h):
    gaps = [y - x for x, y in zip(top, top[1:] + [top[0] + h])]
    folded = gaps[::2] + gaps[1::2][::-1]
    return set(accumulate(folded[:-1]))


def check_small_gaps():
    checked = 0
    for h in range(2, 10):
        for size in range(1, h + 1):
            for heights in combinations(range(h), size):
                rotations = list(cuts(heights, h))
                if size % 2:
                    assert any(2 * spans(run)[0][-1] < h and 2 * spans(run)[1][-1] <= h
                               for run in rotations)
                    assert any(2 * spans(run)[0][-1] <= h and 2 * spans(run)[1][-1] < h
                               for run in rotations)
                else:
                    assert any(2 * spans(run)[0][-1] <= h for run in rotations)
                if size < 2:
                    continue
                for top in rotations:
                    entry, far = spans(top[1:])
                    bridge = top[0]
                    upper = {(top[1] + b) % h for b in far}
                    lower = {(-a) % h for a in entry}
                    assert upper.isdisjoint({(bridge + z) % h for z in lower})
                    by_coordinates = (lower - {0}) | {(z - bridge) % h for z in upper}
                    assert forbidden(top, h) == by_coordinates
                    checked += 1
    print(f"PASS {checked} circular cuts, including even kernels")


def negate(step):
    j, k = step
    return -j, -k


def verify(name, n, h, carry, representatives, half, bridge, ending=None):
    def canonical(q, k):
        multiples, residue = divmod(q, n)
        return residue, (k + multiples * carry) % h

    colors = {canonical(*s) for x in representatives for s in (x, negate(x))}
    if ending is None:
        ending = [] if canonical(*bridge) == canonical(*negate(bridge)) else [negate(bridge)]
    word = half + [bridge] + [negate(x) for x in reversed(half)] + ending
    assert (0, 0) not in colors
    assert len(word) == len(colors) and {canonical(*x) for x in word} == colors
    q = k = 0
    path = [(0, 0)]
    for dq, dk in word:
        q += dq
        k += dk
        path.append(canonical(q, k))
    total = canonical(sum(x for x, _ in colors), sum(y for _, y in colors))
    assert path[-1] == total
    if total != path[0]:
        assert len(set(path)) == len(path)
    else:
        assert path[-1] == path[0] and len(set(path[:-1])) == len(path) - 1
    print(f"PASS {name}: {len(word)} steps, {len(set(path))} vertices")


def signed_run(quotient, heights, sign):
    word = []
    for k in heights:
        word.append((sign * quotient, sign * k))
        sign = -sign
    return word


def main():
    check_small_gaps()
    first = [0, 3, 6]
    top = next(cut for cut in cuts(range(8), 9) if 3 not in forbidden(cut, 9))
    assert top[0] == 3
    half = signed_run(1, first, 1) + signed_run(2, top[1:], -1)
    colors = [(1, k) for k in first] + [(2, k) for k in range(8)]
    verify("nonsplit C27 x C3", 9, 9, 3, colors, half, (-2, -top[0]))

    # The lift w=(3,3) has 2*w=0 because the carry at quotient six is three.
    w = (3, 3)
    outer = [(1, k) for k in first]
    initial = signed_run(1, first, 1)
    pairs = [(3, 3 + k) for k in (1, 3, 4)]
    half = initial + signed_run(3, [-1, 0, 2], -1)
    verify("order-two quotient with involution", 6, 9, 3, outer + pairs + [w],
           half, negate(w))
    half = initial + signed_run(3, [4, 6], -1)
    verify("order-two quotient, largest bridge", 6, 9, 3, outer + pairs,
           half, (-3, -7))
    pairs = [(3, 4), (3, 5)]
    half = initial + signed_run(3, [1], -1)
    verify("order-two quotient, smallest bridge", 6, 9, 3, outer + pairs,
           half, (-3, -4))

    first = [0, 2, 5]
    outer = [(1, k) for k in first]
    pairs = [(3, k) for k in (0, 1, 3)]
    half = signed_run(1, first, 1) + signed_run(3, [0, 1], -1)
    verify("order-two quotient without involution in its fiber", 6, 8, 1,
           outer + pairs, half, (-3, -3))

    # A kernel pair, a singleton, then an even run returning to the entry layer.
    colors = [(0, 3), (1, 0), (2, 0), (2, 2), (3, 1), (3, 3), (3, 6), (4, 2)]
    half = [(0, 3), (-1, 0)] + signed_run(2, [0, 2], 1) + signed_run(3, [1, 3, 6], 1)
    verify("even kernel and even interior run", 11, 8, 2, colors, half, (-4, -2))
    c = (0, 4)
    verify("singleton top with kernel involution", 11, 8, 2, colors + [c],
           [negate(x) for x in reversed(half)], (-4, -2), ending=[c, (4, 2)])

    w, other = (3, 0), (3, 4)
    colors = [(1, 0), (3, 1), (3, 3), w, other, c]
    half = [(1, 0)] + signed_run(3, [-3, -1], -1)
    verify("all three involutions", 6, 8, 0, colors,
           [negate(x) for x in reversed(half)], w, ending=[other, c])


if __name__ == "__main__":
    main()
