# One container size per line. Store exactly 150 liters.
# Each container is used completely full or not used at all (no partial fill),
# and the order does not matter -> combinations, not permutations.
# Containers of the same size are different containers (two 5s = two choices).
# Part two: count only the combinations that use the minimum number of containers.
# data.in has 20 containers -> 2**20 (about 1 million) groups to check.

from itertools import combinations

LITERS = 150


def parse(data):
    return [int(line) for line in data.split()]


def fitting_groups(containers, liters):
    for size in range(1, len(containers) + 1):
        for group in combinations(containers, size):
            if sum(group) == liters:
                yield group


def part_one(containers, liters=LITERS):
    return sum(1 for _ in fitting_groups(containers, liters))



def part_two(containers, liters=LITERS):
    sizes = [len(group) for group in fitting_groups(containers, liters)]
    fewest = min(sizes)
    return sizes.count(fewest)


if __name__ == "__main__":
    with open("data.in") as f:
        containers = parse(f.read())
    print("Part one - combinations:", part_one(containers))
    print("Part two - combinations with fewest containers:", part_two(containers))
