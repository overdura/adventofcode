from resolve import READING, find_aunt, matches, parse

AUNTS = """Sue 1: cars: 9, akitas: 3, goldfish: 0
Sue 2: children: 3, cats: 7, trees: 3
Sue 3: children: 3, cats: 8, trees: 3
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


if __name__ == "__main__":
    test_finds_the_only_matching_sue()
    test_unknown_things_do_not_rule_her_out()
    test_one_wrong_thing_rules_her_out()
    test_complains_if_not_exactly_one_match()
    print("All tests passed")
