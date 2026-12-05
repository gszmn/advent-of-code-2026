import sys
sys.setrecursionlimit(10**5)

def perform_operation(num, button):
    if button == "[bksp]":
        return num // 10
    elif button == "[oct]":
        return int(oct(num)[2:])
    elif "->" in button:
        a, b = button[1], button[4]
        return int("".join([b if d == a else d for d in str(num)]))
    elif "/" in button:
        return num // int(button[2])
    elif "*" in button:
        return num * int(button[2])
    else:
        return num * 10 + int(button[1])

def check_num(num):
    for button in buttons:
        new_num = perform_operation(num, button)
        if len(str(new_num)) <= 4 and new_num not in vals:
            vals.add(new_num)
            check_num(new_num)

with open("input.txt", "r") as input_file:
    buttons = input_file.read().split()

vals = set()
check_num(0)

print(sum(vals))
