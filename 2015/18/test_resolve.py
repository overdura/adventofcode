from resolve import corners_on, neighbours_on, parse, part_one, part_two, step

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


STUCK_AFTER_ONE = """#.##.#
####.#
...##.
......
#...#.
#.####
"""


def test_part_two_example():
    assert part_two(parse(INITIAL), 5) == 17


def test_part_two_first_step_matches_example():
    assert corners_on(step(corners_on(parse(INITIAL)))) == parse(STUCK_AFTER_ONE)


def test_corners_are_on_before_the_first_step():
    assert part_two(parse(INITIAL), 0) == 15 + 2  # 15 on + 2 corners that were off


def test_corners_on_does_not_change_original_grid():
    grid = parse(INITIAL)
    corners_on(grid)
    assert grid == parse(INITIAL)


if __name__ == "__main__":
    test_part_one_example()
    test_first_step_matches_example()
    test_corner_has_only_three_neighbours()
    test_update_is_simultaneous()
    test_part_two_example()
    test_part_two_first_step_matches_example()
    test_corners_are_on_before_the_first_step()
    test_corners_on_does_not_change_original_grid()
    print("All tests passed")
