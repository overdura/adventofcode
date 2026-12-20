# The infinite paper is filled diagonal by diagonal (bottom-left to
# top-right). Each code depends only on the previous one in that order:
#   next = previous * 252533 % 33554393, starting from 20151125.
# Step 1: turn number of (row, col): diagonal d = row + col - 1, there are
#         d * (d - 1) / 2 cells before it, and col is the place inside it.
# Step 2: apply the rule (turn - 1) times. Instead of a loop of millions of
#         steps, pow(a, n, m) computes a**n % m directly (same result).

import re

FIRST = 20151125
FACTOR = 252533
MODULUS = 33554393


def parse(data):
    row, col = (int(n) for n in re.findall(r"\d+", data))
    return row, col


def turn(row, col):
    d = row + col - 1
    return d * (d - 1) // 2 + col


def code_at(row, col):
    return FIRST * pow(FACTOR, turn(row, col) - 1, MODULUS) % MODULUS


def code_at_slow(row, col):
    code = FIRST
    for _ in range(turn(row, col) - 1):
        code = code * FACTOR % MODULUS
    return code


def part_one(row, col):
    return code_at(row, col)


if __name__ == "__main__":
    with open("data.in") as f:
        row, col = parse(f.read())
    print("Part one - code:", part_one(row, col))
