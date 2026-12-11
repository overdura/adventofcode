from resolve import one_replacement, parse, part_one, positions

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


if __name__ == "__main__":
    test_part_one_examples()
    test_only_one_replacement_at_a_time()
    test_positions_finds_every_occurrence()
    print("All tests passed")
