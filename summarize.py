"""Summarize the ten transcribed attempts, not the lab export."""
import csv
from pathlib import Path

totals = {}
with Path(__file__).with_name("results.csv").open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        seconds, passed, independent = map(int, (row["seconds"], row["page_pass"], row["independent"]))
        if not 0 <= independent <= passed <= 1 or seconds < 0:
            raise ValueError(row)
        tasks = totals.setdefault(row["setup"], {})
        if row["task"] in tasks:
            raise ValueError("Duplicate attempt")
        tasks[row["task"]] = (seconds, passed, independent)

print("setup | seconds | page passes | independent")
for setup, tasks in totals.items():
    print(setup, *map(sum, zip(*tasks.values())), sep=" | ")
