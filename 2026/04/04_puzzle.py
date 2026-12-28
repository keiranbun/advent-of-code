from advent_of_code import printQuestion, storeData, storeDataAsList

exampleFile = "./data/example.txt"
puzzleFile = "./data/puzzle.txt"

printQuestion("04")


def part_one():
    file = storeData(puzzleFile)
    total = 0

    for line in file:
        total = total + find_sequence(line)

    print(f"Part One: {total}")


def part_two():
    barcode = storeDataAsList(puzzleFile)

    shortest = find_sequence(barcode)
    print(f"Part Two: {shortest}")


def find_sequence(line):
    question = "?"
    n = len(line)

    for length in range(1, n + 1):
        valid = True

        for x in range(length):
            group = line[x::length]

            target = question
            for char in group:
                if char != question:
                    target = char
                    break

            for char in group:
                if char != question and char != target:
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return length

    return n


part_one()
part_two()
