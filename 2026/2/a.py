def generate_waypoints():
    while True:
        yield "o"
        yield "y"
        yield "g"
        yield "b"
        yield "v"
        yield "r"


moves = 0
waypoints = generate_waypoints()

with open("data.in") as fh:
    for char in fh.readline().strip():
        move = 1
        while char != next(waypoints):
            move += 1
        moves += move


print(moves)
