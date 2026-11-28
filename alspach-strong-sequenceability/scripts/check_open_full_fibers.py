"""Check open full-fiber constructions and a failure of simplicity modulo the total."""
from itertools import permutations, product

from check_quotient_expansions import add, steps, strong, subtract


def check_order(word, expected, moduli):
    assert len(word) == len(expected) and set(word) == expected
    assert strong(word, moduli)
    assert (0,) * len(moduli) not in expected


def relative(vertices, moduli):
    total = subtract(vertices[-1], vertices[0], moduli)
    multiples = {(0,) * len(moduli)}
    point = total
    while point not in multiples:
        multiples.add(point)
        point = add(point, total, moduli)
    points = vertices[:-1]
    return all(subtract(x, y, moduli) not in multiples
               for i, x in enumerate(points) for y in points[:i])


def prime_layer():
    # C25 -> C5 on the second coordinate. The total image has order five.
    moduli = (7, 25)
    lifts = [(1, 1), (2, 2), (4, 3)]
    weights = (2, 0, 1)  # The closing edge includes the nonzero offset at phase zero.
    prefixes = [(0, 0)]
    for a in lifts:
        prefixes.append(add(prefixes[-1], a, moduli))
    g = prefixes[-1]
    vertices = []
    for lap in range(5):
        for (u, v), weight in zip(prefixes, weights):
            vertices.append(((u+lap*g[0])%7, (v+lap*(g[1]+5*weight))%25))
    vertices.append((0, 5*g[1]%25))
    colors = {(x,(y+5*j)%25) for x,y in lifts for j in range(5)}
    word = steps(vertices, moduli)
    check_order(word, colors, moduli)
    assert relative(vertices, moduli)
    print("PASS nonsplit five-element kernel: 15 colors, simple modulo the new total")


def nine_transitions():
    nine = list(range(9))
    double = [(2*x) % 9 for x in nine]
    maps = [double, double, [2,4,6,1,0,5,3,8,7]]
    cases = [(nine, maps, lambda u,v:(u-v)%9)]
    points = list(product(range(3),repeat=2))
    def negative(u):
        return tuple(-j % 3 for j in u)
    def field_alpha(u):
        return (-u[1]%3, u[0])  # alpha squared equals -1 in F9.
    def odometer(u):
        x,y = u
        return ((x+1)%3, (y+(x==2))%3)
    vector_maps = [[points.index(f(u)) for u in points] for f in
                   (field_alpha, field_alpha, lambda u:odometer(negative(u)))]
    cases.append((points,vector_maps,lambda u,v:subtract(u,v,(3,3))))
    for domain, transitions, difference in cases:
        for mapping in transitions:
            assert set(mapping)==set(nine)
            assert {difference(domain[mapping[i]],domain[i]) for i in nine}==set(domain)
        x = 0
        orbit = []
        for _ in domain:
            orbit.append(x)
            for mapping in transitions:
                x=mapping[x]
        assert x==0 and set(orbit)==set(nine)
    print("PASS C9 and C3 x C3: every height and difference used, both composites are nine-cycles")


def last_three():
    moduli = (5, 2, 3)
    base = [(1,1),(1,0),(3,0)]
    word = []
    for j in range(3):
        for i,(x,y) in enumerate(base):
            c = 2 if i==0 else 0
            d = (-1)**i
            word.append((x,y,(c+j*d)%3))
    check_order(word, {(u,v,h) for u,v in base for h in range(3)}, moduli)
    print("PASS total of quotient order two: nine distinct colors and 44 proper intervals")

    moduli = (3,4,3)
    heights = (0,2,3)
    word = [(1,y,j) for j in range(3) for y in heights]
    check_order(word,{(1,y,h) for y in heights for h in range(3)},moduli)
    permutations3=list(permutations(range(3)))
    balanced=0
    for maps in product(permutations3, repeat=3):
        increments=[(out-start)%3 for f in maps for start,out in enumerate(f)]
        if any(increments.count(a)!=3 for a in range(3)):
            continue
        balanced+=1
        f,g,h=maps
        composite=[h[g[f[x]]] for x in range(3)]
        assert composite[composite[0]]==0 or composite[0]==0
    assert balanced==33
    print("PASS nine actual colors in C3 x C4 x C3; all 33 balanced transition triples fail modulo the total")


if __name__ == "__main__":
    prime_layer()
    nine_transitions()
    last_three()
