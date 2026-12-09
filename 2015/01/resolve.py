# Version B: count unexpected characters and warn once at the end


def resolve(data):
    floor = 0
    ignored = 0
    for c in data:
        if c == "(":
            floor += 1
        elif c == ")":
            floor -= 1
        else:
            ignored += 1
    if ignored:
        print(f"Warning: {ignored} unexpected characters ignored")
    return floor


if __name__ == "__main__":
    with open("data.in") as f:
        data = f.read()
    print("Final floor:", resolve(data))
