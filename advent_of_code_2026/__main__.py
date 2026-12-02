import importlib
from datetime import datetime
from zoneinfo import ZoneInfo

import aocd
import click

from advent_of_code_2026.fetch_data import add_data_to_file
from advent_of_code_2026.generate_files import create_day_file


def dynamic_import_day(day):
    try:
        module = importlib.import_module(f"advent_of_code_2026.day{day}.day{day}")
        return getattr(module, f"day{day}")
    except ImportError:
        create_day_file(day)
        try:
            return dynamic_import_day(day)
        except ImportError as e:
            print(f"Failed to import day {day} even after creating file: {e}")
            raise e


@click.command()
@click.argument("part", type=click.IntRange(min=1, max=2))
@click.argument(
    "day",
    type=click.IntRange(min=1, max=12),
    default=lambda: datetime.now(ZoneInfo("America/New_York")).day,
)
@click.option("-s", "--submit", is_flag=True, default=False)
def main(part: int, day: int, submit: bool):
    add_data_to_file(day=day)
    sol = dynamic_import_day(day)(part)
    print(sol)

    part_num_to_string = {1: "a", 2: "b"}
    if sol and submit:
        print("Submitting...")
        aocd.submit(sol, part=part_num_to_string[part], day=day, year=2026)
