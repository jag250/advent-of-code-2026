import os
from io import TextIOWrapper


def day4(part: int):
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "day4.txt")
    with open(file_path, "r") as f:
        if part == 1:
            return part1(f)
        
        else:
            return part2(f)

def check_str(s1, s2):
    for a, b in s1, s2:
        if a != b:
            if a != "?" and b != "?":
                return False

            elif a == "?":
                pass


    return True


def part1(f: TextIOWrapper):
    res = 0
    for l in f:
        for s in range(1, len(l)):
            initial_string = "?" * s
            for i in range(0, len(l)-1, s):
                if not check_str(initial_string, l[i:i+s]):
                    break

            else:
                res += s

    return res
                

def part2(f: TextIOWrapper):
    res = 0
    return res