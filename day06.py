from collections import defaultdict

def find_corner(bulb_wires):
    for bulb,wires in bulb_wires.items():
        if len(wires) == 2:
            return bulb
    raise ValueError(f"No corner found")

def find_edge(bulb_wires, corner):
    curr_wires = bulb_wires[corner]
    wire_count = 0
    curr_bulb = corner
    prev_bulb = None
    edge_path = [corner]

    while wire_count != 2:
        for wire in curr_wires:
            if wire != prev_bulb:
                wire_count = len(bulb_wires[wire])
                if wire_count <= 3:
                    prev_bulb = curr_bulb
                    curr_bulb = wire
                    edge_path.append(curr_bulb)
                    curr_wires = bulb_wires[curr_bulb]
                    break

    return edge_path

def parse_bulb_wires(input):
    bulb_wires = defaultdict(set)
    for line in input.splitlines():
        bulb, to_bulbs = line.split("-")
        for wired_bulb in to_bulbs.split(","):
            bulb_wires[bulb].add(wired_bulb)
            bulb_wires[wired_bulb].add(bulb)
    return bulb_wires

def step_inward(bulb_wires, curr, seen):
    for wire in bulb_wires[curr] - seen:
        if bulb_wires[wire] & seen == {curr}:
            return wire
    raise ValueError(f"no way foward from {curr}")

def find_middle(bulb_wires, edge):
    middle_i = len(edge) // 2
    curr = edge[middle_i]
    seen = set(edge)

    for _ in range(middle_i):
        prev, curr = curr, step_inward(bulb_wires, curr, seen)
        seen |= bulb_wires[prev]
    return curr

# def find_middle(bulb_wires, edge):
#     edge_len = len(edge)
#     middle_i = edge_len // 2

#     curr_bulb = edge[middle_i]
#     curr_wires = bulb_wires[curr_bulb]

#     seen = set(edge)
#     for wire in curr_wires:
#         if wire not in seen:
#             prev_bulb = curr_bulb
#             curr_bulb = wire
#             curr_wires = bulb_wires[curr_bulb] 
#             break

#     i = 1
#     while i < middle_i:
#         for wire in curr_wires:
#             wrong_way = False
#             if wire != prev_bulb:
#                 potential_wires = bulb_wires[wire]
#                 for pot_wire in potential_wires:
#                     if pot_wire in seen:
#                         if pot_wire != curr_bulb:
#                             wrong_way = True
#                             break
#                 if not wrong_way:
#                     prev_bulb = curr_bulb
#                     curr_bulb = wire
#                     curr_wires = bulb_wires[curr_bulb]
#                     seen.update(bulb_wires[prev_bulb])
#                     i += 1
#                     break
#     return curr_bulb

def part1(text):
    bulb_wires = parse_bulb_wires(text)
    first_bulb = find_corner(bulb_wires)
    edge = find_edge(bulb_wires, first_bulb)
    return find_middle(bulb_wires, edge)
        
test = """7-8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
6-9,8"""
print(part1(test)) # expects 6

test2 = """13-14,18
14-15,19
15-20
16-17,21
17-18,22
18-19,23
19-20,24
20-25
21-22
22-23
1-2,6
2-2,3,7
3-4,8,2
4-5,9,3
11-12,16
12-13,17
23-24
24-25,23
5-10
6-7,11
8-9,13
9-10,14
10-15
7-8,12
"""
print(part1(test2)) # expects 13

test3 = """1-4
9-8,6
7-8,4
5-4,2,8
2-1
3-2
6-3,5
"""
print(part1(test3)) # expects 5

test4 = """48-8,39
28-48,6
30-46,14
33-17
16-11,42
35-21,41
42-43,36
38-23,17
20-25
49-11
3-27
41-16,5
14-38,33
43-19
2-29,48
9-45,26
47-4,18
1-49
32-33
18-30,45
4-10,30
5-42,7
10-5,46
24-41,10
36-19,31
15-37,34
19-20
12-24,4
7-36,23
34-35,24
29-15,8
13-1,21
40-18,9
8-34,12
27-25
6-39,22
45-14,32
21-49,16
37-13,35
11-43
39-12,47
22-47,40
46-7,38
23-31,3
44-2,28
31-20,27
26-32
17-3
"""
print(part1(test4))   # should print 10

with open("day06_input.txt","r") as file:
    text = file.read()

print(part1(text))



"""part 2"""

def build_grid(bulb_wires):
    corner = find_corner(bulb_wires)
    row0 = find_edge(bulb_wires, corner)
    grid = [[] for _ in row0]
    grid[0] = row0
    seen = set(row0)

    for row in range(1, len(row0)):
        new_row = []
        for bulb in grid[row-1]:
            new_bulb = (bulb_wires[bulb] - seen).pop()
            new_row.append(new_bulb)
        grid[row] = new_row
        seen.update(new_row)
    return grid

def find_middle(grid):
    edge_len = len(grid[0])
    return grid[edge_len // 2][edge_len // 2]

def part1_v2(text):
    bulb_wires = parse_bulb_wires(text)
    grid = build_grid(bulb_wires)
    return find_middle(grid)

with open("day06_input.txt","r") as file:
    text = file.read()

print(part1_v2(text))

def find_pos(grid, bulb):
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == bulb:
                return (row, col)
    raise ValueError("Bulb not found in grid")

def find_shift(pos, exp_pos):
    return (exp_pos[0] - pos[0], exp_pos[1] - pos[1])

def apply_shift(pos, shift):
    return (pos[0]+shift[0], pos[1]+shift[1])

def rot90(pos, grid_len):
    return ((grid_len-1) - pos[1], pos[0])

def transpose(pos):
    return (pos[1], pos[0])

def find_rot_flip_shift(pos, exp_pos, grid_len):
    rotations = 0
    flip = False
    for _ in range(2):
        for _ in range(4):
            shift = find_shift(pos[0], exp_pos[0])
            shifted_pos = [apply_shift(p, shift) for p in pos]
            if shifted_pos == exp_pos:
                return (rotations, flip, shift)
            pos = [rot90(p, grid_len) for p in pos]
            rotations += 1
        rotations = 0
        pos = [transpose(p) for p in pos]
        flip = True
    raise ValueError("Never found proper orientation")

def apply_rot_flip(pos, grid_len, rotations, flip, shift):
    if flip:
        pos = transpose(pos)
    for rot in range(rotations):
        pos = rot90(pos, grid_len)

    return apply_shift(pos, shift)

exp_pos1 = (47,30)
exp_pos2 = (29,59)
exp_pos3 = (56,35)
# exp_pos1 = (11,20)
# exp_pos2 = (10,22)
# exp_pos3 = (12,20)

bulb_wires = parse_bulb_wires(text)
grid = build_grid(bulb_wires)
pos1 = find_pos(grid, "1")
pos2 = find_pos(grid, "2")
pos3 = find_pos(grid, "3")

rotations, flip, shift = find_rot_flip_shift([pos1, pos2, pos3],[exp_pos1, exp_pos2, exp_pos3], len(grid))
pos2026 = find_pos(grid, "2026")
answer = apply_rot_flip(pos2026, len(grid), rotations, flip, shift)
print(answer)

# I did not like this problem at all. I spent way to long trying to figure this one out and approaching the problem completely wrong...