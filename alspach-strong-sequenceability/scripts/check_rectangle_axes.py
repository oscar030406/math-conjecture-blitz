"""Construct orders with two prescribed axes and verify each finite example."""

from itertools import accumulate, permutations
from operator import xor

from check_binary_subspace import linear_table, modified_rectangle, verify


def axes_path(qrank, hrank, horizontal, vertical):
    if len(horizontal) <= 1 and len(horizontal) < len(vertical):
        path = axes_path(hrank, qrank, vertical, horizontal)
        return [((v & ((1 << hrank) - 1)) << qrank) | (v >> hrank) for v in path]

    mask = (1 << qrank) - 1
    rectangle, gap = modified_rectangle(hrank, qrank)
    corner, neighbor = rectangle[:2]
    quotient, height = neighbor & mask, neighbor >> qrank
    if not horizontal:
        return rectangle + [corner]
    if len(horizontal) == 1:
        change_q = linear_table(qrank, [quotient], horizontal)
        change_h = (linear_table(hrank, [gap], vertical) if vertical
                    else {i: i for i in range(1 << hrank)})
        path = [corner, neighbor] + [z ^ quotient for z in rectangle[1:] + [corner]]
        if vertical:
            path.append(path[-1] ^ (gap << qrank))
        return [change_q[z & mask] | (change_h[z >> qrank] << qrank) for z in path]

    qpath = list(accumulate(horizontal, xor, initial=0))
    beta, adjacent = qpath[1:3]
    change_q = linear_table(qrank, [corner, quotient], [beta, adjacent ^ beta])
    hpath = list(accumulate(vertical, xor, initial=0))
    if vertical:
        free = next(h for h in range(1 << hrank) if h not in hpath)
        change_h = linear_table(hrank, [gap, height], [vertical[0], free])
    else:
        free = height
        change_h = {i: i for i in range(1 << hrank)}
    rectangle = [change_q[z & mask] | (change_h[z >> qrank] << qrank) for z in rectangle]
    path = qpath[:1:-1] + [free << qrank] + rectangle[1:] + [beta, 0]
    if vertical:
        path[-1] = beta | (vertical[0] << qrank)
        path.extend(z << qrank for z in hpath[1:])
    return path


def one_order_per_subset(rank):
    words = []
    for mask in range(1 << ((1 << rank) - 1)):
        items = [j for j in range(1, 1 << rank) if mask & (1 << (j - 1))]
        for word in permutations(items):
            points = list(accumulate(word, xor, initial=0))
            if len(set(points)) == len(points) - int(len(points) > 1 and points[0] == points[-1]):
                words.append(word)
                break
        else:
            raise ValueError(items)
    return words


def main():
    total = 0
    for qrank, hrank in [(2, 2), (3, 2), (2, 3)]:
        rectangle = {q | (h << qrank) for q in range(1, 1 << qrank) for h in range(1, 1 << hrank)}
        hw = one_order_per_subset(hrank)
        for horizontal in one_order_per_subset(qrank):
            for vertical in hw:
                path = axes_path(qrank, hrank, horizontal, vertical)
                word = [v ^ w for v, w in zip(path, path[1:])]
                verify(word, rectangle | set(horizontal) | {v << qrank for v in vertical})
                total += 1
    example = axes_path(2, 2, (2,), (2,))
    print("four-dimensional vertices:", *example)
    print(f"PASS: {total} pairs of axis subsets")


if __name__ == "__main__":
    main()
