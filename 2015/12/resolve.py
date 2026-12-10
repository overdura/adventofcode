# Sum every number in a JSON document.
# The document is parsed into lists and dicts and walked recursively,
# so strings are never mistaken for numbers ("4" in quotes is not counted).
# Part two: ignore any object (dict) that has the VALUE "red" in any of its
# properties, together with everything inside it. Only values count, not
# keys, and "red" inside a list has no effect.

import json


def total(node, ignore_red=False):
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(total(item, ignore_red) for item in node)
    if isinstance(node, dict):
        if ignore_red and "red" in node.values():
            return 0
        return sum(total(value, ignore_red) for value in node.values())
    return 0  # strings and anything else add nothing


def part_one(document):
    return total(json.loads(document))


def part_two(document):
    return total(json.loads(document), ignore_red=True)


if __name__ == "__main__":
    with open("data.in") as f:
        document = f.read()
    print("Part one - sum of all numbers:", part_one(document))
    print("Part two - sum without red objects:", part_two(document))
