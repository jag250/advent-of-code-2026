import os
from io import TextIOWrapper


def day3(part: int):
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "day3.txt")
    with open(file_path, "r") as f:
        if part == 1:
            return part1(f)

        else:
            return part2(f)


def part1(f: TextIOWrapper):
    res = 0
    g = [list(l.strip()) for l in f]
    for i, r in enumerate(g):
        for j, c in enumerate(r):
            if c == "#":
                k = j + 1
                while k < len(r):
                    if (
                        r[k] == "#"
                        and i + k - j < len(g)
                        and g[i + k - j][j] == g[i + k - j][k] == "#"
                    ):
                        res += 1
                    k += 1

    return res


def part2(f: TextIOWrapper):
    res = 0
    g = [list(l.strip()) for l in f]
    for i, r in enumerate(g):
        for j, c in enumerate(r):
            if c == "#":
                # super weird iteration. check for 2nd corner anywhere bottom-right of the chosen #
                l = i
                while l < len(g):
                    k = j + 1
                    while k < len(r):
                        # vector from point A to B is (l-i, k-j)
                        # 90 degree clockwise rotation vector should be (k-j, -(l-i)) and add to our first point to get our third point
                        # then add the original vector to the new point to get the 4th one
                        # after simplification, third point is found at {i+k-j, j-l+i} and fourth at {k-j+l, k-l+i}
                        if (
                            g[l][k] == "#"
                            and i + k - j < len(g)
                            and 0 <= j - l + i
                            and k - j + l < len(g)
                            and g[i + k - j][j - l + i] == "#"
                            and g[k - j + l][k - l + i] == "#"
                        ):
                            res += 1
                        k += 1

                    l += 1
    return res
