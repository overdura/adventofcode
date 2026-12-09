from resolve import (
    has_no_forbidden_pair,
    has_pair_twice,
    has_repeat_with_gap,
    has_three_vowels,
    is_nice,
    is_nice_v2,
    parse,
)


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


def test_part_two_examples():
    assert is_nice_v2("qjhvhtzxzqqjkmpb")
    assert is_nice_v2("xxyxx")
    assert not is_nice_v2("uurcxstgmygtbstg")  # no repeat with a gap
    assert not is_nice_v2("ieodomkazucvgmuy")  # no pair twice
    assert is_nice_v2("aaaaa")  # pair at 1-2 and 3-4, and a_a


def test_pair_twice_without_overlap():
    assert has_pair_twice("xyxy")
    assert has_pair_twice("aabcdefgaa")
    assert has_pair_twice("aaaa")
    assert not has_pair_twice("aaa")
    assert has_pair_twice("aaaaa")


def test_repeat_with_gap():
    assert has_repeat_with_gap("xyx")
    assert has_repeat_with_gap("abcdefeghi")
    assert has_repeat_with_gap("aaa")
    assert not has_repeat_with_gap("abba")


if __name__ == "__main__":
    test_part_one_examples()
    test_repeated_vowels_count()
    test_forbidden_pairs_must_be_adjacent_and_in_order()
    test_parse_strips_and_skips_blank_lines()
    test_part_two_examples()
    test_pair_twice_without_overlap()
    test_repeat_with_gap()
    print("All tests passed")
