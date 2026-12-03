colors = ["r", "o", "y", "g", "b", "v"]
chars = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
program = "rybryb"
distance = 0
current_index = 5

for char in program:
    chars[char] += 1

print(chars)

for c in colors:
    if not chars[c] == 0:
        distance += (chars[c] - 1) * 6

while current_index > 0:
    steps = 5
    if chars[colors[current_index]] == 0:
        steps -= 1
        current_index -=1
    current_index -=1
    distance += steps

print(distance)
            
