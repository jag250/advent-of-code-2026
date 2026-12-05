import heapq
import math
import os
from collections import Counter
from operator import itemgetter


def day1(part: int):
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "day1.txt")
    with open(file_path, "r") as f:
        if part == 1:
            return part1(f)

        else:
            return part2(f)


def part1(f):
    return math.prod([t[0] for t in Counter(map(int, f)).most_common(3)])


def part2(f):
    return math.prod(
        [
            t[0]
            for t in heapq.nsmallest(
                3, Counter(int(l) for l in f).items(), key=itemgetter(1)
            )
        ]
    )
