# Input: replacement rules "A => B", a blank line, then the molecule.
# Part one: apply exactly ONE replacement, at every position where each rule
# fits, always starting from the original molecule (not chaining changes).
# Count the DISTINCT molecules that come out (a set removes repeats).
# Assumption (checked in data.in): no single-letter rule (like "C") could
# match the first letter of a two-letter element (like "Ca") in the molecule,
# so a plain text search finds the right positions.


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


if __name__ == "__main__":
    with open("data.in") as f:
        rules, molecule = parse(f.read())
    print("Part one - distinct molecules:", part_one(rules, molecule))
