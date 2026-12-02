"""Summarize failed-login events from a local CSV file."""
import argparse, csv
from collections import Counter
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", default=str(Path(__file__).with_name("sample.csv")))
    p.add_argument("--threshold", type=int, default=3)
    a = p.parse_args()
    with open(a.csv_file, newline="", encoding="utf-8-sig") as f:
        rows = csv.DictReader(f)
        required = {"timestamp", "source", "user", "event"}
        if not rows.fieldnames or not required.issubset(rows.fieldnames):
            p.error("CSV columns must include timestamp,source,user,event")
        failures = [r for r in rows if r["event"].strip().lower() in {"failed_login", "login_failed", "başarısız_giriş"}]
    counts = Counter((r["source"], r["user"]) for r in failures)
    print(f"Failed login events: {len(failures)}")
    alerts = [(key, n) for key, n in counts.items() if n >= a.threshold]
    if not alerts:
        print("No groups exceeded the threshold.")
    for (source, user), n in sorted(alerts, key=lambda x: (-x[1], x[0])):
        print(f"ALERT {n} failures | source={source} | user={user}")

if __name__ == "__main__":
    main()
