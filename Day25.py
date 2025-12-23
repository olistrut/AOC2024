import time
from itertools import product
from collections import defaultdict
import re

def solve(filename):
    result1, result2 = 0, 0

    locks = []
    keys = []
    for block in open(filename).read().split("\n\n"):
        new_combination = [0, 0, 0, 0, 0]
        if "#" in block[0:5]:
            # lock
            for line in block.split("\n")[1:]:
                for x in range(5):
                    if line[x] == "#":
                        new_combination[x] += 1
            locks.append(tuple(new_combination))

        else:
            # key
            for line in block.split("\n")[0:-1]:
                for x in range(5):
                    if line[x] == "#":
                        new_combination[x] += 1

            keys.append(tuple(new_combination))

    for lock in locks:
        for key in keys:
            if all(lock[i] + key[i] <= 5 for i in range(5)): 
                   result1 += 1

    return result1, result2


start = time.time()
p1, p2 = solve("input/input25-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input25.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
