# Each line: "<Name>: capacity C, durability D, flavor F, texture T, calories K".
# A cookie uses exactly 100 teaspoons in total.
# Each property total = sum(teaspoons * value). A negative total becomes 0.
# Score = PRODUCT of capacity, durability, flavor and texture (not calories).
# Part two: only cookies with EXACTLY 500 calories (not "at most 500").
# Brute force: try every way to split 100 teaspoons between the ingredients.
# data.in has 4 ingredients -> about 177,000 splits.

import re
from math import prod

TOTAL_TEASPOONS = 100
SCORED = ("capacity", "durability", "flavor", "texture")


def parse(data):
    ingredients = {}
    for line in data.splitlines():
        if not line.strip():
            continue
        name, props = line.split(":")
        ingredients[name.strip()] = {
            prop: int(value) for prop, value in re.findall(r"(\w+) (-?\d+)", props)
        }
    return ingredients


def splits(total, parts):
    """Every way to write `total` as `parts` non-negative integers."""
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in splits(total - first, parts - 1):
            yield (first,) + rest


def score(amounts, ingredients):
    totals = []
    for prop in SCORED:
        total = sum(n * ing[prop] for n, ing in zip(amounts, ingredients))
        totals.append(max(total, 0))
    return prod(totals)


def calories(amounts, ingredients):
    return sum(n * ing["calories"] for n, ing in zip(amounts, ingredients))


def part_one(ingredients):
    values = list(ingredients.values())
    return max(score(a, values) for a in splits(TOTAL_TEASPOONS, len(values)))



def part_two(ingredients, target=500):
    values = list(ingredients.values())
    return max(
        score(a, values)
        for a in splits(TOTAL_TEASPOONS, len(values))
        if calories(a, values) == target
    )


if __name__ == "__main__":
    with open("data.in") as f:
        ingredients = parse(f.read())
    print("Part one - best cookie score:", part_one(ingredients))
    print("Part two - best 500-calorie cookie:", part_two(ingredients))
