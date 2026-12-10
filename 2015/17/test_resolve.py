from resolve import fitting_groups, part_one, part_two

EXAMPLE = [20, 15, 10, 5, 5]


def test_part_one_example():
    assert part_one(EXAMPLE, 25) == 4


def test_same_size_containers_are_different():
    groups = sorted(fitting_groups(EXAMPLE, 25))
    assert groups.count((20, 5)) == 2  # first 5 and second 5


def test_containers_are_used_completely_or_not_at_all():
    # 20 + "half of 10" would be 25, but partial filling is not allowed
    assert part_one([20, 10], 25) == 0


def test_part_two_example():
    # Fewest containers: 2 -> 15+10, 20+5 (first), 20+5 (second)
    assert part_two(EXAMPLE, 25) == 3


def test_part_two_ignores_bigger_groups():
    # 10 alone fits; 5+5 also fits but uses more containers
    assert part_two([10, 5, 5], 10) == 1


if __name__ == "__main__":
    test_part_one_example()
    test_same_size_containers_are_different()
    test_containers_are_used_completely_or_not_at_all()
    test_part_two_example()
    test_part_two_ignores_bigger_groups()
    print("All tests passed")
