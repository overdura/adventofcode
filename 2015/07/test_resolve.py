from resolve import parse, signal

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


if __name__ == "__main__":
    test_part_one_example()
    test_lines_out_of_order()
    test_number_as_operand_and_wire_to_wire()
    test_lshift_stays_in_16_bits()
    print("All tests passed")
