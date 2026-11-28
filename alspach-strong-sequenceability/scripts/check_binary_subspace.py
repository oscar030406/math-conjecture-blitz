"""Construct and verify strong orders of complements of binary subspaces."""
from functools import lru_cache
from itertools import accumulate, combinations
from operator import xor


@lru_cache(maxsize=None)
def field(rank):
    """Find a polynomial basis in which X generates the multiplicative group."""
    size = 1 << rank
    for modulus in range(size + 1, 2 * size, 2):
        powers = [1]
        value = 2
        while True:
            if value & size:
                value ^= modulus
            if value == 1:
                break
            powers.append(value)
            value <<= 1
        if len(powers) == size - 1:
            return powers, {x: i for i, x in enumerate(powers)}
    raise AssertionError("No primitive polynomial found")


def differences(cycle):
    return [v ^ w for v, w in zip(cycle, cycle[1:] + cycle[:1])]


def colors(rank, powers, logs):
    """Color each pair {z,z+t} by 1, 2 or 3, with t=1+g^(-1)."""
    t = 1 ^ powers[-1]
    result = {}
    for h in powers:
        start = logs[h] - logs[t]
        bits = [powers[(start+i) % len(powers)] >> (rank-1) for i in range(rank-1)]
        last = bits[-1]
        run = next((i for i, b in enumerate(reversed(bits)) if b != last), len(bits))
        result[h] = 1 + last if run % 2 else 3
    return result


def linear_table(rank, source, target):
    def complete_basis(initial):
        basis, span = [], {0}
        for x in [*initial, *(1 << i for i in range(rank))]:
            if x not in span:
                basis.append(x)
                span |= {v ^ x for v in span}
        return basis

    table = {0: 0}
    for a, b in zip(complete_basis(source), complete_basis(target)):
        table.update({x ^ a: y ^ b for x, y in table.items()})
    assert all(table[x] == y for x, y in zip(source, target))
    return table


def modified_rectangle(hrank, qrank, equal_projection=False):
    """Reverse the first lap and start at the unique height-zero vertex."""
    H, hlogs = field(hrank)
    Q, qlogs = field(qrank)
    X = colors(hrank, H, hlogs)
    if equal_projection:
        change = {X[1]: 1, X[H[-2]]: Q[1]}
        third = next(c for c in (1, 2, 3) if c not in change)
        change[third] = next(z for z in Q if z not in change.values())
        X = {h: change[c] for h, c in X.items()}
    big = [(h << qrank) | Q[(j + qlogs[X[h]]) % len(Q)]
           for j in range(len(Q)) for h in H]
    t = H[0] ^ H[-1]
    first = big[:len(H)]
    big[:len(H)] = [(t << qrank) ^ z for z in reversed(first)]
    w = X[t]
    i = big.index(w)
    return big[i:] + big[:i], t


def relative_cycle(hrank, qrank, inside=(), equal_projection=False, keep_prefix=False,
                   junction_height=None):
    """Return distinct vertices. The low bits are the quotient coordinate."""
    H, _ = field(hrank)
    Q, qlogs = field(qrank)
    mask = (1 << qrank) - 1
    big, t = modified_rectangle(hrank, qrank, equal_projection)
    w = big[0]
    neighbor = big[1]
    e = neighbor & mask
    if inside:
        used = set(accumulate(inside, xor, initial=0))
        outside = junction_height if junction_height is not None else next(a for a in H if a not in used)
        transform = linear_table(hrank, [t, neighbor >> qrank], [inside[0], outside])
        big = [(transform[z >> qrank] << qrank) | (z & mask) for z in big]
        neighbor = big[1]
    if inside or keep_prefix:
        affine = linear_table(qrank, [1 ^ Q[-1], Q[1] ^ Q[-1]], [w, w ^ e])
        small = [affine[v ^ Q[-1]] for v in Q]
        assert small[-1] == 0
    else:
        scale_log = qlogs[e] - qlogs[1 ^ Q[1]]
        scaled = [Q[(i + scale_log) % len(Q)] for i in range(len(Q))]
        small = [v ^ scaled[0] ^ w for v in scaled]
    assert small[:2] == [w, w ^ e]
    return [w] + small[:0:-1] + [neighbor ^ e] + big[1:]


def geometric_cut(rank, missing):
    """Map the initial independent powers 1,X to up to two prescribed holes."""
    powers, _ = field(rank)
    table = linear_table(rank, powers[:len(missing)], missing)
    return [table[x] for x in powers[len(missing):]]


def order(hrank, qrank, deletion=None):
    if qrank == 0:
        return []
    if hrank <= 1:
        missing = [1 << qrank] if hrank else []
        if deletion is not None:
            missing.append(deletion)
        return geometric_cut(hrank + qrank, missing)
    if qrank == 1:
        heights, _ = field(hrank)
        steps = differences(heights)
        steps.insert(1, 0)
        word = [(h << 1) | 1 for h in steps]
    else:
        word = differences(relative_cycle(hrank, qrank))
    if deletion is None:
        return word
    i = word.index(deletion)
    return word[i+1:] + word[:i]


