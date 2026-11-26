"""Construct strong orders in C_q x C_h for the one-coset theorem."""

from itertools import combinations, permutations, zip_longest


def greedy_block(pool, modulus):
    remaining = set(pool)
    seen = {0}
    end = 0
    block = []
    for _ in range(len(pool)):
        next_step = next((x for x in sorted(remaining) if (end + x) % modulus not in seen), None)
        if next_step is None:
            break
        remaining.remove(next_step)
        end = (end + next_step) % modulus
        seen.add(end)
        block.append(next_step)
    if len(remaining) > len(block):
        raise RuntimeError("Maximal path did not cover half of its input")
    return block, remaining


def sequencing(pool, modulus):
    """At most seven elements. Search from the definition; all cases have a certificate."""
    for order in permutations(sorted(pool)):
        s = 0
        seen = {0}
        for j, step in enumerate(order, 1):
            s = (s + step) % modulus
            if s in seen and (s != 0 or j != len(order)):
                break
            seen.add(s)
        else:
            return order
    raise RuntimeError("No sequencing for the residual set")


def last_two_blocks(pool, modulus):
    """At most fourteen elements, as in the proof of Corollary 4.2."""
    pool = sorted(pool)
    if len(pool) <= 7:
        order = sequencing(pool, modulus)
        if order and sum(order) % modulus == 0:
            return [order[:1], order[1:]]
        return [order]
    fixed = pool[:len(pool) - 8]
    forbidden = {0, sum(pool) % modulus}
    last = next(x for x in pool[len(fixed):] if (sum(fixed) + x) % modulus not in forbidden)
    first = fixed + [last]
    return [sequencing(first, modulus), sequencing(set(pool) - set(first), modulus)]


def construct(q, h, kernel, outside):
    """Kernel is in {0} x C_h. The outside list gives coordinates in {1} x C_h."""
    kernel = tuple(kernel)
    outside = tuple(outside)
    m = len(outside)
    if not (1 <= m < q and len(kernel) < (15 << (m - 1))):
        raise ValueError("Input outside the stated quantitative family")
    if (len(set(kernel)) != len(kernel) or not all(0 < x < h for x in kernel)
            or len(set(outside)) != m or not all(0 <= x < h for x in outside)):
        raise ValueError("Invalid residues or repeated elements")
    blocks = []
    remaining = set(kernel)
    while len(remaining) > 14:
        block, remaining = greedy_block(remaining, h)
        blocks.append(block)
    blocks.extend(last_two_blocks(remaining, h))
    if len(blocks) > m + 1:
        raise RuntimeError("Too many kernel blocks")
    order = []
    for block, sep in zip_longest(blocks, outside):
        order.extend((0, x) for x in (block or ()))
        if sep is not None:
            order.append((1, sep))
    return order


def verify(order, q, h, kernel, outside):
    expected = {(0, x) for x in kernel} | {(1, x) for x in outside}
    if len(order) != len(expected) or set(order) != expected:
        raise ValueError("Not a permutation")
    # Difference from the constructor: enumerate every interval in the full group.
    for start in range(len(order)):
        a = b = 0
        for end in range(start, len(order)):
            x, y = order[end]
            a, b = (a + x) % q, (b + y) % h
            if (a, b) == (0, 0):
                raise ValueError(f"Zero interval at {start + 1}..{end + 1}")


def examples():
    q, h = 4, 101
    kernel = sorted({value % h for x in range(1, 10) for value in (-x, x)})
    outside = [0, 1, 100]
    order = construct(q, h, kernel, outside)
    verify(order, q, h, kernel, outside)
    total = tuple(sum(x[i] for x in order) % n for i,n in enumerate((q,h)))
    negative = tuple(-x % n for x,n in zip(total, (q,h)))
    assert len(order) == 21 and negative == (1,0) and negative in order
    by_hand = ([(0, i) for i in range(1, 10)] + [(1, 0)] +
               [(0, (-i) % h) for i in range(1, 10)] + [(1, 1), (1, 100)])
    verify(by_hand, q, h, kernel, outside)
    print(f"k=21 total={total} negative={negative} order={order}")
    tested = 0
    for q, h in [(3, 5), (4, 8)]:
        for m in range(1, q):
            for outside in combinations(range(h), m):
                for t in range(h):
                    for kernel in combinations(range(1, h), t):
                        verify(construct(q, h, kernel, outside), q, h, kernel, outside)
                        tested += 1
    print(f"product examples checked={tested}")
    # Remainders with 8 to 14 elements take the split branch of last_two_blocks.
    split = 0
    for t in range(8, 15):
        for kernel in combinations(range(1, 16), t):
            verify(construct(2, 16, kernel, (0,)), 2, 16, kernel, (0,))
            split += 1
    print(f"split-branch examples checked={split}")


if __name__ == "__main__":
    examples()
