from resolve import calories, parse, part_one, part_two, score, splits

EXAMPLE = """Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3
"""


def test_part_one_example():
    ingredients = parse(EXAMPLE)
    values = list(ingredients.values())
    assert score((44, 56), values) == 62842880
    assert part_one(ingredients) == 62842880


def test_negative_property_makes_score_zero():
    values = list(parse(EXAMPLE).values())
    # 100 butterscotch: capacity -100 -> 0, so the whole product is 0
    assert score((100, 0), values) == 0


def test_splits_always_add_up_and_cover_every_case():
    all_splits = list(splits(3, 2))
    assert all_splits == [(0, 3), (1, 2), (2, 1), (3, 0)]
    assert all(sum(s) == 100 for s in splits(100, 3))
    assert len(list(splits(100, 4))) == 176851


def test_part_two_example():
    ingredients = parse(EXAMPLE)
    values = list(ingredients.values())
    assert calories((40, 60), values) == 500
    assert part_two(ingredients) == 57600000


def test_calories_must_be_exactly_500_not_at_most():
    # More A = better score and fewer calories (600 - 2a).
    # Exactly 500 -> a = 50. "At most 500" would allow a = 100 (higher score).
    ingredients = parse(
        "A: capacity 2, durability 1, flavor 1, texture 1, calories 4\n"
        "B: capacity 1, durability 1, flavor 1, texture 1, calories 6\n"
    )
    assert part_two(ingredients) == 150 * 100**3


if __name__ == "__main__":
    test_part_one_example()
    test_negative_property_makes_score_zero()
    test_splits_always_add_up_and_cover_every_case()
    test_part_two_example()
    test_calories_must_be_exactly_500_not_at_most()
    print("All tests passed")
