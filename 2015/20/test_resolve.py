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


def test_elves_stop_after_max_visits():
    # Elf 1 with max 2 visits: houses 1 and 2 only, not house 3
    presents = presents_per_house(3, per_elf=11, max_visits=2)
    assert presents[1:] == [11, 11 + 22, 33]  # house 3 gets only elf 3


def test_part_two_rules_change_the_answer():
    # Without the visit limit house 3 would also get elf 1's presents
    assert presents_per_house(3, per_elf=11)[3] == 11 + 33


if __name__ == "__main__":
    test_presents_examples()
    test_first_house_with_at_least_target()
    test_at_least_not_exactly()
    test_upper_bound_is_enough()
    test_elves_stop_after_max_visits()
    test_part_two_rules_change_the_answer()
    print("All tests passed")
