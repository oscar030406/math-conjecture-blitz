"""Replay every branch against the definition, checking signed integer certificates."""

import json
import sys
from pathlib import Path


def check(data):
    n, proof = data["n"], data["nodes"]
    if type(n) is not int or n < 1:
        raise ValueError("Expected a positive size")
    seen = set()
    counts = {"zero": 0, "equal": 0, "linear": 0}

    def visit(rows):
        key = format(sum(1 << mask for mask in rows), "x")
        if key in seen:
            return
        seen.add(key)
        entry = proof[key]
        if "sum" in entry:
            result = [0] * n
            for mask, coeff in entry["sum"]:
                if mask not in rows or type(coeff) is not int:
                    raise ValueError(f"Invalid integer relation at {key}")
                for i in range(n):
                    result[i] += coeff * ((mask >> i) & 1)
            if sorted(x for x in result if x) not in ([-1], [1], [-1, 1]):
                raise ValueError(f"Invalid contradiction at {key}")
            counts["linear"] += 1
            return
        order = entry["order"]
        if sorted(order) != list(range(n)):
            raise ValueError(f"Invalid permutation at {key}")
        used = set()
        for length in range(1, n):
            for start in range(n - length + 1):
                block = set(order[start:start + length])
                row = sum(2 ** i for i in block)
                if row in rows:
                    raise ValueError(f"The certificate repeats a row at {key}")
                for old in sorted(rows):
                    difference = [int(i in block) - ((old >> i) & 1) for i in range(n)]
                    terms = sorted(value for value in difference if value)
                    if terms in ([-1], [1]):
                        counts["zero"] += 1
                        break
                    if terms == [-1, 1]:
                        counts["equal"] += 1
                        break
                else:
                    image = entry["rename"][str(row)]
                    if sorted(image) != list(range(n)):
                        raise ValueError(f"Nonbijective relabeling at {key}")
                    used.add(str(row))
                    translated = {sum(2 ** image[i] for i in range(n) if mask & (1 << i))
                                  for mask in rows | {row}}
                    visit(translated)
        if used != set(entry["rename"]):
            raise ValueError(f"Unexpected branch at {key}")

    visit({0})
    if seen != set(proof):
        raise ValueError("The certificate contains unreachable states")
    return len(seen), counts


if __name__ == "__main__":
    for filename in sys.argv[1:]:
        data = json.loads(Path(filename).read_text(encoding="utf-8"))
        states, counts = check(data)
        print(f"k={data['n']} states={states} zero={counts['zero']} "
              f"equal={counts['equal']} linear={counts['linear']}")
