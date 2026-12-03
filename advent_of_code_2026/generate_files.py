import inspect
import os
from pathlib import Path

template = inspect.cleandoc("""
    import os
    from io import TextIOWrapper


    def day%d(part: int):
        current_dir = os.path.dirname(__file__)
        file_path = os.path.join(current_dir, "day%d.txt")
        with open(file_path, "r") as f:
            if part == 1:
                return part1(f)
            
            else:
                return part2(f)


    def part1(f: TextIOWrapper):
        res = 0
        return res
                    

    def part2(f: TextIOWrapper):
        res = 0
        return res
""")


def create_day_file(day):
    if not Path(f"advent_of_code_2026/day{day}").exists():
        os.mkdir(f"advent_of_code_2026/day{day}")
    with open(Path(f"advent_of_code_2026/day{day}/day{day}.py"), "w") as f:
        f.write(template % (day, day))
