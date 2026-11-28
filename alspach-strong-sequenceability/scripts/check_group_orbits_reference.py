"""Check the small groups by definition, or a complete log for a range of orders by Burnside's lemma."""

import argparse
from collections import defaultdict
from itertools import accumulate, combinations, permutations, product
from math import prod
from pathlib import Path
import re
import subprocess

from brute_force_reference import abelian_groups, decode


def group_name(factors):
    return 'x'.join(f'C{factor}' for factor in factors)


def add(x, y, factors):
    return tuple((a + b) % d for a, b, d in zip(x, y, factors))


def automorphisms(elements, factors):
    choices = [[g for g in elements if all(d * x % m == 0 for x, m in zip(g, factors))]
               for d in factors]
    for generators in product(*choices):
        images = [tuple(sum(c * g[j] for c, g in zip(a, generators)) % d
                        for j, d in enumerate(factors)) for a in elements]
        if len(set(images)) == len(elements):
            yield dict(zip(elements, images))


def fixed_count(action, target, elements, factors):
    zero = elements[0]
    required = tuple(-x % d for x, d in zip(target, factors))
    remaining = set(elements[1:])
    counts = {x: int(x == required) for x in elements}
    if required != zero:
        # The action fixes the target, so it fixes the required element.
        remaining.remove(required)
    while remaining:
        start = remaining.pop()
        cycle_sum = start
        current = action[start]
        while current != start:
            remaining.remove(current)
            cycle_sum = add(cycle_sum, current, factors)
            current = action[current]
        next_counts = counts.copy()
        for x, count in counts.items():
            next_counts[add(x, cycle_sum, factors)] += count
        counts = next_counts
    return counts[target]


def expected_counts(factors):
    elements = [decode(i, factors) for i in range(prod(factors))]
    actions = list(automorphisms(elements, factors))
    seen = set()
    layers = {}
    for i, target in enumerate(elements):
        if target in seen:
            continue
        orbit = {action[target] for action in actions}
        seen.update(orbit)
        stabilizer = [action for action in actions if action[target] == target]
        fixed = sum(fixed_count(action, target, elements, factors) for action in stabilizer)
        reps, remainder = divmod(fixed, len(stabilizer))
        assert not remainder, (factors, target)
        covered = fixed_count(dict(zip(elements, elements)), target, elements, factors)
        layers[i] = (len(orbit), reps, covered)
    return layers


def verify_log(output, groups):
    rows = defaultdict(dict)
    row_pattern = r'^(\S+) sum=(\d+) sums_in_orbit=(\d+) representatives=(\d+) covered=(\d+)$'
    for group, target, orbit, reps, covered in re.findall(row_pattern, output, re.M):
        assert int(target) not in rows[group], (group, target)
        rows[group][int(target)] = tuple(map(int, (orbit, reps, covered)))
    ending = r'^PASS (\S+) subsets=(\d+) representatives=(\d+) direct=(\d+) reduced=(\d+) seconds=\d+\.\d+$'
    summaries = re.findall(ending, output, re.M)
    endings = {group: tuple(map(int, numbers)) for group, *numbers in summaries}
    assert len(summaries) == len(endings), 'duplicate summary line'
    assert set(rows) == set(endings) == {group_name(factors) for factors in groups}, 'group lists differ'

    for factors in groups:
        group = group_name(factors)
        expected = expected_counts(factors)
        assert rows[group] == expected, (group, 'Burnside counts differ')
        subsets = 2 ** (prod(factors) - 1)
        reps = sum(r for _, r, _ in expected.values())
        directly_covered = sum(o * c for o, _, c in expected.values())
        assert endings[group] == (subsets, reps, directly_covered, subsets - directly_covered), group
        print(f'PASS {group} subsets={subsets} Burnside representatives={reps}', flush=True)


def has_sequencing(subset, factors):
    zero = (0,) * len(factors)
    for order in permutations(subset):
        sums = list(accumulate(order, lambda x, y: add(x, y, factors)))
        if len(sums) == len(set(sums)) and zero not in sums[:-1]:
            return True
    return False


def verify_small_groups(binary):
    output = []
    groups = [g for n in range(2, 13) for g in abelian_groups(n)]
    for factors in groups:
        n = prod(factors)
        elements = [decode(i, factors) for i in range(1, n)]
        for k in range(n):
            for subset in combinations(elements, k):
                assert has_sequencing(subset, factors), (factors, subset)
        group_args = [str(n), str(n)] if len(factors) == 1 else ['--group', ','.join(map(str, factors))]
        output.append(subprocess.check_output([binary, *group_args, '2'], text=True))
    verify_log(''.join(output), groups)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--binary', type=Path, help='compare the compiled program with direct small-group checks')
    source.add_argument('--log', type=Path, help='check counts in the complete log for the selected orders')
    parser.add_argument('--min-order', type=int, default=33, help='first order in the log (default 33)')
    parser.add_argument('--max-order', type=int, default=39, help='last order in the log (default 39)')
    args = parser.parse_args()
    if args.binary:
        verify_small_groups(args.binary.resolve())
    else:
        if not 2 <= args.min_order <= args.max_order:
            parser.error('the log range must satisfy 2 <= min-order <= max-order')
        groups = [g for n in range(args.min_order, args.max_order + 1) for g in abelian_groups(n)]
        verify_log(args.log.read_text(encoding='utf-8-sig'), groups)


if __name__ == '__main__':
    main()
