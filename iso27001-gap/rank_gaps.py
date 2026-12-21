"""Rank the open gaps by risk (likelihood x impact) and count each status."""
import csv
from collections import Counter
from pathlib import Path

with open(Path(__file__).parent / "gaps.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(dict(Counter(r["status"] for r in rows)))
for r in rows:
    r["risk"] = int(r["likelihood"]) * int(r["impact"])
for r in sorted((r for r in rows if r["status"] != "met"), key=lambda r: (-r["risk"], int(r["weeks"]))):
    print(f"{r['risk']:>3}  {r['control']:<7} {r['status']:<8} {r['name']}: {r['action']} ({r['weeks']} weeks)")
