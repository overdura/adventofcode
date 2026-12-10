# Each reindeer flies at <speed> km/s for <fly> seconds, then rests for
# <rest> seconds, and repeats. Race length: 2503 seconds.
# Simulated second by second: each reindeer has a state ("flying" or
# "resting"), the seconds left in that state, and the distance so far.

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


def race(reindeer, seconds):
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
    return {name: s["distance"] for name, s in state.items()}


def part_one(reindeer, seconds=RACE_SECONDS):
    return max(race(reindeer, seconds).values())


if __name__ == "__main__":
    with open("data.in") as f:
        reindeer = parse(f.read())
    print("Part one - winning distance:", part_one(reindeer))
