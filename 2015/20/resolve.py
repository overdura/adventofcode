# Elf n visits houses n, 2n, 3n... and leaves `per_elf * n` presents in each.
# Find the LOWEST house number that gets AT LEAST the input presents.
# Part one: 10 presents per elf number, elves never stop.
# Part two: 11 presents per elf number, each elf stops after 50 houses.
# Upper bound: house n always gets presents from elf n (it is elf n's first
# house), so house target // per_elf is surely enough.
# Sieve: for each elf, add its presents to every house it visits (~9 s).


def presents_per_house(limit, per_elf=10, max_visits=None):
    presents = [0] * (limit + 1)
    for elf in range(1, limit + 1):
        last = limit if max_visits is None else min(limit, elf * max_visits)
        for house in range(elf, last + 1, elf):
            presents[house] += per_elf * elf
    return presents


def first_house(target, per_elf=10, max_visits=None):
    limit = target // per_elf
    presents = presents_per_house(limit, per_elf, max_visits)
    for house in range(1, limit + 1):
        if presents[house] >= target:
            return house
    return None


def part_one(target):
    return first_house(target)


def part_two(target):
    return first_house(target, per_elf=11, max_visits=50)


if __name__ == "__main__":
    with open("data.in") as f:
        target = int(f.read())
    print("Part one - lowest house number:", part_one(target))
    print("Part two - lowest house number:", part_two(target))
