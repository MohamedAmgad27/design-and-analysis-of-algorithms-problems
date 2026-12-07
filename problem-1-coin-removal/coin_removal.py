def removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]:
    if coins.count('H') % 2 == 0:
        return False, []

    flips: list[int] = []
    last_removed = -1

    for i in range(n):
        current = coins[i]

        if last_removed != -1 and i == last_removed + 1:
            current = 'T' if current == 'H' else 'H'

        if current == 'H':
            for j in range(i, last_removed, -1):
                flips.append(j)
            last_removed = i

    return True, flips


