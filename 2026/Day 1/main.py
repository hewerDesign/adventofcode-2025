from collections import Counter

with open("2026/Day 1/input.txt", "r") as file:
    data = file.read().strip().splitlines()

most_common = Counter(data).most_common(3)
print(most_common)

multiplied = int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])
print(multiplied)
