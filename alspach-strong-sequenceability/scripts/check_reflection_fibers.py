"""Construct both switches and recheck the resulting cycle from its actual steps."""


from check_quotient_expansions import add, subtract as sub


def make_cycle(mods, vertices, w_index, g_height=0):
    # Triple the last cyclic modulus, giving a possibly nonsplit extension.
    large = (*mods[:-1], 3 * mods[-1])
    zero = (0,) * len(mods)
    delta = (*zero[:-1], mods[-1])
    minus = sub(zero, delta, large)
    t = len(vertices)
    q, v, r = vertices[:3]
    labels = [sub(y, x, mods) for x, y in zip(vertices, vertices[1:] + vertices[:1])]
    assert t % 2 == 1 and len(set(vertices)) == len(set(labels)) == t
    assert zero not in labels
    w = vertices[w_index]
    z = labels[w_index - 1]
    assert add(q, z, mods) not in vertices
    u = add(add(w, q, mods), labels[1], mods)
    g = (*u[:-1], u[-1] + g_height * mods[-1])
    section, free = {}, []
    for x in sorted(vertices):
        if x in section:
            continue
        y = sub(u, x, mods)
        if y == x:
            section[x] = next(s for s in (x, add(x, delta, large), add(x, minus, large))
                              if add(s, s, large) == g)
        elif y in vertices:
            section[x], section[y] = x, sub(g, x, large)
            free.append((x, y))
        else:
            section[x] = x
            free.append((x, None))

    def discrepancy(s):
        total = sub(add(add(s[w], s[q], large), s[r], large), s[v], large)
        return sub(total, g, large)

    old = discrepancy(section)
    adjustable = False
    for x, y in free:
        for h in (delta, minus):
            trial = section.copy()
            trial[x] = add(trial[x], h, large)
            if y is not None:
                trial[y] = sub(trial[y], h, large)
            value = discrepancy(trial)
            adjustable |= value != old
            if old != zero and value == zero:
                section = trial
                break
        if discrepancy(section) == zero and old != zero:
            break
    assert discrepancy(section) == zero
    for x in vertices:
        y = sub(u, x, mods)
        if y in section:
            assert add(section[x], section[y], large) == g
    mode = "adjusted" if old != zero else "automatic" if not adjustable else "already zero"

    edge = [sub(section[y], section[x], large)
            for x, y in zip(vertices, vertices[1:] + vertices[:1])]
    reflected = [edge[(w_index - 1 - i) % t] for i in range(t)]
    expected = {add(c, h, large) for c in labels for h in (zero, delta, minus)}
    for sign in (delta, minus):
        h = sign
        double = []
        for i in range(2*t):
            double.append(add(edge[i % t], h, large))
            h = sub(zero, h, large)
        double[0], double[1] = double[1], double[0]
        start = add(section[q], sign, large)
        assert add(start, double[0], large) == sub(g, section[w], large)
        word = [double[0], *reflected, *double[1:]]
        word[0], word[1] = word[1], word[0]
        assert len(word) == 3*t and set(word) == expected
        points = [zero]
        for step in word:
            points.append(add(points[-1], step, large))
        assert points[-1] == zero
        if len(set(points[:-1])) == 3*t:
            return mode, points[:-1]
    raise AssertionError("Both second-switch vertices were occupied")


def check():
    cyclic = [(n,) for n in (0, 1, 3, 6, 5)]
    mode, first = make_cycle((12,), cyclic, 2, 1)
    assert mode == "adjusted"
    four = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 0, 1),
            (0, 0, 2), (0, 1, 0), (1, 0, 2)]
    mode, other = make_cycle((2, 2, 3), four, 5, 1)
    assert mode == "automatic"
    print(f"PASS C36 to C12, adjusted section, {len(first)} colors")
    print(f"PASS C2 x C2 x C9 to C2 x C2 x C3, automatic section, {len(other)} colors")


if __name__ == "__main__":
    check()
