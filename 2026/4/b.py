source = "roygbv"

# perms = {}
# for i in range(1, 20):
#     perms[i] = list(product(source, repeat=i))


def can_produce(pattern, line):
    while line:
        chunk = line[:len(pattern)]
        line = line[len(pattern):]

        # print(pattern, chunk, end="")

        new_pattern = ""

        for x, y in zip(pattern, chunk):
            if x == "?":
                if y == "?":
                    new_pattern += "?"
                else:
                    new_pattern += y
            else:
                if y != "?" and y != x:
                    return False
                else:
                    new_pattern += x

        # print(f"-> {new_pattern}")

        pattern = new_pattern

    return True


# print(can_produce("o??v?", "??y"))

def solve(line):
    for i in range(1, len(line)):
        pattern = line[:i]
        rest = line[i:]

        # print(pattern, rest)

        if can_produce(pattern, rest):
            return i

        # print()
        # print()

    return 0



result = 0

with open("data.in") as fh:
    long_line = ""
    for line in fh.readlines():
        long_line += line.strip()

    result += solve(long_line)

print(result)
