# Seat everyone at a round table to maximise total happiness.
# Each line: "<A> would gain|lose <N> happiness units by sitting next to <B>."
# gain = +N, lose = -N. Happiness is NOT symmetric: A next to B adds
# happiness[(A, B)] + happiness[(B, A)].
# Round table: N people -> N pairs of neighbours (the last sits next to the first).
# Brute force over every order (permutations), like day 9.
# Part two: add "Me" with 0 happiness both ways with everyone.
# data.in has 8 people and all 56 ordered pairs (checked).

import re
from itertools import permutations

LINE = re.compile(r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.")


def parse(data):
    happiness = {}
    people = set()
    for line in data.splitlines():
        match = LINE.match(line.strip())
        if not match:
            continue
        person, verb, amount, neighbour = match.groups()
        value = int(amount) if verb == "gain" else -int(amount)
        happiness[(person, neighbour)] = value
        people.update((person, neighbour))
    return people, happiness


def table_happiness(order, happiness):
    neighbours = zip(order, order[1:] + order[:1])  # last one sits next to the first
    return sum(happiness[(a, b)] + happiness[(b, a)] for a, b in neighbours)


def best_happiness(people, happiness):
    return max(table_happiness(order, happiness) for order in permutations(people))


def add_guest(people, happiness, guest="Me"):
    # Returns copies, so part one's data is left untouched.
    new_happiness = dict(happiness)
    for person in people:
        new_happiness[(guest, person)] = 0
        new_happiness[(person, guest)] = 0
    return people | {guest}, new_happiness


def part_one(people, happiness):
    return best_happiness(people, happiness)


def part_two(people, happiness):
    return best_happiness(*add_guest(people, happiness))


if __name__ == "__main__":
    with open("data.in") as f:
        people, happiness = parse(f.read())
    print("Part one - best total happiness:", part_one(people, happiness))
    print("Part two - best total happiness with me:", part_two(people, happiness))
