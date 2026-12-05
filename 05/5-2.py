from collections import deque
visited = {0}
queue = deque([0])

def add(value, b_val):
    if value == 0:
        value = b_val
    else:
        value = int(str(value) + str(b_val))
    return value

def multiply(value, b_val):
    return value * b_val

def divide(value, b_val):
    return value // b_val
            
def octal(value):
    return int(format(value, "o"))

def replace(value, val1, val2):
    return int(str(value).replace(str(val1), str(val2)))

def remove_last(value):
    return value // 10

def press_button(button):
    global value
    button_cmd = buttons[button]
    if button_cmd.startswith("*"):
        multiply(int(button_cmd[1:]))
    elif button_cmd.startswith("/"):
        divide(int(button_cmd[1:]))
    elif button_cmd[1:3] == "->":
        replace(button_cmd[0], button_cmd[-1])
    elif button_cmd == "oct":
        octal()
    elif button_cmd == "bksp":
        remove_last()
    else:
        add(int(button_cmd))

# Different buttons are here
def get_next_values(value):
    return{
        octal(value),
        multiply(value, 7),
        add(value, 4),
        replace(value, 0, 3),
        add(value, 9),
        multiply(value, 6),
        replace(value, 1, 9),
        divide(value, 3),
        remove_last(value)
    }

while queue:
    value = queue.popleft()

    for new_value in get_next_values(value):
        if 0 <= new_value <= 9999:
            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)

print(sum(visited))
