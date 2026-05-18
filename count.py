import csv
import sys

csv.field_size_limit(sys.maxsize)

CSV1 = "/root/.claude/uploads/f3a603c3-26bd-4e34-944a-98ca41de1ed5/96b27f43-roofing110part1_20260518T110943544Z_OK_ONLY_MILLIONVERIFIER1779125343471.COMDefaultviewexport.csv"
OUT = "/home/user/main/output/roofing110part1_deduped.csv"

for path in [CSV1, OUT]:
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # header
        n = sum(1 for _ in reader)
    print(f"{path}: {n} data rows")
