#!/usr/bin/env python3
"""Policy Change Tracker + Impact Analyst, deterministic clause diff.

Clauses are lines (numbered or plain). Reports added, removed and
modified clauses, then flags impact areas by keyword. Reviewers
approve or reject; the script never edits a policy.

Usage: python3 policy_diff.py policy_v1.txt policy_v2.txt
"""
import argparse
import difflib
import json
import re

IMPACT_KEYWORDS = {
    "controls": ["control", "must", "required", "shall"],
    "attestations": ["attest", "certify", "sign off", "acknowledge"],
    "exceptions": ["exception", "waiver", "deviation", "exempt"],
    "data": ["data", "retention", "delete", "encrypt"],
    "access": ["access", "password", "mfa", "privilege"],
}


def clauses(path):
    with open(path, encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    cleaned = []
    for ln in lines:
        cleaned.append(re.sub(r"^\d+[\.\)]\s*", "", ln))
    return cleaned


def diff(old, new):
    old_set, new_set = set(old), set(new)
    added = [c for c in new if c not in old_set]
    removed = [c for c in old if c not in new_set]
    modified = []
    for a in removed:
        match = difflib.get_close_matches(a, added, n=1, cutoff=0.6)
        if match:
            modified.append({"from": a, "to": match[0]})
    changed_text = " ".join(added + removed).lower()
    impacts = [area for area, kws in IMPACT_KEYWORDS.items()
               if any(k in changed_text for k in kws)]
    return {
        "agents": ["policy-change-tracker", "policy-impact-analyst"],
        "clauses_old": len(old), "clauses_new": len(new),
        "added": added, "removed": removed, "modified": modified,
        "impact_areas": impacts,
        "gate": "authorised reviewer approves or rejects the change",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old_policy")
    ap.add_argument("new_policy")
    args = ap.parse_args()
    print(json.dumps(diff(clauses(args.old_policy),
                          clauses(args.new_policy)), indent=2))


if __name__ == "__main__":
    main()
