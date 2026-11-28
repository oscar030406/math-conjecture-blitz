"""Verify one representative for every tested binary set of holes of nullity one."""
from functools import reduce
from operator import xor

from check_binary_subspace import (balanced_pair, differences, field, geometric_cut,
                                   include_inside, linear_table, order, verify)


def three_holes(rank, inside, d):
    """The exterior holes in F4 x H are (1,0), (2,0), (3,d)."""
    heights, _ = field(rank)
    Q, _ = field(2)
    a, b, c = heights[:3]
    closed = bool(inside) and reduce(xor, inside, 0) == 0
    if d and closed:
        change = linear_table(rank, [b ^ c, c], [d, inside[0]])
    elif d:
        change = linear_table(rank, [b ^ c], [d])
    elif inside:
        change = linear_table(rank, [a], [inside[0]])
    else:
        change = {h:h for h in heights}
    # First ratios are gamma,gamma. Every lap has total exponent 1 modulo 3.
    exponents = [1, 1, -1] + [1,-1] * ((len(heights)-3)//2)
    vertices = []
    index = 2
    for _ in Q:
        for h, shift in zip(heights, exponents):
            vertices.append((change[h] << 2) | Q[index % 3])
            index += shift
    A, B, C = vertices[:3]
    assert [v & 3 for v in (A,B,C)] == [3,1,2]
    vertices[1] = A ^ B ^ C
    if d:
        path = [A ^ 3, A] + vertices[:0:-1]
        steps = [v ^ w for v,w in zip(path,path[1:])]
    else:
        steps = differences(vertices[1:] + vertices[:1])
    vertical = [x << 2 for x in inside]
    if inside and (not d or closed):
        return steps[:-1] + vertical[:1] + steps[-1:] + vertical[1:]
    return steps + vertical


def circuit_core(rank, extra_dimension=False):
    """A circuit spanning everything, or spanning a hyperplane."""
    if rank == 2:
        return ((order(2,1), {2,4,6}) if extra_dimension else ([], {1,2,3}))
    if rank == 3 and not extra_dimension:
        return [3,5,6], {1,2,4,7}
    kernel = rank - (1 if extra_dimension else 2)
    basis = [1 << i for i in range(kernel)]
    d = reduce(xor, basis)
    inside = geometric_cut(kernel, basis)
    holes = {x << 2 for x in basis}
    if extra_dimension:
        holes.update([1, (d << 2) | 1])
        return balanced_pair(kernel, inside, 1, (d << 2) | 1), holes
    holes.update([1, 2, (d << 2) | 3])
    return three_holes(kernel, inside, d), holes


def circuit_with_independent_holes(rank, k, singles):
    if k == 1:
        word, holes = circuit_core(rank, extra_dimension=True)
        if singles:
            extra = 1 if rank == 2 else 2
            i = word.index(extra)
            word = word[i+1:] + word[:i]
            holes.add(extra)
        return word, holes
    inside, core = circuit_core(rank)
    if k == 0:
        return inside, core
    deleted = [1 << i for i in range(singles)]
    if k == singles == 2:
        word = include_inside(rank, k, inside)
        i = next(j for j, v in enumerate(word)
                 if (v & 3) and (word[j-1] & 3) and (v & 3) != (word[j-1] & 3))
        basis = [1 << (k+j) for j in range(rank)]
        change = linear_table(rank+k, basis+[word[i-1],word[i]], basis+deleted)
        chain = word[i+1:] + word[:i+1]
        word = [change[x] for x in chain[:-2]]
    else:
        word = include_inside(rank, k, inside, deleted)
    return word, {x << k for x in core} | set(deleted)


def main():
    total = 0
    for n in range(2, 10):
        for r in range(2, n+1):
            k = n-r
            for j in range(k+1):
                word, holes = circuit_with_independent_holes(r,k,j)
                verify(word, set(range(1,1 << n)) - holes)
                assert len(holes) == r+j+1
                span = {0}
                for x in holes:
                    span |= {v ^ x for v in span}
                assert len(span) == 1 << (r+j)
                total += 1
    count = 0
    for r in range(2, 6):
        for inside,d in [([],0),([1],0),([1,2,3],0),([1,2],3),([1,2],2),
                         ([],1),([2,1,3],1)]:
            holes = {1,2,(d << 2) | 3}
            exterior = {v for v in range(1 << (r+2)) if v & 3}
            verify(three_holes(r,inside,d), (exterior-holes) | {y << 2 for y in inside})
            count += 1
    print(f"PASS: {total} nullity-one representatives through ambient dimension 9")
    print(f"PASS: {count} three-hole constructions")


if __name__ == "__main__":
    main()
