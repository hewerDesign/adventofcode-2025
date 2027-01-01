with open("2026/Day 2/input.txt") as f:
    commands = list(f.read())
print(commands)

pattern = ['r', 'o', 'y', 'g', 'b', 'v'] * 1000
moves = 0
starting_index = 0

for i in commands:
    if i in pattern:
        moves += pattern.index(i) - starting_index
        starting_index = pattern.index(i)

print(moves)
