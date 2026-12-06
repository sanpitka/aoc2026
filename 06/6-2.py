from collections import defaultdict
from collections import deque

instructions = defaultdict(set)
locations = {"1": (47, 30), "2": (29,59), "3": (56,35)}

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

def relative_location(node, distances_a, distances_b, side):
    d_a = distances_a[node]
    d_b = distances_b[node]

    x = (d_a - d_b + side) // 2
    y = d_a - x

    return (x, y)

def orientations(x, y):
    return [
        (x, y),
        (-y, x),
        (-x, -y),
        (y, -x),
        (-x, y),
        (x, -y),
        (y, x),
        (-y, -x)
    ]

def find_location(grid, locations, target):
    corners = find_corners(grid)
    corner_a = corners[0]
    distances_a = find_distances(grid, corner_a)

    corner_b = min(
        (corner for corner in corners if corner != corner_a),
        key=lambda corner: distances_a[corner]
    )

    side = distances_a[corner_b]
    distances_b = find_distances(grid, corner_b)

    relative_locations = {
        node: relative_location(
            node, distances_a, distances_b, side
        )
        for node in set(locations) | {target}
    }

    for i in range(8):
        x, y = orientations(*relative_locations["1"])[i]

        offset_x = locations["1"][0] - x
        offset_y = locations["1"][1] - y

        transformed = {}

        for node, (x, y) in relative_locations.items():
            new_x, new_y = orientations(x, y)[i]

            transformed[node] = (
                new_x + offset_x,
                new_y + offset_y
            )

        if all(transformed[node] == locations[node]
               for node in locations):

            return transformed[target]

    return None

result = find_location(instructions, locations, "2026")

print(result)
