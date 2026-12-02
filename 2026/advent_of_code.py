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
