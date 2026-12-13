"""--- Day 1: Dusty Shed ---
Maybe there's a faster way to find what they're looking for: identify the three most common IDs in the list. For example:

57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
In this list, the three most common IDs are 76, 57, and 43. Surely, these are the IDs for the gizmos, contraptions, and apparatuses! (Multiplying these IDs together gives 186276.)

Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?

To begin, get your puzzle input.

--- Part Two ---
That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the example list above, the three least common IDs are 45, 78, and 55; these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?

"""

from collections import Counter
import math

def approach1():
    with open("day01_input.txt", "r", encoding="utf-8") as file:
        values = file.read().splitlines()

    value_counts = dict()

    for value in values:
        if value in value_counts:
            value_counts[value] += 1
        else:
            value_counts[value] = 1

    top_three = []

    for value in value_counts:
        if len(top_three) == 3:
            value_count = value_counts[value]
            third_value = top_three[2]
            if value_count > value_counts[third_value]:
                second_value = top_three[1]
                if value_count > value_counts[second_value]:
                    first_value = top_three[0]
                    if value_count > value_counts[first_value]:
                        top_three = [value, first_value, second_value]
                    else:
                        top_three[2] = second_value
                        top_three[1] = value
                else:
                    top_three[2] = value
        elif len(top_three) < 1:
            top_three = [value]
        elif len(top_three) < 2:
            if value_counts[value] > value_counts[top_three[0]]:
                top_three = [value, top_three[0]]
            else:
                top_three = [top_three[0], value]
        else:
            if value_counts[value] > value_counts[top_three[0]]:
                top_three = [value, top_three[0], top_three[1]]
            else:
                if value_counts[value] > value_counts[top_three[1]]:
                    top_three = [top_three[0], value, top_three[1]]
                else:
                    top_three = [top_three[0], top_three[1], value]

    # print(top_three)
    return int(top_three[0])*int(top_three[1])*int(top_three[2])

def approach2():
    with open("day01_input.txt", "r", encoding="utf-8") as file:
        values = [int(line) for line in file]

    value_counts = Counter(values)
    top_three = [value for value, _ in value_counts.most_common(3)]

    return math.prod(top_three)

def approach3():
    with open("day01_input.txt", "r", encoding="utf-8") as file:
        values = [int(line) for line in file]

    value_counts = {}
    for value in values:
        value_counts[value] = value_counts.get(value, 0) + 1 

    keys = list(value_counts.keys())
    num_uniq_values = len(keys)

    for i in range(num_uniq_values):
        for j in range(i+1, num_uniq_values):
            i_key = keys[i]
            j_key = keys[j]
            if value_counts[i_key] < value_counts[j_key]:
                keys[i] = j_key
                keys[j] = i_key

    # sorted_value_counts = {key:value_counts[key] for key in keys}

    answer = 1
    for k in range(3):
        answer *= keys[k]
    return answer

def approach4(count=3, top=True):
    with open("day01_input.txt", "r", encoding="utf-8") as file:
        values = [int(line) for line in file]

    value_counts = {}
    for value in values:
        value_counts[value] = value_counts.get(value, 0) + 1 

    keys = list(value_counts.keys())
    num_uniq_values = len(keys)
    
    for i in range(count):
        for j in range(i+1, num_uniq_values):
            i_key = keys[i]
            j_key = keys[j]

            if top:
                if value_counts[i_key] < value_counts[j_key]:
                    keys[i] = j_key
                    keys[j] = i_key
            else:
                if value_counts[i_key] > value_counts[j_key]:
                    keys[i] = j_key
                    keys[j] = i_key

    answer = 1
    for k in range(count):
        answer *= keys[k]
    return answer


print(approach1())
print(approach2())
print(approach3())
print(approach4(top=False))