# Each line defines one wire: "<expression> -> <wire>".
# Expressions: VALUE, NOT X, X AND Y, X OR Y, X LSHIFT N, X RSHIFT N,
# where each operand is a number or another wire.
# Lines are NOT in order: a wire is computed on demand from its inputs,
# and every computed value is cached so each wire is solved only once.
# Signals are 16-bit (0..65535), so results are masked with 0xFFFF.

MASK = 0xFFFF

OPERATIONS = {
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "LSHIFT": lambda a, b: (a << b) & MASK,
    "RSHIFT": lambda a, b: a >> b,
}


def parse(data):
    circuit = {}
    for line in data.splitlines():
        if not line.strip():
            continue
        expression, wire = line.split(" -> ")
        circuit[wire.strip()] = expression.split()
    return circuit


def signal(circuit, wire, cache=None):
    if cache is None:
        cache = {}

    def value_of(operand):
        if operand.isdigit():
            return int(operand)
        return signal(circuit, operand, cache)

    if wire in cache:
        return cache[wire]

    tokens = circuit[wire]
    if len(tokens) == 1:
        result = value_of(tokens[0])
    elif tokens[0] == "NOT":
        result = ~value_of(tokens[1]) & MASK
    else:
        left, op, right = tokens
        result = OPERATIONS[op](value_of(left), value_of(right))

    cache[wire] = result
    return result


def override(circuit, wire, value):
    # Returns a copy, so the original circuit is left untouched.
    new_circuit = dict(circuit)
    new_circuit[wire] = [str(value)]
    return new_circuit


def part_one(circuit):
    return signal(circuit, "a")


def part_two(circuit):
    a = part_one(circuit)
    # signal() starts with an empty cache, so every wire is reset.
    return signal(override(circuit, "b", a), "a")


if __name__ == "__main__":
    with open("data.in") as f:
        circuit = parse(f.read())
    print("Part one - signal on wire a:", part_one(circuit))
    print("Part two - signal on wire a:", part_two(circuit))
