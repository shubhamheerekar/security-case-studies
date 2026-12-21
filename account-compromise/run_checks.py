"""Load the two log extracts into SQLite and run every check in checks.sql."""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent
db = sqlite3.connect(":memory:")
for table in ("signins", "audit"):
    with open(HERE / f"{table}.csv", newline="", encoding="utf-8") as f:
        head, *rows = csv.reader(f)
    db.execute(f"CREATE TABLE {table} ({', '.join(head)})")
    db.executemany(f"INSERT INTO {table} VALUES ({', '.join('?' * len(head))})", rows)

for check in (HERE / "checks.sql").read_text(encoding="utf-8").split(";"):
    if check.strip():
        cur = db.execute(check)
        print(check.strip().splitlines()[0])
        print("  " + " | ".join(c[0] for c in cur.description))
        for row in cur:
            print("  " + " | ".join(map(str, row)))
        print()
