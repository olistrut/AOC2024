import time
import re
import sys

from collections import deque
from collections import defaultdict

class Node: 
    def __init__(self, x, y, length, predecessor):
        self.x = x
        self.y = y
        self.length = length
        self.predecessor = predecessor


def solve(filename, bound_1, bound_2):
    result1, result2 = 0, 0

    track = {}
    walls = {}

    for y, line in enumerate(open(filename).readlines()):
        for x, c in enumerate(line):
            if c in [".", "S", "E"]:
                track[x, y] = "."
            if c == "S":
                start = (x, y)
            elif c == "E":
                goal = (x, y)
            elif c == "#":
                walls[x, y] = "#"
    width = x
    height = y

    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    # Walk along the race track to calculate upper bounds for cheats
    pos = Node(start[0], start[1], 0, None)
    visited = set()
    while pos != None:
        visited.add((pos.x, pos.y))
        for dx, dy in directions:
            nx = pos.x + dx
            ny = pos.y + dy
            if (nx, ny) in track and (nx, ny) not in visited:
                pos = Node(nx, ny, pos.length + 1, pos)
                break
        
        if (pos.x, pos.y) == goal:
            print("Found goal in", pos.length, "steps")
            race_path = {}
            while pos is not None:
                race_path[pos.x, pos.y] = pos
                if pos.predecessor != None:
                    pos.predecessor.next = pos
                pos = pos.predecessor
            break



    # Part 1 - for all wall elements, check if they could be a cheat element and if so 
    # calculate how many steps in the path we can save. 
    # This totally relies on the fact that there is only one path through the maze
    # Part 1 now being calculated within part 2
    #
    # cheats_1 = defaultdict(set)
    # for pos, node in reversed(race_path.items()):
    #     for dx, dy in directions:
    #         nx = node.x + dx
    #         ny = node.y + dy
    #         if (nx, ny) in walls and (nx + dx, ny + dy) in track: # found a shortcut
    #             saving = abs(race_path[nx + dx, ny + dy].length - race_path[node.x, node.y].length) - 2
    #             if saving >= bound_1:
    #                 cheats_1[saving].add ((nx, ny))
    #
    # for saving in sorted(cheats_1):
    #     result1 += len(cheats_1[saving])


    # Combined Part 1 and Part 2 implementation
    # Every cheat in part 2 wiil be a tuple of entry point, exit point and length of the wall passage
    cheats_1 = defaultdict(lambda: 0)
    cheats_2 = defaultdict(lambda: 0)
    max_cheat = 20

    for start_pos, node in reversed(race_path.items()):
        # Walk along the race track. For every path element, go through a search field of +/-20 in 
        # x and y directions as cheat exits.
        # For each of these, we test if taking the shortcut actually results in a saving
        # Note: A cheat doesn't have to go through walls only. It can also go along the track or 
        # cross the track
        for i in range(max(-max_cheat, -node.x), min(max_cheat + 1, width - node.x)):
            for j in range(max(-(max_cheat - abs(i)), -node.y), min(max_cheat - abs(i) + 1, height - node.y)):
                nx = node.x + i 
                ny = node.y + j 
                if (nx, ny) in race_path and race_path[nx, ny].length > race_path[start_pos].length:
                    saving = race_path[nx, ny].length - race_path[node.x, node.y].length - abs(i) - abs(j)
                    if saving >= bound_2:
                        cheats_2[node.x, node.y, nx, ny] = saving
                    if abs(i) + abs(j) == 2:
                        if saving >= bound_1:
                            cheats_1[node.x, node.y, nx, ny] = saving

    result1 = len(cheats_1)
    result2 = len(cheats_2)

    # Debug helper part 1 
    # buckets = defaultdict(lambda: 0)
    # for cheat_value in cheats_1.values():
    #   buckets[cheat_value] += 1
    # for bucket in sorted(buckets):
    #   print(buckets[bucket], "cheats with savings of", bucket)

    # Debug helper part 2 
    # buckets = defaultdict(lambda: 0)

    # for cheat_value in cheats_2.values():
    #   buckets[cheat_value] += 1
    # for bucket in sorted(buckets)           :
    #   print(buckets[bucket], "cheats with savings of", bucket)

    return result1, result2


start = time.time()
p1, p2 = solve("input/input20-sample.txt", 1, 50)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input20.txt", 100, 100)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
