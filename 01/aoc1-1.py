numbers = {}

with open("numbers.txt") as n:
    for rivi in n:
        rivi = rivi.strip()
        if rivi in numbers:
            numbers[rivi] += 1
        else:
            numbers[rivi] = 1

sorted_numbers = dict(sorted(
    numbers.items(),
    key=lambda item: item[1],
    reverse=True
    )
)

numbers_multiplied = 1

for number in list(sorted_numbers)[:3]:
    numbers_multiplied *= int(number)

print(numbers_multiplied)
