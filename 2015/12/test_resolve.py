from resolve import part_one


def test_part_one_examples():
    assert part_one("[1,2,3]") == 6
    assert part_one('{"a":2,"b":4}') == 6
    assert part_one("[[[3]]]") == 3
    assert part_one('{"a":{"b":4},"c":-1}') == 3
    assert part_one('{"a":[-1,1]}') == 0
    assert part_one('[-1,{"a":1}]') == 0
    assert part_one("[]") == 0
    assert part_one("{}") == 0


def test_multi_digit_and_negative_numbers():
    assert part_one("[42]") == 42
    assert part_one('{"a":-1}') == -1


def test_known_limit_numbers_inside_strings_are_counted():
    # "4" is a string, not a number, but the regex can't tell the difference.
    # Fine for this puzzle (no string contains a number), wrong in general.
    assert part_one('{"a":"4"}') == 4


if __name__ == "__main__":
    test_part_one_examples()
    test_multi_digit_and_negative_numbers()
    test_known_limit_numbers_inside_strings_are_counted()
    print("All tests passed")
