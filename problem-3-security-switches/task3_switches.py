def turnOffSwitches(n: int) -> tuple[int, list[int]]:
    if n <= 0:
        raise ValueError("n must be a positive integer")

    def solve(k: int) -> list[int]:
        # Base case: a single switch needs one toggle
        if k == 1:
            return [1]

        # Decrease: solve the problem with k-1 switches
        smaller = solve(k - 1)

        result = []

        # For odd k, switch k must be toggled once first
        if k % 2 == 1:
            result.append(k)

        # Extend: place switch k after every move of the smaller solution
        for switch in smaller:
            result.append(switch)
            result.append(k)

        return result

    toggles = solve(n)
    return len(toggles), toggles