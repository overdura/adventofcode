from resolve import paper_needed, parse, ribbon_needed


def test_paper_needed_examples():
    assert paper_needed(2, 3, 4) == 58
    assert paper_needed(1, 1, 10) == 43


def test_ribbon_needed_examples():
    assert ribbon_needed(2, 3, 4) == 34
    assert ribbon_needed(1, 1, 10) == 14


def test_parse_skips_blank_lines():
    assert parse("2x3x4\n\n1x1x10\n") == [(2, 3, 4), (1, 1, 10)]


def test_parse_ignores_malformed_lines():
    assert parse("2x3x4x5\n2X3X4\n-2x3x4\n2x3\n") == []


if __name__ == "__main__":
    test_paper_needed_examples()
    test_ribbon_needed_examples()
    test_parse_skips_blank_lines()
    test_parse_ignores_malformed_lines()
    print("All tests passed")
