from resolve import first_house, presents_per_house


def test_presents_examples():
    # Houses 1..9 from the puzzle statement
    assert presents_per_house(9)[1:] == [10, 30, 40, 70, 60, 120, 80, 150, 130]


def test_first_house_with_at_least_target():
    assert first_house(70) == 4
    assert first_house(120) == 6


def test_at_least_not_exactly():
    # No house gets exactly 65; house 4 gets 70, which is at least 65
    assert first_house(65) == 4


def test_upper_bound_is_enough():
    assert first_house(10) == 1


if __name__ == "__main__":
    test_presents_examples()
    test_first_house_with_at_least_target()
    test_at_least_not_exactly()
    test_upper_bound_is_enough()
    print("All tests passed")
