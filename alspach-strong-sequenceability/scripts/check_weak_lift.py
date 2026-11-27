"""Replay the weak-order lifting construction on small cyclic quotients."""

from itertools import accumulate


def vertices(word, modulus):
    return [x % modulus for x in accumulate(word, initial=0)]


def strong(word, modulus):
    path = vertices(word, modulus)
    if path[-1] == 0:
        path.pop()
    return len(set(path)) == len(path)


def weak_words(choices, modulus, word=(), total=0, seen=frozenset()):
    """List every nonempty word of distinct lifts whose nonempty prefixes differ."""
    for x in choices:
        end = (total + x) % modulus
        if end not in seen:
            extended = word + (x,)
            yield extended
            yield from weak_words(choices - {x}, modulus, extended, end, seen | {end})


def cuts(word, modulus):
    if len(word) == 1:
        return [((), word), (word, ())]
    if len(word) == 2:
        a, b = word
        return [((a,), (b,)), ((b,), (a,))]
    b, *tail = word
    if (b + tail[0]) % modulus == 0:
        tail.reverse()
    c, *rest = tail
    return [((b,), tuple(tail)), ((c, b), tuple(rest))]


def lifted_orders(kernel, outside, modulus, quotient):
    """Use the placements in the proof for a fixed pair of weak input words."""
    for first, second in cuts(kernel, modulus):
        if len(outside) == 1:
            yield first + outside + second
        elif sum(outside) % quotient != 0:
            yield first + outside[1:] + second + outside[:1]
        elif len(outside) == 2:
            yield first + outside[:1] + second + outside[1:]
        else:
            yield outside[:1] + first + outside[1:2] + second + outside[2:]


def check_periodic_cycle():
    """Replay the single-duplicate construction in C2 x C12."""
    cycle = [0, 3, 1, 6, 10, 7, 9, 4]
    d = 3
    assert {(v + d) % 12 for v in cycle} == set(cycle)
    steps = [(b - a) % 12 for a, b in zip(cycle, cycle[1:] + cycle[:1])]
    assert len(set(steps)) == len(cycle) and d in steps and 0 not in steps
    word = [(1, d)] + [(0, a) for a in steps[:-1]] + [(1, 0), (0, steps[-1])]
    first = vertices([a for a, _ in word], 2)
    second = vertices([b for _, b in word], 12)
    path = list(zip(first, second))
    assert len(set(path)) == len(path) and path[-1] == (0, 3)


def main():
    total = 0
    for modulus, quotient in [(6, 3), (8, 2), (8, 4), (9, 3), (10, 5), (12, 3), (12, 4)]:
        elements = set(range(1, modulus))
        kernel = {x for x in elements if x % quotient == 0}
        inside_words = list(weak_words(kernel, modulus))
        count = 0
        for outer in weak_words(elements - kernel, quotient):
            for inner in inside_words:
                proposed = lifted_orders(inner, outer, modulus, quotient)
                assert any(strong(word, modulus) for word in proposed), (modulus, quotient, inner, outer)
                count += 1
        print(f"C{modulus} -> C{quotient}: {count} pairs of weak words")
        total += count

    orders = list(lifted_orders((5, 20), (24, 1, 6), 25, 5))
    assert vertices(orders[0], 25) == [0, 5, 6, 12, 7, 6]
    assert vertices(orders[1], 25) == [0, 20, 21, 2, 7, 6]
    check_periodic_cycle()
    print("C2 x C12: single repeated label on a periodic eight-step cycle")
    print(f"PASS: {total} lifts over seven cyclic quotients and the C25 example")


if __name__ == "__main__":
    main()
