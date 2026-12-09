from resolve import deliver, parse, part_one, part_two


def test_part_one_examples():
    assert part_one(parse(">")) == 2
    assert part_one(parse("^>v<")) == 4
    assert part_one(parse("^v^v^v^v^v")) == 2


def test_part_two_examples():
    assert part_two(parse("^v")) == 3
    assert part_two(parse("^>v<")) == 3
    assert part_two(parse("^v^v^v^v^v")) == 11


def test_part_two_house_visited_by_both_counts_once():
    # Santa: > then ^ -> (1, 1). Robo-Santa: ^ then > -> (1, 1).
    assert part_two(parse(">^^>")) == 4


def test_start_house_gets_two_presents_in_square():
    assert deliver(parse("^>v<"))[(0, 0)] == 2


def test_unexpected_characters_are_ignored():
    assert parse(">x\n") == [(1, 0)]


if __name__ == "__main__":
    test_part_one_examples()
    test_part_two_examples()
    test_part_two_house_visited_by_both_counts_once()
    test_start_house_gets_two_presents_in_square()
    test_unexpected_characters_are_ignored()
    print("All tests passed")
