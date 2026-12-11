# Input: replacement rules "A => B", a blank line, then the molecule.
# Part one: apply exactly ONE replacement, at every position where each rule
# fits, always starting from the original molecule (not chaining changes).
# Count the DISTINCT molecules that come out (a set removes repeats).
# Part two: fewest steps to build the molecule starting from "e".
# Going forward explodes, so we go BACKWARDS: start from the molecule and
# apply rules in reverse (right side -> left side) until only "e" is left.
# Rules "e => X" are only used at the very end (the whole molecule is X).
# If we get stuck (no rule fits and it is not "e"), we start again from the
# molecule with the rules in another random order. A fixed seed keeps runs
# repeatable. For this puzzle every successful path has the same length.
# Assumption (checked in data.in): no single-letter rule (like "C") could
# match the first letter of a two-letter element (like "Ca") in the molecule,
# so a plain text search finds the right positions.

import random


def parse(data):
    rules = []
    molecule = ""
    for line in data.splitlines():
        line = line.strip()
        if "=>" in line:
            left, right = line.split(" => ")
            rules.append((left, right))
        elif line:
            molecule = line
    return rules, molecule


def positions(text, part):
    start = text.find(part)
    while start != -1:
        yield start
        start = text.find(part, start + 1)


def one_replacement(rules, molecule):
    results = set()
    for left, right in rules:
        for i in positions(molecule, left):
            results.add(molecule[:i] + right + molecule[i + len(left):])
    return results


def part_one(rules, molecule):
    return len(one_replacement(rules, molecule))



def steps_from_e(rules, molecule, max_attempts=1000, seed=0):
    rng = random.Random(seed)
    from_e = {right for left, right in rules if left == "e"}
    reverse = [(right, left) for left, right in rules if left != "e"]
    for _ in range(max_attempts):
        current, steps = molecule, 0
        rng.shuffle(reverse)
        while current not in from_e:
            for right, left in reverse:
                if right in current:
                    current = current.replace(right, left, 1)
                    steps += 1
                    break
            else:
                break  # stuck: no rule fits
        if current in from_e:
            return steps + 1  # the final "e => current" step
    return None


def part_two(rules, molecule):
    return steps_from_e(rules, molecule)


if __name__ == "__main__":
    with open("data.in") as f:
        rules, molecule = parse(f.read())
    print("Part one - distinct molecules:", part_one(rules, molecule))
    steps = part_two(rules, molecule)
    if steps is None:
        print("Part two - no path found, try more attempts")
    else:
        print("Part two - fewest steps from e:", steps)
