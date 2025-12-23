import time

def solve(filename):
    file = open(filename)
    lines = file.read().split("\n")

    a1, a2 = map(list, zip(*map(lambda x:x.split() if len(x)>1 else [], lines)))
    elements = zip(sorted(a1), sorted(a2))
    result1 = 0
    result2 = 0

    for element in elements:
        result1 += abs(int(element[1])-int(element[0]))

    for element in a1:
        result2 += a2.count(element)*int(element)

    return result1, result2


start = time.time()

filename = "input/input01-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)


filename = "input/input01.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
