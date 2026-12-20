from resolve import least_mana_to_win, parse, play_round, start


def play(sequence, boss_hp, boss_damage, hp, mana):
    state = start(boss_hp, hp, mana)
    for spell in sequence:
        result, state = play_round(state, spell, boss_damage)
        if result != "continue":
            return result, state
    return "continue", state


def test_first_example_fight():
    result, state = play(["Poison", "Magic Missile"], 13, 8, hp=10, mana=250)
    assert result == "win"
    assert state["hp"] == 2 and state["mana"] == 24


def test_second_example_fight():
    sequence = ["Recharge", "Shield", "Drain", "Poison", "Magic Missile"]
    result, state = play(sequence, 14, 8, hp=10, mana=250)
    assert result == "win"
    assert state["hp"] == 1 and state["mana"] == 114


def test_cannot_recast_active_effect_but_can_cast_another():
    s = start(100)
    _, s = play_round(s, "Poison", 1)
    result, _ = play_round(s, "Poison", 1)
    assert result == "lose"  # Poison still active -> can't cast it
    result, _ = play_round(s, "Shield", 1)
    assert result == "continue"  # a different effect is fine


def test_effect_ending_this_turn_can_be_recast():
    # Poison lasts 6 turns. Cast on my turn 1 -> it acts on turns 2..7 and
    # its timer reaches 0 at the START of my turn 7, so I can cast it again then.
    s = start(1000)
    _, s = play_round(s, "Poison", 1)          # turns 1-2
    _, s = play_round(s, "Magic Missile", 1)   # turns 3-4
    result, _ = play_round(s, "Poison", 1)     # turn 5: timer is 1 -> still active
    assert result == "lose"
    _, s = play_round(s, "Magic Missile", 1)   # turns 5-6
    result, _ = play_round(s, "Poison", 1)     # turn 7: ends this turn -> allowed
    assert result == "continue"


def test_least_mana_is_never_more_than_a_known_win():
    assert least_mana_to_win(13, 8, hp=10, mana=250) <= 173 + 53
    assert least_mana_to_win(14, 8, hp=10, mana=250) <= 229 + 113 + 73 + 173 + 53


def test_hard_mode_loses_one_hit_point_on_my_turn_only():
    s = start(100)
    _, normal = play_round(s, "Magic Missile", 1)
    _, hard = play_round(s, "Magic Missile", 1, hard=True)
    assert normal["hp"] - hard["hp"] == 1  # one round = my turn + boss turn


def test_hard_mode_can_kill_me_before_effects():
    s = {**start(100), "hp": 1}
    result, _ = play_round(s, "Drain", 1, hard=True)
    assert result == "lose"  # drops to 0 before I can heal


def test_hard_mode_never_cheaper():
    normal = least_mana_to_win(30, 6, hp=30, mana=400)
    hard = least_mana_to_win(30, 6, hp=30, mana=400, hard=True)
    assert hard is None or hard >= normal


def test_parse():
    assert parse("Hit Points: 58\nDamage: 9\n") == (58, 9)


if __name__ == "__main__":
    test_first_example_fight()
    test_second_example_fight()
    test_cannot_recast_active_effect_but_can_cast_another()
    test_effect_ending_this_turn_can_be_recast()
    test_least_mana_is_never_more_than_a_known_win()
    test_hard_mode_loses_one_hit_point_on_my_turn_only()
    test_hard_mode_can_kill_me_before_effects()
    test_hard_mode_never_cheaper()
    test_parse()
    print("All tests passed")
