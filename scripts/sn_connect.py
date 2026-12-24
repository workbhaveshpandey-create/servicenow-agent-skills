#!/usr/bin/env python3
"""ServiceNow connection test and capability discovery (read-only).

Credentials come from environment variables injected by the secure vault:
  SN_USER + SN_PASS   basic auth for a least-privilege service account
  SN_TOKEN            bearer token (OAuth), preferred

Usage:
  python3 sn_connect.py --instance https://company.service-now.com
  python3 sn_connect.py --mock
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

PROBE_TABLES = [
    "cmdb_ci", "incident", "problem", "change_request", "sc_cat_item",
    "sys_user", "sys_user_group", "sys_update_set",
    "sn_risk_risk", "sn_compliance_policy", "sn_compliance_control",
]


def auth_header():
    token = os.environ.get("SN_TOKEN")
    if token:
        return {"Authorization": f"Bearer {token}"}
    user, password = os.environ.get("SN_USER"), os.environ.get("SN_PASS")
    if user and password:
        raw = base64.b64encode(f"{user}:{password}".encode()).decode()
        return {"Authorization": f"Basic {raw}"}
    return None


def probe(instance, table, headers):
    url = (f"{instance}/api/now/table/{table}"
           f"?sysparm_limit=1&sysparm_fields=sys_id")
    req = urllib.request.Request(url, headers={**headers,
                                               "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status == 200
    except urllib.error.HTTPError as e:
        if e.code == 429:
            print("Rate limited (429). Stop and retry later.", file=sys.stderr)
            sys.exit(2)
        return False
    except urllib.error.URLError as e:
        print(f"Cannot reach instance: {e.reason}", file=sys.stderr)
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instance", help="https://company.service-now.com")
    ap.add_argument("--mock", action="store_true",
                    help="Print a sample capability report, no network")
    args = ap.parse_args()

    if args.mock:
        report = {"instance": "https://demo.service-now.com",
                  "mode": "read-only", "mock": True,
                  "readable": PROBE_TABLES[:8],
                  "not_readable": PROBE_TABLES[8:]}
        print(json.dumps(report, indent=2))
        return

    if not args.instance:
        ap.error("--instance is required unless --mock is used")
    headers = auth_header()
    if not headers:
        print("No credentials. Set SN_TOKEN or SN_USER/SN_PASS via the "
              "secure vault. Never paste passwords in chat.",
              file=sys.stderr)
        sys.exit(2)

    instance = args.instance.rstrip("/")
    readable, blocked = [], []
    for table in PROBE_TABLES:
        (readable if probe(instance, table, headers) else blocked).append(table)
    print(json.dumps({"instance": instance, "mode": "read-only",
                      "readable": readable, "not_readable": blocked},
                     indent=2))


if __name__ == "__main__":
    main()
