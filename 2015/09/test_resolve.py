from resolve import parse, part_one, part_two, route_length

EXAMPLE = """London to Dublin = 464
London to Belfast = 518
Dublin to Belfast = 141
"""


def test_part_one_example():
    places, distances = parse(EXAMPLE)
    assert part_one(places, distances) == 605


def test_part_two_example():
    places, distances = parse(EXAMPLE)
    assert part_two(places, distances) == 982


def test_distances_work_both_ways():
    _, distances = parse(EXAMPLE)
    assert distances[("London", "Dublin")] == distances[("Dublin", "London")] == 464


def test_route_has_one_leg_less_than_places():
    _, distances = parse(EXAMPLE)
    # London -> Dublin -> Belfast: 2 legs, no return to London
    assert route_length(("London", "Dublin", "Belfast"), distances) == 464 + 141


if __name__ == "__main__":
    test_part_one_example()
    test_part_two_example()
    test_distances_work_both_ways()
    test_route_has_one_leg_less_than_places()
    print("All tests passed")
