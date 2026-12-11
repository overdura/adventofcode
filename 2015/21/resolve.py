# RPG fight. Boss stats come from data.in; I start with 100 hit points.
# Each turn ONE side attacks (I go first). Damage = attacker damage - defender
# armor, but at least 1. Whoever drops to 0 or less loses, checked after every
# single attack (if my hit kills the boss, he does not hit back).
# Shop: EXACTLY one weapon, 0 or 1 armor, 0 to 2 different rings.
# Part two: same shop rules; the MOST gold I can spend and still LOSE.
# Brute force: 5 * 6 * 22 = 660 loadouts.

from itertools import combinations

MY_HIT_POINTS = 100

# (name, cost, damage, armor)
WEAPONS = [
    ("Dagger", 8, 4, 0),
    ("Shortsword", 10, 5, 0),
    ("Warhammer", 25, 6, 0),
    ("Longsword", 40, 7, 0),
    ("Greataxe", 74, 8, 0),
]
ARMORS = [
    ("Leather", 13, 0, 1),
    ("Chainmail", 31, 0, 2),
    ("Splintmail", 53, 0, 3),
    ("Bandedmail", 75, 0, 4),
    ("Platemail", 102, 0, 5),
]
RINGS = [
    ("Damage +1", 25, 1, 0),
    ("Damage +2", 50, 2, 0),
    ("Damage +3", 100, 3, 0),
    ("Defense +1", 20, 0, 1),
    ("Defense +2", 40, 0, 2),
    ("Defense +3", 80, 0, 3),
]


def parse(data):
    stats = {}
    for line in data.splitlines():
        if ":" in line:
            key, value = line.split(":")
            stats[key.strip()] = int(value)
    return {"hp": stats["Hit Points"], "damage": stats["Damage"], "armor": stats["Armor"]}


def loadouts():
    armor_options = [[]] + [[a] for a in ARMORS]
    ring_options = [list(c) for n in range(3) for c in combinations(RINGS, n)]
    for weapon in WEAPONS:
        for armor in armor_options:
            for rings in ring_options:
                yield [weapon] + armor + rings


def player_from(items, hp=MY_HIT_POINTS):
    cost = sum(i[1] for i in items)
    return cost, {"hp": hp, "damage": sum(i[2] for i in items), "armor": sum(i[3] for i in items)}


def i_win(player, boss):
    my_hp, boss_hp = player["hp"], boss["hp"]
    my_hit = max(player["damage"] - boss["armor"], 1)
    boss_hit = max(boss["damage"] - player["armor"], 1)
    while True:
        boss_hp -= my_hit
        if boss_hp <= 0:
            return True
        my_hp -= boss_hit
        if my_hp <= 0:
            return False


def fights(boss):
    """Cost and result (True = I win) of every valid loadout."""
    for items in loadouts():
        cost, player = player_from(items)
        yield cost, i_win(player, boss)


def part_one(boss):
    return min(cost for cost, win in fights(boss) if win)


def part_two(boss):
    return max(cost for cost, win in fights(boss) if not win)


if __name__ == "__main__":
    with open("data.in") as f:
        boss = parse(f.read())
    print("Part one - least gold to win:", part_one(boss))
    print("Part two - most gold and still lose:", part_two(boss))
