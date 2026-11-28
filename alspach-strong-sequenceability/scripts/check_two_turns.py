"""Check two cyclic ordering criteria by enumerating short words on a CPU."""

from collections import Counter
from itertools import accumulate, combinations, permutations


def strong(word, modulus):
    """Test every nonempty proper interval, including those meeting an endpoint."""
    for first in range(len(word)):
        total = 0
        for last in range(first, len(word)):
            total += word[last]
            if total % modulus == 0 and (first != 0 or last != len(word) - 1):
                return False
    return True


def subsets(items):
    for count in range(len(items) + 1):
        yield from combinations(items, count)


def positive_checks():
    tested = 0
    for modulus in range(2, 15):
        for terms in subsets(range(1, modulus)):
            if terms and sum(terms) <= 2 * modulus:
                assert any(strong(word, modulus) for word in permutations(terms))
                tested += 1
    return tested


def signed_checks():
    tested = repeated = 0
    for modulus in range(2, 12):
        lists = [part for part in subsets(range(1, modulus)) if sum(part) < modulus]
        for pos in lists:
            for neg in lists:
                if not pos and not neg:
                    continue
                allowed = {0}
                if sum(pos) == sum(neg):
                    allowed.add(sum(pos))
                for p in permutations(pos):
                    vertices = set(accumulate(p, initial=0))
                    for q in permutations(neg):
                        if vertices & set(accumulate(q, initial=0)) == allowed:
                            word = p[::-1] + tuple(-value for value in q)
                            assert strong(word, modulus)
                            break
                    else:
                        continue
                    break
                else:
                    raise AssertionError((modulus, pos, neg))
                tested += 1
                repeated += bool(set(pos) & {modulus - a for a in neg})
    return tested, repeated


def first_order(terms, modulus):
    def extend(word, remaining, position, visited):
        if not remaining:
            return word
        for value in remaining:
            nxt = (position + value) % modulus
            if nxt not in visited or (len(remaining) == 1 and nxt == 0):
                found = extend(word + (value,), remaining - {value}, nxt, visited | {nxt})
                if found is not None:
                    return found
        return None

    witness = extend((), frozenset(terms), 0, {0})
    assert witness is not None and strong(witness, modulus)
    return witness


def three_turn_checks():
    single_target = small_steps = beyond_three = 0
    for modulus in range(2, 16):
        for terms in subsets(range(1, modulus)):
            total = sum(terms)
            if total <= 2 * modulus:
                continue
            sums = 1
            for value in terms:
                sums |= sums << value
            single = all(not (sums >> weight & 1)
                         for weight in range(2 * modulus, total, modulus))
            surplus = total - 2 * modulus
            small = surplus < modulus and sum(x for x in terms if x <= surplus) <= surplus
            if single or small:
                first_order(terms, modulus)
                single_target += single
                small_steps += small
                beyond_three += single and total > 3 * modulus
    return single_target, small_steps, beyond_three


def gap_checks():
    tested = split = 0
    for s in range(1, 7):
        for count in range(2, 6):
            triple = count % 2 == 0
            for gaps in combinations(range(2*s + 1, 2*s + 9), count):
                both = [g + offset for g in gaps for offset in (-s, s)]
                if len(set(both)) != 2*count or (triple and 2*s in both):
                    continue
                modulus = sum(gaps) + int(triple)*s
                if not triple and gaps[-1] == 3*s:
                    gaps = gaps[1:] + gaps[:1]
                phase = [0 if i % 2 == 0 else -s for i in range(count + 1)]
                if triple:
                    phase[-1] = -2*s
                else:
                    phase[-2:] = [-2*s, -s]
                changes = [b-a for a, b in zip(phase, phase[1:])]
                first = tuple(g + change for g, change in zip(gaps, changes))
                second = tuple(g - change for g, change in zip(gaps, changes))
                if triple:
                    word = first + second + (s, 2*s)
                else:
                    word = first + second[:-1] + (s, second[-1])
                assert len(set(word)) == len(word) and sum(word) == 2*modulus + s
                assert strong(word, modulus)
                tested += 1
                pos = word.index(s)
                for x in range(1, (s+1)//2):
                    assert any(strong(word[:pos] + pair + word[pos+1:], modulus)
                               for pair in ((x, s-x), (s-x, x)))
                    split += 1
    return tested, split


def boundary_checks():
    # Positive subset sums independently identify each named boundary case.
    rows = [
        ("two blocks", 12, (1, 2, 3, 4, 5, 6)),
        ("bridge", 12, (1, 2, 3, 4, 5, 8)),
        ("exchange to blocks", 12, (1, 2, 3, 4, 5, 7)),
        ("exchange to bridge", 11, (1, 2, 3, 4, 5, 6)),
        ("odd middle, another split", 27, (1, 5, 6, 7, 8, 9, 10)),
        ("odd middle, count", 39, (8, 9, 10, 11, 12, 13, 14)),
        ("odd upper, unique", 46, (10, 11, 12, 13, 14, 15, 16)),
        ("odd upper, empty", 53, (12, 13, 14, 15, 16, 17, 18)),
        ("even middle, with Y", 16, (1, 4, 5, 6, 7, 8)),
        ("even middle, without Y", 21, (1, 6, 7, 8, 9, 10)),
    ]
    for name, modulus, terms in rows:
        surplus = sum(terms) - modulus
        partials = list(accumulate(reversed(terms)))
        t = next(i + 1 for i, weight in enumerate(partials) if weight > surplus)
        largest = partials[t - 1]
        counts = Counter(len(part) for part in subsets(terms) if sum(part) == modulus)
        m = len(terms) // 2
        if name.startswith("exchange"):
            b, c = (5, 4) if name.endswith("blocks") else (6, 4)
            assert t < m and largest == modulus and b in terms[-t:] and c in terms[:-t]
            exchanged = modulus - b + c
            assert exchanged != surplus and (exchanged > surplus) == name.endswith("blocks")
        elif name.startswith("odd middle"):
            assert t == m and largest == modulus
            second = largest - terms[-m] + terms[-m - 1]
            assert (second > surplus) == name.endswith("split")
        elif name.startswith("odd upper"):
            assert t > m and counts == ({m + 1: 1} if name.endswith("unique") else {})
        elif name.startswith("even middle"):
            assert t >= m and counts[m] > 0
            assert counts[m + 1] == int(name.endswith("with Y"))
        else:
            assert t < len(terms) / 2 and (largest > modulus) == (name == "bridge")
        witness = next(word for word in permutations(terms) if strong(word, modulus))
        print(f"{name}: N={modulus}, t={t}, W-N={largest - modulus}, order={witness}")


if __name__ == "__main__":
    print(f"positive sets, 2 <= N <= 14: {positive_checks()}")
    signed, repeated = signed_checks()
    print(f"signed pairs, 2 <= N <= 11: {signed}, with repeated residues: {repeated}")
    boundary_checks()
    print("single target, small steps, single target beyond three turns:", *three_turn_checks())
    print("gap constructions and two-step expansions:", *gap_checks())
