"""Generate the F_2^5 certificate from scratch with only the Python standard library."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
from random import Random


POINTS = tuple(range(1, 32))
IDENTITY = (1, 2, 4, 8, 16)
BITS = tuple(1 << point for point in range(32))
HYPERPLANE_COMPLEMENTS = tuple(
    sum(BITS[v] for v in POINTS if (normal & v).bit_count() % 2)
    for normal in POINTS
)


def signature(mask):
    # Invertible linear maps permute the hyperplane complements.
    return tuple(sorted((mask & h).bit_count() for h in HYPERPLANE_COMPLEMENTS))


def points_in(mask):
    return [point for point in POINTS if mask & BITS[point]]


def basis_span(points):
    """List all 32 vectors in the coordinates of a basis containing a basis of points."""
    span = [0]
    for vector in (*points, *IDENTITY):
        if vector not in span:
            span += [value ^ vector for value in span]
    return span


def find_map(source_span, source, target):
    """Find a linear bijection by choosing images of basis vectors one at a time."""
    pattern = [bool(source & BITS[vector]) for vector in source_span]

    def extend(target_span, occupied):
        width = len(target_span)
        if width == 32:
            return target_span
        for vector in POINTS:
            if occupied & BITS[vector]:
                continue
            new_vectors = [value ^ vector for value in target_span]
            if any(bool(target & BITS[value]) != pattern[index]
                   for index, value in enumerate(new_vectors, width)):
                continue
            new_occupied = occupied | sum(BITS[value] for value in new_vectors)
            image = extend(target_span + new_vectors, new_occupied)
            if image is not None:
                return image
        return None

    target_span = extend([0], 1)
    if target_span is None:
        return None
    return [target_span[source_span.index(vector)] for vector in IDENTITY]


def representative_layers():
    previous = [0]
    yield previous, []
    for _ in range(1, 16):
        representatives = []
        extensions = []
        classes = defaultdict(list)
        known_maps = {}
        for parent, mask in enumerate(previous):
            for point in POINTS:
                if mask & BITS[point]:
                    continue
                source = mask | BITS[point]
                if source not in known_maps:
                    span = basis_span(points_in(source))
                    bucket = classes[signature(source)]
                    for index, target in bucket:
                        columns = find_map(span, source, target)
                        if columns is not None:
                            break
                    else:
                        index, columns = len(representatives), IDENTITY
                        representatives.append(source)
                        bucket.append((index, source))
                    known_maps[source] = index, columns
                target, columns = known_maps[source]
                extensions.append([parent, point, target, columns])
        yield representatives, extensions
        previous = representatives


def find_order(points, random):
    """Grow a rainbow path from its two prescribed endpoints."""
    if not points:
        return []
    endpoint = 0
    for point in points:
        endpoint ^= point

    def extend(left, right, visited):
        nonlocal budget
        budget -= 1
        if budget < 0:
            return False
        if len(remaining) == 1:
            color = remaining[0]
            if left ^ right == color:
                left_colors.append(color)
                return True
            return False

        left_count = sum(not visited & BITS[left ^ color] for color in remaining)
        right_count = sum(not visited & BITS[right ^ color] for color in remaining)
        from_left = left_count <= right_count
        start = left if from_left else right
        path = left_colors if from_left else right_colors
        for index, color in enumerate(remaining):
            next_vertex = start ^ color
            if visited & BITS[next_vertex]:
                continue
            path.append(color)
            remaining.pop(index)
            next_left = next_vertex if from_left else left
            next_right = right if from_left else next_vertex
            if extend(next_left, next_right, visited | BITS[next_vertex]):
                return True
            remaining.insert(index, color)
            path.pop()
            if budget < 0:
                return False
        return False

    for _ in range(64):
        budget = 20_000
        remaining = points.copy()
        random.shuffle(remaining)
        left_colors, right_colors = [], []
        if extend(0, endpoint, 1 | BITS[endpoint]):
            return left_colors + right_colors[::-1]
    raise RuntimeError(f"ordering search exhausted its budget for {points}")


def generate():
    random = Random(0)
    universe = sum(BITS[v] for v in POINTS)
    layers = []
    for size, (representatives, extensions) in enumerate(representative_layers()):
        rows = []
        for mask in representatives:
            points = points_in(mask)
            complement = points_in(universe ^ mask)
            rows.append([points, find_order(points, random), find_order(complement, random)])
        layers.append([rows, extensions])
        print(f"sizes {size:2} and {31-size:2}: {len(rows):3} representatives each, "
              f"{len(extensions):4} extensions generated", flush=True)
    return layers


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[1] / "certificates" / "binary_five.json"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?", default=default)
    args = parser.parse_args()
    layers = generate()
    args.certificate.parent.mkdir(parents=True, exist_ok=True)
    # One line per row keeps individual witnesses readable and diffs local.
    with args.certificate.open("w", encoding="ascii", newline="\n") as output:
        output.write("[\n")
        for index, (rows, extensions) in enumerate(layers):
            if index:
                output.write(",\n")
            output.write("[[\n")
            output.write(",\n".join(json.dumps(row, separators=(",", ":")) for row in rows))
            output.write("\n],[\n")
            output.write(",\n".join(json.dumps(row, separators=(",", ":")) for row in extensions))
            output.write("\n]]")
        output.write("\n]\n")
