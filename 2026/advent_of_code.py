# export PYTHONPATH="/home/keiran/git/advent-of-code/2026"

# ANSI Escape Codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"


def printQuestion(question):
    print(f"{GREEN}--------------------")
    print(f"    Question {question}")
    print(f"--------------------{RESET}")


def printData(data):
    with open(data) as file:
        for line in file:
            print(line.strip())


def storeData(data):
    dataList = []

    with open(data) as file:
        for line in file:
            dataList.append(line.strip())

    return dataList


def splitDataLine(data):
    dataList = []

    with open(data) as file:
        for line in file:
            dataList.append(line.strip())

    data = dataList[0]

    removeLeftBracket = data.replace("[", "")
    removeRightBracket = removeLeftBracket.replace("]", "")

    data = removeRightBracket

    return data.split()


def storeDataAsList(data):
    dataList = []

    with open(data) as file:
        for line in file:
            dataList.extend(line.split())

    return "".join(dataList)


def storeArrayData(data):
    with open(data) as file:
        grid = [list(line.strip()) for line in file]

        return grid


def storeDataSplit(data):
    dataList = []

    with open(data) as file:
        for line in file:
            for value in line:
                dataList.append(value.strip())

    return dataList


def stringToArray(string):
    return list(string)
