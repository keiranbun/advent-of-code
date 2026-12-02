from advent_of_code import printQuestion, storeData

testFile = "./data/01_test_data.txt"
inputFile = "./data/01_puzzle_input.txt"

printQuestion("01")
test = storeData(inputFile)

value_dict = {}
for value in test:
    if value in value_dict:
        value_dict[value] += 1
    else:
        value_dict[value] = 1

top_values = dict(
    sorted(value_dict.items(), key=lambda item: item[1], reverse=True)[:3]
)
low_values = dict(sorted(value_dict.items(), key=lambda item: item[1])[:3])

top_keys = list(top_values.keys())
bottom_keys = list(low_values.keys())

most_common_total = 1
for i in top_keys:
    most_common_total = most_common_total * int(i)

least_common_total = 1
for i in bottom_keys:
    least_common_total = least_common_total * int(i)

print(f"Top 3 - Most Common Multiplied = {most_common_total}")
print(f"Low 3 - Least Common Multiplied = {least_common_total}")
