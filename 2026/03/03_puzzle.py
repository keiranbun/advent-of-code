from advent_of_code import printQuestion, storeArrayData

exampleFile = "./data/example.txt"
puzzleFile = "./data/puzzle.txt"

printQuestion("03")


def partOne():
    grid = storeArrayData(puzzleFile)

    tree = "#"
    steps = 0
    squares = 0

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == tree and c + 1 < len(grid[c]):
                for v in range(c + 1, len(grid[c])):
                    steps = 0

                    # find another tree in row and keep step value
                    if grid[r][v] == tree:
                        steps = v - c

                        # find if it makes a square
                        if (
                            r + steps < len(grid)
                            and c + steps < len(grid[c])
                            and grid[r][c] == tree
                            and grid[r][c + steps] == tree
                            and grid[r + steps][c] == tree
                            and grid[r + steps][c + steps] == tree
                        ):
                            squares = squares + 1

    print(f"Part One: {squares}")


def partTwo():
    grid = storeArrayData(puzzleFile)

    tree = "#"
    steps = 0
    squares = 0

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == tree and c + 1 < len(grid[c]):
                for v in range(c + 1, len(grid[c])):
                    steps = 0

                    # find another tree in row and keep step value
                    if grid[r][v] == tree:
                        steps = v - c

                        # find if it makes a square
                        if (
                            r + steps < len(grid)
                            and c + steps < len(grid[c])
                            and grid[r][c] == tree
                            and grid[r][c + steps] == tree
                            and grid[r + steps][c] == tree
                            and grid[r + steps][c + steps] == tree
                        ):
                            squares = squares + 1

                # tilted squares
                for r2 in range(r + 1, len(grid[r])):
                    for c2 in range(c + 1, len(grid[c])):
                        if grid[r2][c2] == tree:
                            dr = r2 - r
                            dc = c2 - c

                            r3, c3 = r + dc, c - dr
                            r4, c4 = r2 + dc, c2 - dr

                            if (
                                0 <= r3 < len(grid[r])
                                and 0 <= c3 < len(grid[c])
                                and 0 <= r4 < len(grid[r])
                                and 0 <= c4 < len(grid[c])
                                and grid[r3][c3] == tree
                                and grid[r4][c4] == tree
                            ):
                                squares = squares + 1

    print(f"Part Two: {squares}")


partOne()
partTwo()
