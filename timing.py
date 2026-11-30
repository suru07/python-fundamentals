"""Summarise synthetic delay measurements, in milliseconds."""
import csv
import sys
from collections import defaultdict
from math import isfinite
from pathlib import Path
from statistics import mean


def summarise(path):
    groups = defaultdict(list)
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source)
        if not {"setting", "delay_ms"}.issubset(rows.fieldnames or []):
            raise ValueError("Expected setting and delay_ms columns")
        for row in rows:
            label = (row["setting"] or "").strip()
            delay = float(row["delay_ms"] or "nan")
            if not label or not isfinite(delay) or delay < 0:
                raise ValueError(f"Invalid measurement on line {rows.line_num}")
            groups[label].append(delay)
    if not groups:
        raise ValueError("At least one measurement is required")
    for label, values in sorted(groups.items()):
        print(f"{label}: {len(values)} trials, mean {mean(values):.1f} ms")


if __name__ == "__main__":
    try:
        summarise(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample.csv"))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
