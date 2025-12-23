import time
from collections import defaultdict
import functools


def solve(filename):
    result1 = 0
    result2 = 0

    m = {}
    rotate = { (1,0): (0,1), (0, 1): (-1, 0), (-1, 0): (0, -1), (0, -1): (1, 0)}

    file = open(filename)

    y = 0
    pos = (0,0)
    for line in file:
        line = line.strip()
        x = 0
        for c in line: 
            m[(x,y)] = c
            if c == "^": 
                pos = (x, y)
                m[(x,y)] = "."
            x += 1
        y += 1

    visited = set()

    obstacles = 0
    dir = (0, -1)
    while pos in m:

        oldPos = pos
        pos = (pos[0] + dir[0], pos[1] + dir[1])
        if pos in m and (m[pos] == "#"):
            pos = oldPos
            dir = rotate[dir]
        elif pos in m and pos not in visited: 
            # only positions that we can actually reach are candidates for a new obstacle
            visited.add(pos)
            state = (pos, dir)
            # create new obstacle
            obstacle = pos
            
            cache = set()
            pos = oldPos

            dir = rotate[dir]

            while pos in m:
                oldPos = pos
                pos = (pos[0] + dir[0], pos[1] + dir[1])
                if pos in m and (m[pos] == "#" or pos == obstacle):
                    pos = oldPos
                    
                    dir = rotate[dir]

                    if (pos, dir) in cache:
                        obstacles += 1
                        pos, dir = state
                        break
                    else:
                        cache.add((pos, dir))
            # if we get here, we have run off the map without hitting an obstacle
            pos, dir = state

    return len(visited), obstacles



start = time.time()

filename = "input/input06-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input06.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)


print("Total time: ", time.time() - start)
