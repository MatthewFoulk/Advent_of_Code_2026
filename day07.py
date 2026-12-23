def parse_instructions(raw_instructions):
    instructions = {}
    for line in raw_instructions:
        line = line.split(" ")
        if "at" in line:
            x_cord, y_cord = line[3].split(",")
            instructions[line[0]] = ("AT",(int(x_cord), int(y_cord))) 
        elif "from" in line:
            x_change, y_change = line[2].split(",")
            from_val = line[4]
            instructions[line[0]] = ("FROM", (from_val, (int(x_change), int(y_change))))
            # # add reverse since this goes both ways
            # instructions[from_val] = ("FROM", (line[0], (-int(x_change), -int(y_change))))
        elif "between" in line:
            instructions[line[0]] = ("BETWEEN", (line[3], line[5]))
        else:
            raise ValueError("Unknown instruction")
    return instructions

def find_pos(instructions, to_find):
    known  = {}
    frontier = {to_find}
    seen = {to_find}
    to_calc = [to_find]

    while frontier:
        point = frontier.pop()
        step_type, step = instructions[point]
        if step_type == "AT":
            known[point] = step
        elif step_type == "FROM":
            from_point = step[0]
            if from_point not in seen:
                frontier.add(from_point)
                to_calc.append(from_point)
        elif step_type == "BETWEEN":
            pointA, pointB = step[0], step[1]
            if pointA not in seen:
                frontier.add(pointA)
                to_calc.append(pointA)
            if  pointB not in seen:
                frontier.add(pointB)
                to_calc.append(pointB)
        seen.add(point)

    for point in reversed(to_calc):
        step_type, step = instructions[point]
        if step_type == "FROM":
            from_point_x, from_point_y = known[step[0]]
            x_change, y_change = step[1]
            known[point] = (from_point_x+x_change, from_point_y+y_change)
        elif step_type == "BETWEEN":
            pointA, pointB = known[step[0]], known[step[1]]
            dist = (pointB[0] - pointA[0], pointB[1] - pointA[1])
            known[point] = (pointA[0] + dist[0]//2, pointA[1] + dist[1]//2)

    return known[to_find]

def part1(raw_instructions):
    instructions = parse_instructions(raw_instructions)
    return find_pos(instructions, "SHOVEL")

def part2(raw_instructions):
    instructions = parse_instructions(raw_instructions)
    return find_pos(instructions, "X")

# test1 = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B""".splitlines()

# result = part1(test1) # expected (10185, 13797)
# print(result)

# test2 = """X is between C and B
# B is +2,+2 from C
# C is +2,+2 from A
# A is at 0,0
# """.splitlines()
# result = part2(test2)
# print(result)

with open("day07_input.txt", "r") as file:
    raw_instructions = file.read().splitlines()

result = part1(raw_instructions)
print(result)

result = part2(raw_instructions)
print(result)

