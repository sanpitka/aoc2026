from collections import deque

instructions = {}

with open("instructions.txt") as file:
    for row in file:
        parts = row.strip().split()

        if parts:
            instructions[parts[0]] = parts

tree = {}
cleared_coordinates = deque()


def find_next(node):
    node_name = node[0]

    if node_name in tree:
        return

    if "at" in node:
        tree[node_name] = node[-1]

    elif "from" in node:
        tree[node_name] = [node[2], node[4]]
        next_node = instructions[node[-1]]
        find_next(next_node)

    elif "between" in node:
        tree[node_name] = [node[3], node[5]]
        next_node1 = instructions[node[3]]
        next_node2 = instructions[node[5]]
        find_next(next_node1)
        find_next(next_node2)


def is_coordinates(value):
    return (
        isinstance(value, list)
        and len(value) == 2
        and all(isinstance(v, (int, float)) for v in value)
    )


def find_coordinates():

    for key, value in tree.items():
        if isinstance(value, str):
            x, y = value.split(",")
            tree[key] = [int(x), int(y)]
            cleared_coordinates.append((key, tree[key]))

    while cleared_coordinates:
        name, coordinates = cleared_coordinates.popleft()

        for key, values in tree.items():

            if is_coordinates(values):
                continue

            for i, value in enumerate(values):
                if value == name:
                    values[i] = coordinates

            tree[key] = calculate(values)

            if is_coordinates(tree[key]):
                cleared_coordinates.append((key, tree[key]))


def calculate(values):
    x = values[0]
    y = values[1]

    if (
        isinstance(x, str)
        and x.startswith(("+", "-"))
        and is_coordinates(y)
    ):
        dx, dy = x.split(",")

        return [
            y[0] + int(dx),
            y[1] + int(dy)
        ]

    elif is_coordinates(x) and is_coordinates(y):
        return [
            (x[0] + y[0]) // 2,
            (x[1] + y[1]) // 2
        ]

    return values


find_next(instructions["SHOVEL"])
find_coordinates()

print(str(tree["SHOVEL"][0])+","+str(tree["SHOVEL"][1]))
