colors = ["r", "o", "y", "g", "b", "v"]
chars = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
distance = 0
current_index = 5

with open("program.txt") as p:
    for text in p:
        for char in text:
            if not char == "\n":
                chars[char] += 1

if chars["r"] > 0:
    distance = 6

for color in colors:
    while chars[color] > 1:
        distance += 6
        chars[color] -= 1

for c in colors:
    if not chars[c] == 0:
        distance += (chars[c] - 1) * 6

while current_index > 0:
    steps = 5
    while chars[colors[current_index]] == 0:
        steps -= 1
        current_index -=1
    current_index -=1
    distance += steps

print(distance)
