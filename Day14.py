import time
import re

class Robot:
    def __init__(self, x, y, xDir, yDir):
        self.x = x
        self.y = y
        self.xDir = xDir
        self.yDir = yDir


def solve(filename, width, height):
    result1, result2 = 0, 0
    robots = []
    robots100 = []
    robots2024 = []

    for line in open(filename).readlines():
        matches = re.findall("p\=(\d+)\,(\d+) v\=([+-]*\d+),([+-]*\d+)", line)
        pos = (int(matches[0][0]), int(matches[0][1]))
        dir =  (int(matches[0][2]), int(matches[0][3]))
        #print("Pos", pos, "Dir", dir)
        robots2024.append(Robot(pos[0], pos[1], dir[0], dir[1]))

        robots100.append(Robot(pos[0], pos[1], dir[0], dir[1]))
        robots.append(Robot(pos[0], pos[1], dir[0], dir[1]))

    for robot in robots100:
        robot.x = (robot.x + robot.xDir * 100) % width
        robot.y = (robot.y + robot.yDir * 100) % height
    
    quadrants = [0, 0, 0 ,0]

    
    while len(robots) > 100: # only run for part 2
        result2 += 1
        countX = 0

        for robot in robots2024:
            robot.x = (robot.x + robot.xDir ) % width
            robot.y = (robot.y + robot.yDir ) % height
            if robot.x == width // 2:
                countX += 1

        if countX >= 34:
            print(result2)
            for y in range(10, height+1-10):
                for x in range(width+1):
                    found = False
                    for robot in robots2024:
                        if robot.x == x and robot.y == y:
                            found = True
                            print("#", end="")
                            break
                    if not found:
                        print(".", end="")
                print()

            if input("x<enter> to exit") == "x":
                break


    for y in range(10, height+1-10):
        for x in range(width+1):
            found = False
            for robot in robots:
                if robot.x == x and robot.y == y:
                    found = True
                    print("#", end="")
                    break
            if not found:
                print(".", end="")
        print()


    answer = ""
    # answer = input("Press y<enter> to run part 2")
    if answer == "y":
        while answer != "x":
            for robot in robots:
                robot.x = (robot.x + robot.xDir) % width
                robot.y = (robot.y + robot.yDir) % height

            for y in range(30, height+1-15):
                for x in range(width+1):
                    found = False
                    for robot in robots:
                        if robot.x == x and robot.y == y:
                            found = True
                            print("#", end="")
                            break
                    if not found:
                        print(".", end="")
                print()
            

            answer = input("Press x<enter> to exit at current count or <enter> to continue")
            result2 += 1
 
    quadrants = [0, 0, 0 ,0]
    for robot in robots100:
        if robot.x > width // 2:
            if robot.y > height // 2:
                quadrants[3] += 1
            elif robot.y < height // 2:
                quadrants[1] += 1
        elif robot.x < width // 2 :
            if robot.y < height // 2:
                quadrants[0] += 1
            elif robot.y > height // 2:
                quadrants[2] += 1

    result1 = quadrants[0] * quadrants[1] * quadrants[2] * quadrants[3]

    return result1, result2


start = time.time()

p1, p2 = solve("input/input14-sample.txt", 11, 7)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

# 229638240 is too high
# 221130000 is too
p1, p2 = solve("input/input14.txt", 101, 103)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
