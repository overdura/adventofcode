from resolve import has_no_forbidden_pair, has_three_vowels, is_nice, parse


def test_part_one_examples():
    assert is_nice("ugknbfddgicrmopn")
    assert is_nice("aaa")
    assert not is_nice("jchzalrnumimnmhp")  # no double letter
    assert not is_nice("haegwjzuvuyypxyu")  # contains xy
    assert not is_nice("dvszwmarrgswjxmb")  # only one vowel


def test_repeated_vowels_count():
    assert has_three_vowels("aaa")


def test_forbidden_pairs_must_be_adjacent_and_in_order():
    assert has_no_forbidden_pair("axb")
    assert has_no_forbidden_pair("ba")
    assert not has_no_forbidden_pair("xaby")


def test_parse_strips_and_skips_blank_lines():
    assert parse("aaa  \n\nugknbfddgicrmopn\n") == ["aaa", "ugknbfddgicrmopn"]


if __name__ == "__main__":
    test_part_one_examples()
    test_repeated_vowels_count()
    test_forbidden_pairs_must_be_adjacent_and_in_order()
    test_parse_strips_and_skips_blank_lines()
    print("All tests passed")
