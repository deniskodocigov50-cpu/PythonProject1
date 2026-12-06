import csv
with open("data.csv", "r", encoding='utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

data = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
with open("output.csv", "w", newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data)

import json
with open("example.json", mode = "r", encoding='utf-8') as file:
    data = json.load(file)
    print(data)

data = {
    "a": "1, 2, 3]",
    "b": 4,
}

json_string = json.dumps(data, indent = 4)
print(json_string)