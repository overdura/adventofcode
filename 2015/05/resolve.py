# A string is nice if it meets ALL of these rules:
#   1. At least three vowels (aeiou), repeated vowels count ("aaa" has three).
#   2. At least one letter that appears twice in a row ("xx").
#   3. None of the forbidden pairs ab, cd, pq, xy (only adjacent, in that order).
# Part two replaces those rules with (ALL must be met):
#   1. A pair of letters that appears twice without overlapping
#      ("xyxy", "aaaa" yes; "aaa" no).
#   2. A letter that repeats with exactly one letter between ("xyx", "aaa").
# Lines are stripped when reading; blank lines are skipped.
# Assumes lowercase input (checked: data.in has only a-z).

VOWELS = "aeiou"
FORBIDDEN = ("ab", "cd", "pq", "xy")


def parse(data):
    return [line.strip() for line in data.splitlines() if line.strip()]


def has_three_vowels(s):
    return sum(1 for c in s if c in VOWELS) >= 3


def has_double_letter(s):
    return any(a == b for a, b in zip(s, s[1:]))


def has_no_forbidden_pair(s):
    return not any(pair in s for pair in FORBIDDEN)


def is_nice(s):
    return has_three_vowels(s) and has_double_letter(s) and has_no_forbidden_pair(s)


def has_pair_twice(s):
    for i in range(len(s) - 1):
        if s[i : i + 2] in s[i + 2 :]:
            return True
    return False


def has_repeat_with_gap(s):
    return any(a == c for a, c in zip(s, s[2:]))


def is_nice_v2(s):
    return has_pair_twice(s) and has_repeat_with_gap(s)


def part_one(strings):
    return sum(1 for s in strings if is_nice(s))


def part_two(strings):
    return sum(1 for s in strings if is_nice_v2(s))


if __name__ == "__main__":
    with open("data.in") as f:
        strings = parse(f.read())
    print("Part one - nice strings:", part_one(strings))
    print("Part two - nice strings:", part_two(strings))
