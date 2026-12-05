buttons = ["oct", "*7", "4", "0->3", "9", "*6", "1->9", "/3", "bksp"]
value = 0

def add(b_val):
    global value
    if value == 0:
        value = b_val
    else:
        value = int(str(value) + str(b_val))
    return value

def multiply(b_val):
    global value
    value *= b_val

def divide(b_val):
    global value
    value = int(value / b_val)
            
def octal():
    global value
    octal = []
    quotient = int(value / 8)
    octal.append(str(value % 8))
    while quotient > 0:
        octal.append(str(quotient % 8))
        quotient = int(quotient / 8)
    octal.reverse()
    value = int("".join(octal))

def replace(val1, val2):
    global value
    value_list = list(str(value))
    for i in range(0,len(value_list)):
        if value_list[i] == str(val1):
            value_list[i] = str(val2)
    value = int("".join(value_list))

def remove_last():
    global value
    value = int(value / 10)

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

b_length = len(buttons)
numbers = [0]
for i in range(0, b_length):
    for j in range(0, b_length):
        for k in range(0, b_length):
            press_button(i)
            press_button(j)
            press_button(k)
            if value not in numbers:
                numbers.append(value)
            value = 0
numbers.sort()
print(numbers)
print(sum(numbers))
    
