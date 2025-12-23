import time
import re

def recursiveSolve(value, numbers, operators):
    result = 0
    if len(numbers) == 1:
        if value == numbers[0]:
            return value

    else:
        for operator in operators:
            newNumbers = []
            if operator == "+":
                newNumbers.append(numbers[0] + numbers[1])
            elif operator == "*":
                newNumbers.append(numbers[0] * numbers[1])
            else:
                newNumbers.append(int(str(numbers[0])+str(numbers[1])))
            newNumbers += numbers[2:]
        
            if newNumbers[0] <= value:
                r = recursiveSolve(value, newNumbers, operators)        
                if r:
                    result += r
                    break

    return result


def solve(filename):
    result1 = 0
    result2 = 0

    file = open(filename)

    for line in file:
        value, *operands = map(int, filter(None, re.split("[\W\:]",line.strip())))
        result1 += recursiveSolve(value, operands, ["+","*"])
        result2 += recursiveSolve(value, operands, ["+","*", "|"])
        
    return result1, result2

start = time.time()

filename = "input/input07-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input07.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
