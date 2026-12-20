from resolve import code_at, code_at_slow, parse, turn


def test_turn_order_from_the_first_table():
    assert turn(1, 1) == 1
    assert turn(2, 1) == 2
    assert turn(1, 2) == 3
    assert turn(1, 4) == 10
    assert turn(6, 1) == 16
    assert turn(2, 5) == 20


def test_codes_from_the_second_table():
    assert code_at(1, 1) == 20151125
    assert code_at(2, 1) == 31916031
    assert code_at(1, 2) == 18749137
    assert code_at(4, 3) == 21345942
    assert code_at(6, 6) == 27995004


def test_fast_and_slow_give_the_same_code():
    for row in range(1, 8):
        for col in range(1, 8):
            assert code_at(row, col) == code_at_slow(row, col)


def test_parse():
    text = "Enter the code at row 2978, column 3083."
    assert parse(text) == (2978, 3083)


if __name__ == "__main__":
    test_turn_order_from_the_first_table()
    test_codes_from_the_second_table()
    test_fast_and_slow_give_the_same_code()
    test_parse()
    print("All tests passed")
