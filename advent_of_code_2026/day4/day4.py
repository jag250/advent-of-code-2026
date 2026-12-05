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


def find_min_instructions(l: str) -> int:
    k = l.strip()
    for s in range(1, len(k)):
        initial_str = ["?"] * s
        for i in range(0, len(k), s):
            curr_str = k[i : i + s]
            for j in range(s):
                if (
                    j < len(curr_str)
                    and initial_str[j] != curr_str[j]
                    and curr_str[j] != "?"
                ):
                    if initial_str[j] == "?":
                        initial_str[j] = curr_str[j]

                    else:
                        break

            else:
                continue

            break
        else:
            return s

    return len(k)


def part1(f: TextIOWrapper):
    res = 0
    for l in f:
        res += find_min_instructions(l)

    return res


def part2(f: TextIOWrapper):
    return find_min_instructions("".join([l.strip() for l in f]))
