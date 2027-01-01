safe_position = 50
zeros = 0
input = []

def turn_right(n):
    global safe_position, zeros
    clicks = n
    while clicks > 0:
        if safe_position == 99:
            safe_position = 0
            clicks -= 1
            zeros += 1
        else:
            safe_position += 1
            clicks -= 1


def turn_left(n):
    global safe_position, zeros
    clicks = n
    while clicks > 0:
        if safe_position == 1:
            safe_position -= 1
            clicks -= 1
            zeros += 1
        elif safe_position == 0:
            safe_position = 99
            clicks -=1
        else:
            safe_position -= 1
            clicks -= 1


with open('input.txt', 'r') as f:
    for line in f:
        input.append(line.strip())

for i in input:
    if i.__contains__('L'):
        turn_left(int(i[1:]))
    elif i.__contains__('R'):
        turn_right(int(i[1:]))

print(zeros)
