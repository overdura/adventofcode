from resolve import i_win, loadouts, parse, part_one, part_two


def test_example_fight():
    player = {"hp": 8, "damage": 5, "armor": 5}
    boss = {"hp": 12, "damage": 7, "armor": 2}
    assert i_win(player, boss)


def test_i_attack_first_and_win_a_close_fight():
    # Both die in one hit; I hit first, so I win.
    assert i_win({"hp": 1, "damage": 10, "armor": 0}, {"hp": 1, "damage": 10, "armor": 0})


def test_every_attack_does_at_least_one_damage():
    # My damage 0 vs armor 5 still hits for 1: boss with 3 hp dies on my 3rd hit
    assert i_win({"hp": 100, "damage": 0, "armor": 100}, {"hp": 3, "damage": 1, "armor": 5})


def test_shop_rules():
    all_loadouts = list(loadouts())
    assert len(all_loadouts) == 5 * 6 * 22
    for items in all_loadouts:
        weapons = [i for i in items if i[0] in {"Dagger", "Shortsword", "Warhammer", "Longsword", "Greataxe"}]
        rings = [i for i in items if i[0].startswith(("Damage", "Defense"))]
        assert len(weapons) == 1
        assert len(rings) <= 2 and len(set(rings)) == len(rings)


def test_parse():
    assert parse("Hit Points: 104\nDamage: 8\nArmor: 1\n") == {"hp": 104, "damage": 8, "armor": 1}


def test_parts_on_easy_and_hard_bosses():
    weak_boss = {"hp": 1, "damage": 0, "armor": 0}
    assert part_one(weak_boss) == 8  # cheapest loadout: just the Dagger
    strong_boss = {"hp": 1000, "damage": 1000, "armor": 0}
    # I always lose, so part two is the most expensive valid loadout
    assert part_two(strong_boss) == 74 + 102 + 100 + 80


if __name__ == "__main__":
    test_example_fight()
    test_i_attack_first_and_win_a_close_fight()
    test_every_attack_does_at_least_one_damage()
    test_shop_rules()
    test_parse()
    test_parts_on_easy_and_hard_bosses()
    print("All tests passed")
