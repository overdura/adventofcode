from resolve import parse, run

EXAMPLE = """inc a
jio a, +2
tpl a
inc a
"""


def test_example():
    assert run(parse(EXAMPLE))["a"] == 2


def test_example_with_a_starting_at_one():
    # inc a -> 2, jio a (2 is not 1) -> no jump, tpl a -> 6, inc a -> 7
    assert run(parse(EXAMPLE), a=1)["a"] == 7


def test_jio_means_one_not_odd():
    # a = 3 is odd but not one -> no jump -> tpl runs -> 9, then inc -> 10
    program = parse("jio a, +2\ntpl a\ninc a\n")
    assert run(program, a=3)["a"] == 10


def test_jie_jumps_on_zero_because_zero_is_even():
    program = parse("jie a, +2\ninc b\ninc a\n")
    assert run(program) == {"a": 1, "b": 0}


def test_jump_before_the_first_instruction_ends_the_program():
    program = parse("inc a\njmp -5\ninc a\n")
    assert run(program)["a"] == 1


def test_hlf_is_integer_half():
    assert run(parse("hlf a\n"), a=7)["a"] == 3


def test_unknown_instruction_is_reported():
    try:
        run(parse("dec a\n"))
    except ValueError:
        pass
    else:
        raise AssertionError("expected a ValueError")


if __name__ == "__main__":
    test_example()
    test_example_with_a_starting_at_one()
    test_jio_means_one_not_odd()
    test_jie_jumps_on_zero_because_zero_is_even()
    test_jump_before_the_first_instruction_ends_the_program()
    test_hlf_is_integer_half()
    test_unknown_instruction_is_reported()
    print("All tests passed")
