#!/usr/bin/env python3
"""Four-agent risk treatment pipeline, deterministic.

Agents: Risk Classifier -> Coverage Judge -> Gap Control Drafter ->
Governance Publisher. Coverage is STRONG / PARTIAL / GAP from the
controls actually listed; the model never invents a verdict.

CSV columns: risk_id, risk, controls (semicolon-separated), owner
Usage: python3 risk_treatment.py risks.csv
"""
import argparse
import csv
import json


def norm(row):
    return {(k or "").strip().lower(): (v or "").strip()
            for k, v in row.items()}


def evaluate(rows):
    results = []
    for r in rows:
        controls = [c.strip() for c in r.get("controls", "").split(";")
                    if c.strip()]
        if len(controls) >= 2:
            verdict = "STRONG"
        elif len(controls) == 1:
            verdict = "PARTIAL"
        else:
            verdict = "GAP"
        item = {
            "risk_id": r.get("risk_id", ""),
            "risk": r.get("risk", ""),
            "owner": r.get("owner", "") or "UNASSIGNED",
            "controls_found": controls,
            "coverage": verdict,
            "pipeline": {
                "risk_classifier": "classified",
                "coverage_judge": verdict,
                "gap_control_drafter": (
                    None if verdict == "STRONG" else
                    f"DRAFT: add a preventive control for "
                    f"'{r.get('risk', 'this risk')}' with an owner, "
                    f"a test frequency and evidence capture."),
                "governance_publisher": (
                    "ready for reviewer approval"
                    if verdict != "STRONG" else "no action, evidence filed"),
            },
            "gate": "authorised reviewer retains final approval",
        }
        results.append(item)
    summary = {v: sum(1 for x in results if x["coverage"] == v)
               for v in ("STRONG", "PARTIAL", "GAP")}
    return {"total_risks": len(results), "summary": summary,
            "results": results}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_file")
    args = ap.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8-sig") as f:
        rows = [norm(r) for r in csv.DictReader(f)]
    print(json.dumps(evaluate(rows), indent=2))


if __name__ == "__main__":
    main()
