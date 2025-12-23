import time
from itertools import pairwise
from itertools import chain

def safetyCheck(data):
    return all((a > b) and ((a-b)<=3) for a, b in list(pairwise(data))) or all((a < b) and ((b-a)<=3) for a, b in list(pairwise(data)))


def solve(filename):
    file = open(filename)

    result1 = 0
    result2 = 0

    for line in file:
        data = [int(x) for x in line.strip().split()]
        if safetyCheck(data):
            result1 += 1
            result2 += 1
        elif any(safetyCheck(list(chain(data[:i],data[i+1:]))) for i in range(len(data))):
            result2 += 1


    return result1, result2


start = time.time()

filename = "input/input02-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)


filename = "input/input02.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
