# 1000x1000 grid of lights (0..999 on each axis), all off at the start.
# Each line: "<action> x1,y1 through x2,y2", action = turn on | turn off | toggle.
# Ranges are inclusive on both ends. First corner is always the smaller one
# (checked: data.in has 300 lines and all of them follow this).
# Malformed lines are ignored, with a single warning at the end.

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


def apply(instructions):
    grid = [[False] * SIZE for _ in range(SIZE)]
    for action, x1, y1, x2, y2 in instructions:
        for x in range(x1, x2 + 1):
            row = grid[x]
            for y in range(y1, y2 + 1):
                if action == "turnon":
                    row[y] = True
                elif action == "turnoff":
                    row[y] = False
                else:
                    row[y] = not row[y]
    return grid


def part_one(instructions):
    return sum(sum(row) for row in apply(instructions))


if __name__ == "__main__":
    with open("data.in") as f:
        instructions = parse(f.read())
    print("Part one - lights on:", part_one(instructions))
