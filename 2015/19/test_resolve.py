from resolve import one_replacement, parse, part_one, positions, steps_from_e

EXAMPLE = """H => HO
H => OH
O => HH

HOH
"""


def test_part_one_examples():
    rules, molecule = parse(EXAMPLE)
    assert one_replacement(rules, molecule) == {"HOOH", "HOHO", "OHOH", "HHHH"}
    assert part_one(rules, "HOHOHO") == 7


def test_only_one_replacement_at_a_time():
    rules, molecule = parse(EXAMPLE)
    assert "HOOHO" not in one_replacement(rules, molecule)  # that would be two


def test_positions_finds_every_occurrence():
    assert list(positions("HOH", "H")) == [0, 2]
    assert list(positions("CaCa", "Ca")) == [0, 2]


EXAMPLE_E = """e => H
e => O
H => HO
H => OH
O => HH
"""


def test_part_two_examples():
    rules, _ = parse(EXAMPLE_E)
    assert steps_from_e(rules, "HOH") == 3
    assert steps_from_e(rules, "HOHOHO") == 6


def test_molecule_that_is_already_one_step_from_e():
    rules, _ = parse(EXAMPLE_E)
    assert steps_from_e(rules, "H") == 1


if __name__ == "__main__":
    test_part_one_examples()
    test_only_one_replacement_at_a_time()
    test_positions_finds_every_occurrence()
    test_part_two_examples()
    test_molecule_that_is_already_one_step_from_e()
    print("All tests passed")
