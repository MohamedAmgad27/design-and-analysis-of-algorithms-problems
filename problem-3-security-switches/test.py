from task3_switches import turnOffSwitches

def run_test_case(n: int):
    """Simulate every move, check it is legal, and confirm all switches end OFF."""
    min_moves, toggles = turnOffSwitches(n)
    state = [1] * n  # initially all switches are ON

    print(f"=== Test Case: n = {n} ===")
    print(f"Minimum Moves : {min_moves}")
    print(f"Toggles Order : {toggles}")
    print(f"Initial State : {' '.join(map(str, state))}")
    print("-" * 35)

    for step, sw in enumerate(toggles, start=1):
        idx = sw - 1  # convert from 1-based to 0-based

        # Check the move is legal
        if idx < n - 1:
            assert state[idx + 1] == 1, f"Illegal move on switch {sw}: right neighbor is OFF!"
            assert all(x == 0 for x in state[idx + 2:]), f"Illegal move on switch {sw}: switches further right are ON!"

        state[idx] ^= 1  # toggle
        print(f"Step {step:2d} | Toggle Switch {sw} -> {' '.join(map(str, state))}")

    assert all(x == 0 for x in state), "Error: Not all switches are OFF!"
    print("Status: PASSED (All switches are OFF)")
    print("=" * 35 + "\n")


if __name__ == "__main__":
    # 3+ test cases as required by the report guidelines
    for n_val in [1, 2, 3, 4]:
        run_test_case(n_val)