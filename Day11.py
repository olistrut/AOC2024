import time


def recursiveSolve(stone, cache, n):
    if n == 0:
        return 1
    elif (stone, n) in cache:
        return cache[(stone, n)]
    elif stone == 0:
        cache[1, n-1] = recursiveSolve(1, cache, n-1)
        return cache[1, n-1]
    elif len(str(stone)) % 2 == 0:
        left, right = int(str(stone)[:len(str(stone))//2]), int(str(stone)[len(str(stone))//2:])
        cache[left, n-1] = recursiveSolve(left, cache, n-1)
        cache[right, n-1] = recursiveSolve(right, cache, n-1)
        return cache[left, n-1] + cache[right, n-1]
    else:
        cache[stone*2024, n-1] = recursiveSolve(stone*2024, cache, n-1)
        return cache[stone*2024, n-1]


def solve(filename):
    stones = list(map(int, list(open(filename).read().split())))

    cache = {}
    result1, result2 = 0, 0

    for s in stones:
        result1 += recursiveSolve(s, cache, 25)
        result2 += recursiveSolve(s, cache, 75)

    return result1, result2


start = time.time()

p1, p2 = solve("input/input11-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input11.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
