"""Check Zhan and Bie's Conjecture 1 (INTEGERS 26, A15) on a CPU.

Run with Python 3.10 or newer. Each row is compared with both the
bivariate generating function and the usual large Schroeder recurrence.
For small n a third calculation uses the paper's literal push rule.
"""
import argparse
from functools import cache
from itertools import combinations, permutations


def first_stack_literal(permutation):
    stack, output = [], []
    for value in permutation:
        while any(value < a < b or a < b < value or b < value < a
                  for a, b in combinations(reversed(stack), 2)):
            output.append(stack.pop())
        stack.append(value)
    return output + stack[::-1]


def west_sort(permutation):
    stack, output = [], []
    for value in permutation:
        while stack and stack[-1] < value:
            output.append(stack.pop())
        stack.append(value)
    return output + stack[::-1]


def count_with_first(n, pivot):
    """Values are zero-based. The first input stays at the first stack's bottom."""
    pop_order = sorted((v for v in range(n) if v != pivot),
                       key=lambda v: (v - pivot) % n, reverse=True)
    above = {v: sum(1 << w for w in pop_order if (w-pivot) % n > (v-pivot) % n)
             for v in pop_order}

    def push_second(stack, emitted, value):
        # West pops the smallest pending values. They must be the next outputs.
        popped = stack & ((1 << value) - 1)
        size = popped.bit_count()
        if popped != ((1 << size) - 1) << emitted:
            return None
        return (stack ^ popped) | (1 << value), emitted + size

    def feed(popped, second, emitted):
        for value in pop_order:
            if popped & (1 << value):
                result = push_second(second, emitted, value)
                if result is None:
                    return None
                second, emitted = result
        return second, emitted

    @cache
    def visit(unused, first, second):
        emitted = n-1 - unused.bit_count() - first.bit_count() - second.bit_count()
        if not unused:
            result = feed(first, second, emitted)
            if result is None:
                return 0
            result = push_second(*result, pivot)
            if result is None:
                return 0
            pending, emitted = result
            return int(pending == (1 << n) - (1 << emitted))

        count, remaining = 0, unused
        while remaining:
            bit = remaining & -remaining
            value = bit.bit_length() - 1
            popped = first & above[value]
            result = feed(popped, second, emitted)
            if result is not None:
                count += visit(unused ^ bit, (first ^ popped) | bit, result[0])
            remaining ^= bit
        return count

    count = visit(((1 << n)-1) ^ (1 << pivot), 0, 0)
    visit.cache_clear()
    return count


def generating_function(max_degree):
    # G = 1 + (x+z-xz)G^2 - xz G^3.
    series, square, cube = {}, {}, {}
    for degree in range(max_degree + 1):
        for low in range(degree + 1):
            high = degree - low
            series[low, high] = (int(degree == 0) + square.get((low-1, high), 0)
                                 + square.get((low, high-1), 0)
                                 - square.get((low-1, high-1), 0) - cube.get((low-1, high-1), 0))
            for previous, current in ((series, square), (square, cube)):
                current[low, high] = sum(previous[i, j] * series[low-i, high-j]
                                         for i in range(low+1) for j in range(high+1))
    return series


def check(max_n, literal_through):
    assert first_stack_literal((3, 1, 2, 4)) == [2, 1, 4, 3]  # Figure 2.
    series = generating_function(max_n-1)
    schroeder = [1]
    for n in range(1, max_n+1):
        row = [count_with_first(n, a) for a in range(n)]
        assert row == [series[a, n-1-a] for a in range(n)], n
        assert sum(row) == schroeder[-1], n
        if n <= literal_through:
            literal = [0] * n
            for permutation in permutations(range(n)):
                if west_sort(first_stack_literal(permutation)) == list(range(n)):
                    literal[permutation[0]] += 1
            assert row == literal, n
        print(f"n={n:2d}  sortable={sum(row):8d}  by first element={row}", flush=True)
        schroeder.append(schroeder[-1] + sum(a*b for a,b in zip(schroeder, reversed(schroeder))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--literal-through", type=int, default=7)
    args = parser.parse_args()
    if args.max_n < 1 or args.literal_through < 0:
        parser.error("use max-n >= 1 and literal-through >= 0")
    check(args.max_n, args.literal_through)
