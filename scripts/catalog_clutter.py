#!/usr/bin/env python3
"""Catalog clutter analysis from a CSV export.

Expected columns (any subset, case-insensitive): name, short_description,
active, sys_updated_on, order_count (optional).

Usage: python3 catalog_clutter.py catalog.csv [--stale-days 180]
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
    ap.add_argument("--stale-days", type=int, default=180)
    args = ap.parse_args()

    with open(args.csv_file, newline="", encoding="utf-8-sig") as f:
        rows = [norm(r) for r in csv.DictReader(f)]
    total = len(rows)
    if not total:
        print(json.dumps({"error": "empty csv"}))
        return

    now = datetime.now(timezone.utc)
    names = Counter(r.get("name", "").lower() for r in rows if r.get("name"))
    issues = Counter()
    retire_candidates = []

    for r in rows:
        name = r.get("name", "")
        if name and names[name.lower()] > 1:
            issues["duplicate_name"] += 1
        if not r.get("short_description"):
            issues["no_description"] += 1
        if r.get("active", "").lower() in ("false", "0", "no"):
            issues["inactive_but_listed"] += 1
        updated = parse_date(r.get("sys_updated_on", ""))
        stale = bool(updated and (now - updated).days > args.stale_days)
        if stale:
            issues["stale"] += 1
        orders = r.get("order_count", "")
        unused = orders.isdigit() and int(orders) == 0
        if unused:
            issues["never_ordered"] += 1
        if name and (unused or stale) and r.get("active", "").lower() not in (
                "false", "0", "no"):
            retire_candidates.append(name)

    print(json.dumps({
        "total_items": total,
        "issues": dict(issues),
        "retire_candidates": sorted(set(retire_candidates))[:50],
    }, indent=2))


if __name__ == "__main__":
    main()
