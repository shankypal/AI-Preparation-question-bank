"""Study calculator. Usage: python size.py --peak-factor 1.5 --case 12"""
from pathlib import Path
from decimal import Decimal
import argparse
import json

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--case", type=int, choices=range(1, 15))
parser.add_argument("--peak-factor", type=Decimal, default=Decimal("1"))
args = parser.parse_args()
if not args.peak_factor.is_finite() or args.peak_factor <= 0:
    parser.error("use a positive finite peak factor")

rows = json.loads(Path(__file__).with_name("workloads.json").read_text(encoding="utf8"),
                  parse_float=Decimal)
for row in rows:
    if args.case and args.case != row["id"]:
        continue
    daily = Decimal(row["daily"])
    peak = row["peak"] * args.peak_factor
    live = peak * row["mean"]
    failures = int(daily * 30 * (100 - row["sla"]) / 100)
    print(f"{row['id']:02}. {row['name']} | average/s {daily / 86400:.3f} | "
          f"peak/s {peak} | in flight {live} | failures/30 days {failures}")

