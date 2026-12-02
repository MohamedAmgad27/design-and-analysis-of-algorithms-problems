def breakAllSquares(n):
    # Grid of size (2n+1) x (2n+1); toothpicks sit where (row + col) is odd
    size = 2 * n + 1
    sticks = [(r, c) for r in range(size) for c in range(size) if (r + c) % 2 == 1]
    index = {s: i for i, s in enumerate(sticks)}
    total = len(sticks)

    # Bitmasks over squares, indexed by toothpick:
    # first = squares starting here, last = squares ending here, contains = squares using it
    first = [0] * total
    last = [0] * total
    contains = [0] * total

    # Register every square of every size with its perimeter toothpicks
    sid = 0
    for k in range(1, n + 1):
        for i in range(n - k + 1):
            for j in range(n - k + 1):
                ids = []
                for t in range(k):
                    ids.append(index[(2 * i, 2 * j + 2 * t + 1)])            # top
                    ids.append(index[(2 * (i + k), 2 * j + 2 * t + 1)])      # bottom
                    ids.append(index[(2 * i + 2 * t + 1, 2 * j)])            # left
                    ids.append(index[(2 * i + 2 * t + 1, 2 * (j + k))])      # right
                bit = 1 << sid
                first[min(ids)] |= bit
                last[max(ids)] |= bit
                for x in ids:
                    contains[x] |= bit
                sid += 1

    memo = {}

    # Min removals from toothpick p onward; alive = started squares still unbroken
    def solve(p, alive):
        if p == total:
            return 0
        key = (p, alive)
        if key in memo:
            return memo[key]

        # Remove toothpick p: breaks every square containing it
        best = 1 + solve(p + 1, alive & ~contains[p])
        # Keep toothpick p: only valid if no unbroken square ends here
        if not alive & last[p]:
            best = min(best, solve(p + 1, (alive | first[p]) & ~last[p]))

        memo[key] = best
        return best

    solve(0, 0)

    # Rebuild the removed set by following the optimal choices
    removed = []
    alive = 0
    for p in range(total):
        if not alive & last[p]:
            nxt = (alive | first[p]) & ~last[p]
            if solve(p + 1, nxt) == solve(p, alive):
                alive = nxt
                continue
        removed.append(sticks[p])
        alive &= ~contains[p]
    return removed


if __name__ == "__main__":
    n = int(input("Enter n: "))
    removed = breakAllSquares(n)
    print("Minimum toothpicks to remove:", len(removed))
    for r, c in removed:
        print((r, c))