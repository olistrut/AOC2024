import time
from collections import defaultdict
import itertools


def solve(filename):
    result1 = 0
    result2 = 0

    m = defaultdict(lambda: [])
    antinodes_pt1 = {}
    antinodes_pt2 = {}

    file = open(filename)

    y = 0
    for line in file:
        line = line.strip()
        x = 0
        for c in line: 
            if c!= ".":
                m[c].append((x,y))
            x += 1
        y += 1
    width = x
    height = y

    for type in m.keys():
        #print("Antenna type", type)
        for p1, p2 in itertools.combinations(m[type], 2):
            # set antenna pos as antinodes for part 2
            antinodes_pt2[p1] = type
            antinodes_pt2[p2] = type

            # calculate antinode positions - first direction
            candidate = (p1[0] - (p2[0] - p1[0]), p1[1] - (p2[1] - p1[1]))

            # part 1
            if (0 <= candidate[0] < width and 0 <= candidate[1] < height):
                antinodes_pt1[candidate] = type

            # part 2 only
            while (0 <= candidate[0] < width and 0 <= candidate[1] < height):
                antinodes_pt2[candidate] = type
                candidate = (candidate[0] - (p2[0] - p1[0]), candidate[1] - (p2[1] - p1[1]))

            # calculate antinode positions - second direction
            candidate = (p2[0] + (p2[0] - p1[0]), p2[1] + (p2[1] - p1[1]))
            
            # part 1
            if (0 <= candidate[0] < width and 0 <= candidate[1] < height):
                # part 1 & 2
                antinodes_pt1[candidate] = type
            # part 2 only
            while (0 <= candidate[0] < width and 0 <= candidate[1] < height):
                antinodes_pt2[candidate] = type
                candidate = (candidate[0] + (p2[0] - p1[0]), candidate[1] + (p2[1] - p1[1]))

    return len(antinodes_pt1), len(antinodes_pt2)

start = time.time()

filename = "input/input08-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input08.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
