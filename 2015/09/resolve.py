# Each line: "<from> to <to> = <distance>". Distances work both ways.
# Visit every place exactly once, starting and ending anywhere.
# Brute force: try every order of the places (permutations) and keep the
# shortest. data.in has 8 places -> 8! = 40320 routes, which is instant.
# A route with N places has N - 1 legs (it does not return to the start).
# Assumes every pair of places has a distance (checked: 8 places, 28 pairs).

from itertools import permutations


def parse(data):
    distances = {}
    places = set()
    for line in data.splitlines():
        if not line.strip():
            continue
        route, distance = line.split(" = ")
        a, b = route.split(" to ")
        distances[(a, b)] = int(distance)
        distances[(b, a)] = int(distance)
        places.update((a, b))
    return places, distances


def route_length(route, distances):
    return sum(distances[(a, b)] for a, b in zip(route, route[1:]))


def all_route_lengths(places, distances):
    return [route_length(route, distances) for route in permutations(places)]


def part_one(places, distances):
    return min(all_route_lengths(places, distances))


def part_two(places, distances):
    return max(all_route_lengths(places, distances))


if __name__ == "__main__":
    with open("data.in") as f:
        places, distances = parse(f.read())
    print("Part one - shortest route:", part_one(places, distances))
    print("Part two - longest route:", part_two(places, distances))
