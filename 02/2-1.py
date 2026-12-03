colors = ["r", "o", "y", "g", "b", "v"]
chars = []
distance = -1
color = -1

with open("program.txt") as p:
    for text in p:
        chars = list(text)

chars.pop()

for c in chars:
    while True:
        color += 1
        distance += 1
        if color > 5:
            color = 0
        if c == colors[color]:
            break

print(distance)
            
