""" Task 4: balance black and white points on every row and column."""

import argparse
from collections import defaultdict


CASES = (
    ("Case 1 | Odd row", [(0, 0), (1, 0), (2, 0)]),
    ("Case 2 | Even cycle", [(0, 0), (1, 0), (0, 1), (1, 1)]),
    ("Case 3 | Mixed rows and columns", [
        (0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)
    ]),
)


def colorPoints(n, points):
    """Return 'B'/'W' in input order for n distinct coordinate pairs."""
    if n != len(points):
        raise ValueError("n must match the number of points")

    rows, columns = defaultdict(list), defaultdict(list)
    seen = set()
    for index, (x, y) in enumerate(points):
        if (x, y) in seen:
            raise ValueError(f"duplicate point: {(x, y)}")
        seen.add((x, y))
        rows[y].append(index)
        columns[x].append(index)

    # Each point has at most one partner per direction.
    partners = [[] for _ in range(n)]
    for groups in (rows, columns):
        for line in groups.values():
            for position in range(0, len(line) - 1, 2):
                a, b = line[position], line[position + 1]
                partners[a].append(b)
                partners[b].append(a)

    colors = ["B"] * n
    visited = [False] * n
    for root in range(n):
        if visited[root]:
            continue
        visited[root] = True
        stack = [root]
        while stack:
            point = stack.pop()
            for partner in partners[point]:
                if visited[partner]:
                    continue
                visited[partner] = True
                # This flip fixes every pair incident to this white point.
                if colors[point] == "B":
                    colors[partner] = "W"
                stack.append(partner)
    return colors


def show_case(name, points):
    """Print the input, output, and an independent count on each line."""
    n = len(points)
    colors = colorPoints(n, points)
    print(name)
    print(f"n = {n}")
    print("Points:", points)
    print("Colors:", " ".join(colors))

    counts = defaultdict(lambda: {"B": 0, "W": 0})
    for (x, y), color in zip(points, colors):
        counts["y", y][color] += 1
        counts["x", x][color] += 1

    valid = True
    for axis, heading in (("y", "Rows"), ("x", "Columns")):
        summary = []
        for (direction, coordinate), count in counts.items():
            if direction == axis:
                black, white = count["B"], count["W"]
                valid = valid and abs(black - white) <= 1
                summary.append(f"{axis}={coordinate}: {black}B/{white}W")
        print(f"{heading}: {', '.join(summary)}")
    print("PASS: every line has a difference of at most 1" if valid else "FAIL")
    return valid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="run only the six-point example")
    args = parser.parse_args()
    cases = CASES[-1:] if args.demo else CASES
    results = []
    for number, (name, points) in enumerate(cases):
        if number:
            print()
        results.append(show_case(name, points))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
