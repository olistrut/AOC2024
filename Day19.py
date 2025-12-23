import time
import re
from collections import defaultdict

def construct(pattern, towels): # part 1 only - simple recursive solution
    for towel in towels:
        if pattern == towel:
            return True            
        elif len(pattern) > len(towel):
            if pattern[0:len(towel)] == towel:
                if construct(pattern[len(towel):], towels): 
                    return True
    return False

def searchPatterns(patternSet, towels, minElements, maxElements): # working part 2 implementation - way to slow for input data
    result = 0
    print(minElements, maxElements)
    for i in range(minElements, maxElements+1):
        for pattern in itertools.product(towels, repeat=i):
            pattern = "".join(pattern)
            if pattern in patternSet:
                result += 1
    return result

def part_1_and_2(patterns, towels):
    result1, result2 = set(), 0

    prefix_table = defaultdict(set)
    for pattern in patterns:
        for i in range(1, len(pattern)+1):
            prefix_table[i].add(pattern[:i])


    candidates = defaultdict(lambda: defaultdict(int))
    candidates[0][""] = 1

    current_length = 0
    while candidates[current_length]:
        for candidate, candidate_count in candidates[current_length].items():
            for towel in towels:
                new_candidate = candidate + towel
                if new_candidate in patterns:
                    result2 += candidates[current_length][candidate]
                    result1.add(new_candidate)
                    continue
                elif new_candidate in prefix_table[len(new_candidate)]:
                    candidates[len(new_candidate)][new_candidate] += candidate_count
        current_length += 1
    return len(result1), result2

def solve(filename):
    result1, result2 = 0, 0

    line, block = open(filename).read().split("\n\n")
    patterns = set(block.split("\n"))

    # eliminate towels that do not show up in any patterns
    towels = set()
    for towel in re.findall("(\w+)", line):
        for pattern in patterns:
            if towel in pattern:
                towels.add(towel)
                break

    result1, result2 = part_1_and_2(patterns, towels)
    return result1, result2


start = time.time()
p1, p2 = solve("input/input19-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input19.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
