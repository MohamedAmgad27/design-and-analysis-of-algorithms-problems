from poisoned_wine import designWineTests, decodeResults


def simulate_test(testers, poisoned_barrel):

    possible, schedule, decoder = designWineTests(testers)

    if not possible:
        return False

    # Determine the selected encoding base
    base = 2 if 2 ** testers >= 1000 else 3

    # Simulate the testers' outcomes
    outcomes = []

    for t in range(testers):

        if base == 2:
            # One testing round
            if poisoned_barrel in schedule[t][1]:
                outcomes.append(1)
            else:
                outcomes.append(0)

        else:
            # Two testing rounds
            if poisoned_barrel in schedule[t][1]:
                outcomes.append(1)

            elif poisoned_barrel in schedule[t][2]:
                outcomes.append(2)

            else:
                outcomes.append(0)

    # Decode the results
    identified = decoder.get(tuple(outcomes))

    return identified == poisoned_barrel


def test_cases():

    # Test Case 1: 10 testers
    assert simulate_test(10, 527)
    print("Test 1 passed: 10 testers, barrel 527")

    # Test Case 2: 8 testers
    assert simulate_test(8, 999)
    print("Test 2 passed: 8 testers, barrel 999")

    # Test Case 3: 8 testers, another barrel
    assert simulate_test(8, 0)
    print("Test 3 passed: 8 testers, barrel 0")

    # Test Case 4: Insufficient testers
    possible, schedule, decoder = designWineTests(6)

    assert not possible
    print("Test 4 passed: 6 testers are insufficient")

    print("\nAll tests passed!")


if __name__ == "__main__":
    test_cases()