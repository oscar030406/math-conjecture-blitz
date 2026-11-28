"""Derandomize the binary-rank tail construction by counting order completions."""
from functools import reduce
from itertools import permutations
from math import factorial
from operator import xor
from random import Random

from check_binary_rank_pairs import completions, coordinates, elimination, orient, pair_basis, verify


def affine_basis(items):
    basis = []
    base = items[0]
    for x in items[1:]:
        rows, _ = elimination(y ^ base for y in basis)
        if coordinates(x ^ base, rows) is None:
            basis.append(x)
    return [base, *basis]


def forest_events(pairs, rows):
    m = len(pairs)
    neighbors = []
    for i, (a, _) in enumerate(pairs):
        mask = coordinates(a, rows)
        neighbors.append(None if mask is None else
                         {j for j in range(m) if j != i and mask >> j & 1})
    mutual = [{j for j in s if neighbors[j] is not None and i in neighbors[j]}
              if s is not None else set() for i, s in enumerate(neighbors)]
    unseen = {i for i in range(m) if neighbors[i] is not None}
    while unseen:
        root = min(unseen)
        component, stack = {root}, [root]
        while stack:
            new = mutual[stack.pop()] - component
            component.update(new)
            stack.extend(new)
        unseen -= component
        if any(neighbors[i] != mutual[i] for i in component):
            continue
        for first in sorted(component):
            left = neighbors[first]
            right = component - {first} - left
            before = {i: set() for i in component - {first}}
            for y in left:
                for z in right:
                    if z in neighbors[y]:
                        before[y].add(z)
                    else:
                        before[z].add(y)
            blocks = [{first}]
            while before:
                sources = {v for v, preceding in before.items() if not preceding}
                if not sources:
                    break
                blocks.append(sources)
                before = {v: preceding - sources for v, preceding in before.items()
                          if v not in sources}
            else:
                yield blocks


def choose_order(m, events, threshold):
    prefix = []
    while len(prefix) < m:
        for i in range(m):
            if i in prefix:
                continue
            extended = [*prefix, i]
            if threshold * factorial(m-len(extended)) > sum(
                    weight * completions(m, extended, event) for weight, event in events):
                prefix = extended
                break
        else:
            return next(order for order in permutations(range(m))
                        if sum(weight * completions(m, order, event)
                               for weight, event in events) < threshold)
    return prefix


def construct_tail(items):
    affine = affine_basis(items)
    m = len(affine) - 1
    t = len(items) - 2 * m
    assert 1 <= t < m
    pool = [x for x in items if x not in affine]
    current = reduce(xor, items, 0)
    targets = [current]
    reverse_tail = []
    for _ in range(t):
        x = next(x for x in pool if current ^ x and current ^ x not in targets)
        pool.remove(x)
        reverse_tail.append(x)
        current ^= x
        targets.append(current)
    pairs, rows, relations = pair_basis([*affine, *pool])
    assert not relations
    affine_coset = coordinates(pairs[0][0], rows) is None
    threshold = 2 if affine_coset else 1
    events = [(threshold, event) for event in forest_events(pairs, rows)]
    labels = set(range(m))
    for target in targets[:-1]:
        if target == 0:
            continue
        mask = coordinates(target, rows)
        if mask is not None:
            first = {i for i in labels if mask >> i & 1}
            events.append((threshold, [first, labels - first]))
        for i, (a, _) in enumerate(pairs):
            mask = coordinates(target ^ a, rows)
            if mask is not None:
                first = {j for j in labels if j != i and mask >> j & 1}
                events.append((1, [first, {i}, labels - first - {i}]))
    order = choose_order(m, events, threshold)
    core = orient([pairs[i] for i in order], forbidden=targets[:-1])
    word = [*core, *reversed(reverse_tail)]
    verify(items, word)
    return word


if __name__ == "__main__":
    for m in range(3, 8):
        prefix = (0,)
        for event in ([{0}, {1}], [{0, 2}, {1}], [set(), {2}, set(range(m)) - {2}]):
            def matches(order, start):
                for group in event:
                    if set(order[start:start+len(group)]) != group:
                        return False
                    start += len(group)
                return True
            exact = sum(any(matches(order, start)
                            for start in range(m - sum(map(len, event)) + 1))
                        for order in permutations(range(m)) if order[:1] == prefix)
            assert exact == completions(m, prefix, event)
    print("PASS: exact completion counts against permutations through seven blocks")
    rng = Random(20261128)
    count = 0
    for m, t in ((5, 1), (6, 1), (7, 1), (9, 1), (16, 2), (23, 3), (22, 5)):
        for _ in range(3):
            items = rng.sample(range(1, 1 << m), 2 * m + t)
            if len(affine_basis(items)) == m + 1 and reduce(xor, items, 0):
                construct_tail(items)
                count += 1
    print(f"PASS: {count} fully constructed sets with one to five tail elements")
    count = 0
    for m, t in ((5, 3), (8, 6), (10, 8), (13, 10)):
        for _ in range(2):
            items = rng.sample(range(1 << m, 2 << m), 2 * m + t)
            assert len(affine_basis(items)) == m + 1
            construct_tail(items)
            count += 1
    print(f"PASS: {count} sets in nonzero affine cosets, with up to ten tail elements")
