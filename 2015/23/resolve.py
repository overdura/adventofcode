# Tiny computer with registers a and b (start at 0, never negative).
# A program counter (pc) says which instruction runs next:
#   hlf r      r = r // 2 (integer half), next
#   tpl r      r = r * 3, next
#   inc r      r = r + 1, next
#   jmp off    jump off instructions away (can be negative)
#   jie r, off jump if r is EVEN (0 is even)
#   jio r, off jump if r is exactly ONE (not "odd")
# Part two: same program, but register a starts at 1.
# The program ends when pc points outside the program, before the first
# instruction or after the last one.


def parse(data):
    program = []
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        op, args = line.split(" ", 1)
        program.append((op, [a.strip() for a in args.split(",")]))
    return program


def run(program, a=0, b=0):
    registers = {"a": a, "b": b}
    pc = 0
    while 0 <= pc < len(program):
        op, args = program[pc]
        if op == "hlf":
            registers[args[0]] //= 2
            pc += 1
        elif op == "tpl":
            registers[args[0]] *= 3
            pc += 1
        elif op == "inc":
            registers[args[0]] += 1
            pc += 1
        elif op == "jmp":
            pc += int(args[0])
        elif op == "jie":
            pc += int(args[1]) if registers[args[0]] % 2 == 0 else 1
        elif op == "jio":
            pc += int(args[1]) if registers[args[0]] == 1 else 1
        else:
            raise ValueError(f"Unknown instruction {op!r} at line {pc + 1}")
    return registers


def part_one(program):
    return run(program)["b"]



def part_two(program):
    return run(program, a=1)["b"]


if __name__ == "__main__":
    with open("data.in") as f:
        program = parse(f.read())
    print("Part one - register b:", part_one(program))
    print("Part two - register b (a starts at 1):", part_two(program))
