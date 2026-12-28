#!/usr/bin/env python3
"""Release Radar: kya naya aaya, tumhare modules ke liye kya matlab hai.

Data references/releases.json se aata hai, jo har hafte official
ServiceNow sources se refresh hota hai. Ye script sirf padhta hai.
Kuch change nahi karta.

Usage:
  python3 release_radar.py --modules itsm,csm
  python3 release_radar.py --modules ai --version "Brazil Patch 4"
  python3 release_radar.py --version "Australia Patch 4"
"""
import argparse
import json
import re
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "references" / "releases.json"


def load(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def relevant(data, modules):
    """Sirf woh changes jo user ke modules ko chhoote hain.

    Modules na diye hon toh sab dikhao. 'platform' wale changes
    sabke liye relevant hain, kyunki woh poori instance ko lagte hain.
    """
    wanted = {m.strip().lower() for m in modules if m.strip()}
    out = []
    for change in data["changes"]:
        tags = {t.lower() for t in change["modules"]}
        if not wanted or tags & wanted or "platform" in tags:
            out.append(change)
    return out


def parse_version(text):
    """'Brazil Patch 4' -> ('brazil', 4). Samajh na aaye toh (None, None)."""
    if not text:
        return None, None
    match = re.search(r"(brazil|australia|zurich)\D*patch\s*(\d+)",
                      text.lower())
    if not match:
        return None, None
    return match.group(1), int(match.group(2))


def security_verdict(data, version_text):
    """December 2026 CVE batch ke fixes tumhare version me hain ya nahi."""
    family, patch = parse_version(version_text)
    advisory = data["security_advisory"]
    if family is None:
        return {"verdict": "unknown",
                "plain": "Version samajh nahi aaya. Aise likho: "
                         "\"Brazil Patch 4\". Bina version ke security "
                         "ka jawab nahi diya ja sakta."}
    fixed_from = advisory["fixed_from_patch"][family]
    if patch > fixed_from:
        return {"verdict": "fixed",
                "plain": f"{family.title()} Patch {patch} me December "
                         f"2026 ke teeno security fixes hain. "
                         f"Koi action nahi chahiye."}
    if patch == fixed_from:
        return {"verdict": "check_hotfix_week",
                "plain": f"{family.title()} Patch {patch} par fixes "
                         f"hotfix week W46 ya baad wale build me hain. "
                         f"Apna exact build check karo. W46 se pehle "
                         f"hai toh patch karo."}
    return {"verdict": "patch_now",
            "plain": f"{family.title()} Patch {patch} purana hai. "
                     f"December 2026 ke security fixes Patch "
                     f"{fixed_from} se aaye. Jald se jald patched "
                     f"version par jao, pehle sub-production par test "
                     f"karke."}


def staleness(data, today=None):
    """Data 14 din se purana ho toh saaf warning do."""
    today = today or date.today()
    checked = date.fromisoformat(data["checked_on"])
    age = (today - checked).days
    return {"checked_on": data["checked_on"], "age_days": age,
            "stale": age > 14,
            "plain": ("Ye data 14 din se purana hai. Pehle weekly "
                      "check chalao, phir is par bharosa karo."
                      if age > 14 else
                      "Data taaza hai, pichhle 14 din ke andar check "
                      "hua tha.")}


def report(data, modules=(), version=None, today=None):
    changes = relevant(data, modules)
    return {
        "checked_on": data["checked_on"],
        "data_freshness": staleness(data, today),
        "current_family": data["current_family"],
        "your_modules": sorted({m.strip().lower() for m in modules
                                if m.strip()}),
        "relevant_changes": [
            {"title": c["title"], "date": c["date"],
             "plain": c["plain"], "action": c["action"],
             "source": c["source"]} for c in changes],
        "security": security_verdict(data, version),
        "note": "Read-only report hai. Patch ya upgrade ka koi bhi "
                "step approval ke bina mat chalao.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modules", default="",
                    help="comma list, jaise itsm,csm,ai")
    ap.add_argument("--version", default=None,
                    help='instance version, jaise "Brazil Patch 4"')
    args = ap.parse_args()
    modules = args.modules.split(",") if args.modules else []
    print(json.dumps(report(load(), modules, args.version),
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
