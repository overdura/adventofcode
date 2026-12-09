# 1000x1000 grid of lights (0..999 on each axis), all off at the start.
# Each line: "<action> x1,y1 through x2,y2", action = turn on | turn off | toggle.
# Ranges are inclusive on both ends. First corner is always the smaller one
# (checked: data.in has 300 lines and all of them follow this).
# Malformed lines are ignored, with a single warning at the end.
# Part two: each light has a brightness (starts at 0).
#   turn on +1, turn off -1 (never below 0), toggle +2.

SIZE = 1000
ACTIONS = ("turnon", "turnoff", "toggle")


def parse(data):
    instructions = []
    ignored = 0
    for line in data.splitlines():
        compact = line.replace(" ", "")
        if not compact:
            continue
        action = next((a for a in ACTIONS if compact.startswith(a)), None)
        try:
            start, end = compact[len(action):].split("through")
            x1, y1 = (int(n) for n in start.split(","))
            x2, y2 = (int(n) for n in end.split(","))
        except (TypeError, ValueError):
            ignored += 1
            continue
        instructions.append((action, x1, y1, x2, y2))
    if ignored:
        print(f"Warning: {ignored} malformed lines ignored")
    return instructions


ON_OFF = {
    "turnon": lambda v: True,
    "turnoff": lambda v: False,
    "toggle": lambda v: not v,
}

BRIGHTNESS = {
    "turnon": lambda v: v + 1,
    "turnoff": lambda v: max(v - 1, 0),
    "toggle": lambda v: v + 2,
}


def apply(instructions, rules, initial):
    grid = [[initial] * SIZE for _ in range(SIZE)]
    for action, x1, y1, x2, y2 in instructions:
        change = rules[action]
        for x in range(x1, x2 + 1):
            row = grid[x]
            for y in range(y1, y2 + 1):
                row[y] = change(row[y])
    return grid


def part_one(instructions):
    return sum(sum(row) for row in apply(instructions, ON_OFF, False))


def part_two(instructions):
    return sum(sum(row) for row in apply(instructions, BRIGHTNESS, 0))


if __name__ == "__main__":
    with open("data.in") as f:
        instructions = parse(f.read())
    print("Part one - lights on:", part_one(instructions))
    print("Part two - total brightness:", part_two(instructions))
