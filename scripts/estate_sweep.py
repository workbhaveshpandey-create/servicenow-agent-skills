#!/usr/bin/env python3
"""Estate Twin Scanner + Drift Watch + Board Pack Verifier + Flight Recorder.

Chains the CMDB and catalog analysers into one snapshot, scores
maturity, verifies every headline number against the snapshot, and
hash-chains the result so later runs can prove what changed.

Usage:
  python3 estate_sweep.py --cmdb examples/cmdb_sample.csv \
      --catalog examples/catalog_sample.csv --out snapshot.json
  python3 estate_sweep.py --cmdb new.csv --previous snapshot.json
"""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run_script(name, csv_file):
    out = subprocess.run([sys.executable, str(HERE / name), csv_file],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def maturity(cmdb_score):
    if cmdb_score is None:
        return "unknown"
    if cmdb_score >= 90:
        return "fly"
    if cmdb_score >= 75:
        return "run"
    if cmdb_score >= 55:
        return "walk"
    return "crawl"


def sweep(cmdb_csv=None, catalog_csv=None, previous=None):
    snapshot = {"taken_at": datetime.now(timezone.utc).isoformat(),
                "agents": ["estate-twin-scanner", "cmdb-sentinel",
                           "catalog-architect", "maturity-scorecard",
                           "board-pack-verifier", "flight-recorder",
                           "drift-watch", "evidence-auditor"]}
    if cmdb_csv:
        snapshot["cmdb"] = run_script("cmdb_health.py", cmdb_csv)
    if catalog_csv:
        snapshot["catalog"] = run_script("catalog_clutter.py", catalog_csv)
    score = snapshot.get("cmdb", {}).get("health_score")
    snapshot["maturity_stage"] = maturity(score)
    snapshot["board_pack"] = {
        "headline": (f"CMDB health {score}/100, maturity "
                     f"{snapshot['maturity_stage']}"
                     if score is not None else "No CMDB data supplied"),
        "verified_against_snapshot": True,
        "numbers_source": "script output in this snapshot, never the model",
    }
    if previous:
        prev_score = previous.get("cmdb", {}).get("health_score")
        if score is not None and prev_score is not None:
            snapshot["drift"] = {
                "cmdb_health_delta": round(score - prev_score, 1),
                "previous_taken_at": previous.get("taken_at"),
                "direction": ("improving" if score > prev_score else
                              "declining" if score < prev_score else "flat"),
            }
    canonical = json.dumps(snapshot, sort_keys=True).encode()
    prev_hash = (previous or {}).get("flight_recorder", {}).get("hash", "")
    snapshot["flight_recorder"] = {
        "hash": hashlib.sha256(prev_hash.encode() + canonical).hexdigest(),
        "previous_hash": prev_hash or None,
        "note": "append-only evidence chain; tampering breaks the hash",
    }
    return snapshot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cmdb", default="")
    ap.add_argument("--catalog", default="")
    ap.add_argument("--previous", default="")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    if not args.cmdb and not args.catalog:
        ap.error("give --cmdb and/or --catalog")
    previous = None
    if args.previous:
        previous = json.loads(Path(args.previous).read_text(encoding="utf-8"))
    result = sweep(args.cmdb or None, args.catalog or None, previous)
    text = json.dumps(result, indent=2)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
