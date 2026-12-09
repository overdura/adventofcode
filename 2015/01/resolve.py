# Unexpected characters (anything other than "(" or ")") are ignored:
# they don't move the floor and don't count as a position.

MOVES = {"(": 1, ")": -1}


def parse(data):
    moves = [MOVES[c] for c in data if c in MOVES]
    ignored = len(data) - len(moves)
    if ignored:
        print(f"Warning: {ignored} unexpected characters ignored")
    return moves


def part_one(moves):
    return sum(moves)


def part_two(moves):
    floor = 0
    for position, move in enumerate(moves, start=1):
        floor += move
        if floor == -1:
            return position
    return None


if __name__ == "__main__":
    with open("data.in") as f:
        moves = parse(f.read())
    print("Part one - final floor:", part_one(moves))
    basement = part_two(moves)
    if basement is None:
        print("Part two - never enters the basement")
    else:
        print("Part two - first basement position:", basement)
