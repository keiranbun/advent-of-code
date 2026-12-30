from collections import deque
from itertools import product
from queue import Empty

from advent_of_code import printQuestion, splitDataLine

exampleFile = "./data/example.txt"
puzzleFile = "./data/puzzle.txt"

printQuestion("05")

MAX_VALUE = 9999


def pressButton(total: int, button: str) -> int:
    if button.startswith("*"):
        button = button[1:]
        return total * int(button)
    if button.startswith("/"):
        button = button[1:]
        return total // int(button)
    if "->" in button:
        old, new = button.split("->")
        return int(str(total).replace(old, new) or 0)
    if button == "oct":
        return int(oct(total).removeprefix("0o"))
    if button == "bksp":
        return int(str(total)[:-1] or 0)

    return int(f"{total}{button}")


def pressButtonPartTwo(total: int, button: str) -> int:
    if button.startswith("*"):
        button = button[1:]
        value = total * int(button)
    elif button.startswith("/"):
        button = button[1:]
        value = total // int(button)
    elif "->" in button:
        old, new = button.split("->")
        value = int(str(total).replace(old, new) or 0)
    elif button == "oct":
        value = int(oct(total).removeprefix("0o"))
    elif button == "bksp":
        value = int(str(total)[:-1] or 0)
    else:
        value = int(f"{total}{button}")

    if value > MAX_VALUE:
        return total
    else:
        return value


def returnGrandTotal(array) -> int:
    # sum of all of these numbers (counting each distinct number only once)
    distinct = list(dict.fromkeys(array))

    grandTotal = 0
    for value in distinct:
        grandTotal = grandTotal + value

    return grandTotal


def example():
    file = splitDataLine(exampleFile)
    print(file)

    # button presses
    oneButton = list(product(file, repeat=1))
    twoButton = list(product(file, repeat=2))
    threeButton = list(product(file, repeat=3))

    allButtons = oneButton + twoButton + threeButton

    totalList = [0]  # add 0 for no button pushed

    for seq in allButtons:
        total = 0
        for button in seq:
            total = pressButton(total, button)
        totalList.append(total)

    print(f"Example: {returnGrandTotal(totalList)}")


def partOne():
    file = splitDataLine(puzzleFile)

    # button presses
    oneButton = list(product(file, repeat=1))
    twoButton = list(product(file, repeat=2))
    threeButton = list(product(file, repeat=3))

    allButtons = oneButton + twoButton + threeButton

    totalList = [0]  # add 0 for no button pushed

    for seq in allButtons:
        total = 0
        for button in seq:
            total = pressButton(total, button)
        totalList.append(total)

    print(f"Part One: {returnGrandTotal(totalList)}")


def partTwo():
    file = splitDataLine(puzzleFile)

    seen: set[int] = {0}
    queue: deque[int] = deque([0])

    while queue:
        current = queue.popleft()

        for button in file:
            next_val = pressButtonPartTwo(current, button)
            if next_val is None or next_val in seen:
                continue

            seen.add(next_val)
            queue.append(next_val)

    print(f"Part Two: {sum(seen)}")


example()
partOne()
partTwo()
