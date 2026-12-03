forest = []
squares = 0

with open("forest.txt") as f:
    for row in f:
        forest_row = []
        for char in row:
            if not char == "\n":
                forest_row.append(char)
        forest.append(forest_row)

last_pos = len(forest) if len(forest) < len(forest[0]) else len(forest[0])

for x in range(len(forest[0]) - 1):
    for y in range(len(forest) - 1):
        if forest[x][y] == '#':
            edge = 0
            while True:
                edge += 1
                if x + edge == last_pos or y + edge == last_pos:
                    break
                if forest[x][y + edge] == '#' and forest[x + edge][y] == '#' and forest[x + edge][y + edge] == '#':
                    squares += 1

print(squares)
        
