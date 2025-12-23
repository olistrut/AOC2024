import time
from collections import defaultdict
from collections import deque
from queue import PriorityQueue

class Node: 
    def __init__(self, x, y, direction, predecessor, costToNode):
        self.x = x
        self.y = y
        self.direction = direction
        self.predecessor = predecessor
        self.costToNode = costToNode

def estimateDistance(source, target):
    return abs(source[0] - target[0]) + abs(source[1] - target[1])

def solve(filename):
    result1 = 0

    width = 0
    start = (0, 0)
    goal = (0, 0)
    nodes = {}

    # Possible directions we can take in the next step depending on the current direction, avoiding going back
    directions = {(1, 0): [(1, 0), (0, 1), (0, -1)], 
                  (-1, 0): [(-1, 0), (0,1), (0, -1)],
                  (0, 1): [(1,0), (-1, 0), (0,1)],
                  (0, -1): [(1, 0), (-1, 0), (0, -1)]}

    costs = defaultdict(lambda: 1001)
    costs[(1, 0, (1,0))] = 1
    costs[(-1, 0, (-1,0))] = 1
    costs[(0, 1, (0,1))] = 1  
    costs[(0, -1, (0,-1))] = 1

    for height, line in enumerate(open(filename).readlines()):
        for width, c in enumerate(line):
            if c != "#":
                if c == "S":
                    start = (width, height)
                elif c == "E":
                    goal = (width, height)
                nodes[width, height] = Node(width, height, None, None, None)


    # Part 1 - Find shortest path
    # cost == none signals infinity
    openSet = PriorityQueue()
    openSet.put((0, start))

    nodes[start] = Node(start[0], start[1], (1, 0), None, 0)

    while not openSet.empty():
        _, pos = openSet.get()

        current = nodes[pos]

        if (current.x, current.y) == goal:
            result1 = nodes[goal].costToNode
        else:
            for (dx, dy) in directions[current.direction]:
                neighbour = (current.x + dx, current.y + dy)
                if neighbour in nodes: # ensure we stay in bounds - outer walls are not set up as nodes
                    tentative_gScore = current.costToNode + costs[(dx, dy, current.direction)]

                    if nodes[neighbour].costToNode == None or tentative_gScore < nodes[neighbour].costToNode:
                        # nodes[neighbour].predecessor = current # Only needed if we want to display the path
                        nodes[neighbour].costToNode = tentative_gScore
                        nodes[neighbour].direction = (dx, dy)
                        openSet.put((tentative_gScore, neighbour))

    # part 2: DFS with result1 as upper bound
    queue = deque()
    queue.append(Node(start[0], start[1], (1,0), None, 0))
    benches = set()

    while queue:
        current = queue.pop()
        if (current.x, current.y) == goal:
            result1 = nodes[goal].costToNode

            # trace back all paths to start and add to set benches
            backQueue = deque([current])
            while backQueue:
                node = backQueue.popleft()
                benches.add((node.x, node.y))
                if node.predecessor != None: 
                    backQueue.append(node.predecessor)

        else:
            for (dx, dy) in directions[current.direction]:
                neighbour = (current.x + dx, current.y + dy)
                if neighbour in nodes: # this ensures we stay in bounds
                    tentative_gScore = current.costToNode + costs[(dx, dy, current.direction)]
                    
                    # Path cannot be shorter than what we have seen in part 1, so we can use the data in nodes[].costToNode as a bound
                    if tentative_gScore == nodes[neighbour].costToNode or tentative_gScore == nodes[neighbour].costToNode + 1000:
                        # No need to update nodes[costToNode] as that is the lowest possible number already
                        if tentative_gScore <= result1 :
                            queue.append(Node(neighbour[0], neighbour[1], (dx, dy), current, tentative_gScore))

    return result1, len(benches)


start = time.time()
p1, p2 = solve("input/input16-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input16.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
