import time
from collections import defaultdict


def calcGPS(floor):
    result = 0
    for k, v in floor.items():
        if v in "O[":
            result += 100 * k[1] + k[0]
    return result

def shiftLR(floor, position, dir):
    newPos = (position[0] + dir[0], position[1] + dir[1])
    if floor[newPos] == "#":
        return False
    elif floor[newPos] == ".":
        floor[newPos] = floor[position]
        return True
    elif floor[newPos] in "O[]":
        if shiftLR(floor, newPos, dir):
            floor[newPos] = floor[position]
            return True
        else: 
            return False

def shiftUD(floor, positionList, dir, action):
    newPosList = [(position[0] + dir[0], position[1] + dir[1]) for position in positionList]
    if any(floor[newPos] == "#" for newPos in newPosList):
        return False
    elif all(floor[newPos] == "." for newPos in newPosList):
        if action:
            for i, newPos in enumerate(newPosList):
                floor[newPos] = floor[positionList[i]]
                floor[positionList[i]] = "."
        return True
    else:
        nextLevel = set()
        for newPos in newPosList:
            if floor[newPos] == "[":
                nextLevel.add((newPos[0] + 1, newPos[1]))
                nextLevel.add((newPos[0], newPos[1]))
            elif floor[newPos] == "]":
                nextLevel.add((newPos[0] - 1, newPos[1]))
                nextLevel.add((newPos[0], newPos[1]))
            elif floor[newPos] == "O":
                nextLevel.add(newPos)
        if shiftUD(floor, list(nextLevel), dir, False):
            shiftUD(floor, list(nextLevel), dir, True)
            return True
        else:
            return False


def createMap1(warehouse):
    floor = {}
    height = 0
    for line in warehouse.split("\n"):
        width = 0
        for element in line: 
            if element == "@":
                floor[width, height] =  "."
                position = (width, height)
            elif element == "O":
                floor[width, height] = "O"
            else:
                floor[width, height] =  element
            width += 1
        height += 1
    return position, floor

def createMap2(warehouse):
    floor = {}
    height = 0
    for line in warehouse.split("\n"):
        width = 0
        for element in line: 
            if element == "@":
                floor[width, height] =  "."
                floor[width + 1, height] =  "."
                position = (width, height)
            elif element == "O":
                floor[width, height] = "["
                floor[width + 1, height] = "]"
            else:
                floor[width, height] = element
                floor[width + 1, height] = element
            width += 2
        height += 1
    return position, floor


def solve(filename):
    result1, result2 = 0, 0

    warehouse, commands = open(filename).read().split("\n\n")
    commands = commands.strip()
    position_1, floor_1 = createMap1(warehouse)
    position_2, floor_2 = createMap2(warehouse)

    directions = {"<": (-1, 0), ">": (1, 0), "^": (0, -1), "v": (0, 1)}

    for position, floor in [(position_1, floor_1), (position_2, floor_2)]:
        for cmd in commands:
            if cmd in "<>^v":
                dir = directions[cmd]
                if cmd in "<>":
                    if shiftLR(floor, position, dir):
                        position = (position[0] + dir[0], position[1] + dir[1])
                elif cmd in "^v":
                    if shiftUD(floor, [position], dir, True):
                        position = (position[0] + dir[0], position[1] + dir[1])

    result1 = calcGPS(floor_1)
    result2 = calcGPS(floor_2)
    return result1, result2


start = time.time()

p1, p2 = solve("input/input15-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input15.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
