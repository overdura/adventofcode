from resolve import add_guest, parse, part_one, part_two, table_happiness

EXAMPLE = """Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol.
"""


def test_part_one_example():
    people, happiness = parse(EXAMPLE)
    assert part_one(people, happiness) == 330


def test_gain_is_positive_and_lose_is_negative():
    _, happiness = parse(EXAMPLE)
    assert happiness[("Alice", "Bob")] == 54
    assert happiness[("Alice", "Carol")] == -79


def test_happiness_is_not_symmetric():
    _, happiness = parse(EXAMPLE)
    assert happiness[("Alice", "Bob")] != happiness[("Bob", "Alice")]


def test_round_table_closes_the_circle():
    happiness = {("A", "B"): 1, ("B", "A"): 2, ("B", "C"): 3,
                 ("C", "B"): 4, ("C", "A"): 5, ("A", "C"): 6}
    # A-B, B-C and C-A (closing the circle): 3 pairs for 3 people
    assert table_happiness(("A", "B", "C"), happiness) == (1 + 2) + (3 + 4) + (5 + 6)


def test_add_guest_does_not_change_original_data():
    people, happiness = parse(EXAMPLE)
    new_people, new_happiness = add_guest(people, happiness)
    assert "Me" in new_people and "Me" not in people
    assert ("Me", "Alice") in new_happiness and ("Me", "Alice") not in happiness
    assert part_one(people, happiness) == 330


def test_guest_has_zero_happiness_both_ways():
    people, happiness = parse(EXAMPLE)
    _, new_happiness = add_guest(people, happiness)
    assert new_happiness[("Me", "Bob")] == new_happiness[("Bob", "Me")] == 0


if __name__ == "__main__":
    test_part_one_example()
    test_gain_is_positive_and_lose_is_negative()
    test_happiness_is_not_symmetric()
    test_round_table_closes_the_circle()
    test_add_guest_does_not_change_original_data()
    test_guest_has_zero_happiness_both_ways()
    print("All tests passed")