def verify(word, expected):
    assert len(word) == len(expected) and set(word) == expected
    vertices = list(accumulate(word, xor, initial=0))
    if len(vertices) > 1 and vertices[-1] == 0:
        vertices.pop()
    assert len(vertices) == len(set(vertices))


def include_inside(h, k, inside, deleted=()):
    circle = relative_cycle(h, k, inside, keep_prefix=True)
    assert circle[1] == 0
    colors = differences(circle[1:] + circle[:1])
    if inside:
        colors = colors[:-1] + [inside[0] << k, colors[-1]] + [y << k for y in inside[1:]]
    if not deleted:
        return colors
    height_basis = [1 << (k+j) for j in range(h)]
    table = linear_table(h+k, height_basis + colors[:len(deleted)], height_basis + list(deleted))
    return [table[x] for x in colors[len(deleted):]]


def delete_two(h, k, a, b):
    rank = h + k
    if h == 0:
        return geometric_cut(rank, [a, b])
    if h == 1:
        line = 1 << k
        if a ^ b != line:
            return geometric_cut(rank, [line, a, b])
        table = linear_table(rank, [1 << (rank-2), 1 << (rank-1)], [line, a])
        return [table[x] for x in order(2, rank-2)]
    word = order(h, k) if k == 1 else differences(relative_cycle(h, k, equal_projection=True))
    mask = (1 << k) - 1
    same = (a & mask) == (b & mask)
    i = next(j for j, v in enumerate(word) if ((v & mask) == (word[j-1] & mask)) == same)
    c, d = word[i-1], word[i]
    height_basis = [1 << j for j in range(h)]
    height_map = (linear_table(h, [(c ^ d) >> k], [(a ^ b) >> k]) if same
                  else {z:z for z in height_basis})
    source = [z << k for z in height_basis] + [c,d]
    target = [height_map[z] << k for z in height_basis] + [a,b]
    change = linear_table(rank, source, target)
    tail = word[i+1:] + word[:i+1]
    return [change[x] for x in tail[:-2]]


def balanced_pair(h, inside, a, b):
    k = 2
    total = list(accumulate(inside, xor))[-1]
    assert a ^ b == total << k
    if len(inside) == 1:
        return delete_two(h,k,a,b) + [total << k]
    circle = relative_cycle(h,k,inside,keep_prefix=True,junction_height=total)
    colors = differences(circle[1:] + circle[:1])
    word = colors[:-1] + [inside[0] << k, colors[-1]] + [z << k for z in inside[1:]]
    basis = [1 << (k+j) for j in range(h)]
    change = linear_table(h+k, basis + word[:2], basis + [a,b])
    return [change[z] for z in word[2:]]


def check_inclusions():
    total = cuts = balances = 0
    for h in range(2, 6):
        all_heights = field(h)[0]
        for k in range(2, 6):
            available = {v for v in range(1 << (h+k)) if v & ((1 << k)-1)}
            for inside in ([], [1], [1,2,3], [1,2], all_heights[:-1], all_heights):
                verify(inside, set(inside))
                w = include_inside(h, k, inside)
                verify(w, available | {z << k for z in inside})
                total += 1
                bound = min(k, (1 << k)-3)
                for length in range(1, bound+1):
                    deleted = [(1 << j) | ((j % ((1 << h)-1) + 1) << k) for j in range(length)]
                    w = include_inside(h, k, inside, deleted)
                    verify(w, (available-set(deleted)) | {z << k for z in inside})
                    cuts += 1
                residue = list(accumulate(inside, xor, initial=0))[-1]
                if k == 2 and residue:
                    a = (1 << k) | 3
                    b = a ^ (residue << k)
                    w = balanced_pair(h, inside, a, b)
                    verify(w, (available-{a,b}) | {z << k for z in inside})
                    balances += 1
    return total, cuts, balances


def main():
    cases = deletions = doubles = 0
    for h in range(6):
        for k in range(6):
            mask = (1 << k) - 1
            allowed = {v for v in range(1 << (h+k)) if v & mask}
            word = order(h, k)
            verify(word, allowed)
            cases += 1
            for a in sorted(allowed) if h+k <= 6 else word[:1]:
                verify(order(h, k, a), allowed-{a})
                deletions += 1
            pairs = list(combinations(sorted(allowed), 2)) if h+k <= 4 else []
            if h+k > 4 and len(word) >= 2:
                pairs = [(word[0],word[-1])]
                if h >= 1 and k >= 1:
                    pairs.extend([(1, (1 << k) | 1)])
            for a, b in pairs:
                verify(delete_two(h,k,a,b), allowed-{a,b})
                doubles += 1
            if (h,k) in {(2,2),(3,2)}:
                print(f"dim H={h}, dim Q={k}: {word}")
    print(f"PASS: {cases} subspace complements and {deletions} one-step deletions")
    print(f"PASS: {doubles} two-step deletions")
    inside, cuts, balances = check_inclusions()
    print(f"PASS: {inside} inclusions, {cuts} independent cuts and {balances} equal-projection cuts")


if __name__ == "__main__":
    main()
