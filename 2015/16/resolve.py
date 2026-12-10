# Each line: "Sue N: thing: count, thing: count, thing: count".
# We only remember 3 things per Sue; anything not listed is UNKNOWN,
# so it never rules her out. A Sue matches if every thing we remember
# equals the reading from the machine (exact match, not "closest").
# Part two: cats and trees must be GREATER than the reading, pomeranians and
# goldfish FEWER than the reading (strictly); everything else still exact.
# The puzzle expects exactly one match; anything else is reported.

import re

READING = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}


def parse(data):
    aunts = {}
    for line in data.splitlines():
        match = re.match(r"Sue (\d+): (.*)", line.strip())
        if not match:
            continue
        number, things = match.groups()
        aunts[int(number)] = {
            thing: int(count) for thing, count in re.findall(r"(\w+): (\d+)", things)
        }
    return aunts


def matches(remembered, reading):
    return all(reading[thing] == count for thing, count in remembered.items())


GREATER = {"cats", "trees"}
FEWER = {"pomeranians", "goldfish"}


def matches_ranges(remembered, reading):
    for thing, count in remembered.items():
        if thing in GREATER:
            ok = count > reading[thing]
        elif thing in FEWER:
            ok = count < reading[thing]
        else:
            ok = count == reading[thing]
        if not ok:
            return False
    return True


def find_aunt(aunts, reading, rule=matches):
    found = [number for number, remembered in aunts.items() if rule(remembered, reading)]
    if len(found) != 1:
        raise ValueError(f"Expected exactly one matching Sue, found {found}")
    return found[0]


def part_one(aunts):
    return find_aunt(aunts, READING)


def part_two(aunts):
    return find_aunt(aunts, READING, rule=matches_ranges)


if __name__ == "__main__":
    with open("data.in") as f:
        aunts = parse(f.read())
    print("Part one - Sue number:", part_one(aunts))
    print("Part two - Sue number:", part_two(aunts))
