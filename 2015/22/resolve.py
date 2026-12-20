# Wizard fight. I start with 50 hit points and 500 mana; boss stats in data.in.
# Turn order: my turn, boss turn, my turn... At the START of every turn
# (both mine and the boss's), active effects apply and their timers go down.
# On my turn I must cast a spell I can afford whose effect is NOT already
# active (a different effect is fine; one that ends this turn can be recast).
# If I can't cast anything, I lose. Boss hits for max(damage - armor, 1).
# Whoever drops to 0 or less loses, checked right away (no hit back).
#
# Part two (hard mode): at the start of each of MY turns, before effects
# apply, I lose 1 hit point; if that drops me to 0, I lose.
#
# Search: always explore first the fight with the LEAST mana spent so far
# (priority queue, same idea as Dijkstra). The first win found is the cheapest.

import heapq
from itertools import count

MY_HIT_POINTS = 50
MY_MANA = 500

# name: (cost, instant damage, instant heal, effect turns)
SPELLS = {
    "Magic Missile": (53, 4, 0, 0),
    "Drain": (73, 2, 2, 0),
    "Shield": (113, 0, 0, 6),
    "Poison": (173, 0, 0, 6),
    "Recharge": (229, 0, 0, 5),
}


def parse(data):
    stats = {}
    for line in data.splitlines():
        if ":" in line:
            key, value = line.split(":")
            stats[key.strip()] = int(value)
    return stats["Hit Points"], stats["Damage"]


def apply_effects(state):
    """Start of any turn: effects act and their timers go down."""
    s = dict(state)
    s["armor"] = 0
    if s["Shield"] > 0:
        s["armor"] = 7
        s["Shield"] -= 1
    if s["Poison"] > 0:
        s["boss_hp"] -= 3
        s["Poison"] -= 1
    if s["Recharge"] > 0:
        s["mana"] += 101
        s["Recharge"] -= 1
    return s


def cast(state, spell):
    """My spell. Returns the new state, or None if I can't cast it."""
    cost, damage, heal, turns = SPELLS[spell]
    if cost > state["mana"] or (turns and state[spell] > 0):
        return None
    s = dict(state)
    s["mana"] -= cost
    s["spent"] += cost
    s["boss_hp"] -= damage
    s["hp"] += heal
    if turns:
        s[spell] = turns
    return s


def play_round(state, spell, boss_damage, hard=False):
    """My turn with `spell`, then the boss turn.
    Returns ("win" | "lose" | "continue", new_state)."""
    s = dict(state)
    if hard:
        s["hp"] -= 1
        if s["hp"] <= 0:
            return "lose", s
    s = apply_effects(s)
    if s["boss_hp"] <= 0:
        return "win", s
    s = cast(s, spell)
    if s is None:
        return "lose", state
    if s["boss_hp"] <= 0:
        return "win", s
    s = apply_effects(s)
    if s["boss_hp"] <= 0:
        return "win", s
    s["hp"] -= max(boss_damage - s["armor"], 1)
    if s["hp"] <= 0:
        return "lose", s
    return "continue", s


def start(boss_hp, hp=MY_HIT_POINTS, mana=MY_MANA):
    return {"hp": hp, "mana": mana, "boss_hp": boss_hp, "spent": 0, "armor": 0,
            "Shield": 0, "Poison": 0, "Recharge": 0}


def least_mana_to_win(boss_hp, boss_damage, hp=MY_HIT_POINTS, mana=MY_MANA, hard=False):
    tie = count()  # breaks ties in the queue so dicts are never compared
    queue = [(0, next(tie), False, start(boss_hp, hp, mana))]
    while queue:
        spent, _, won, state = heapq.heappop(queue)
        if won:
            return spent  # cheapest fight in the queue, and it is a win
        for spell in SPELLS:
            result, new_state = play_round(state, spell, boss_damage, hard)
            if result != "lose":
                heapq.heappush(queue, (new_state["spent"], next(tie), result == "win", new_state))
    return None


def part_one(boss_hp, boss_damage):
    return least_mana_to_win(boss_hp, boss_damage)



def part_two(boss_hp, boss_damage):
    return least_mana_to_win(boss_hp, boss_damage, hard=True)


if __name__ == "__main__":
    with open("data.in") as f:
        boss_hp, boss_damage = parse(f.read())
    print("Part one - least mana to win:", part_one(boss_hp, boss_damage))
    print("Part two - least mana to win (hard):", part_two(boss_hp, boss_damage))
