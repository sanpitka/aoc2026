from collections import defaultdict
from collections import deque

instructions = defaultdict(set)

with open("wires.txt") as wires:
    for row in wires:
        light, neighbours = row.strip().split("-")
        for neighbour in neighbours.split(","):
            instructions[light].add(neighbour)
            instructions[neighbour].add(light)
            
def find_corners(grid):
    corners = [node for node in grid if len(grid[node]) == 2]
    return corners

def find_distances(grid, startpoint):
    distances = {startpoint: 0}
    queue = deque([startpoint])

    while queue:
        node = queue.popleft()

        for neighbor in grid[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
                
    return distances

def find_middlepoint(grid):
    corners = find_corners(instructions)
    distances = [find_distances(instructions, corner) for corner in corners]

    for node in grid:
        distance_from_corners = {distance[node] for distance in distances}

        if len(distance_from_corners) == 1:
            print(node)


find_middlepoint(instructions)

    
        
