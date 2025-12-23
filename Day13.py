import time
import re

import sympy

def solve(filename):
    result1, result2 = 0, 0

    for block in open(filename).read().split("\n\n"):
        matches = re.findall("Button A: X([\+\-]+[\d]+)\, Y([\+\-]+[\d]+)\s+" +
                       "Button B: X([\+\-]+[\d]+)\, Y([\+\-]+[\d]+)\s+" + 
                       "Prize: X\=([\d]+), Y\=(\d+)", block)
        ax = int(matches[0][0])
        ay = int(matches[0][1])
        bx = int(matches[0][2])
        by = int(matches[0][3])
        destX = int(matches[0][4])
        destY = int(matches[0][5])
        
        stepsA, stepsB = sympy.symbols("stepsA, stepsB")

        # part 1 
        r = sympy.solve([stepsA * ax + stepsB * bx - destX, stepsA * ay + stepsB * by - destY], stepsA, stepsB, dict = True)

        r1 = r[0][stepsA]
        r2 = r[0][stepsB]

        if r1 <= 100 and r2 <= 100 and isinstance(r1, sympy.core.numbers.Integer) and isinstance(r2, sympy.core.numbers.Integer) :
            result1 += int(r1)*3 + int(r2)

        # part 2
        destX = destX + 10000000000000 
        destY = destY + 10000000000000

        r = sympy.solve([stepsA * ax + stepsB * bx - destX, stepsA * ay + stepsB * by - destY], stepsA, stepsB, dict = True)

        r1 = r[0][stepsA]
        r2 = r[0][stepsB]
        if isinstance(r1, sympy.core.numbers.Integer) and isinstance(r2, sympy.core.numbers.Integer):
            result2 += int(r[0][stepsA])*3 + int(r[0][stepsB])

    return result1, result2


start = time.time()

p1, p2 = solve("input/input13-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input13.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
