from resolve import override, parse, part_two, signal

EXAMPLE = """123 -> x
456 -> y
x AND y -> d
x OR y -> e
x LSHIFT 2 -> f
y RSHIFT 2 -> g
NOT x -> h
NOT y -> i
"""


def test_part_one_example():
    circuit = parse(EXAMPLE)
    expected = {"d": 72, "e": 507, "f": 492, "g": 114,
                "h": 65412, "i": 65079, "x": 123, "y": 456}
    for wire, value in expected.items():
        assert signal(circuit, wire) == value


def test_lines_out_of_order():
    circuit = parse("x AND y -> d\n123 -> x\n456 -> y\n")
    assert signal(circuit, "d") == 72


def test_number_as_operand_and_wire_to_wire():
    circuit = parse("1 AND x -> y\n3 -> x\ny -> a\n")
    assert signal(circuit, "a") == 1


def test_lshift_stays_in_16_bits():
    circuit = parse("65535 -> x\nx LSHIFT 1 -> y\n")
    assert signal(circuit, "y") == 65534


def test_override_does_not_change_original_circuit():
    circuit = parse("123 -> b\nb -> a\n")
    override(circuit, "b", 7)
    assert signal(circuit, "a") == 123


def test_part_two_feeds_a_back_into_b():
    # Part one: b=4 -> a=8. Part two: b=8 -> a=16.
    circuit = parse("4 -> b\nb LSHIFT 1 -> a\n")
    assert part_two(circuit) == 16


if __name__ == "__main__":
    test_part_one_example()
    test_lines_out_of_order()
    test_number_as_operand_and_wire_to_wire()
    test_lshift_stays_in_16_bits()
    test_override_does_not_change_original_circuit()
    test_part_two_feeds_a_back_into_b()
    print("All tests passed")
