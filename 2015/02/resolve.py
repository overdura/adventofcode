# Each line is a present's dimensions as "LxWxH" (positive integers assumed).
# Blank or malformed lines are ignored, with a single warning at the end.


def parse(data):
    presents = []
    ignored = 0
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("x")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            ignored += 1
            continue
        presents.append(tuple(int(p) for p in parts))
    if ignored:
        print(f"Warning: {ignored} malformed lines ignored")
    return presents


def paper_needed(l, w, h):
    sides = [l * w, w * h, h * l]
    return 2 * sum(sides) + min(sides)


def ribbon_needed(l, w, h):
    perimeters = [2 * (l + w), 2 * (w + h), 2 * (h + l)]
    return min(perimeters) + l * w * h


def part_one(presents):
    return sum(paper_needed(l, w, h) for l, w, h in presents)


def part_two(presents):
    return sum(ribbon_needed(l, w, h) for l, w, h in presents)


if __name__ == "__main__":
    with open("data.in") as f:
        presents = parse(f.read())
    print("Part one - total wrapping paper:", part_one(presents))
    print("Part two - total ribbon:", part_two(presents))
