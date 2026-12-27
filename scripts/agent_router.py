#!/usr/bin/env python3
"""Route a ServiceNow request to the named specialist agents in agents.json.

Usage:
  python3 agent_router.py --list
  python3 agent_router.py --coverage
  python3 agent_router.py "change risk check karo, kal deploy hai"
"""
import argparse
import json
from collections import Counter
from pathlib import Path

ROSTER = Path(__file__).resolve().parent.parent / "agents.json"


def load():
    return json.loads(ROSTER.read_text(encoding="utf-8"))


def route(query, agents, limit=5):
    q = query.lower()
    scored = []
    for a in agents:
        score = 0
        for kw in a["keywords"]:
            if kw in q:
                score += 3 if " " in kw else 2
        for word in q.replace(",", " ").split():
            if len(word) > 3 and word in a["mission"].lower():
                score += 1
        if score:
            scored.append((score, a))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    return [{"id": a["id"], "name": a["name"], "layer": a["layer"],
             "score": s, "mission": a["mission"], "gate": a["gate"],
             "script": a["script"]} for s, a in scored[:limit]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--coverage", action="store_true")
    args = ap.parse_args()
    data = load()
    agents = data["agents"]
    if args.coverage:
        print(json.dumps({
            "version": data["version"],
            "total_agents": len(agents),
            "by_layer": dict(Counter(a["layer"] for a in agents)),
            "script_backed": sum(1 for a in agents if a["script"]),
            "knowledge_only": sum(1 for a in agents if not a["script"]),
        }, indent=2))
    elif args.list:
        print(json.dumps([{"id": a["id"], "name": a["name"],
                           "layer": a["layer"]} for a in agents], indent=2))
    elif args.query:
        hits = route(args.query, agents)
        print(json.dumps({"query": args.query, "agents": hits,
                          "note": "Run the top agent first; chain the rest "
                                  "when its output feeds them. Approval "
                                  "gates in the roster always apply."},
                         indent=2))
    else:
        ap.error("give a query, --list or --coverage")


if __name__ == "__main__":
    main()
