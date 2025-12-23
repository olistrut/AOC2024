import time
from itertools import product
from collections import defaultdict

def recursive_search(start, sets, dense_set):
    dense_set.add(start)
    for node in sets[start]:
        if node not in dense_set: # this check is not deeded, but speeds things up
            if all(node2 in sets[node] for node2 in dense_set):
                # step down only if node is connected to all nodes already in dense_set
                tmp_set = recursive_search(node, sets, dense_set.copy())
                if len(tmp_set) > len(dense_set):
                    dense_set = tmp_set
    return dense_set

def solve(filename):
    result1, result2 = 0, 0
    sets = defaultdict(lambda: set())

    for line in open(filename).readlines():
        a, b = line.strip().split("-")
        sets[a].add(b)
        sets[b].add(a)

    # find all interconnected triples
    interconnected_triples = set()
    for root, nodes in sets.items():
        for node1, node2 in product(nodes, repeat=2):
            if node2 in sets[node1] and any(s[0] == "t" for s in (root, node1, node2)):
                interconnected_triples.add(tuple(sorted((root, node1, node2))))

    result1 = len(interconnected_triples)

    max_len = 0
    for root in sets: 
        # for each starting point root (connected to all nodes in v)
        # we run a recursive search trying all possible subsets of nodes
        dense_set = recursive_search(root, sets, set())
        if len(dense_set) > max_len:
            result2 = my_string = ','.join(map(str, sorted(dense_set)))
            max_len = len(dense_set)

    return result1, result2


start = time.time()
p1, p2 = solve("input/input23-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input23.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
