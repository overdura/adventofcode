# Find the lowest positive number that, appended to the secret key,
# gives an MD5 hash (in hex) starting with at least N zeroes.
# Part one: 5 zeroes. Part two: 6 zeroes.
# Gives up after MAX_ATTEMPTS to avoid looping forever.

from hashlib import md5

MAX_ATTEMPTS = 100_000_000


def mine(key, zeroes=5, max_attempts=MAX_ATTEMPTS):
    prefix = "0" * zeroes
    for number in range(1, max_attempts + 1):
        digest = md5(f"{key}{number}".encode()).hexdigest()
        if digest.startswith(prefix):
            return number
    return None


def report(part, result):
    if result is None:
        print(f"Part {part} - no AdventCoin found in {MAX_ATTEMPTS} attempts")
    else:
        print(f"Part {part} - lowest number:", result)


if __name__ == "__main__":
    with open("data.in") as f:
        key = f.read().strip()
    report("one", mine(key, zeroes=5))
    report("two", mine(key, zeroes=6))
