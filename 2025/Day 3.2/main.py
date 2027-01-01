input = []

with open('input.txt', 'r') as file:
    for line in file:
        input.append(line.strip())


def select_12_digits(n):
    s = str(n)
    digits = list(map(int, s))
    length = len(digits)

    result = []
    last_index = -1  # no digit chosen yet

    for step in range(12):
        ignore_suffix = 11 - step  # 12, 11, ..., 1
        end_index = length - ignore_suffix

        start = last_index + 1
        best_digit = -1
        best_pos = None

        for i in range(start, end_index):
            d = digits[i]
            if d > best_digit:
                best_digit = d
                best_pos = i

        result.append(best_digit)
        last_index = best_pos

    return result


def process_list(numbers):
    results = []

    for num in numbers:
        digits = select_12_digits(num)
        combined = int("".join(map(str, digits)))
        results.append(combined)

    total = sum(results)
    return results, total


results, total = process_list(input)

print("12-digit results:", results)
print("Sum:", total)
