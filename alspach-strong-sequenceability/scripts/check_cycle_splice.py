"""Test a cycle splice by enumerating cut positions and every proper interval."""

from collections import Counter

from check_quotient_expansions import strong


def differences(points, modulus):
    return Counter((v-u) % modulus for u in points for v in points if u != v)


def check_splices(cycle, path, modulus, closed):
    tails = path if closed else path[:-1]
    heads = path[1:]+path[:1] if closed else path[1:]
    first = [(b-a) % modulus for a,b in zip(cycle,cycle[1:]+cycle[:1])]
    second = [(b-a) % modulus for a,b in zip(tails,heads)]
    expected = set(first+second)
    assert 0 not in expected and len(expected)==len(first)+len(second)
    rx, ry = differences(cycle,modulus), differences(path,modulus)
    energy = sum(v*ry[d] for d,v in rx.items())
    bound = energy + sum(rx[b] for b in second) + sum(ry[a] for a in first)
    count = 0
    example = None
    for i in range(len(cycle)):
        # The first cycle is read once from its cut. Exchange its last step.
        inner = first[i:]+first[:i]
        for j in range(len(second)):
            word = second[:j]+inner[:-1]+[second[j],inner[-1]]+second[j+1:]
            assert set(word)==expected and len(word)==len(expected)
            if strong([(c,) for c in word],(modulus,)):
                count += 1
                if example is None:
                    example = word
    pairs = len(cycle)*len(second)
    assert bound < pairs and count >= pairs-bound
    print(f"PASS {'cycle' if closed else 'path'}: D={energy}, cost={bound}, "
          f"{count}/{pairs} successful cuts, example {example}")


if __name__ == "__main__":
    x = [0,1,3]
    y = [0,10,2,30,60,100,150,210]
    check_splices(x,y,251,True)
    check_splices(x,y,251,False)
