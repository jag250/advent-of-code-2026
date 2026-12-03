from typing import Collection
from collections import Counter
import os
from io import TextIOWrapper


def day2(part: int):
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "day2.txt")
    with open(file_path, "r") as f:
        if part == 1:
            return part1(f)
        
        else:
            return part2(f)


COLORS = {
    "r" : 0,
    "o" : 1, 
    "y" : 2, 
    "g" : 3, 
    "b" : 4, 
    "v" : 5, 
}

def distance(old_pos: str, new_pos: str) -> int:
    a = COLORS[old_pos]
    b = COLORS[new_pos]
    if a == b:
        return 6

    elif a < b:
        return b - a

    else:
        return (b-a)%6


def part1(f: TextIOWrapper):
    res = 0
    curr_pos = "r"
    for color in f.read():
        res += distance(curr_pos, color)
        curr_pos = color

    return res
                

def part2(f: TextIOWrapper):
    res = 0
    # If we have all 6 colors in the input, we are guaranteed to get a distance of 5 on each color switch
    # and we'll switch colors 5 times, so we can probably math this out to get O(1) time.
    # I'd bet there's a color missing so I'll do this right the first time.
    # The optimal ordering is r -> v -> b -> g -> y -> o so we just check for existence in this order to determine how far we travel during transitions
    s = f.read()

    total_colors = len(s)
    unique_colors = set(s)
    transitions = len(unique_colors)

    curr_pos = "r"
    for color in ("r", "v", "b", "g", "y", "o"):
        if color in unique_colors:
            res += distance(curr_pos, color)
            curr_pos = color
    
    res += (total_colors-transitions)*6
    return res
