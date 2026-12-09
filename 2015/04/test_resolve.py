from resolve import mine


def test_part_one_examples():
    assert mine("abcdef") == 609043
    assert mine("pqrstuv") == 1048970


def test_gives_up_when_limit_is_too_low():
    assert mine("abcdef", max_attempts=10) is None


def test_finds_it_when_limit_is_exactly_the_answer():
    assert mine("abcdef", max_attempts=609043) == 609043


def test_gives_up_when_limit_is_one_below_the_answer():
    assert mine("abcdef", max_attempts=609042) is None


def test_more_zeroes_is_never_found_earlier():
    # A hash with 6 leading zeroes also has 5, so part two >= part one.
    assert mine("abcdef", zeroes=6, max_attempts=609043) is None


if __name__ == "__main__":
    test_part_one_examples()
    test_gives_up_when_limit_is_too_low()
    test_finds_it_when_limit_is_exactly_the_answer()
    test_gives_up_when_limit_is_one_below_the_answer()
    test_more_zeroes_is_never_found_earlier()
    print("All tests passed")
