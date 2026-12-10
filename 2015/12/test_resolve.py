from resolve import part_one, part_two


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


def test_numbers_inside_strings_are_not_counted():
    # The regex version counted this as 4; parsing the JSON fixes it.
    assert part_one('{"a":"4"}') == 0


def test_part_two_examples():
    assert part_two("[1,2,3]") == 6
    assert part_two('[1,{"c":"red","b":2},3]') == 4
    assert part_two('{"d":"red","e":[1,2,3,4],"f":5}') == 0
    assert part_two('[1,"red",5]') == 6


def test_red_as_key_does_not_count():
    assert part_two('{"red":1}') == 1


def test_red_hides_nested_children():
    assert part_two('[1,{"a":"red","b":{"c":100}}]') == 1


if __name__ == "__main__":
    test_part_one_examples()
    test_multi_digit_and_negative_numbers()
    test_numbers_inside_strings_are_not_counted()
    test_part_two_examples()
    test_red_as_key_does_not_count()
    test_red_hides_nested_children()
    print("All tests passed")
