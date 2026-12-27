#!/usr/bin/env python3
"""Turn an estate snapshot into a simple, clean HTML report.

Written for a normal non-technical reader: short sentences, technical
words explained, no buzzwords, plain design. Every number comes from
the snapshot script output.

Usage: python3 report_html.py snapshot.json --out report.html
"""
import argparse
import html
import json
from pathlib import Path

# gap name -> (plain name, why it matters, in everyday words)
GAPS = {
    "no_owner": ("No owner",
                 "If this breaks, nobody is responsible for fixing it."),
    "no_support_group": ("No support team",
                         "Problems with this have no team to go to."),
    "stale": ("Very old record",
              "This may describe a machine that no longer exists."),
    "duplicate_name": ("Same name twice",
                       "Two records, one name. Reports get confused."),
    "no_location": ("No location",
                    "Nobody knows where this physically is."),
    "no_lifecycle_status": ("Live or retired, unknown",
                            "Nobody knows if this is still in use."),
    "duplicate_serial": ("Same serial number twice",
                         "Two records claim the same physical machine."),
}


def score_words(score):
    if score is None:
        return "No score yet. We need the asset list first."
    if score >= 90:
        return "Very good. Small clean-up only."
    if score >= 75:
        return "Good. A little clean-up will make it strong."
    if score >= 55:
        return "Okay, but it needs clean-up."
    return "Weak. This needs attention soon."


def score_colour(score):
    if score is None:
        return "#666666"
    return "#1a7f37" if score >= 75 else "#b45309" if score >= 55 else "#b42318"


def render(snapshot):
    cmdb = snapshot.get("cmdb", {})
    score = cmdb.get("health_score")
    total = cmdb.get("total_cis", 0)
    taken = html.escape(str(snapshot.get("taken_at", ""))[:10])
    rows = ""
    for gap in cmdb.get("top_gaps", []):
        name, why = GAPS.get(gap, (gap.replace("_", " "), ""))
        info = cmdb.get("issues", {}).get(gap, {})
        rows += (f"<li><strong>{html.escape(name)}</strong> — "
                 f"{info.get('count', '?')} out of {total} items "
                 f"({info.get('pct', '?')}%). {html.escape(why)}</li>\n")
    if not rows:
        rows = "<li>Nothing wrong found in this check.</li>\n"
    catalog = snapshot.get("catalog", {})
    retire = catalog.get("retire_candidates", [])
    drift = snapshot.get("drift")
    drift_html = ""
    if drift:
        drift_html = (f"<p>Since the last check, the score moved "
                      f"{drift['cmdb_health_delta']:+} points "
                      f"({html.escape(drift['direction'])}).</p>")
    evidence = snapshot.get("flight_recorder", {}).get("hash", "")[:16]
    width = score if isinstance(score, (int, float)) else 0
    colour = score_colour(score)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ServiceNow health report</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;margin:0;
background:#f7f7f5;color:#1c1c1a;line-height:1.6}}
main{{max-width:680px;margin:32px auto;padding:32px;background:#ffffff;
border:1px solid #e3e3de;border-radius:12px}}
h1{{font-size:24px;margin:0 0 4px}}
h2{{font-size:17px;margin:28px 0 8px}}
.sub{{color:#5c5c58;margin:0 0 24px}}
.score{{font-size:52px;font-weight:700;color:{colour};line-height:1}}
.score small{{font-size:16px;color:#5c5c58;font-weight:400}}
.bar{{height:10px;background:#ececea;border-radius:99px;overflow:hidden;
margin:12px 0}}
.fill{{height:100%;width:{width}%;background:{colour}}}
li{{margin:8px 0}}
.next{{background:#f7f7f5;border:1px solid #e3e3de;border-radius:12px;
padding:16px}}
small{{color:#5c5c58}}
</style></head><body><main>
<h1>Your ServiceNow health report</h1>
<p class="sub">Checked on {taken}. Simple words, no jargon.
Technical words are explained where they appear.</p>

<div class="score">{score if score is not None else '—'}<small> out of 100</small></div>
<div class="bar"><div class="fill"></div></div>
<p><strong>{html.escape(score_words(score))}</strong>
This score is about the CMDB, which is simply the list of all
computers, servers and software your company owns. We checked
{total} items in that list.</p>
{drift_html}

<h2>What is wrong, and why it matters</h2>
<ul>
{rows}</ul>

<h2>The request menu</h2>
<p>The catalog is the menu of things staff can request, like a new
laptop or VPN access. We checked {catalog.get('total_items', 0)} items.
{len(retire)} look unused and could be removed:
{html.escape(', '.join(retire[:10]) or 'none')}.</p>

<h2>What to do next</h2>
<div class="next">
<p>1. Find owners for the items that have none.<br>
2. Remove the unused menu items listed above.<br>
3. Check again every week, and get a message only if something changes.</p>
<p><strong>Nothing will be changed in your ServiceNow without your
approval.</strong> Muse prepares the work, you say yes or no.</p>
</div>

<p><small>Proof: every number above came from a checking script, not
from the AI's imagination. Evidence code {html.escape(evidence)}.</small></p>
</main></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("snapshot")
    ap.add_argument("--out", default="report.html")
    args = ap.parse_args()
    snapshot = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
    Path(args.out).write_text(render(snapshot), encoding="utf-8")
    print(json.dumps({"report": args.out,
                      "score": snapshot.get("cmdb", {}).get("health_score")}))


if __name__ == "__main__":
    main()
