from resolve import neighbours_on, parse, part_one, step

INITIAL = """.#.#.#
...##.
#....#
..#...
#.#..#
####..
"""

AFTER_ONE = """..##..
..##.#
...##.
......
#.....
#.##..
"""


def test_part_one_example():
    assert part_one(parse(INITIAL), 4) == 4


def test_first_step_matches_example():
    assert step(parse(INITIAL)) == parse(AFTER_ONE)


def test_corner_has_only_three_neighbours():
    all_on = parse("##\n##\n")
    assert neighbours_on(all_on, 0, 0) == 3


def test_update_is_simultaneous():
    # A horizontal line of 3 turns into a vertical line of 3.
    # Updating in place would give a different, wrong result.
    blinker = parse(".....\n.....\n.###.\n.....\n.....\n")
    vertical = parse(".....\n..#..\n..#..\n..#..\n.....\n")
    assert step(blinker) == vertical


if __name__ == "__main__":
    test_part_one_example()
    test_first_step_matches_example()
    test_corner_has_only_three_neighbours()
    test_update_is_simultaneous()
    print("All tests passed")
