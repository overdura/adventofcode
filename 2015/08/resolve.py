# Each line is a string literal wrapped in double quotes.
# Code length: characters as written. Memory length: characters it represents.
# Escapes (each one is 1 character in memory): \\  \"  \xHH (two hex digits).
# The string is read left to right, so in "\\x27" the \\ is consumed first
# and "x27" are three normal characters (4 in memory, not 1).
# Part two: encode each literal again: every " and \ gets a \ in front,
# and the result is wrapped in new double quotes.
# Lines are stripped; data.in has no spaces inside the strings (checked).
# Assumes well-formed input: no trailing "\", "\x" always followed by two
# hex digits, and no escapes other than \\, \" and \x.


def parse(data):
    return [line.strip() for line in data.splitlines() if line.strip()]


def memory_length(literal):
    inner = literal[1:-1]  # drop the surrounding quotes
    count = 0
    i = 0
    while i < len(inner):
        if inner[i] == "\\":
            if inner[i + 1] == "x":
                i += 4  # \xHH
            else:
                i += 2  # \\ or \"
        else:
            i += 1
        count += 1
    return count


def encode(literal):
    escaped = literal.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def part_one(literals):
    return sum(len(s) - memory_length(s) for s in literals)


def part_two(literals):
    return sum(len(encode(s)) - len(s) for s in literals)


if __name__ == "__main__":
    with open("data.in") as f:
        literals = parse(f.read())
    print("Part one - code minus memory:", part_one(literals))
    print("Part two - encoded minus code:", part_two(literals))
