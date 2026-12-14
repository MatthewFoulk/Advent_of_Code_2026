def part1(forest):
    total_squares = 0
    forest_len = len(forest)
    for i in range(len(forest)):
        for j in range(len(forest[i])):
            if forest[i][j] == "#":
                for k in range(j+1, len(forest[i])):
                    edge_len = k - j
                    
                    if (i + edge_len) >= forest_len:
                        break
                    
                    if forest[i][k] == "#":
                        sq_pt3 = forest[i+edge_len][k]
                        sq_pt4 = forest[i+edge_len][j]
                    
                        if sq_pt3 == "#" and sq_pt4 == "#":
                            total_squares += 1
    return total_squares

def find_trees(forest):
    trees = set()
    for i in range(len(forest)):
        for j in range(len(forest[i])):
            if forest[i][j] == "#":
                trees.add((i,j))

    return trees

def part2(forest):
    trees = find_trees(forest)
    total_squares = 0

    for r1,c1 in trees:
        for r2,c2 in trees:
            # col not equal to avoid double count
            if r2 >= r1 and c2 > c1:
                row_change = r2 - r1 
                col_change = c2 - c1
                pt3 = (r2 + col_change, c2 - row_change)
                pt4 = (r1 + col_change, c1 - row_change)
                if pt3 in trees and pt4 in trees:
                    total_squares += 1
    return total_squares

# (forest, expected number of squares)
tests = [
    ("""\
#...#
.....
.....
.....
#...#""", 1),
    ("""\
.#..#
.....
.....
.#..#
.....""", 1),
    ("""\
.....
.....
.##..
.##..
.....""", 1),
    ("""\
#.###
.##.#
##.##
.#.#.
.##.#""", 1),
    ("""\
#..#
.##.
.##.
#..#""", 2),
    ("""\
#...#
.....
..#.#
.....
#.#.#""", 2),
    ("""\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2),
    ("""\
.##..
.##.#
.....
#.##.
..##.""", 2),
    ("""\
#.#.#
.....
#.#.#
.....
#.#.#""", 5),
    ("""\
#####
#####
#####
#####
#####""", 30),
]

for text, expected in tests:
    result = part1(text.splitlines())
    assert result == expected, f"expected {expected}, got {result} for:\n{text}"

print("All part1 tests passed")

tests2 = [
    ("""\
#...#
.....
.....
.....
#...#""", 1),
    ("""\
.#...
....#
.....
#....
...#.""", 1),
    ("""\
..#..
.....
#...#
.....
..#..""", 1),
    ("""\
....#..
.......
#......
.......
......#
.......
..#....""", 1),
    ("""\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6),
    ("""\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6),
    ("""\
#.###
.##.#
##.##
.#.#.
.##.#""", 5),
    ("""\
#######
#######
#######
#######
#######
#######
#######""", 196),
]

for text, expected in tests2:
    result2 = part2(text.splitlines())
    assert result2 == expected, f"expected {expected}, got {result2} for:\n{text}"

print("All part2 test passed")

with open("day03_input.txt", "r", encoding="utf-8") as file:
    grid = file.read().splitlines()

print(part1(grid))
print(part2(grid))


