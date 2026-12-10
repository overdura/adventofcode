from resolve import fitting_groups, part_one

EXAMPLE = [20, 15, 10, 5, 5]


def test_part_one_example():
    assert part_one(EXAMPLE, 25) == 4


def test_same_size_containers_are_different():
    groups = sorted(fitting_groups(EXAMPLE, 25))
    assert groups.count((20, 5)) == 2  # first 5 and second 5


def test_containers_are_used_completely_or_not_at_all():
    # 20 + "half of 10" would be 25, but partial filling is not allowed
    assert part_one([20, 10], 25) == 0


if __name__ == "__main__":
    test_part_one_example()
    test_same_size_containers_are_different()
    test_containers_are_used_completely_or_not_at_all()
    print("All tests passed")
