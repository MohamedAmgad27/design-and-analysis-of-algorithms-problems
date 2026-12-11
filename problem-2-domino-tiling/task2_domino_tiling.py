"""
Task 2 - Domino Tiling  (Required technique: Brute Force)
EED461 - Design and Analysis of Algorithms - 2026/2027

Function:
    tileDominoes(n, missing1, missing2) -> (possible, dominoes)

Brute-force idea (exhaustive search with backtracking):
    1. Scan the board in row-major order and take the FIRST uncovered square.
    2. That square must be covered by exactly one domino, and every square
       before it is already covered, so only two choices exist:
           - horizontal : square + its RIGHT neighbour
           - vertical   : square + the neighbour BELOW it
    3. Try one choice, recurse. If the recursion fails, undo (backtrack)
       and try the other choice.
    4. If every square gets covered -> a tiling is found.
       If both choices fail at some square -> that branch is dead.
       If the very first branch is exhausted -> no tiling exists.
"""
import sys
import time
from builtins import ValueError, abs, divmod, enumerate, int, len, list, map, print, range

sys.setrecursionlimit(10000)


def _validate(n, m1, m2):
    if not (2 <= n <= 8):
        raise ValueError("n must satisfy 2 <= n <= 8")
    for (r, c) in (m1, m2):
        if not (0 <= r < n and 0 <= c < n):
            raise ValueError(f"square {(r, c)} is outside the board")
    if m1 == m2:
        raise ValueError("the two missing squares must be different")


def tileDominoes(n, missing1, missing2, quick_checks=True):
    """Return (possible, dominoes). dominoes = [((r1,c1),(r2,c2)), ...]."""
    _validate(n, missing1, missing2)

    # board[r][c] = True  -> square is already covered / missing
    board = [[False] * n for _ in range(n)]
    board[missing1[0]][missing1[1]] = True
    board[missing2[0]][missing2[1]] = True

    # Quick necessary check (O(1)): every domino covers one black + one white
    # square ((r+c) % 2 differs), so the colour counts left must be equal.
    colour = lambda cell: (cell[0] + cell[1]) % 2
    if quick_checks:
        if colour(missing1) == colour(missing2):
            return False, []
        if (n * n - 2) % 2 != 0:      # odd number of squares left (odd n)
            return False, []

    placed = []                        # current partial tiling (stack)

    def solve(pos):
        # move to the first uncovered square at or after pos (row-major)
        while pos < n * n and board[pos // n][pos % n]:
            pos += 1
        if pos == n * n:               # everything covered -> success
            return True
        r, c = divmod(pos, n)

        # choice 1: horizontal domino  (r,c)-(r,c+1)
        if c + 1 < n and not board[r][c + 1]:
            board[r][c] = board[r][c + 1] = True
            placed.append(((r, c), (r, c + 1)))
            if solve(pos + 1):
                return True
            placed.pop()               # backtrack
            board[r][c] = board[r][c + 1] = False

        # choice 2: vertical domino  (r,c)-(r+1,c)
        if r + 1 < n and not board[r + 1][c]:
            board[r][c] = board[r + 1][c] = True
            placed.append(((r, c), (r + 1, c)))
            if solve(pos + 1):
                return True
            placed.pop()               # backtrack
            board[r][c] = board[r + 1][c] = False

        return False                   # both choices failed -> dead branch

    if solve(0):
        return True, list(placed)
    return False, []


# ----------------------------------------------------------------------------
# Helpers: independent verifier + pretty printer + demo
# ----------------------------------------------------------------------------
def verify(n, m1, m2, dominoes):
    """Independently check that a tiling is valid."""
    seen = {m1, m2}
    for (a, b) in dominoes:
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            return False
        for cell in (a, b):
            if not (0 <= cell[0] < n and 0 <= cell[1] < n) or cell in seen:
                return False
            seen.add(cell)
    return len(seen) == n * n


def draw(n, m1, m2, dominoes):
    """ASCII picture: X = missing, same letter = same domino."""
    grid = [["." for _ in range(n)] for _ in range(n)]
    grid[m1[0]][m1[1]] = "X"
    grid[m2[0]][m2[1]] = "X"
    letters = "ABCDEFGHIJKLMNOPQRSTUVWYZabcdefghijklmnopqrstuvwxyz0123456789"
    for i, (a, b) in enumerate(dominoes):
        ch = letters[i % len(letters)]
        grid[a[0]][a[1]] = ch
        grid[b[0]][b[1]] = ch
    return "\n".join(" ".join(row) for row in grid)


def run_case(title, n, m1, m2):
    t0 = time.perf_counter()
    possible, dominoes = tileDominoes(n, m1, m2)
    ms = (time.perf_counter() - t0) * 1000
    print("=" * 60)
    print(title)
    print(f"Input : n = {n}, missing1 = {m1}, missing2 = {m2}")
    print(f"Output: possible = {possible}")
    if possible:
        print(f"        dominoes placed = {len(dominoes)}  "
              f"(valid = {verify(n, m1, m2, dominoes)})")
        print(f"        dominoes = {dominoes}")
        print(draw(n, m1, m2, dominoes))
    else:
        print("        dominoes = []   (no valid tiling exists)")
    print(f"Time  : {ms:.3f} ms")


if __name__ == "__main__":
    if len(sys.argv) == 6:
        # Demo mode:  python task2_domino_tiling.py n r1 c1 r2 c2
        n, r1, c1, r2, c2 = map(int, sys.argv[1:])
        run_case("Demo run", n, (r1, c1), (r2, c2))
    else:
        # Default: run the built-in test cases
        run_case("Test 1 - 4x4, opposite-colour corners removed", 4, (0, 0), (3, 0))
        run_case("Test 2 - 8x8, opposite-colour corners removed", 8, (0, 0), (7, 0))
        run_case("Test 3 - 8x8, two squares in the middle", 8, (3, 3), (4, 3))
        run_case("Test 4 - 5x5 (odd board) -> impossible", 5, (0, 0), (0, 1))
        run_case("Test 5 - 2x2, adjacent squares removed", 2, (0, 0), (0, 1))
        run_case("Test 6 - 6x6, same-colour squares (invalid input) -> impossible",
                 6, (0, 0), (1, 1))
