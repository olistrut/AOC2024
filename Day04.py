import time
from collections import defaultdict

def searchGrid(m, width, height, pos, identifier, searches, pattern): # pattern is XMAS or MMASS
    result = 0
    if m[pos] == identifier:
        for search in searches:
            w = ""
            for coord in search:
                w += m[(pos[0]+coord[0], pos[1]+coord[1])]

            if w == pattern: 
                result += 1
    return result

def solve(filename):
    result1 = 0
    result2 = 0

    m = defaultdict(lambda: ".")

    searches_p1 = [[(0,0),(1,0),(2,0),(3,0)],[(0,0),(-1,0),(-2,0),(-3,0)],[(0,0),(0,1),(0,2),(0,3)],[(0,0),(0,-1),(0,-2),(0,-3)],
                [(0,0),(-1,-1),(-2,-2),(-3,-3)],[(0,0),(1,1),(2,2),(3,3)],[(0,0),(1,-1),(2,-2),(3,-3)],[(0,0),(-1,1),(-2,2),(-3,3)]]

    searches_p2 = [[(-1,-1),(-1,1),(0,0),(1,-1),(1,1)], # M on LHS, S on RHS 
                   [(1,-1),(1,1),(0,0),(-1,-1),(-1,1)], # M on RHS, S on LHS
                   [(-1, -1),(1, -1),(0,0),(-1, 1),(1, 1)], # M on top, S on bottom 
                   [(-1, 1),(1, 1),(0,0),(-1, -1),(1, -1)]] # M on bottom, S on top

    width = 0
    height = 0

    file = open(filename)

    y = 0
    for line in file:
        line = line.strip()
        x = 0
        for c in line: 
            m[(x,y)] = c
            x += 1
        y += 1

    height = y
    width = x

    for x in range(width):
        for y in range(height):

            result1 += searchGrid(m, width, height, (x, y), "X", searches_p1, "XMAS")
            result2 += searchGrid(m, width, height, (x, y), "A", searches_p2, "MMASS")

    return result1, result2


start = time.time()

filename = "input/input04-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input04.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
