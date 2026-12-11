# Elf n visits houses n, 2n, 3n... and leaves 10 * n presents in each one.
# Find the LOWEST house number that gets AT LEAST the input presents.
# Upper bound: house n always gets at least 10 * n presents (from elf n),
# so house target // 10 is surely enough and no later house can be first.
# Sieve: for each elf, add its presents to every house it visits (~9 s).


def presents_per_house(limit):
    presents = [0] * (limit + 1)
    for elf in range(1, limit + 1):
        for house in range(elf, limit + 1, elf):
            presents[house] += 10 * elf
    return presents


def first_house(target, limit=None):
    if limit is None:
        limit = target // 10
    presents = presents_per_house(limit)
    for house in range(1, limit + 1):
        if presents[house] >= target:
            return house
    return None


def part_one(target):
    return first_house(target)


if __name__ == "__main__":
    with open("data.in") as f:
        target = int(f.read())
    print("Part one - lowest house number:", part_one(target))
