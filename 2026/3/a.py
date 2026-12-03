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

def square_points(point, d):
    x, y = point

    yield (x + d, y)
    yield (x, y + d)
    yield (x + d, y + d)

number_of_squares = 0

for tree in trees:
    x, y = tree
    for d in range(1, max_x - x):
        if all(point in trees for point in square_points(tree, d)):
            number_of_squares += 1

print(number_of_squares)
