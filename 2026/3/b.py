max_x, max_y = 0, 0
trees = set()
field = set()

with open("data.in") as fh:
    for y, line in enumerate(fh.readlines()):
        max_y = max(y, max_y)

        for x, char in enumerate(line):
            max_x = max(x, max_x)

            match char:
                case "#":
                    trees.add((x, y))
                case ".":
                    field.add((x, y))

def square_points(point, a, b):
    x, y = point

    yield (x + a, y + b)
    yield (x + a - b, y + a + b)
    yield (x - b, y + a)

number_of_squares = 0

for tree in trees:
    x, y = tree
    for a in range(1, max_x - x):
        for b in range(0, max_y - y):
            if all(point in trees for point in square_points(tree, a, b)):
                number_of_squares += 1

print(number_of_squares)
