# Santa starts at (0, 0) and delivers a present there before moving.
# x grows to the east, y grows to the north.
# Unexpected characters (anything other than ^ v > <) are ignored.

DIRECTIONS = {"^": (0, 1), "v": (0, -1), ">": (1, 0), "<": (-1, 0)}


def parse(data):
    moves = [DIRECTIONS[c] for c in data if c in DIRECTIONS]
    ignored = len(data) - len(moves)
    if ignored:
        print(f"Warning: {ignored} unexpected characters ignored")
    return moves


def deliver(moves):
    x, y = 0, 0
    presents = {(x, y): 1}
    for dx, dy in moves:
        x, y = x + dx, y + dy
        presents[(x, y)] = presents.get((x, y), 0) + 1
    return presents


def part_one(moves):
    return len(deliver(moves))


def part_two(moves):
    santa = deliver(moves[0::2])
    robo_santa = deliver(moves[1::2])
    return len(santa.keys() | robo_santa.keys())


if __name__ == "__main__":
    with open("data.in") as f:
        moves = parse(f.read())
    print("Part one - houses with at least one present:", part_one(moves))
    print("Part two - houses with at least one present:", part_two(moves))
