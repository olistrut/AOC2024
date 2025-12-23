import time
from collections import deque
from copy import deepcopy


class FileRange:
    def __init__(self, id, start, length):
        self.id = id
        self.start = start
        self.length = length


def solve(filename):
    result1, result2 = 0, 0

    input = list(open(filename).read().strip())
    input = list(map(int, input))

    currentFile = 0

    index = 0
    blanks = {}         # dict to allow fast deletion
    blocks = deque()    # deque to facilitate reverse traversal
    diskPos = 0

    while index < len(input):
        newBlock = FileRange(currentFile, diskPos, int(input[index]))
        diskPos += input[index]
        blocks.append(newBlock)

        index += 1

        if index < len(input)-1:
            newSpace = FileRange(-1, diskPos, input[index])
            diskPos += input[index]
            blanks[newSpace] = None

        index += 1
        currentFile += 1

    blocks2 = deepcopy(blocks)
    blanks2 = deepcopy(blanks)

    # part 1 - new attempts
    for space in blanks2:
        block = blocks2[-1]
        while space.start < block.start and space.length > 0:
            if space.length > block.length:
                block.start = space.start
                space.start += block.length
                space.length -= block.length
                blocks2.appendleft(blocks2.pop())
                block = blocks2[-1]
                continue
            elif space.length == block.length:
                block.start = space.start
                space.length = 0
                blocks2.appendleft(blocks2.pop())
                block = blocks2[-1]
                continue
            elif space.length >= 1 and block.length > space.length:
                blocks2.appendleft(FileRange(block.id, space.start, space.length))
                block.length -= space.length
                space.length = 0
                break

    for block in blocks2:
        for i in range(block.start, block.start + block.length):
            result1 += block.id * i

    # part 2
    for block in reversed(blocks):
        for space in blanks:
            if space.start < block.start:
                if space.length > block.length:
                    block.start = space.start
                    space.start += block.length
                    space.length -= block.length
                    break
                elif space.length == block.length:
                    block.start = space.start
                    space.length -= block.length
                    del blanks[space]
                    break
            elif space.start >= block.start:
                break

    for block in blocks:
        for i in range(block.start, block.start + block.length):
            result2 += block.id * i

    return result1, result2


start = time.time()

filename = "input/input09-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input09.txt"
p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
