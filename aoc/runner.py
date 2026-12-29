"""Load, run, time and verify day solutions."""

from __future__ import annotations

import importlib
import time
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "solutions"
INPUTS = ROOT / "inputs"


def input_path(day: int) -> Path:
    return INPUTS / f"day{day:02}.txt"


def get_input(day: int) -> str:
    path = input_path(day)
    data = path.read_text() if path.exists() else ""
    if not data.strip():
        raise SystemExit(f"Paste your puzzle input into {path.relative_to(ROOT)}")
    return data


def load_day(day: int) -> ModuleType:
    return importlib.import_module(f"solutions.day{day:02}")


def existing_days() -> list[int]:
    return sorted(int(p.stem[3:]) for p in SOLUTIONS.glob("day[0-9][0-9].py"))


def _fmt_time(seconds: float) -> str:
    return f"{seconds * 1000:.1f} ms" if seconds < 1 else f"{seconds:.2f} s"


def run_day(day: int, parts: tuple[int, ...] = (1, 2), example: bool = False) -> dict[int, object]:
    module = load_day(day)
    data = module.EXAMPLE if example else get_input(day)
    prefix = "EXAMPLE" if example else "ANSWER"
    print(f"Day {day:02}{' (example)' if example else ''}")
    results = {}
    for part in parts:
        start = time.perf_counter()
        answer = getattr(module, f"part{part}")(data)
        elapsed = time.perf_counter() - start
        results[part] = answer
        expected = getattr(module, f"{prefix}_PART{part}", None)
        if expected is None or answer is None:
            mark = ""
        else:
            mark = "OK" if str(answer) == str(expected) else f"WRONG (expected {expected})"
        print(f"  Part {part}: {str(answer):<20} {mark:<5} [{_fmt_time(elapsed)}]")
    return results


def new_day(day: int) -> Path:
    path = SOLUTIONS / f"day{day:02}.py"
    if path.exists():
        print(f"{path.relative_to(ROOT)} already exists")
    else:
        template = (Path(__file__).parent / "day_template.txt").read_text()
        path.write_text(template.replace("{day}", str(day)))
        print(f"Created {path.relative_to(ROOT)}")
    inp = input_path(day)
    if not inp.exists():
        INPUTS.mkdir(exist_ok=True)
        inp.touch()
        print(f"Created {inp.relative_to(ROOT)} - paste your puzzle input here")
    return path
