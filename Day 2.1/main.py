solution = 0
list1 = []
list2 = []


with open("input.txt", "r") as file:
    for i in file:
        items_split = i.split(",")
        for j in items_split:
            list1.append(int(j.split("-")[0]))
            list2.append(int(j.split("-")[1]))

print(list1)
print(list2)


for idx in range(len(list1)):
    start = list1[idx]
    end = list2[idx]
    
    for n in range(start, end):
        mid = len(str(n)) // 2
        if str(n)[:mid] == str(n)[mid:]:
            solution += n


print(solution)
