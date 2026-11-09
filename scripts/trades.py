"""Build the curated public trade log from private Robinhood activity reports.

Published:
  trades/trade_log.csv   buys and sells of positions held at the latest snapshot,
                         one row per ticker, day and side (volume-weighted price)
  trades/exits.csv       the largest positions fully exited, with the realized
                         percent return (average sell price vs average buy price)
  data/first_buy_dates.csv

Left out: quantities and dollar amounts, dividend reinvestments, same-day
round trips, and individual option trades (summarized in the README instead).

Usage:
    python scripts/trades.py <holdings_csv> <activity_csv> [<activity_csv> ...]
"""

import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP_EXITS = 10


def money(s):
    s = (s or "").replace("$", "").replace(",", "")
    neg = "(" in s
    s = s.replace("(", "").replace(")", "")
    return (-1 if neg else 1) * float(s or 0)


def load(paths):
    seen, out = set(), []
    for p in paths:
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                if r.get("Trans Code") not in ("Buy", "Sell"):
                    continue
                if "Dividend Reinvestment" in (r.get("Description") or ""):
                    continue
                key = tuple(r.get(k) for k in ("Activity Date", "Instrument", "Trans Code",
                                                "Quantity", "Price", "Amount"))
                if key in seen:  # overlapping report ranges
                    continue
                seen.add(key)
                out.append({
                    "date": datetime.strptime(r["Activity Date"], "%m/%d/%Y").date(),
                    "ticker": r["Instrument"].strip(),
                    "side": r["Trans Code"],
                    "qty": float(r["Quantity"] or 0),
                    "value": abs(money(r["Amount"])),
                })
    out.sort(key=lambda t: t["date"])  # Robinhood exports newest first
    return out


def old_notes(path, keys, col):
    """Keep reasons already written in a previous build."""
    if not path.exists():
        return {}
    return {tuple(r[k] for k in keys): r[col] for r in csv.DictReader(open(path)) if r.get(col)}


def main(holdings_csv, paths):
    log_notes = old_notes(ROOT / "trades" / "trade_log.csv", ("date", "ticker", "action"), "reason")
    exit_notes = old_notes(ROOT / "trades" / "exits.csv", ("ticker",), "why_i_sold")
    held = {r["ticker"] for r in csv.DictReader(open(holdings_csv))}
    trades = load(paths)

    by_day = defaultdict(lambda: {"qty": 0.0, "value": 0.0})
    sides = defaultdict(set)
    for t in trades:
        k = (t["date"], t["ticker"], t["side"])
        by_day[k]["qty"] += t["qty"]
        by_day[k]["value"] += t["value"]
        sides[(t["date"], t["ticker"])].add(t["side"])
    round_trips = {k for k, v in sides.items() if len(v) == 2}

    (ROOT / "trades").mkdir(exist_ok=True)
    log = sorted(k for k in by_day if k[1] in held and (k[0], k[1]) not in round_trips)
    with open(ROOT / "trades" / "trade_log.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "ticker", "action", "avg_price", "reason"])
        for d, tk, side in log:
            v = by_day[(d, tk, side)]
            w.writerow([d, tk, side, f"{v['value'] / v['qty']:.2f}" if v["qty"] else "",
                        log_notes.get((str(d), tk, side), "")])

    # Fully exited positions: realized % = avg sell price / avg buy price - 1
    agg = defaultdict(lambda: {"bq": 0.0, "bv": 0.0, "sq": 0.0, "sv": 0.0, "first": None, "last": None})
    for t in trades:
        if t["ticker"] in held:
            continue
        a = agg[t["ticker"]]
        if t["side"] == "Buy":
            a["bq"] += t["qty"]; a["bv"] += t["value"]
            a["first"] = a["first"] or t["date"]
        else:
            a["sq"] += t["qty"]; a["sv"] += t["value"]
            a["last"] = t["date"]
    exits = [(tk, a) for tk, a in agg.items() if a["bq"] and a["sq"]]
    exits.sort(key=lambda x: -x[1]["sv"])
    with open(ROOT / "trades" / "exits.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ticker", "first_buy", "final_sell", "realized_return_pct", "why_i_sold"])
        for tk, a in exits[:TOP_EXITS]:
            ret = (a["sv"] / a["sq"]) / (a["bv"] / a["bq"]) - 1
            w.writerow([tk, a["first"], a["last"], f"{ret * 100:+.1f}", exit_notes.get((tk,), "")])

    first = {}
    for t in sorted(trades, key=lambda t: t["date"]):
        if t["side"] == "Buy":
            first.setdefault(t["ticker"], t["date"])
    with open(ROOT / "data" / "first_buy_dates.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ticker", "first_buy"])
        for tk in sorted(held & first.keys(), key=lambda tk: first[tk]):
            w.writerow([tk, first[tk]])

    print(f"{len(log)} log rows for current holdings, {min(len(exits), TOP_EXITS)} exits, "
          f"{len(round_trips)} same-day round trips left out")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
