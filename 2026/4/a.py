from itertools import cycle, product

source = "roygbv"

perms = {}
for i in range(1, 10):
    perms[i] = list(product(source, repeat=i))

# print(('b', 'b', 'b', 'v') in perms[4])

def can_produce(perm, line):
    perm = cycle(perm)

    for x, y in zip(perm, line):
        if y not in ['?', x]:
            return False

    return True


def solve(line):
    for i in range(1, 10):
        for perm in perms[i]:
            if can_produce(perm, line):
                return i

    print(line)

result = 0

with open("data.in") as fh:
    for line in fh.readlines():
        result += solve(line.strip())

print(result)