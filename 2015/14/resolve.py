# Each reindeer flies at <speed> km/s for <fly> seconds, then rests for
# <rest> seconds, and repeats. Race length: 2503 seconds.
# Simulated second by second: each reindeer has a state ("flying" or
# "resting"), the seconds left in that state, and the distance so far.
# Part two: after everyone moves each second, every reindeer in the lead
# (ties included) gets one point. Winner = most points.

import re

RACE_SECONDS = 2503
LINE = re.compile(
    r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\."
)


def parse(data):
    reindeer = {}
    for line in data.splitlines():
        match = LINE.match(line.strip())
        if not match:
            continue
        name, speed, fly, rest = match.groups()
        reindeer[name] = {"speed": int(speed), "fly": int(fly), "rest": int(rest)}
    return reindeer


def simulate(reindeer, seconds):
    """Yields the distance of every reindeer after each second."""
    state = {
        name: {"status": "flying", "left": r["fly"], "distance": 0}
        for name, r in reindeer.items()
    }
    for _ in range(seconds):
        for name, r in reindeer.items():
            s = state[name]
            if s["status"] == "flying":
                s["distance"] += r["speed"]
            s["left"] -= 1
            if s["left"] == 0:
                if s["status"] == "flying":
                    s["status"], s["left"] = "resting", r["rest"]
                else:
                    s["status"], s["left"] = "flying", r["fly"]
        yield {name: s["distance"] for name, s in state.items()}


def race(reindeer, seconds):
    distances = {name: 0 for name in reindeer}
    for distances in simulate(reindeer, seconds):
        pass
    return distances


def points(reindeer, seconds):
    score = {name: 0 for name in reindeer}
    for distances in simulate(reindeer, seconds):
        lead = max(distances.values())
        for name, distance in distances.items():
            if distance == lead:  # ties: every leader gets a point
                score[name] += 1
    return score


def part_one(reindeer, seconds=RACE_SECONDS):
    return max(race(reindeer, seconds).values())


def part_two(reindeer, seconds=RACE_SECONDS):
    return max(points(reindeer, seconds).values())


if __name__ == "__main__":
    with open("data.in") as f:
        reindeer = parse(f.read())
    print("Part one - winning distance:", part_one(reindeer))
    print("Part two - winning points:", part_two(reindeer))
