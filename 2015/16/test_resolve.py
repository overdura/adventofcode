from resolve import READING, find_aunt, matches, matches_ranges, parse

AUNTS = """Sue 1: cars: 9, akitas: 3, goldfish: 0
Sue 2: children: 3, cats: 7, trees: 3
Sue 3: children: 3, cats: 8, trees: 4
"""


def test_finds_the_only_matching_sue():
    assert find_aunt(parse(AUNTS), READING) == 2


def test_unknown_things_do_not_rule_her_out():
    # Sue 2 says nothing about cars, perfumes... and still matches
    assert matches({"children": 3}, READING)


def test_one_wrong_thing_rules_her_out():
    assert not matches({"children": 3, "cats": 8}, READING)


def test_complains_if_not_exactly_one_match():
    two_matches = parse("Sue 1: children: 3\nSue 2: cats: 7\n")
    try:
        find_aunt(two_matches, READING)
    except ValueError:
        pass
    else:
        raise AssertionError("expected a ValueError")


def test_cats_and_trees_must_be_strictly_greater():
    assert matches_ranges({"cats": 8}, READING)
    assert not matches_ranges({"cats": 7}, READING)  # equal is not enough
    assert not matches_ranges({"trees": 2}, READING)


def test_pomeranians_and_goldfish_must_be_strictly_fewer():
    assert matches_ranges({"goldfish": 4}, READING)
    assert not matches_ranges({"goldfish": 5}, READING)
    assert not matches_ranges({"pomeranians": 4}, READING)


def test_other_things_are_still_exact():
    assert matches_ranges({"children": 3}, READING)
    assert not matches_ranges({"children": 4}, READING)


def test_part_two_can_pick_a_different_sue():
    aunts = parse(AUNTS)  # Sue 2: cats 7, trees 3 (exact). Sue 3: cats 8, trees 4 (greater)
    assert find_aunt(aunts, READING) == 2
    assert find_aunt(aunts, READING, rule=matches_ranges) == 3


if __name__ == "__main__":
    test_finds_the_only_matching_sue()
    test_unknown_things_do_not_rule_her_out()
    test_one_wrong_thing_rules_her_out()
    test_complains_if_not_exactly_one_match()
    test_cats_and_trees_must_be_strictly_greater()
    test_pomeranians_and_goldfish_must_be_strictly_fewer()
    test_other_things_are_still_exact()
    test_part_two_can_pick_a_different_sue()
    print("All tests passed")
