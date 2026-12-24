#!/usr/bin/env python3
"""CMDB health analysis from a CSV export. Runs locally, data stays home.

Expected columns (any subset, case-insensitive): name, sys_class_name,
owned_by, support_group, location, install_status, sys_updated_on,
serial_number, ip_address.

Usage: python3 cmdb_health.py cmdb.csv [--stale-days 90]
"""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone


def norm(row):
    return {(k or "").strip().lower(): (v or "").strip()
            for k, v in row.items()}


def parse_date(text):
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_file")
    ap.add_argument("--stale-days", type=int, default=90)
    args = ap.parse_args()

    with open(args.csv_file, newline="", encoding="utf-8-sig") as f:
        rows = [norm(r) for r in csv.DictReader(f)]
    total = len(rows)
    if not total:
        print(json.dumps({"error": "empty csv"}))
        return

    now = datetime.now(timezone.utc)
    issues = Counter()
    names = Counter(r.get("name", "").lower() for r in rows if r.get("name"))
    serials = Counter(r.get("serial_number", "").lower()
                      for r in rows if r.get("serial_number"))

    for r in rows:
        if not r.get("owned_by"):
            issues["no_owner"] += 1
        if not r.get("support_group"):
            issues["no_support_group"] += 1
        if not r.get("location"):
            issues["no_location"] += 1
        if not r.get("install_status"):
            issues["no_lifecycle_status"] += 1
        updated = parse_date(r.get("sys_updated_on", ""))
        if updated and (now - updated).days > args.stale_days:
            issues["stale"] += 1
        if r.get("name") and names[r["name"].lower()] > 1:
            issues["duplicate_name"] += 1
        if r.get("serial_number") and serials[r["serial_number"].lower()] > 1:
            issues["duplicate_serial"] += 1

    weights = {"no_owner": 25, "no_support_group": 20, "stale": 20,
               "duplicate_name": 15, "no_location": 10,
               "no_lifecycle_status": 5, "duplicate_serial": 5}
    penalty = sum(weights[k] * (issues.get(k, 0) / total) for k in weights)
    score = round(max(0, 100 - penalty), 1)

    print(json.dumps({
        "total_cis": total,
        "health_score": score,
        "stale_threshold_days": args.stale_days,
        "issues": {k: {"count": issues.get(k, 0),
                       "pct": round(100 * issues.get(k, 0) / total, 1)}
                   for k in weights},
        "top_gaps": [k for k, _ in issues.most_common(3)],
    }, indent=2))


if __name__ == "__main__":
    main()
