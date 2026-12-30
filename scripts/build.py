"""Build the public portfolio files from a private brokerage snapshot.

The raw snapshot (share counts and dollar values) never enters this repo.
This script reads it from outside the repo and writes only percentages:
position weights, sleeve weights, and percent returns.

Usage:
    python scripts/build.py <private folder>/raw_snapshot_2026-11-08.tsv
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent

import json

# Options, crypto and cash come from a private JSON next to the snapshot
# (extras_<date>.json) so no dollar values live in this repo.
EXTRA = {}

SLEEVES = {
    "Core index & factor": "VOO SPY QQQ IWM QUAL USMV COWZ VTV",
    "International": "VEA VXUS VWO EWJ SCHY",
    "Mega-cap tech & platforms": "MSFT AMZN META GOOGL AAPL ORCL IBM UBER SE TSLA APP PLTR DKNG TTWO ANT NFLX SNOW",
    "Semis & AI infrastructure": "NVDA AMD AVGO TSM MU INTC MRVL ASML LRCX TXN GFS UCTT COHR TTMI GLW SNPS SMH SOXX DELL CRWV NBIS NOK SMTC",
    "Power, grid & energy": "VST BE D SO DUK XE UUUU VIST AR TE WLDN DY ACM CAT FPS VG ETN BKV",
    "Defense & aerospace": "LMT RTX HII LHX TXT GE BA HONA AIR SARO VVX KTOS ITA SPCX FLY HAWK ONDS BWXT CRS RDW KRMN",
    "Healthcare & biotech": "AZN PFE BMY JNJ LLY ISRG NBIX VRTX ALNY BCRX PHVS SNDX GENB TEM XLV IDYA PGEN OMDA AGIO CLDX",
    "Cybersecurity": "CRWD PANW OKTA GEN AKAM CLBT",
    "Credit & income": "JAAA JBBB ARCC OBDC EIC",
    "Financials": "JPM GS IBKR NU APO KKR BHF",
    "Materials & critical minerals": "FCX MP USAR LAC PPTA GLD",
    "Industrials & other": "DAN",
    "Quantum & crypto-linked": "RGTI QBTS QNT INFQ BTDR CIFR WULF IREN",
    "Defensive, income & fixed income": "SCHD JEPI PG WMT WM LQD TLT BOXX SGOV VNQ KMLM DHT IEI",
    "Tactical (leveraged ETFs & options)": "TQQQ AMZU NVDU MUU SNXX HOOG HOOX ROBN",
}
SLEEVE_OF = {t: s for s, tickers in SLEEVES.items() for t in tickers.split()}


def load(path):
    rows = []
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            shares, price, avg = float(r["shares"]), float(r["price"]), float(r["avg_cost"])
            equity = float(r["equity"])
            ticker = r["ticker"]
            if ticker not in SLEEVE_OF:
                sys.exit(f"No sleeve assigned for {ticker}; add it to SLEEVES.")
            rows.append(
                {
                    "ticker": ticker,
                    "name": r["name"],
                    "sleeve": SLEEVE_OF[ticker],
                    "equity": equity,
                    "cost": shares * avg,
                    "ret_pct": (price / avg - 1) * 100,
                }
            )
    return rows


def pct(x, signed=False):
    return f"{x:+.1f}%" if signed else f"{x:.1f}%"


def main(snapshot):
    date = Path(snapshot).stem.split("_")[-1]
    EXTRA.update(json.load(open(Path(snapshot).with_name(f"extras_{date}.json"))))
    rows = load(snapshot)
    opt_value = sum(v for _, v, _ in EXTRA["options"])
    total = sum(r["equity"] for r in rows) + opt_value + EXTRA["crypto"] + EXTRA["cash"]
    for r in rows:
        r["weight"] = r["equity"] / total * 100
    rows.sort(key=lambda r: -r["weight"])

    # Sleeve rollup
    sleeve = defaultdict(lambda: {"equity": 0.0, "cost": 0.0, "n": 0})
    for r in rows:
        s = sleeve[r["sleeve"]]
        s["equity"] += r["equity"]
        s["cost"] += r["cost"]
        s["n"] += 1
    tac = sleeve["Tactical (leveraged ETFs & options)"]
    tac["equity"] += opt_value
    tac["n"] += len(EXTRA["options"])
    for _, value, cost in EXTRA["options"]:
        if cost is not None:  # only options with a known cost basis count toward return
            tac["cost"] += cost
    known_opt_value = sum(v for _, v, c in EXTRA["options"] if c is not None)
    unknown_opt_value = opt_value - known_opt_value

    sleeve_rows = []
    for name, s in sleeve.items():
        eq_for_ret = s["equity"] - (unknown_opt_value if name.startswith("Tactical") else 0)
        sleeve_rows.append(
            {
                "sleeve": name,
                "positions": s["n"],
                "weight": s["equity"] / total * 100,
                "ret_pct": (eq_for_ret / s["cost"] - 1) * 100,
            }
        )
    sleeve_rows.sort(key=lambda r: -r["weight"])
    sleeve_rows.append({"sleeve": "Cash (high-yield sweep)", "positions": 0,
                        "weight": EXTRA["cash"] / total * 100, "ret_pct": None})
    sleeve_rows.append({"sleeve": "Crypto", "positions": 3,
                        "weight": EXTRA["crypto"] / total * 100, "ret_pct": None})

    stock_cost = sum(r["cost"] for r in rows)
    stock_eq = sum(r["equity"] for r in rows)
    summary = {
        "positions": len(rows) + len(EXTRA["options"]),
        "invested_pct": (1 - EXTRA["cash"] / total) * 100,
        "cash_pct": EXTRA["cash"] / total * 100,
        "unrealized_pct": (stock_eq / stock_cost - 1) * 100,
        "winners": sum(r["ret_pct"] > 0 for r in rows),
        "losers": sum(r["ret_pct"] <= 0 for r in rows),
        "top10_pct": sum(r["weight"] for r in rows[:10]),
    }

    write_csvs(rows, sleeve_rows, date)
    write_chart(sleeve_rows)
    write_readme_tables(rows, sleeve_rows, summary, date)
    print(f"Built snapshot {date}: {summary}")


def write_csvs(rows, sleeve_rows, date):
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    with open(out / f"holdings_{date}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ticker", "name", "sleeve", "weight_pct", "return_pct"])
        for r in rows:
            w.writerow([r["ticker"], r["name"], r["sleeve"], f"{r['weight']:.2f}", f"{r['ret_pct']:.1f}"])
    with open(out / f"sleeves_{date}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sleeve", "positions", "weight_pct", "return_pct"])
        for r in sleeve_rows:
            ret = "" if r["ret_pct"] is None else f"{r['ret_pct']:.1f}"
            w.writerow([r["sleeve"], r["positions"], f"{r['weight']:.2f}", ret])


def write_chart(sleeve_rows):
    """Horizontal bars, one hue: weight by sleeve. Light and dark variants for GitHub."""
    themes = {
        "light": {"bg": "#fcfcfb", "bar": "#2a78d6", "text": "#0b0b0b", "muted": "#52514e"},
        "dark": {"bg": "#0d1117", "bar": "#3987e5", "text": "#f0efec", "muted": "#c3c2b7"},
    }
    data = list(reversed([r for r in sleeve_rows if r["weight"] >= 0.1]))
    labels = [r["sleeve"] for r in data]
    vals = [r["weight"] for r in data]
    for mode, c in themes.items():
        fig, ax = plt.subplots(figsize=(8, 5.2), dpi=160)
        fig.patch.set_facecolor(c["bg"])
        ax.set_facecolor(c["bg"])
        bars = ax.barh(labels, vals, height=0.6, color=c["bar"])
        for b, v in zip(bars, vals):
            ax.text(b.get_width() + 0.4, b.get_y() + b.get_height() / 2, f"{v:.1f}%",
                    va="center", fontsize=9, color=c["text"])
        ax.set_xlim(0, max(vals) * 1.15)
        ax.tick_params(axis="y", colors=c["text"], labelsize=9, length=0)
        ax.tick_params(axis="x", colors=c["muted"], labelsize=8)
        ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0f}%")
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(c["muted"])
        ax.set_title("Portfolio weight by sleeve", loc="left", color=c["text"], fontsize=11, pad=10)
        fig.tight_layout()
        fig.savefig(ROOT / "charts" / f"sleeves_{mode}.png", facecolor=c["bg"])
        plt.close(fig)


def write_readme_tables(rows, sleeve_rows, summary, date):
    lines = [f"<!-- generated by scripts/build.py from snapshot {date} -->", ""]
    lines += [
        f"| Positions | Invested | Cash | Unrealized return on current holdings | Winners / losers | Top 10 weight |",
        "|---|---|---|---|---|---|",
        f"| {summary['positions']} | {pct(summary['invested_pct'])} | {pct(summary['cash_pct'])} | "
        f"{pct(summary['unrealized_pct'], True)} | {summary['winners']} / {summary['losers']} | "
        f"{pct(summary['top10_pct'])} |",
        "",
        "### Sleeves",
        "",
        "| Sleeve | Positions | Weight | Return |",
        "|---|---:|---:|---:|",
    ]
    for r in sleeve_rows:
        ret = "" if r["ret_pct"] is None else pct(r["ret_pct"], True)
        lines.append(f"| {r['sleeve']} | {r['positions'] or ''} | {pct(r['weight'])} | {ret} |")
    lines += ["", "### Top 15 positions", "", "| # | Ticker | Name | Sleeve | Weight | Return |",
              "|---:|---|---|---|---:|---:|"]
    for i, r in enumerate(rows[:15], 1):
        lines.append(f"| {i} | {r['ticker']} | {r['name']} | {r['sleeve']} | "
                     f"{pct(r['weight'])} | {pct(r['ret_pct'], True)} |")
    block = "\n".join(lines)
    (ROOT / "data" / "readme_tables.md").write_text(block + "\n")

    readme = ROOT / "README.md"
    start, end = "<!-- TABLES:START -->", "<!-- TABLES:END -->"
    text = readme.read_text()
    if start in text and end in text:
        head, rest = text.split(start, 1)
        _, tail = rest.split(end, 1)
        readme.write_text(f"{head}{start}\n{block}\n{end}{tail}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
