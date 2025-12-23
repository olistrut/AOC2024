import time
from collections import defaultdict
import itertools

def part1(input):
    input = list(map(int, input))    
    result1 = 0
    counter = {}
    posCache = {}

    currentFile = 0
    maxFile = len(input) // 2
    index = 0
    rPos = len(input) - 1 ## assumes last element is always a file element, not free space
    expanded = []
    defrag = []

    rightId = maxFile
    
    while index < len(input):
        posCache[currentFile] = len(expanded)
        expanded += [str(currentFile)] * int(input[index])
        counter[currentFile] = int(input[index])
        index += 1

        if index < len(input)-1:
            freeSpace = input[index]
            expanded += ["."] * freeSpace
        index += 1
        currentFile += 1

    index = 0
    currentFile = 0
    while index < len(input) and rightId >= currentFile:
        #expanded += [str(currentFile)] * int(input[index])
        defrag += [currentFile] * input[index]

        index += 1

        if index < len(input)-1:
            freeSpace = input[index]
            #expanded += ["."] * freeSpace

            while freeSpace > 0 and (rightId != currentFile):
                rightId = rPos // 2
                if rightId <= currentFile:
                    break
                else:
                    input[rPos] = input[rPos] - 1
                    defrag.append(rightId)
                    freeSpace -= 1
                    if input[rPos] == 0:
                        rPos -= 2

            index += 1

        currentFile += 1

    for x,y in enumerate(defrag):
        result1 += x * int(y)
    
    return result1, expanded, counter, posCache


def part2(input, expanded, counter, posCache):
    result2 = 0

    index = 0
    defrag = expanded.copy()
    id = int(max(defrag))
    currentEnd = len(defrag)

    while id > 0:
        index = 0
        while index < currentEnd - 2:
            # find free space
            index = defrag.index(".", index)

            freeSpace = 0
            while index+freeSpace < len(defrag) and defrag[index+freeSpace] == ".":
                freeSpace += 1

            blockLength = counter[id]
            
            pos = posCache[id]

            if freeSpace >= blockLength and pos > index:
            
                index += blockLength+1

                # move and wipe
                for i in range(blockLength):
                    defrag[pos+i] = "."
                    defrag[index-blockLength-1+i] = id

                currentEnd = pos
                
                break
            else:
                index += freeSpace

        id -= 1


    #print(defrag)
    for x,y in enumerate(defrag):
        if y!= ".": result2 += x * int(y)
    
    return result2

def solve(filename):
    input = list(open(filename).read().strip())
    result1, expanded, counter, posCache = part1(input)
    result2 = part2(input, expanded, counter, posCache)

    return result1, result2

start = time.time()

filename = "input/input09-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input09.txt"

if p1 == 1928 and p2 == 2858:
    p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
