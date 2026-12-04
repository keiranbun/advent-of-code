from advent_of_code import printQuestion, storeDataSplit, stringToArray

testFile = "./data/02_test_data.txt"
inputFile = "./data/02_puzzle_input.txt"

printQuestion("02")


def exampleQuestion():
    data = storeDataSplit(testFile)
    del data[-1]
    waypoints = stringToArray("oygbvr")

    index = 0
    dataIndex = 0
    distance = 1

    while dataIndex < len(data):
        currentWaypoint = waypoints[index]
        currentProgram = data[dataIndex]

        if currentWaypoint == currentProgram:
            dataIndex = dataIndex + 1
            if dataIndex < len(data):
                distance = distance + 1
        else:
            distance = distance + 1

        index = (index + 1) % len(waypoints)

    print(distance)


def partOne():
    data = storeDataSplit(inputFile)
    del data[-1]
    waypoints = stringToArray("oygbvr")

    index = 0
    dataIndex = 0
    distance = 1

    while dataIndex < len(data):
        currentWaypoint = waypoints[index]
        currentProgram = data[dataIndex]

        if currentWaypoint == currentProgram:
            dataIndex = dataIndex + 1
            if dataIndex < len(data):
                distance = distance + 1
        else:
            distance = distance + 1

        index = (index + 1) % len(waypoints)

    print(f"Part One: {distance}")


def partTwo():
    data = storeDataSplit(inputFile)
    del data[-1]

    r = []
    v = []
    b = []
    g = []
    y = []
    o = []

    for value in data:
        match value:
            case "r":
                r.append(value)
            case "v":
                v.append(value)
            case "b":
                b.append(value)
            case "g":
                g.append(value)
            case "y":
                y.append(value)
            case "o":
                o.append(value)

    combined = r + v + b + g + y + o

    waypoints = stringToArray("oygbvr")

    index = 0
    dataIndex = 0
    distance = 1

    while dataIndex < len(combined):
        currentWaypoint = waypoints[index]
        currentProgram = combined[dataIndex]

        if currentWaypoint == currentProgram:
            dataIndex = dataIndex + 1
            if dataIndex < len(data):
                distance = distance + 1
        else:
            distance = distance + 1

        index = (index + 1) % len(waypoints)

    print(f"Part One: {distance}")


partOne()
partTwo()
