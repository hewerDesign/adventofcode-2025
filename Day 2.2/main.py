solution = 0
list1 = []
list2 = []

def check_repetition(n):
    s = str(n)
    length = len(s)

    for size in range(1, length // 2 + 1):
        if length % size != 0:
            continue

        block = s[:size]
        if block * (length // size) == s:
            return True

    return False




with open("input.txt", "r") as file:
    for i in file:
        items_split = i.split(",")
        for j in items_split:
            list1.append(int(j.split("-")[0]))
            list2.append(int(j.split("-")[1]))

print(list1)
print(list2)


for start, end in zip(list1, list2):
    for n in range(start, end):
        if check_repetition(n):
            solution += n


print(solution)
