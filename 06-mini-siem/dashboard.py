"""A tiny local dashboard summary for the bundled synthetic CSV."""
import csv
from collections import Counter
from pathlib import Path

source = Path(__file__).parents[1] / "03-log-analizi" / "sample.csv"
with source.open(newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
failed = [r for r in rows if r["event"].strip().lower() == "failed_login"]
by_source = Counter(r["source"] for r in failed)
print("MINI SIEM — synthetic sample")
print(f"Total events: {len(rows)}")
print(f"Failed logins: {len(failed)}")
print("Failed logins by source:")
for source, count in by_source.most_common():
    print(f"  {source}: {count}")
print("Reminder: investigate alerts; counts alone do not prove malicious activity.")
