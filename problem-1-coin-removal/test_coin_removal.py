from coin_removal import removeCoins


def verify_clear(n: int, coins: list[str], possible: bool, flips: list[int]) -> bool:
    expected_possible = (coins.count('H') % 2 == 1)
    if possible != expected_possible:
        return False
    if not possible:
        return flips == []
    if len(flips) != n or set(flips) != set(range(n)):
        return False

    board: list[str | None] = list(coins)
    for idx in flips:
        if board[idx] != 'H':
            return False
        board[idx] = None
        if idx - 1 >= 0 and board[idx - 1] is not None:
            board[idx - 1] = 'T' if board[idx - 1] == 'H' else 'H'
        if idx + 1 < n and board[idx + 1] is not None:
            board[idx + 1] = 'T' if board[idx + 1] == 'H' else 'H'

    return all(c is None for c in board)


test_cases = [
    ("Test Case 1: n = 5 (Standard Solvable Row)", ['T', 'H', 'H', 'T', 'H']),
    ("Test Case 2: n = 7 (Tricky Stranded T's & Flipped H)", ['T', 'T', 'H', 'H', 'T', 'T', 'H']),
    ("Test Case 3: n = 6 (Impossible Row - Prompt Diagram, 4 H's)", ['T', 'H', 'H', 'T', 'H', 'H']),
    ("Test Case 4: n = 1 (Boundary Case - Single H)", ['H']),
    ("Test Case 5: n = 4 (Boundary Case - All T's, 0 H's)", ['T', 'T', 'T', 'T']),
]

for title, coins in test_cases:
    n = len(coins)
    possible, flips = removeCoins(n, coins)
    is_valid = verify_clear(n, coins, possible, flips)

    print("=" * 62)
    print(title)
    print(f"Input n       : {n}")
    print(f"Input coins   : {coins}")
    print(f"Output        : possible = {possible}, flips = {flips}")
    print(f"Valid Result? : {is_valid}")
    assert is_valid
    print("PASSED")
print("=" * 62)