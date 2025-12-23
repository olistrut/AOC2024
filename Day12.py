import time
from collections import deque, defaultdict


class Region:
    def __init__(self, crop, plots, perimeter, corners):
        self.crop = crop # the crop (letter) planted in the region
        self.plots = plots # number of plots (squares) in each region
        self.perimeter = perimeter # perimeter length for each region 
        self.corners = corners # number of corners (=sides) for the region


def solve(filename):
    result1, result2 = 0, 0

    field = defaultdict(lambda: ".")
    
    for y, line in enumerate(open(filename).readlines()):
        for x, c in enumerate(line.strip()):
            field[x, y] = c

    
    visited = set()
    regionQueue = deque()
    plotQueue = deque()

    regions = []

    regionQueue.append((0, 0))
    while len(regionQueue) > 0:

        currentPos = regionQueue.popleft()
        plotQueue.append(currentPos)

        if currentPos not in visited:
            currentCrop = field[currentPos]
            # print("Exploring a new region at", current, "for crop", currentCrop)

            region = Region(currentCrop, 0, 0, 0)
            regions.append(region)

            while len(plotQueue) > 0:
                currentPos = plotQueue.popleft()
                    
                if currentPos not in visited:                
                    visited.add(currentPos)
                    region.plots += 1

                    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        nx, ny =  currentPos[0] + dx, currentPos[1] + dy
                        if field[nx, ny] == currentCrop:
                            plotQueue.append((nx, ny))
                        elif field[nx, ny] != ".":
                            region.perimeter += 1
                            regionQueue.append((nx, ny))
                        else:
                            region.perimeter += 1

                    # identify corners of current area
                    for searchfields in [[(-1, 0), (0, -1)], [(0, -1), (1, 0)], [(1, 0), (0, 1)], [(0, 1), (-1, 0)]]: # "outer" corners where two neighbouring fields are different
                        nx1, ny1 =  currentPos[0] + searchfields[0][0], currentPos[1] + searchfields[0][1]
                        nx2, ny2 =  currentPos[0] + searchfields[1][0], currentPos[1] + searchfields[1][1]
                        if field[nx1, ny1] != currentCrop and field[nx2, ny2] != currentCrop: # corner
                            region.corners += 1
                    
                    for searchfields in [[(1, -1), (0, -1), (1, 0)], [(1, 1), (1, 0), (0, 1)], [(-1, 1), (-1, 0), (0, 1)], [(-1, -1), (-1, 0), (0, -1)]]: # "inner" corners
                        nx1, ny1 =  currentPos[0] + searchfields[0][0], currentPos[1] + searchfields[0][1]
                        nx2, ny2 =  currentPos[0] + searchfields[1][0], currentPos[1] + searchfields[1][1]
                        nx3, ny3 =  currentPos[0] + searchfields[2][0], currentPos[1] + searchfields[2][1]

                        if field[nx1, ny1] != currentCrop and field[nx1, ny1] != "." and field[nx2, ny2] == currentCrop and field[nx3, ny3] == currentCrop: # corner
                            region.corners += 1

            result1 += region.plots * region.perimeter
            result2 += region.plots * region.corners

    #for region in regions:
        # print(region.crop, region.plots, region.perimeter, region.corners)

    return result1, result2


start = time.time()

p1, p2 = solve("input/input12-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input12.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
