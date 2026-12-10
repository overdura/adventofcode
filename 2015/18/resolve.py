# Conway's Game of Life on a 100x100 grid: "#" = on, "." = off.
#   On:  stays on with 2 or 3 neighbours on, otherwise turns off.
#   Off: turns on with exactly 3 neighbours on, otherwise stays off.
# Neighbours = the 8 around (including diagonals). Outside the grid counts as off.
# All lights update at the same time: each step builds a NEW grid from the
# old one, so no light sees a neighbour that already changed in this step.

STEPS = 100
NEIGHBOURS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def parse(data):
    return [[c == "#" for c in line.strip()] for line in data.splitlines() if line.strip()]


def neighbours_on(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    return sum(
        grid[r + dr][c + dc]
        for dr, dc in NEIGHBOURS
        if 0 <= r + dr < rows and 0 <= c + dc < cols
    )


def step(grid):
    new_grid = []
    for r, row in enumerate(grid):
        new_row = []
        for c, on in enumerate(row):
            n = neighbours_on(grid, r, c)
            new_row.append(n in (2, 3) if on else n == 3)
        new_grid.append(new_row)
    return new_grid


def lights_on(grid):
    return sum(sum(row) for row in grid)


def part_one(grid, steps=STEPS):
    for _ in range(steps):
        grid = step(grid)
    return lights_on(grid)


if __name__ == "__main__":
    with open("data.in") as f:
        grid = parse(f.read())
    print("Part one - lights on:", part_one(grid))
