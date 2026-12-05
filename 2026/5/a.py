from itertools import product

numbers = set()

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

for a, b, c in product(buttons, repeat=3):
    # print()
    # print(a, b, c)
    # print()

    display = "0"

    display = apply(a, display)
    numbers.add(int(display))

    display = apply(b, display)
    numbers.add(int(display))

    display = apply(c, display)
    numbers.add(int(display))

    # print('---')

# for number in sorted(numbers):
#     print(number)


# print()
print(sum(numbers))
