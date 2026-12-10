from resolve import look_and_say, play


def test_examples():
    assert look_and_say("1") == "11"
    assert look_and_say("11") == "21"
    assert look_and_say("21") == "1211"
    assert look_and_say("1211") == "111221"
    assert look_and_say("111221") == "312211"


def test_last_group_is_not_lost():
    assert look_and_say("311") == "1321"


def test_play_chains_steps():
    assert play("1", 5) == "312211"


if __name__ == "__main__":
    test_examples()
    test_last_group_is_not_lost()
    test_play_chains_steps()
    print("All tests passed")
