#!/usr/bin/env python3
"""Deterministic calculators. Numbers come from here, never from the model.

Usage:
  python3 calculators.py licence --seats 200 --active 140 --cost-per-seat 1200
  python3 calculators.py grc --hours-per-week 20 --hourly-cost 60
  python3 calculators.py roi --investment 50000 --monthly-saving 8000
"""
import argparse
import json


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("licence")
    p.add_argument("--seats", type=int, required=True)
    p.add_argument("--active", type=int, required=True)
    p.add_argument("--cost-per-seat", type=float, required=True,
                   help="annual cost per seat")

    p = sub.add_parser("grc")
    p.add_argument("--hours-per-week", type=float, required=True)
    p.add_argument("--hourly-cost", type=float, required=True)

    p = sub.add_parser("roi")
    p.add_argument("--investment", type=float, required=True)
    p.add_argument("--monthly-saving", type=float, required=True)

    args = ap.parse_args()

    if args.cmd == "licence":
        unused = max(0, args.seats - args.active)
        print(json.dumps({
            "seats": args.seats, "active": args.active, "unused": unused,
            "utilisation_pct": round(100 * args.active / args.seats, 1)
            if args.seats else 0,
            "annual_leakage": round(unused * args.cost_per_seat, 2),
        }, indent=2))
    elif args.cmd == "grc":
        weekly = args.hours_per_week * args.hourly_cost
        print(json.dumps({
            "weekly_cost": round(weekly, 2),
            "annual_cost": round(weekly * 52, 2),
            "hours_per_year": round(args.hours_per_week * 52, 1),
        }, indent=2))
    elif args.cmd == "roi":
        payback = (args.investment / args.monthly_saving
                   if args.monthly_saving else None)
        print(json.dumps({
            "investment": args.investment,
            "monthly_saving": args.monthly_saving,
            "payback_months": round(payback, 1) if payback else None,
            "first_year_net": round(args.monthly_saving * 12
                                    - args.investment, 2),
        }, indent=2))


if __name__ == "__main__":
    main()
