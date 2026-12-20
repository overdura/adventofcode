# Split all packages into groups of EQUAL weight (total / number of groups).
# The first group must have the FEWEST packages; among those, the smallest
# quantum entanglement (product of its weights). The other groups only need
# to be POSSIBLE with the packages that are left (checked, not built).
# Part two: the same with 4 groups instead of 3.
# Technique: combinations by increasing size (like day 17), stop at the
# first size that has any valid first group.
# data.in: 29 distinct packages (all prime except 1), total 1536.
# The "p not in group" filter relies on all weights being distinct (checked).

from itertools import combinations
from math import prod


def parse(data):
    return [int(x) for x in data.split()]


def can_split(packages, target, groups):
    """Can `packages` be split into `groups` groups weighing `target` each?"""
    if groups == 1:
        return sum(packages) == target
    for size in range(1, len(packages) + 1):
        for group in combinations(packages, size):
            if sum(group) == target:
                rest = list(packages)
                for p in group:
                    rest.remove(p)
                if can_split(rest, target, groups - 1):
                    return True
    return False


def best_entanglement(packages, groups=3):
    total = sum(packages)
    if total % groups:
        return None
    target = total // groups
    for size in range(1, len(packages) + 1):
        candidates = [g for g in combinations(packages, size) if sum(g) == target]
        for group in sorted(candidates, key=prod):
            rest = [p for p in packages if p not in group]
            if can_split(rest, target, groups - 1):
                return prod(group)
    return None


def part_one(packages):
    return best_entanglement(packages, groups=3)



def part_two(packages):
    return best_entanglement(packages, groups=4)


if __name__ == "__main__":
    with open("data.in") as f:
        packages = parse(f.read())
    print("Part one - quantum entanglement:", part_one(packages))
    print("Part two - quantum entanglement (4 groups):", part_two(packages))
