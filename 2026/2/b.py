from collections import Counter


def generate_waypoints():
    while True:
        yield "o"
        yield "y"
        yield "g"
        yield "b"
        yield "v"
        yield "r"


moves = 0
position = "r"


def closest_from_waypoint(position):
    waypoints = generate_waypoints()

    while True:
        if next(waypoints) == position:
            break

    for i in range(1, 7):
        yield i, next(waypoints)


def furtherst_from_waypoint(position):
    return reversed(list(closest_from_waypoint(position)))


with open("data.in") as fh:
    options = Counter(fh.readline().strip())

    while position:
        # print(position, options, end="")

        new_positions = furtherst_from_waypoint(position)
        position = None

        for distance, new_position in new_positions:
            if options[new_position]:
                options[new_position] -= 1
                moves += distance
                position = new_position
                break

        # print(f" -> {new_position}")


print(moves)
