import time
from collections import defaultdict


def solve(filename):
    result1, result2 = 0, 0

    m = defaultdict(lambda: -1)

    trailheads = set()

    for y, line in enumerate(open(filename).read().split()):
        for x, c in enumerate(line):
            m[x, y] = int(c)
            if int(c) == 0:
                trailheads.add((x, y))

    for s in trailheads:
        queue = [s]
        visited = set()

        # BFS from each trailhead
        while queue:

            x, y = queue.pop(0)
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = x + dx, y + dy

                if m[x, y] == 8 and m[nx, ny] == 9:
                    if (nx, ny) not in visited:
                        # For part 1 only count each peak once
                        result1 += 1
                    # For part 2 count each path to the peak (each time we reach a peak)
                    result2 += 1
                    visited.add((nx, ny))

                elif m[nx, ny] == m[x, y] + 1:
                    queue.append((nx, ny))
                    visited.add((nx, ny))

    return result1, result2


start = time.time()

p1, p2 = solve("input/input10-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input10.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
