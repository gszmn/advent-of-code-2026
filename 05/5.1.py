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

with open("input.txt", "r") as input_file:
    buttons = input_file.read().split()

vals = set()
for button_1 in buttons:
    for button_2 in buttons:
        for button_3 in buttons:
            num = 0
            for button in [button_1, button_2, button_3]:
                num = perform_operation(num, button)
                vals.add(num)

print(sum(vals))
