import math
import sys
from collections import deque

sys.setrecursionlimit(100_000)  # hit recursion limit for part2

APPEND = 0
MULTIPLY = 1
DIVIDE = 2
REPLACE = 3
OCTAL = 4
BKSP = 5

def parse_buttons(raw_buttons):
    return raw_buttons.replace("[","").replace("]","").split(" ")

def get_button_type(button):
    button_len = len(button)
    if button_len == 1:
        return APPEND
    elif button_len == 3:
        return OCTAL
    elif button_len == 4:
        if button[0] == "b":
            return BKSP
        else:
            return REPLACE
    else:
        if button[0] == "*":
            return MULTIPLY
        else:
            return DIVIDE

def push_button(screen, button):
    button_type = get_button_type(button)
    if screen == "" and button_type not in [APPEND, REPLACE]:
        return screen

    if button_type == APPEND:
        screen = button_append(screen, button)
    elif button_type == MULTIPLY:
        screen = button_mult(screen, button)
    elif button_type == DIVIDE:
        screen = button_div(screen, button)
    elif button_type == REPLACE:
        screen = button_replace(screen, button)
    elif button_type == OCTAL:
        screen = button_octal(screen)
    elif button_type == BKSP:
        screen = button_bkspc(screen)
    return screen

def button_append(screen, button):
    return screen + button

def button_mult(screen, button):
    return str(int(screen) * int(button[1]))

def button_div(screen, button):
    return str(math.floor(int(screen) / int(button[1])))

def button_replace(screen, button):
    to_replace = button[0]
    replace_with = button[3]
    if to_replace == '0' and screen == "":
        return str(replace_with)
    return screen.replace(to_replace, replace_with)

def button_octal(screen):
    val = int(screen)
    digits = []
    while val != 0:
        val, tmp = divmod(val,8)
        digits.append(str(tmp))
    return "".join(reversed(digits))

def button_bkspc(screen):
    return screen[:-1]

def part1(buttons):
    unique_vals = set()
    screen = ""
    for button1 in buttons:
        screen1 = push_button(screen, button1)
        if screen1 != "":
            unique_vals.add(int(screen1))    
        for button2 in buttons:
            screen2 = push_button(screen1, button2)
            if screen2 != "":
                unique_vals.add(int(screen2)) 
            for button3 in buttons:
                screen3 = push_button(screen2, button3)
                if screen3 != "":
                    unique_vals.add(int(screen3))     
    return sum(unique_vals)

def part2_helper(buttons, screen, unique_vals):
    for button in buttons:
        new_screen = push_button(screen, button)
        if len(new_screen) <= 4 and len(new_screen) > 0 and new_screen != screen:
            if int(new_screen) not in unique_vals:
                unique_vals.add(int(new_screen))
                part2_helper(buttons, new_screen, unique_vals)
    return unique_vals

def part2(buttons):
    return sum(part2_helper(buttons, "", set()))

def part2_v2(buttons):
    # created after a refresher on BFS and DFS with claude
    seen = {""}
    # frontier = deque([""]) #BFS
    frontier = [""]

    while frontier:
        # screen = frontier.popleft() # BFS
        screen = frontier.pop()

        for button in buttons:
            new_screen = push_button(screen, button)
            if len(new_screen) <= 4 and new_screen not in seen:
                frontier.append(new_screen)
                seen.add(new_screen)
    seen.remove("")
    return sum({int(s) for s in seen})

tests = [("[2]",246),("[9] [*9] [/2] [1->9] [oct] [bksp]",4268), ("[0->7]",7)]

for test, expected in tests:
    result = part1(parse_buttons(test))
    assert result == expected, f"Expect: {expected}, got {result}"

tests2 = [("[2]",2468),("[9] [*9] [/2] [1->9] [oct] [bksp]",35332647), ("[0->7]",7)]

for test, expected in tests2:
    result = part2(parse_buttons(test))
    assert result == expected, f"Expect: {expected}, got {result}"

with open("day05_input.txt","r") as file:
    raw_buttons = file.read()

print(part1(parse_buttons(raw_buttons)))
print(part2(parse_buttons(raw_buttons)))
print(part2_v2(parse_buttons(raw_buttons)))