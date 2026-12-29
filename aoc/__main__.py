"""Command line entry point: `python -m aoc <command> ...`

  python -m aoc new 5            scaffold solutions/day05.py and an empty inputs/day05.txt
  python -m aoc run 5            run both parts on your input (timed, checked vs ANSWER_PARTn)
  python -m aoc run 5 -e         run on the EXAMPLE in the solution file
  python -m aoc run 5 -p 2       run only part 2
  python -m aoc run              run every day that exists
"""

from __future__ import annotations

import argparse

from aoc import runner


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code 2026 helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="create a solution file and empty input file")
    p_new.add_argument("day", type=int)

    p_run = sub.add_parser("run", help="run solutions")
    p_run.add_argument("day", type=int, nargs="?", help="omit to run all days")
    p_run.add_argument("-p", "--part", type=int, choices=(1, 2))
    p_run.add_argument("-e", "--example", action="store_true", help="use EXAMPLE input")

    args = parser.parse_args(argv)

    if args.command == "new":
        runner.new_day(args.day)
    elif args.command == "run":
        parts = (args.part,) if args.part else (1, 2)
        days = [args.day] if args.day else runner.existing_days()
        for day in days:
            runner.run_day(day, parts, example=args.example)


if __name__ == "__main__":
    main()
