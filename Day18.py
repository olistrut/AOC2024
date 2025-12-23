import time
from collections import defaultdict
from queue import PriorityQueue

def estimateDistance(source, target):
    return abs(source[0] - target[0]) + abs(source[1] - target[1])

def shortestPath(field, goal):
    # A* algorithm to find one shortest path
    # cost == none signals infinity
    start = (0, 0)

    openSet = PriorityQueue()
    openSet.put((0, start))

    costs = defaultdict(lambda: None)
    estimatedCosts = defaultdict(lambda: None)
    costs[start] = 0
    predecessors = {}

    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]


    while not openSet.empty():
        _, current = openSet.get()

        if current == goal:
            # only for visualisation
            # inPath = {}
            # while current in predecessors:
            #     inPath[current] = True
            #     current = predecessors[current]
            # for y in range(goal[1]+1):
            #     for x in range(goal[0]+1):
            #         if (x, y) in inPath:
            #             print("o", end="")
            #         else:
            #             print(field[x, y], end="")
            #     print()

            return costs[current]

        else:
            for (dx, dy) in directions:
                neighbour = (current[0] + dx, current[1] + dy)
                if neighbour in field and field[neighbour] != "#" : # ensure we stay in bounds
                    tentative_gScore = costs[current] + 1

                    if costs[neighbour] == None or tentative_gScore < costs[neighbour]:
                        predecessors[neighbour] = current # Only needed if we want to display the path
                        costs[neighbour] = tentative_gScore
                        estimatedCosts[neighbour] = tentative_gScore + estimateDistance(neighbour, goal)
                        openSet.put((tentative_gScore, neighbour))

def dropN(lines, goal, drops):
    field = {}

    for y in range(goal[1]+1):
        for x in range(goal[0]+1):
            field[x, y] = "."
        
    for i in range(drops):
        line = lines[i].strip()
        x, y = map(int, line.strip().split(","))
        field[x, y] = "#"

    return shortestPath(field, goal)



def solve(filename, goal, drops):
    result1, result2 = 0, 0

    lines = open(filename).readlines()
    
    result1 = dropN(lines, goal, drops)

    # binary search to find lowest drop count blocking all paths
    low = 0
    high = len(lines)
    mid = 0
 
    while low < high:
       
        mid = (high + low) // 2
        l = dropN(lines, goal, low)
        m = dropN(lines, goal, mid)
        h = dropN(lines, goal, high)
        
        if high - low == 1:
            if h:
                mid = high
            break
        else:
            if m and not h:
                low = mid
            elif l and not m:
                high = mid
            else:
                break
    
    result2 = tuple(map(int, lines[mid].strip().split(",")))

    return result1, result2


start = time.time()
p1, p2 = solve("input/input18-sample.txt", (6, 6), 12)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input18.txt", (70, 70), 1024)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
