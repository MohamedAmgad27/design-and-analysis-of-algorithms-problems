from itertools import combinations

import pytest

from task6 import breakAllSquares


def all_toothpicks(n):
    size = 2 * n + 1
    return [(r, c) for r in range(size) for c in range(size) if (r + c) % 2 == 1]


def all_squares(n):
    squares = []
    for k in range(1, n + 1):
        for i in range(n - k + 1):
            for j in range(n - k + 1):
                perimeter = set()
                for t in range(k):
                    perimeter.add((2 * i, 2 * j + 2 * t + 1))
                    perimeter.add((2 * (i + k), 2 * j + 2 * t + 1))
                    perimeter.add((2 * i + 2 * t + 1, 2 * j))
                    perimeter.add((2 * i + 2 * t + 1, 2 * (j + k)))
                squares.append(perimeter)
    return squares


def breaks_all(n, removed):
    removed = set(removed)
    return all(sq & removed for sq in all_squares(n))


def brute_force_min(n):
    sticks = all_toothpicks(n)
    for k in range(len(sticks) + 1):
        for combo in combinations(sticks, k):
            if breaks_all(n, combo):
                return k


def show(test, n, removed, extra=""):
    print(f"\n[{test}]")
    print(f"  Input : n = {n}")
    print(f"  Output: {len(removed)} toothpicks removed")
    print(f"          {removed}")
    if extra:
        print(f"  {extra}")


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_result_breaks_every_square(n):
    removed = breakAllSquares(n)
    ok = breaks_all(n, removed)
    show("breaks every square", n, removed, f"Every square broken: {ok}")
    assert ok


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_removed_are_valid_distinct_toothpicks(n):
    removed = breakAllSquares(n)
    distinct = len(removed) == len(set(removed))
    valid = set(removed) <= set(all_toothpicks(n))
    show("valid distinct toothpicks", n, removed, f"Distinct: {distinct}, valid positions: {valid}")
    assert distinct and valid


@pytest.mark.parametrize("n, expected", [(1, 1), (2, 3)])
def test_known_minimum(n, expected):
    removed = breakAllSquares(n)
    show("known minimum", n, removed, f"Expected count: {expected}")
    assert len(removed) == expected


@pytest.mark.parametrize("n", [1, 2, 3])
def test_minimality_against_brute_force(n):
    removed = breakAllSquares(n)
    expected = brute_force_min(n)
    show("minimality vs brute force", n, removed, f"Brute-force minimum: {expected}")
    assert len(removed) == expected


def test_minimum_never_decreases_with_n():
    sizes = [len(breakAllSquares(n)) for n in range(1, 5)]
    print("\n[monotonicity]")
    print("  Input : n = 1..4")
    print(f"  Output: minimum counts = {sizes}")
    assert sizes == sorted(sizes)