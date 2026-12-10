from resolve import encode, memory_length, parse, part_one, part_two


def test_part_one_examples():
    assert memory_length('""') == 0
    assert memory_length('"abc"') == 3
    assert memory_length('"aaa\\"aaa"') == 7
    assert memory_length('"\\x27"') == 1
    examples = ['""', '"abc"', '"aaa\\"aaa"', '"\\x27"']
    assert part_one(examples) == 23 - 11


def test_backslash_escape_is_consumed_before_x():
    # "\\x27" -> \ then x, 2, 7 -> 4 characters in memory
    assert memory_length('"\\\\x27"') == 4


def test_any_hex_pair_counts_as_one():
    assert memory_length('"\\xAA"') == 1
    assert memory_length('"\\xff"') == 1


def test_parse_strips_lines():
    assert parse('"abc"  \n\n""\n') == ['"abc"', '""']


def test_part_two_examples():
    assert encode('""') == '"\\"\\""'
    assert encode('"abc"') == '"\\"abc\\""'
    assert encode('"aaa\\"aaa"') == '"\\"aaa\\\\\\"aaa\\""'
    assert encode('"\\x27"') == '"\\"\\\\x27\\""'
    examples = ['""', '"abc"', '"aaa\\"aaa"', '"\\x27"']
    assert part_two(examples) == 42 - 23


def test_encode_growth_is_two_plus_quotes_plus_backslashes():
    s = '"a\\\\b\\"c"'
    assert len(encode(s)) - len(s) == 2 + s.count('"') + s.count("\\")


if __name__ == "__main__":
    test_part_one_examples()
    test_backslash_escape_is_consumed_before_x()
    test_any_hex_pair_counts_as_one()
    test_parse_strips_lines()
    test_part_two_examples()
    test_encode_growth_is_two_plus_quotes_plus_backslashes()
    print("All tests passed")
