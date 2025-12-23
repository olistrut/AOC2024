import time
from collections import defaultdict
import functools


def solve(filename):
    result1 = 0
    result2 = 0

    sortOrder = defaultdict(lambda: [])

    def page_cmp(p1, p2):
        nonlocal sortOrder
        if p2 in sortOrder[p1]:
            return -1
        else:
            return 1


    rules, books = open(filename).read().split("\n\n")
    rules = rules.split("\n")
    for rule in rules:
        before, after = rule.split("|")
        sortOrder[before].append(after)

    booksToUpdate = []

    for b, book in enumerate(books.strip().split("\n")):
        pages = book.split(",")
        correct = True
        for i, before in enumerate(pages):
            for j, after in enumerate(pages[i+1:]):
                so = sortOrder[before]
                if after not in sortOrder[before]:
                    correct = False
                    break
            if not correct:
                break

        if correct: 
            result1 += int(pages[len(pages) // 2])
        else:
            booksToUpdate.append(book)
            # print("Reordering book", b)
            pages = sorted(pages, key = functools.cmp_to_key(page_cmp))
            # print("Reordered to ", pages)
            result2 += int(pages[len(pages) // 2])

    return result1, result2


start = time.time()

filename = "input/input05-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

filename = "input/input05.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
