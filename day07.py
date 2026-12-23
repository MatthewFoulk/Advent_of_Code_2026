def parse_instructions(raw_instructions):
    instructions = {}
    for line in raw_instructions:
        line = line.split(" ")
        to_add = None
        if line[0] not in instructions:
            instructions[line[0]] = []
        if "at" in line:
            x_cord, y_cord = line[3].split(",")
            to_add = ("AT",None, (int(x_cord), int(y_cord))) 
        elif "from" in line:
            x_change, y_change = line[2].split(",")
            from_val = line[4]
            to_add = ("FROM", from_val, (int(x_change), int(y_change)))
            # add reverse since this goes both ways
            if from_val not in instructions:
                instructions[from_val] = []
            instructions[from_val].append(("FROM", line[0], (-int(x_change), -int(y_change))))
        elif "between" in line:
            to_add = ("BETWEEN", {line[3], line[5]},None)
            # add inputs as blanks
            if line[3] not in instructions:
                instructions[line[3]] = []
            if line[5] not in instructions:
                instructions[line[5]] = []
        else:
            raise ValueError("Unknown instruction")

        instructions[line[0]].append(to_add)
    return instructions

def find_pos(instructions, to_find):
    known  = {}
    frontier = {to_find}
    seen = set()

    while frontier:
        point = frontier.pop()
        for instruction in instructions[point]:
            step_type, depends_on, step = instruction
            if step_type == "AT":
                known[point] = step
            elif step_type == "FROM":
                from_point = depends_on
                if from_point not in seen:
                    frontier.add(from_point)
            elif step_type == "BETWEEN":
                pointA, pointB = depends_on
                if pointA not in seen:
                    frontier.add(pointA)
                if  pointB not in seen:
                    frontier.add(pointB)
        seen.add(point)

    to_calc = seen - known.keys()
    solved = set()

    while to_find not in known.keys():
        for point in to_calc:
            for instruction in instructions[point]:
                step_type, depends_on, step = instruction
                if check_depends_in_known(depends_on, known):
                    if step_type == "FROM":
                        from_point_x, from_point_y = known[depends_on]
                        x_change, y_change = step
                        known[point] = (from_point_x+x_change, from_point_y+y_change)
                    elif step_type == "BETWEEN":
                        pointA, pointB = depends_on
                        pointA_val, pointB_val = known[pointA], known[pointB]
                        dist = (pointB_val[0] - pointA_val[0], pointB_val[1] - pointA_val[1])
                        known[point] = (pointA_val[0] + dist[0]//2, pointA_val[1] + dist[1]//2)
                    solved.add(point)
                    break
        if len(solved) == 0 and to_find not in known.keys():
            raise ValueError(f"Could not resolve {to_find}")
        to_calc -= solved
        solved.clear()
    return known[to_find]

def check_depends_in_known(depends_on, known):
    if isinstance(depends_on, set):
        return depends_on <= known.keys()
    elif isinstance(depends_on, str):
        return depends_on in known.keys()
    return True # AT instructions

def part1(raw_instructions):
    instructions = parse_instructions(raw_instructions)
    return find_pos(instructions, "SHOVEL")

def part2(raw_instructions):
    instructions = parse_instructions(raw_instructions)
    return find_pos(instructions, "X")

test1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines()

result = part1(test1) # expected (10185, 13797)
print(result)

test2 = """X is between C and B
B is +2,+2 from C
C is +2,+2 from A
A is at 0,0
""".splitlines()
result = part2(test2)
print(result)

with open("day07_input.txt", "r") as file:
    raw_instructions = file.read().splitlines()

result = part1(raw_instructions)
print(result)

result = part2(raw_instructions)
print(result)

