"""Finite checks for insertions of two steps with opposite quotient images."""

from itertools import accumulate


def strong(word, modulus):
    vertices = [0, *(x % modulus for x in accumulate(word))]
    if vertices[-1] == 0:
        vertices.pop()
    return len(set(vertices)) == len(vertices)


def circular_insertions(base, a, b):
    for i in range(len(base)):
        rotated = base[i:] + base[:i]
        for j in range(len(base) + 1):
            yield [a] + rotated[:j] + [b] + rotated[j:]


def linear_insertions(base, a, b):
    for i in range(len(base) + 1):
        for j in range(i, len(base) + 1):
            for first, last in [(a, b), (b, a)]:
                yield base[:i] + [first] + base[i:j] + [last] + base[j:]


def integer_order(word):
    """Make the nonempty positive and negative prefix sums meet only at a common end."""
    def order_lists(left, right):
        if not left or not right:
            return left, right
        if sum(left) < sum(right):
            other, own = order_lists(right, left)
            return own, other
        for item in left:
            if sum(left) - item != sum(right):
                reduced = left.copy()
                reduced.remove(item)
                own, other = order_lists(reduced, right)
                return own + [item], other
        assert len(left) == 1
        return left, right

    left, right = order_lists([x for x in word if x > 0], [-x for x in word if x < 0])
    return left[::-1] + [-x for x in right]


def small_example():
    base = [-4, -3, -1, 7, -11, 6, 1, -6, 2]
    for closed in [True, False]:
        source = base if closed else base[:-1]
        candidates = list((circular_insertions if closed else linear_insertions)(source, 5, 4))
        assert len(candidates) == 90
        assert len(set(map(tuple, candidates))) == len(candidates)
        assert strong(source, 9)
        assert all(not strong(word, 45) for word in candidates)
        actual = source + [5, 4]
        order = integer_order(actual)
        assert sorted(order) == sorted(actual) and strong(order, 45)
        print(f"C45 {'closed' if closed else 'open'}: {len(candidates)} fail, order {order}")


def family(q, k):
    assert 3 <= q < k and all(k % divisor for divisor in range(2, int(k**0.5) + 1))
    assert k % q != 0
    marks = [-k*x + q*(j + k*5**j)
             for x in range(q) for i in range(k) for j in [(i*(x+1)) % k]]
    a, b = (q-1)*k, k
    d = a+b
    base = [end-start for start, end in zip(marks, marks[1:] + [marks[0]-d])]
    actual = base+[a, b]
    assert len(set(actual)) == len(actual) and 0 not in actual
    assert len(set(x % d for x in marks)) == d
    assert strong(base, d) and strong(base[:-1], d)
    periods = {x % d: i for i, x in enumerate(marks)}
    for i, x in enumerate(marks):
        j = periods[(x+a) % d]
        assert marks[j] - x - d*(j < i) == -b
    bound = 2*sum(map(abs, actual))
    modulus = (bound//d+1)*d
    assert all(not strong(word, modulus) for word in circular_insertions(base, a, b))
    assert all(not strong(word, modulus) for word in linear_insertions(base[:-1], a, b))
    for word in (actual, base[:-1]+[a, b]):
        order = integer_order(word)
        assert sorted(order) == sorted(word) and strong(order, modulus)
    print(f"q={q}, k={k}: {d*(d+1)} circular and {d*(d+1)} linear failures")


def walecki_observations(q, multiplier):
    vertices = [multiplier*(-1)**i*((i+1)//2) % q for i in range(q)]
    times = {point: i for i, point in enumerate(vertices)}
    assert len(times) == q
    ascents = [times[x] < times[(x+1) % q] for x in range(q)]
    doubled = list(accumulate(ascents + ascents, initial=0))
    counts = {}
    for source, target in zip(vertices, vertices[1:]):
        label = (target-source) % q
        counts[label] = doubled[source+label]-doubled[source]
    assert set(counts) == set(range(1, q))
    return counts


def check_cyclic_quotient():
    for k in range(1, 1024):
        q = 2*k+1
        small = [1+i//2 if i%2 == 0 else k-i//2 for i in range(k)]
        cycle = small+[x+k for x in reversed(small)]
        steps = [(y-x) % q for x,y in zip(cycle,cycle[1:]+cycle[:1])]
        assert strong(steps,q) and set(steps) == set(range(1,q))

    for q in range(4, 2050, 2):
        k = q//2
        base = walecki_observations(q, 1)
        assert all(h == (i+1)//2 for i, h in base.items())
        if q in (4, 6):
            continue
        if q == 10:
            assert base[5] - walecki_observations(q, 3)[5] == 1
        else:
            e = 1 if k % 2 == 0 else 2
            u = pow(k-e, -1, q)
            assert base[3] - walecki_observations(q, u)[3] == 1

    for k, vertices in [(2, [(0,0),(-1,0),(-2,1),(-2,0),(-1,1),(0,1)]),
                        (3, [(0,0),(0,1),(-1,2),(-2,2),(-2,1),(-3,0),(-2,0),(-1,1)])]:
        assert len(set(vertices)) == len(vertices)
        assert max(x for x,y in vertices)-min(x for x,y in vertices) <= 3
        differences = [(v-x,(w-y) % k) for (x,y),(v,w) in zip(vertices,vertices[1:])]
        actual = [(0,h) for h in range(1,k)]+[(-1,h) for h in range(k)]+[(1,0),(1,1)]
        assert sorted(differences) == sorted(actual)
    print("cyclic quotients: Walecki comparisons 4..2048 (even), both small paths verified")


if __name__ == "__main__":
    check_cyclic_quotient()
    small_example()
    for params in [(3, 5), (4, 5), (5, 7)]:
        family(*params)
