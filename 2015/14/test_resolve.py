from resolve import parse, part_one, race

EXAMPLE = """Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.
"""


def test_part_one_example():
    reindeer = parse(EXAMPLE)
    distances = race(reindeer, 1000)
    assert distances == {"Comet": 1120, "Dancer": 1056}
    assert part_one(reindeer, 1000) == 1120


def test_stops_flying_exactly_after_fly_seconds():
    reindeer = parse(EXAMPLE)
    assert race(reindeer, 10)["Comet"] == 140
    assert race(reindeer, 11)["Comet"] == 140  # first second of rest


def test_starts_flying_again_after_rest():
    reindeer = parse(EXAMPLE)
    # Comet cycle: 10 flying + 127 resting = 137 seconds
    assert race(reindeer, 137)["Comet"] == 140
    assert race(reindeer, 138)["Comet"] == 154


def test_matches_closed_formula():
    reindeer = parse(EXAMPLE)
    for t in (0, 1, 9, 10, 11, 136, 137, 138, 1000, 2503):
        for name, r in reindeer.items():
            cycle = r["fly"] + r["rest"]
            expected = (t // cycle) * r["fly"] * r["speed"] + min(t % cycle, r["fly"]) * r["speed"]
            assert race(reindeer, t)[name] == expected


if __name__ == "__main__":
    test_part_one_example()
    test_stops_flying_exactly_after_fly_seconds()
    test_starts_flying_again_after_rest()
    test_matches_closed_formula()
    print("All tests passed")
