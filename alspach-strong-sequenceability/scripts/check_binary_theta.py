"""Check the finite vertex certificates for binary missing sets of nullity two."""

from itertools import accumulate
from operator import xor

from check_binary_circuits import circuit_core, three_holes
from check_binary_subspace import verify


def circuit_weights(circuit):
    """Minimum number of actual circuit elements representing each vector."""
    weights = {0: 0}
    for color in sorted(circuit):
        for vector, weight in tuple(weights.items()):
            new = vector ^ color
            weights[new] = min(weights.get(new, len(circuit)), weight + 1)
    return weights


def circuit_data(size, hyperplane=False):
    word, circuit = circuit_core(size - 1, extra_dimension=hyperplane)
    dimension = size - 1 + int(hyperplane)
    verify(word, set(range(1, 1 << dimension)) - circuit)
    visited = set(accumulate(word, xor, initial=0))
    return word, visited, circuit_weights(circuit)


def main():
    pairs = {
        5: [(1, 8, 9), (2, 4, 8)],
        6: [(2, 4, 7), (3, 4, 24)],
        7: [(3, 4, 56)],
        8: [(4, 4, 112)],
    }
    for size, certificates in pairs.items():
        _, visited, weights = circuit_data(size)
        for weight, a, b in certificates:
            assert a not in visited and b not in visited
            assert weights[a ^ b] == weight

    # The spanning four-element circuit is {1,2,4,7}.
    _, visited, weights = circuit_data(4)
    assert weights[7] == 1 and visited == {0, 3, 6}

    word, visited, weights = circuit_data(4, hyperplane=True)
    assert 15 in (word[0], word[-1]) and 15 not in weights
    for weight, target in [(1, 13), (2, 9)]:
        assert target not in visited and weights[target] == weight

    word = three_holes(2, [], 1)
    verify(word, set(range(1, 16)) - {4, 8, 12, 1, 2, 7})
    assert list(accumulate(word, xor, initial=0)) == [0, 3, 9, 15, 2, 11, 14, 1, 10, 4]
    print("PASS: 6 missing pairs, 2 hyperplane targets and the three-arm example")


if __name__ == "__main__":
    main()
