"""Track my portfolio's return vs VOO, quarter by quarter, in percentages only.

Dollar values never enter this repo. They live in a private CSV outside it:

    date,total_value,net_deposits,voo_price
    2026-12-31,<total>,0,<VOO close>
    2027-03-31,<total>,<money added since last row>,<VOO close>

net_deposits is money I added (or took out, as a negative number) since the
previous row, so new deposits don't count as gains.

Each period's return uses the Modified Dietz method, which assumes deposits came
in halfway through the period:

    return = (end - start - deposits) / (start + deposits / 2)

Usage:
    python scripts/performance.py <private folder>/performance.csv
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(private_csv):
    rows = list(csv.DictReader(open(private_csv)))
    if len(rows) < 1:
        sys.exit("Need at least a baseline row.")
    out, cum_p, cum_v = [], 1.0, 1.0
    for prev, cur in zip(rows, rows[1:]):
        start, end = float(prev["total_value"]), float(cur["total_value"])
        dep = float(cur["net_deposits"] or 0)
        p = (end - start - dep) / (start + dep / 2)
        v = float(cur["voo_price"]) / float(prev["voo_price"]) - 1
        cum_p *= 1 + p
        cum_v *= 1 + v
        out.append({"period_end": cur["date"], "portfolio_pct": p * 100, "voo_pct": v * 100,
                    "cum_portfolio_pct": (cum_p - 1) * 100, "cum_voo_pct": (cum_v - 1) * 100})

    with open(ROOT / "data" / "performance.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period_end", "portfolio_pct", "voo_pct", "diff_pct", "cum_portfolio_pct", "cum_voo_pct"])
        for r in out:
            w.writerow([r["period_end"], f"{r['portfolio_pct']:.1f}", f"{r['voo_pct']:.1f}",
                        f"{r['portfolio_pct'] - r['voo_pct']:+.1f}",
                        f"{r['cum_portfolio_pct']:.1f}", f"{r['cum_voo_pct']:.1f}"])

    base = rows[0]["date"]
    if out:
        lines = [f"Starting point: {base}. Each row is one quarter.", "",
                 "| Quarter ending | Me | VOO | Difference | Me since start | VOO since start |",
                 "|---|---:|---:|---:|---:|---:|"]
        for r in out:
            lines.append(f"| {r['period_end']} | {r['portfolio_pct']:+.1f}% | {r['voo_pct']:+.1f}% | "
                         f"{r['portfolio_pct'] - r['voo_pct']:+.1f} pts | {r['cum_portfolio_pct']:+.1f}% | "
                         f"{r['cum_voo_pct']:+.1f}% |")
    else:
        lines = [f"Starting point recorded on {base}. The first comparison comes at the end of the next quarter."]
    block = "\n".join(lines)
    readme = ROOT / "README.md"
    start, end = "<!-- PERF:START -->", "<!-- PERF:END -->"
    text = readme.read_text()
    if start in text and end in text:
        head, rest = text.split(start, 1)
        _, tail = rest.split(end, 1)
        readme.write_text(f"{head}{start}\n{block}\n{end}{tail}")
    print(block)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
