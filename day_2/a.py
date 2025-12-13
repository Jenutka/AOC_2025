data = open("input", "r")

f = data.read()


ranges = f.split(",")

series = []

invalid = 0

for r in ranges:
    series.append([int(x) for x in r.split("-")])

for numbers in series:
    for number in range(numbers[0], numbers[1] + 1):
        str_number = str(number)
        q, r = divmod(len(str_number), 2)
        first, second = str_number[: q + r], str_number[q + r :]
        if first == second:
            invalid += int(number)
        else:
            continue

print(invalid)
