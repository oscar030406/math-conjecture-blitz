"""Exact lift of a specified cyclic quotient word through a kernel of order 3."""

from collections import defaultdict


def reduce_row(row, basis):
    row = list(row)
    for pivot in sorted(basis):
        if row[pivot]:
            c = row[pivot]
            row = [(x - c * y) % 3 for x, y in zip(row, basis[pivot])]
    return row


def add_equation(row, basis):
    row = reduce_row(row, basis)
    pivot = next((i for i, x in enumerate(row[:-1]) if x), None)
    if pivot is None:
        return basis if row[-1] == 0 else None
    scale = row[pivot]  # Both nonzero elements are their own inverses.
    return {**basis, pivot: [(x * scale) % 3 for x in row]}


def avoid(basis, differences):
    """Choose heights satisfying the equations and all nonzero differences."""
    forbidden = defaultdict(set)
    for difference in differences:
        row = reduce_row(difference, basis)
        scale = next((x for x in row[:-1] if x), 0)
        if scale == 0:
            if row[-1] == 0:
                return None
            continue
        normal = tuple((x * scale) % 3 for x in row[:-1])
        forbidden[normal].add((-row[-1] * scale) % 3)
        if len(forbidden[normal]) == 3:
            return None
    if forbidden:
        normal = max(forbidden, key=lambda a: len(forbidden[a]))
        for value in sorted({0, 1, 2} - forbidden[normal]):
            child = add_equation((*normal, -value % 3), basis)
            result = avoid(child, differences)
            if result is not None:
                return result
        return None
    size = len(differences[0]) - 1
    heights = [0] * size
    for pivot in sorted(basis, reverse=True):
        row = basis[pivot]
        heights[pivot] = (-row[-1] - sum(x*y for x,y in zip(row[:-1], heights))) % 3
    return heights


def lift(moduli, word):
    """Last cyclic modulus h in the quotient becomes 3h in the real group."""
    size = len(word)
    zero = (0,) * len(moduli)
    phase = zero
    vertices, steps = defaultdict(list), defaultdict(list)
    points = []
    for i, color in enumerate(word):
        assert color != zero
        following = tuple((a + b) % m for a, b, m in zip(phase, color, moduli))
        point = [0] * (size + 1)
        point[i] = 1
        vertices[phase].append(point)
        points.append(phase)
        change = [0] * (size + 1)
        change[i] = 2
        change[(i + 1) % size] = 1
        change[-1] = ((following[-1] - phase[-1] - color[-1]) // moduli[-1]) % 3
        steps[color].append(change)
        phase = following
    assert phase == zero and all(len(items) == 3 for items in steps.values())
    if any(len(items) > 3 for items in vertices.values()):
        return None
    basis = {0: vertices[zero][0]}  # Set the starting height to zero.
    differences = []
    for items in (*vertices.values(), *steps.values()):
        if len(items) >= 2:
            differences.append([(a - b) % 3 for a, b in zip(*items[:2])])
        if len(items) == 3:
            basis = add_equation([sum(column) % 3 for column in zip(*items)], basis)
            if basis is None:
                return None
    heights = avoid(basis, differences)
    if heights is None:
        return None
    actual = [(*q[:-1], q[-1] + moduli[-1] * h) for q, h in zip(points, heights)]
    large = (*moduli[:-1], 3 * moduli[-1])
    colors = [tuple((b - a) % m for a, b, m in zip(u, v, large))
              for u, v in zip(actual, actual[1:] + actual[:1])]
    assert len(set(actual)) == len(set(colors)) == size
    assert all(tuple(x % m for x, m in zip(c, moduli)) == b for c, b in zip(colors, word))
    return actual


def laps(base, cuts):
    return [v for c in cuts for v in base[c:] + base[:c]]


def check_heights(moduli, word, digits):
    assert len(word) == len(digits)
    location = (0,) * len(moduli)
    corners = []
    for step, digit in zip(word, digits):
        corners.append((*location[:-1], location[-1] + moduli[-1] * int(digit)))
        location = tuple((a + b) % m for a, b, m in zip(location, step, moduli))
    large = (*moduli[:-1], 3 * moduli[-1])
    colors = [tuple((y - x) % m for x, y, m in zip(u, v, large))
              for u, v in zip(corners, corners[1:] + corners[:1])]
    assert not any(location) and len(set(corners)) == len(set(colors)) == len(word)
    assert all(tuple(x % m for x, m in zip(c, moduli)) == b for c, b in zip(colors, word))


def check():
    for q, vals in [((10, 1), [1, 2, 3, 9, 5]), ((12,), [1, 2, 3, 11, 7])]:
        base = [(b,) + (0,) * (len(q) - 1) for b in vals]
        assert lift(q, laps(base, (0, 1, 2))) is not None
        assert lift(q, laps(base, (0, 0, 1))) is None
    # The three rows of the C10 example, read in row order, form one cycle in C10 x C3.
    rows = [(0, 0), (1, 0), (3, 0), (6, 0), (5, 1), (0, 1), (2, 2), (5, 0), (4, 2), (9, 1),
            (0, 2), (3, 1), (2, 1), (7, 2), (8, 1)]
    colors = [((b[0] - a[0]) % 10, (b[1] - a[1]) % 3) for a, b in zip(rows, rows[1:] + rows[:1])]
    assert len(set(rows)) == 15
    assert sorted(colors) == sorted((b, h) for b in (1, 2, 3, 9, 5) for h in range(3))
    vertices = [(0, 0), (0, 1), (1, 0), (0, 2), (1, 2), (3, 0), (3, 2), (1, 1), (3, 1)]
    edges = [((b[0] - a[0]) % 11, (b[1] - a[1]) % 3, 0)
             for a, b in zip(vertices, vertices[1:] + vertices[:1])]
    assert len(set(edges)) == 9
    q = (11, 3, 1)
    for value in (0, 1, 3):
        cuts = tuple(i for i, v in enumerate(vertices) if v[0] == value)
        assert sum(cuts) % 3 == 1
        assert lift(q, laps(edges, cuts)) is None
        assert lift(q, laps(edges, cuts[::-1])) is None
    assert lift(q, laps(edges, (0, 1, 2))) is not None
    check_heights(q, laps(edges, (0, 1, 2)), "020222001211210210121220000")
    exceptional = [(2, 0, 0), (0, 1, 0), (1, 0, 0), (2, 1, 0), (3, 0, 0)]
    check_heights((4, 2, 1), laps(exceptional, (0, 1, 2)), "012122200211011")
    word = laps([(1, 0), (1, 1), (1, 2), (0, 1), (0, 2)], (1, 2, 4))
    check_heights((3, 3, 1), [w + (0,) for w in word], "012012102211000")
    check_heights((3, 3), [w[::-1] for w in word], "011022012011100")
    check_heights((3, 3), word, "002212102211000")
    starts = [(1, 2, 10), (1, 10, 2), (10, 2, 1)]
    word = [(b, 0) for start in starts for b in (*start, 20, 98, 30, 41)]
    check_heights((101, 1), word, "021212120012121000000")
    print("PASS split and nonsplit 15-step lifts; two repeated-order obstructions")
    print("PASS six failed orders of the three periodic cuts; a different 27-step lift")
    print("PASS 15 actual colors for the four-group and outside inverse pair")
    print("PASS all three extensions for three identical quotient colors")
    print("PASS 21 colors from two blocks that each generate C101")


if __name__ == "__main__":
    check()
