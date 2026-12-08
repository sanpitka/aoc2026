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

def find_corners(x, y, edge, angle):
    corners = [[x, y]]
    x1 = x + angle
    y1 = y + (edge - angle)
    x2 = x1 - (edge - angle)
    y2 = y1 + angle
    x3 = x - (edge - angle)
    y3 = y + angle
    corners.append([x1, y1])
    corners.append([x2, y2])
    corners.append([x3, y3])
    return corners

def check_corners(corners):
    for corner in corners:
        if any(c > last_pos - 1 or c < 0 for c in corner):
            return False
    return all(forest[y][x] == "#" for x, y in corners)
    

for y in range(len(forest) - 1):
    for x in range(len(forest[0]) - 1):
        if forest[y][x] == '#':
            for edge in range(1, last_pos):
                angle = edge
                while angle > 0:
                    corners = find_corners(x, y, edge, angle)
                    if check_corners(corners):
                        squares += 1
                    angle -= 1

print(squares)
        
