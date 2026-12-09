from resolve import parse, part_one, part_two


def test_part_one_examples():
    assert part_one(parse("(())")) == 0
    assert part_one(parse("()()")) == 0
    assert part_one(parse("(((")) == 3
    assert part_one(parse("(()(()(")) == 3
    assert part_one(parse("))(((((")) == 3
    assert part_one(parse("())")) == -1
    assert part_one(parse(")))")) == -3
    assert part_one(parse(")())())")) == -3


def test_part_two_examples():
    assert part_two(parse(")")) == 1
    assert part_two(parse("()())")) == 5


def test_part_two_never_enters_basement():
    assert part_two(parse("(((")) is None


def test_unexpected_characters_are_ignored():
    assert parse("(x)\n") == [1, -1]


if __name__ == "__main__":
    test_part_one_examples()
    test_part_two_examples()
    test_part_two_never_enters_basement()
    test_unexpected_characters_are_ignored()
    print("All tests passed")
