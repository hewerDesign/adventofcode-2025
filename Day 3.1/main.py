input = []
jolts = []

with open('input.txt', 'r') as file:
    for line in file:
        input.append(line.strip())


def combined_digits(n):
    s = str(n)
    digits = list(map(int, s))

    # 1. First digit: largest digit except the final one
    first_pool = digits[:-1]
    first = max(first_pool)

    # Find the index of the FIRST occurrence of that digit
    first_index = first_pool.index(first)

    # 2. Second digit: largest digit AFTER the first digit's position
    second_pool = digits[first_index + 1:]
    second = max(second_pool)

    # 3. Combine into a new integer
    return int(f"{first}{second}")


numbers = input

for num in numbers:
    jolts.append(combined_digits(num))

total = sum(jolts)

print("Results list:", jolts)
print("Sum:", total)
