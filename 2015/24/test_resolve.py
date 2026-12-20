from resolve import best_entanglement, can_split

EXAMPLE = [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]


def test_part_one_example():
    # Group 1 = 9 + 11 (2 packages), quantum entanglement 99
    assert best_entanglement(EXAMPLE, groups=3) == 99


def test_part_two_example():
    # 4 groups of 15: group 1 = 11 + 4, quantum entanglement 44
    assert best_entanglement(EXAMPLE, groups=4) == 44


def test_fewest_packages_beats_smaller_entanglement():
    # target 6: {6} has 1 package (QE 6); {1, 5} has QE 5 but 2 packages
    assert best_entanglement([1, 5, 6, 2, 4], groups=3) == 6


def test_rest_must_be_splittable():
    assert can_split([1, 5, 2, 4], 6, 2)
    assert not can_split([1, 2, 9], 6, 2)  # total 12, but no group weighs 6


def test_impossible_when_total_not_divisible():
    assert best_entanglement([1, 2, 4], groups=3) is None


if __name__ == "__main__":
    test_part_one_example()
    test_part_two_example()
    test_fewest_packages_beats_smaller_entanglement()
    test_rest_must_be_splittable()
    test_impossible_when_total_not_divisible()
    print("All tests passed")
