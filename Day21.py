import time
import re
from functools import lru_cache

def get_paths(pad, start, end):
    from_x, from_y = pad[start]
    to_x, to_y = pad[end]
    dx = to_x - from_x
    dy = to_y - from_y

    directions = {">": (1, 0), "v": (0, 1), "<": (-1, 0), "^": (0, -1)}
    
    if dx > 0:
        x_char = ">"
    elif dx < 0:
        x_char = "<"
    else:
        x_char = ""
    
    if dy > 0:
        y_char = "v"
    elif dy < 0:
        y_char = "^"
    else:
        y_char = ""


    # construct all combinations with the right number of the respective
    # horizontal and vertical direction characters
    paths = [""]
    for i in range(abs(dx) + abs(dy)):
        new_paths = []
        for path in paths:
            if x_char in "<>" and path.count(x_char) < abs(dx):
                new_paths.append(path + x_char)
            if y_char in "^v" and path.count(y_char) < abs(dy):
                new_paths.append(path + y_char)
        paths = new_paths

    # filter out panic paths
    panics = set()
    for i, path in enumerate(paths):
        pos = pad[start]
        for p in path:
            nx, ny = directions[p]
            pos = (pos[0] + nx, pos[1] + ny)
            if pad["X"] == pos:
                # we have hit the panic spot - delete this path
                panics.add(i)
                break
    
    for i in panics:
        del paths[i]

    for i, path in enumerate(paths):
        paths[i] = path + "A"

    return paths

def recursive_robot(path, level, max_levels):
    global robotpad_coordinates     

    if level == max_levels + 1:
        return [path]
    start = "A"
    new_path = ""
    paths_2 = [""]
    for c in path:
        new_paths = get_paths(robotpad_coordinates, start, c)
        start = c
    
        tmp_paths = []
        for p2 in paths_2:
            for new_path in new_paths:
                tmp_path = p2 + new_path
                tmp_paths.append(tmp_path)
        
        paths_2 = tmp_paths

    resulting_paths = []
    for path in paths_2:
        resulting_paths.extend(recursive_robot(path, level + 1, max_levels))

    return resulting_paths

@lru_cache
def recursive_robot_len(path, level, max_levels):
    global robotpad_coordinates
    global codepad_coordinates
    if level == 0:
        pad = codepad_coordinates
    else:
        pad = robotpad_coordinates
    if level == max_levels + 1:
        #return [path]
        return len(path)
    start = "A"
    new_path = ""
    paths_2 = [""]
    min_len = None
    result = 0

    for c in path:
        new_paths = get_paths(pad, start, c)
        start = c
        min_len = None
        for path in new_paths:
            x = recursive_robot_len(path, level + 1, max_levels)
            if min_len == None or x < min_len:
                min_len = x
        result += min_len

    return result



codepad_coordinates = {"7": (0, 0), "8": (1, 0), "9": (2, 0), 
                        "4": (0, 1), "5": (1, 1), "6": (2, 1),
                        "1": (0, 2), "2": (1, 2), "3": (2, 2),
                        "X": (0, 3), "0": (1, 3), "A": (2, 3)}

robotpad_coordinates = {"X": (0, 0), "^": (1, 0), "A": (2, 0), 
                               "<": (0,1), "v": (1, 1), ">": (2, 1)}


def solve(filename, levels):
    result1, result2 = 0, 0
    global robotpad_coordinates     
    global codepad_coordinates

    for code in open(filename).readlines():
        code = code.strip()
        last_pos = "A" # 
        result_pt1 = 0
        result_pt2 = 0
        # part 1 - actually calculating and returning all possible command strings
        # for code_press in code:
        #     paths_1 = get_paths(codepad_coordinates, last_pos, code_press)
        #     last_pos = code_press
        #     full_paths = []
        #     for path in paths_1:
        #         full_paths.extend(recursive_robot(path, 1, 2))
        #     result_pt1 += len(sorted(full_paths, key=len)[0])

        # part 1 - counting only
        result_pt1 += recursive_robot_len(code, 0, 2)
        
        # part 2 - getting length of one of the minimum command strings only
        result_pt2 += recursive_robot_len(code, 0, 25)

        #print("Code: ", code, result_pt1)
        #print("Code: ", code, result_pt2)

        result_pt1 *= int(code[:len(code)-1])
        result_pt2 *= int(code[:len(code)-1])

        result1 += result_pt1
        result2 += result_pt2

    return result1, result2

start = time.time()
p1, p2 = solve("input/input21-sample.txt", 0)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input21.txt", 100)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
