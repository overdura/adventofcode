# Find the next valid password: increment like an odometer (a..z, z wraps
# to a and carries to the left) until all rules are met:
#   1. A straight of three increasing letters (abc .. xyz). No wrap: "yza" is not one.
#   2. No i, o or l.
#   3. Two different non-overlapping pairs ("aabb" yes, "aaaa" no).
# Part two: the next valid password after the one from part one.
# Speed-up: if there is an i, o or l, jump past it at once
# (ghi????? -> ghjaaaaa) instead of incrementing one by one.

FORBIDDEN = "iol"


def increment(password):
    letters = list(password)
    i = len(letters) - 1
    while i >= 0:
        if letters[i] == "z":
            letters[i] = "a"
            i -= 1
        else:
            letters[i] = chr(ord(letters[i]) + 1)
            break
    return "".join(letters)


def skip_forbidden(password):
    for i, c in enumerate(password):
        if c in FORBIDDEN:
            return password[:i] + chr(ord(c) + 1) + "a" * (len(password) - i - 1)
    return password


def has_straight(password):
    return any(
        ord(a) + 1 == ord(b) and ord(b) + 1 == ord(c)
        for a, b, c in zip(password, password[1:], password[2:])
    )


def has_no_forbidden(password):
    return not any(c in FORBIDDEN for c in password)


def has_two_different_pairs(password):
    pairs = set()
    i = 0
    while i < len(password) - 1:
        if password[i] == password[i + 1]:
            pairs.add(password[i])
            i += 2  # skip the pair so the next one can't overlap
        else:
            i += 1
    return len(pairs) >= 2


def is_valid(password):
    return (
        has_straight(password)
        and has_no_forbidden(password)
        and has_two_different_pairs(password)
    )


def next_password(password):
    password = skip_forbidden(increment(password))
    while not is_valid(password):
        password = skip_forbidden(increment(password))
    return password


if __name__ == "__main__":
    with open("data.in") as f:
        password = f.read().strip()
    first = next_password(password)
    print("Part one - next password:", first)
    print("Part two - next password:", next_password(first))
