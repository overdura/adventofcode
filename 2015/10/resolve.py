# Look-and-say: read each group of equal digits and write "<count><digit>".
# The output of one step is the input of the next.
# The number of steps is a parameter (part one: 40, part two: 50).
# The last group has no "next" digit after it, so it is written when the
# string ends. The new string is built in a list and joined once (faster
# than adding characters to a string one by one).


def look_and_say(digits):
    result = []
    count = 1
    for i in range(len(digits)):
        current = digits[i]
        next_digit = digits[i + 1] if i + 1 < len(digits) else None
        if current == next_digit:
            count += 1
        else:
            result.append(str(count))
            result.append(current)
            count = 1
    return "".join(result)


def play(digits, steps):
    for _ in range(steps):
        digits = look_and_say(digits)
    return digits


def part_one(digits):
    return len(play(digits, 40))


def part_two(digits):
    return len(play(digits, 50))


if __name__ == "__main__":
    with open("data.in") as f:
        digits = f.read().strip()
    print("Part one - length after 40 steps:", part_one(digits))
    print("Part two - length after 50 steps:", part_two(digits))
