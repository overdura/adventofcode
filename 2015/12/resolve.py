# Sum every number in a JSON document.
# The text is searched for whole numbers (optional minus sign + digits)
# instead of single digits, so "42" is 42 and "-1" is -1.
# Safe because the puzzle says no string contains a number.

import re

NUMBER = re.compile(r"-?\d+")


def part_one(document):
    return sum(int(n) for n in NUMBER.findall(document))


if __name__ == "__main__":
    with open("data.in") as f:
        document = f.read()
    print("Part one - sum of all numbers:", part_one(document))
