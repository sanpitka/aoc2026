mainboard = []
with open("mainboard.txt") as m:
    for row in m:
        row = row.strip()
        row_list = list(row)
        mainboard.append(row_list)

LAST_Y = len(mainboard) - 1
LAST_X = len(mainboard[0]) - 1

def column_time(trace, row, column):
    time = 0
    if trace == "|":
        time += 2
    elif trace == "-":
        time += 3
    elif trace == "F":
        time += 5
    elif trace == "7":
        time += 7
    elif trace == "L":
        time += 11
    elif trace == "J":
        time += 13
    else:
        return 0
    time *= (row + 1 + column * 1000)
    return time

def count_time(grid):
    total_time = 0
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            time = column_time(column, y, x)
            total_time += time

    print(total_time)

def print_rows(grid):
    for y, row in enumerate(grid):
        print(grid[y])


def find_turns(grid):
    for y, row in enumerate(grid):
        prev_row = grid[y-1] if y > 0 else None
        next_row = grid[y+1] if y < LAST_Y else None
        for x, column in enumerate(row):
            if column == ".":
                up_blocked = y == 0 or prev_row[x] in "LJ#-"
                down_blocked = y == LAST_Y or next_row[x] in "F7#-"
                left_blocked = x == 0 or row[x-1] in "7J#|"
                right_blocked = x == LAST_X or row[x+1] in "LF#|"
                up_open = y > 0 and prev_row[x] in "|7F"
                down_open = y < LAST_Y and next_row[x] in "|LJ"
                left_open = x > 0 and row[x-1] in "-LF"
                right_open = x < LAST_X and row[x+1] in "-7J"

                if (left_open and down_open) or (right_blocked and up_blocked):
                        row[x] = "7"
                elif (left_open and up_open) or (right_blocked and down_blocked):
                        row[x] = "J"
                elif (right_open and down_open) or (left_blocked and up_blocked):
                        row[x] = "F"
                elif (right_open and up_open) or (left_blocked and down_blocked):
                        row[x] = "L"
    return grid
    
def find_verticals(grid):
    for y, row in enumerate(grid):
        prev_row = grid[y-1] if y > 0 else None
        next_row = grid[y+1] if y < LAST_Y else None
        for x, column in enumerate(row):
            if column == ".":
                if y == 0:
                    continue
                elif y == LAST_Y:
                    break
                else:
                    left_blocked = x == 0 or row[x-1] in "7J#|"
                    right_blocked = x == LAST_X or row[x+1] in "LF#|"
                    up_open = prev_row[x] in "7F|"
                    down_open = next_row[x] in "LJ|"

                    if (left_blocked and right_blocked) or (up_open and down_open):
                        row[x] = "|"
    return grid

def find_horizontals(grid):
    for y, row in enumerate(grid):
        prev_row = grid[y-1] if y > 0 else None
        next_row = grid[y+1] if y < LAST_Y else None
        for x, column in enumerate(row):
            if column == ".":
                if x == 0 or x == LAST_X:
                    continue
                else:
                    up_blocked = y == 0 or prev_row[x] in "LJ#-"
                    down_blocked = y == LAST_Y or next_row[x] in "7F#-"
                    left_open = row[x-1] in "LF-"
                    right_open = row[x+1] in "7J-"

                    if (up_blocked and down_blocked) or (left_open and right_open):
                        row[x] = "-"
    return grid
    
def deduce():
    new_mainboard = [row.copy() for row in mainboard]
    while True:
        previous = [row.copy() for row in new_mainboard]
        new_mainboard = find_verticals(new_mainboard)
        new_mainboard = find_horizontals(new_mainboard)
        new_mainboard = find_turns(new_mainboard)
        if previous == new_mainboard: 
            break
                    
    return new_mainboard
                
mainboard = deduce()
count_time(mainboard)
        
