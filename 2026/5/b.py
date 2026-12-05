from collections import deque

displays = set()

with open("data.in") as fh:
    buttons = fh.readline().strip().split()


def apply(button, display):
    # print(button, display, end="")

    button = button[1:-1]

    match button:
        case "oct":
            number = int(display)
            display = oct(number)[2:]
        case "bksp":
            display = display[:-1]
            if not display:
                display = "0"
        case _ if button.startswith("*"):
            display = str(int(display) * int(button[1:]))
        case _ if button.startswith("/"):
            display = str(int(display) // int(button[1:]))
        case _ if "->" in button:
            a, b = button.split("->")
            display = display.replace(a, b)
        case _:
            display += button
            display = str(int(display))

    # print(f" -> {display}")

    return display


displays = {"0"}
candidates = deque(["0"])


while candidates:
    display = candidates.pop()

    for button in buttons:
        new_display = apply(button, display)

        if new_display not in displays and len(new_display) <= 4:
            displays.add(new_display)
            candidates.append(new_display)


print(sum(map(int, displays)))
