from resolve import (
    has_no_forbidden,
    has_straight,
    has_two_different_pairs,
    increment,
    is_valid,
    next_password,
    skip_forbidden,
)


def test_rule_examples():
    assert has_straight("hijklmmn")
    assert not has_no_forbidden("hijklmmn")
    assert has_two_different_pairs("abbceffg")
    assert not has_straight("abbceffg")
    assert not has_two_different_pairs("abbcegjk")


def test_next_password_examples():
    assert next_password("abcdefgh") == "abcdffaa"
    assert next_password("ghijklmn") == "ghjaabcc"


def test_next_password_skips_current_valid_one():
    # A valid password is never returned as its own "next".
    assert next_password("abcdffaa") != "abcdffaa"
    assert is_valid(next_password("abcdffaa"))


def test_increment_wraps_and_carries():
    assert increment("xx") == "xy"
    assert increment("xz") == "ya"
    assert increment("azz") == "baa"


def test_straight_does_not_wrap():
    assert not has_straight("ayza")
    assert has_straight("axyz")


def test_same_pair_twice_does_not_count():
    assert not has_two_different_pairs("aaaa")
    assert not has_two_different_pairs("aaa")
    assert has_two_different_pairs("aabb")


def test_skip_forbidden_jumps_past_the_letter():
    assert skip_forbidden("ghijklmn") == "ghjaaaaa"
    assert skip_forbidden("abcdefgh") == "abcdefgh"


def test_result_is_valid():
    assert is_valid(next_password("abcdefgh"))


if __name__ == "__main__":
    test_rule_examples()
    test_next_password_examples()
    test_next_password_skips_current_valid_one()
    test_increment_wraps_and_carries()
    test_straight_does_not_wrap()
    test_same_pair_twice_does_not_count()
    test_skip_forbidden_jumps_past_the_letter()
    test_result_is_valid()
    print("All tests passed")
