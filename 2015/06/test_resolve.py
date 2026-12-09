from resolve import parse, part_one


def test_part_one_examples():
    assert part_one(parse("turn on 0,0 through 999,999")) == 1_000_000
    assert part_one(parse("toggle 0,0 through 999,0")) == 1000
    assert part_one(parse("turn on 0,0 through 999,999\nturn off 499,499 through 500,500")) == 1_000_000 - 4


def test_ranges_are_inclusive():
    assert part_one(parse("turn on 0,0 through 2,2")) == 9


def test_toggle_twice_turns_back_off():
    assert part_one(parse("toggle 0,0 through 1,1\ntoggle 0,0 through 1,1")) == 0


def test_parse_handles_one_and_two_word_actions():
    assert parse("turn on 1,2 through 3,4\ntoggle 5,6 through 7,8") == [
        ("turnon", 1, 2, 3, 4),
        ("toggle", 5, 6, 7, 8),
    ]


def test_parse_ignores_malformed_lines():
    assert parse("switch 0,0 through 1,1\nturn on 0,0 to 1,1\n") == []


if __name__ == "__main__":
    test_part_one_examples()
    test_ranges_are_inclusive()
    test_toggle_twice_turns_back_off()
    test_parse_handles_one_and_two_word_actions()
    test_parse_ignores_malformed_lines()
    print("All tests passed")
