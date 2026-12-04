BARRELS = 1000


def to_base(number, base, digits):
    """Convert a number to a fixed-length base representation."""
    result = []

    for _ in range(digits):
        result.append(number % base)
        number //= base

    return result


def from_base(digits, base):
    """Convert a base representation back to decimal."""
    number = 0

    for i, digit in enumerate(digits):
        number += digit * (base ** i)

    return number


def designWineTests(testers: int):
    """
    Design a testing strategy for 1000 wine barrels.

    Uses:
        Binary encoding (1 round) when possible.
        Ternary encoding (2 rounds) otherwise.

    Returns:
        possible, schedule, decoder
    """

    # Strategy 1: Binary encoding
    if 2 ** testers >= BARRELS:
        base = 2
        rounds = 1

    # Strategy 2: Ternary encoding
    elif 3 ** testers >= BARRELS:
        base = 3
        rounds = 2

    else:
        return False, {}, {}

    # Generate testing schedule
    schedule = {}

    for t in range(testers):
        schedule[t] = {
            1: [],
            2: []
        }

    # Generate decoder
    decoder = {}

    for barrel in range(BARRELS):

        code = to_base(barrel, base, testers)

        decoder[tuple(code)] = barrel

        for tester, digit in enumerate(code):

            if digit == 1:
                schedule[tester][1].append(barrel)

            elif digit == 2:
                schedule[tester][2].append(barrel)

    return True, schedule, decoder


def decodeResults(outcomes, base):
    """
    Identify the poisoned barrel from tester outcomes.

    Binary:
        0 = Alive
        1 = Dead

    Ternary:
        0 = Alive
        1 = Died after round 1
        2 = Died after round 2
    """

    return from_base(outcomes, base)


if __name__ == "__main__":

    for testers in [10, 8, 6]:

        possible, schedule, decoder = designWineTests(testers)

        print(f"\nTesters: {testers}")
        print("Possible:", possible)

        if possible:
            print("Number of rounds:",
                  1 if 2 ** testers >= BARRELS else 2)

            print("Testing schedule generated successfully.")