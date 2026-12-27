#!/usr/bin/env python3
"""Universal compliance intake: Assessor + Router agents, deterministic.

Takes a concern from any channel (email, form, portal, Teams) as plain
text, structures it, classifies type/severity by transparent keyword
rules, and routes it by configured rules. It proposes a record; it
never creates one without approval.

Usage:
  python3 compliance_intake.py --text "Vendor missed SLA, customer data exposed"
  python3 compliance_intake.py --file concern.txt --channel email
"""
import argparse
import json

TYPE_RULES = [
    ("data_privacy", ["customer data", "personal data", "privacy",
                      "data exposed", "unauthorised access",
                      "unauthorized access"], "Vendor risk team"),
    ("third_party", ["vendor", "supplier", "third party", "sla missed",
                     "missed the delivery"], "Vendor risk team"),
    ("policy_exception", ["exception", "waiver", "deviation"],
     "Policy owner"),
    ("audit_observation", ["audit", "observation", "finding"],
     "Internal audit"),
    ("security", ["phishing", "malware", "breach", "password"],
     "Security team"),
]
SEVERITY_RULES = [
    ("critical", ["breach", "data exposed", "ransomware", "outage"]),
    ("high", ["unauthorised", "unauthorized", "customer data", "missed"]),
    ("medium", ["exception", "delay", "vendor"]),
]


def assess(text, channel="email"):
    low = text.lower()
    rtype, owner = "general_concern", "GRC intake queue"
    for name, keywords, route in TYPE_RULES:
        if any(k in low for k in keywords):
            rtype, owner = name, route
            break
    severity = "low"
    for name, keywords in SEVERITY_RULES:
        if any(k in low for k in keywords):
            severity = name
            break
    return {
        "agents": ["universal-intake", "compliance-assessor",
                   "compliance-router"],
        "channel": channel,
        "original_text_retained": text,
        "structured_submission": {
            "type": rtype,
            "severity": severity,
            "summary": text.strip()[:160],
        },
        "routing": {"proposed_owner": owner,
                    "basis": "configured keyword rules, shown to reviewer"},
        "gate": "approve before creating any ServiceNow record",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", default="")
    ap.add_argument("--file", default="")
    ap.add_argument("--channel", default="email",
                    choices=["email", "form", "portal", "teams"])
    args = ap.parse_args()
    text = args.text
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    if not text.strip():
        ap.error("give --text or --file")
    print(json.dumps(assess(text, args.channel), indent=2))


if __name__ == "__main__":
    main()
