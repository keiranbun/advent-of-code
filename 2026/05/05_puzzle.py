from itertools import product

from advent_of_code import printQuestion, splitDataLine

exampleFile = "./data/example.txt"
puzzleFile = "./data/puzzle.txt"

printQuestion("05")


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


example()
partOne()
