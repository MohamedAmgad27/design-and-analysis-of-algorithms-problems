def seatKnights(n: int, friends: list[list[bool]]) -> list[int]:
    memo = {}  #stores all the states with valid or none

    def dp(curr: int, remaining: tuple[int, ...]) -> list[int] | None:
        state = (curr, remaining)
        if state in memo:
            return memo[state]

        # Base case: no unseated knights left .check if last knight is friends with Knight 0 as it is circular table
        if not remaining:
            return [curr] if friends[curr][0] else None

        # try seating each unseated knight next and check whether the last seated one friend with the chosen one
        for i, nxt in enumerate(remaining):
            if friends[curr][nxt]:
                next_remaining = remaining[:i] + remaining[i + 1:] #if yes remove the chosen one from the unseated knights list
                sub_path = dp(nxt, next_remaining)
                if sub_path is not None:
                    memo[state] = [curr] + sub_path #add curr to the valid path and return it
                    return memo[state]

        memo[state] = None # Dead end: no remaining friend leads to a valid circular seating from this state
        return None

    # Fix Knight 0 at seat 0
    result = dp(0, tuple(range(1, n)))
    return result if result is not None else []






## Helper function for testing 
def verify_seating(n: int, friends: list[list[bool]], seating: list[int]) -> bool:
    """Helper to verify that all n knights are seated once and every adjacent circular pair are friends."""
    if len(seating) != n or set(seating) != set(range(n)):
        return False
    for i in range(n):
        u = seating[i]
        v = seating[(i + 1) % n]  # Wraps around to index 0 for the last seat
        if not friends[u][v]:
            return False
    return True



## Main for testing
def main() -> None:
    test_cases = [
       {
            "name": "Test Case 4: n = 8 (Hard Non-Sequential Graph with Dead Ends & Memo Hits)",
            "n": 8,
            "friends": [
                # 0      1      2      3      4      5      6      7
                [False, False, True,  False, True,  True,  False, True],   # 0 friends with: 2, 4, 5, 7 (4 friends)
                [False, False, False, True,  False, True,  True,  True],   # 1 friends with: 3, 5, 6, 7 (4 friends)
                [True,  False, False, False, True,  False, True,  True],   # 2 friends with: 0, 4, 6, 7 (4 friends)
                [False, True,  False, False, False, True,  True,  True],   # 3 friends with: 1, 5, 6, 7 (4 friends)
                [True,  False, True,  False, False, False, True,  True],   # 4 friends with: 0, 2, 6, 7 (4 friends)
                [True,  True,  False, True,  False, False, False, True],   # 5 friends with: 0, 1, 3, 7 (4 friends)
                [False, True,  True,  True,  True,  False, False, False],  # 6 friends with: 1, 2, 3, 4 (4 friends)
                [True,  True,  True,  True,  True,  True,  False, False],  # 7 friends with: 0, 1, 2, 3, 4, 5 (6 friends)
            ],
        },
      {
    "name": "Test Case 2: n = 4 (More Than Half Friends)",
    "n": 4,
    "friends": [
        [False, True,  True,  True],
        [True,  False, True,  True],
        [True,  True,  False, True],
        [True,  True,  True,  False],
    ],
},
      {
    "name": "Test Case 3: n = 5 (Non-Sequential Seating)",
    "n": 5,
    "friends": [
        #  0      1      2      3      4
        [False, False, True,  True,  True],   # 0: 2, 3, 4
        [False, False, True,  True,  True],   # 1: 2, 3, 4
        [True,  True,  False, False, True],   # 2: 0, 1, 4
        [True,  True,  False, False, True],   # 3: 0, 1, 4
        [True,  True,  True,  True,  False],  # 4: 0, 1, 2, 3
    ],
},
    
                {
    "name": "Test Case 6: n = 4 (No Valid Circular Seating)",
    "n": 4,
    "friends": [
        [False, True,  True,  False],
        [True,  False, False, False],
        [True,  False, False, False],
        [False, False, False, False],
    ],
},
      
    ]

    for tc in test_cases:
        n = tc["n"]
        friends = tc["friends"]
        seating = seatKnights(n, friends)
        is_valid = verify_seating(n, friends, seating)

        print("=" * 60)
        print(tc["name"])
        print(f"Input n       : {n}")
        print(f"Output Seating: {seating}")
        if seating:
            pairs = [f"{seating[i]}-{seating[(i + 1) % n]}" for i in range(n)]
            print(f"Circular Pairs: {' | '.join(pairs)}")
        print(f"Valid Circle? : {is_valid}")
    print("=" * 60)


if __name__ == "__main__":
    main()