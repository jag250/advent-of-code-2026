import os
import sys
from io import TextIOWrapper


def day5(part: int):
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "day5.txt")
    with open(file_path, "r") as f:
        if part == 1:
            return part1(f)

        else:
            return part2(f)


def press_button(n: int, button: str) -> int:
    if button.isdigit():
        res = n * 10 + int(button)

    elif button.startswith("*"):
        res = n * int(button[1:])

    elif button.startswith("/"):
        res = n // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        res = int(str(n).replace(a, b))

    elif button == "oct":
        res = int(oct(n)[2:])

    elif button == "bksp":
        res = n // 10

    else:
        print("unexpected button!")
        return -9999999999

    return n if len(str(res)) > 4 else res


def part1(f: TextIOWrapper):
    buttons = [b.strip("[]") for b in f.read().split()]
    res = set()
    curr = 0
    # -1 means no button pressed
    for i in range(-1, len(buttons)):
        for j in range(-1, len(buttons)):
            for k in range(-1, len(buttons)):
                if i != -1:
                    curr = press_button(curr, buttons[i])

                if j != -1:
                    curr = press_button(curr, buttons[j])

                if k != -1:
                    curr = press_button(curr, buttons[k])

                res.add(curr)
                curr = 0

    return sum(res)


def helper(
    curr_num: int, curr_idx: int, buttons: list[str], numbers_seen: set[int]
) -> None:
    new_num = press_button(curr_num, buttons[curr_idx])
    if new_num in numbers_seen:
        return

    numbers_seen.add(new_num)

    for i in range(len(buttons)):
        helper(new_num, (curr_idx + i) % len(buttons), buttons, numbers_seen)


def part2(f: TextIOWrapper):
    sys.setrecursionlimit(5000)
    buttons = [b.strip("[]") for b in f.read().split()]
    numbers_seen = set()
    helper(0, 0, buttons, numbers_seen)
    return sum(numbers_seen)
