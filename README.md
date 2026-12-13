# My Stock Portfolio

This is my real-money Robinhood portfolio. I started investing in March 2025 and I'm putting it here to show how I actually invest: what I own, what I've bought and sold, and what's worked and what hasn't. I only show percentages here, not dollar amounts.

As of December 2, 2026 (holdings snapshot); trades through December 11. Not investment advice.

## How I invest

My goal is long-term wealth. I'm investing for the next 20 to 30 years, not the next few months.

I'm trying to invest more like Warren Buffett. That means an index fund at the core, owning things I actually understand, buying below what something is worth, no margin or leverage, and holding for years. I'm not all the way there yet, and this repo shows the work.

A lot of my early ideas came from Autopilot, an app that copies publicly disclosed portfolios. I still use a few of those portfolios, but I've been cutting back. Copying other people's trades late wasn't working for me, so now I research every new position myself before I buy it: the company's own filings, what analysts are saying, and the charts.

My rules:

- I should be able to explain why I own every position in one sentence
- No more than 5% in any one stock
- No leverage and no margin
- Options only around a specific dated event, and kept small
- If I see a stock on X, I wait 48 hours before buying it
- No trades between 8 PM and 9:30 AM ET. US stocks started trading 23 hours a day in December 2026, and overnight prices are thin and jumpy. If I want something overnight, I set a limit order during the day and let it fill
- Every quarter I compare the portfolio to VOO and rebalance toward my targets

Here's how everything breaks down right now:

- **Core:** index and factor ETFs (S&P 500, Nasdaq-100, small caps, quality, low volatility)
- **Themes:** AI chips and semis, power and the grid, defense and space, biotech
- **International:** developed markets outside the US (Japan, Europe, Canada, Korea). I'm building this up.
- **Credit & income:** CLO ETFs and two BDCs. This is the part of finance I'm most focused on.
- **Defensive:** dividend stocks, utilities, Treasuries, corporate bonds, a managed futures ETF
- **Tactical:** two leveraged ETFs left, under 1% of the account. I'm selling these before the end of the year.
- **Cash:** sitting in high-yield cash

## What changed recently

**December 1, 2026**


- **Built a credit sleeve.** Bought JAAA (AAA CLOs), JBBB (BBB to B CLOs) and ARCC (a BDC), plus APO and KKR, two asset managers that also own insurance companies. Each one has a write-up in [`theses/`](theses/).
- **Sold my leveraged ETFs.** ROBN, HOOX, HOOG, SNXX, MUU and NVDU. These reset every day, so they lose value when a stock chops around, and most of them were down 45% to 80%. Selling them before year end also lets me use the losses for taxes.
- **Stopped four Autopilot portfolios** that were losing to the market or just repeating stocks I already owned. That closed out a lot of small positions.
- **Took profits on a TTWO call option.** I kept the shares.

**December 2, 2026**

- **Started international.** Bought VEA, since almost everything I owned was US stocks.
- **Added a second BDC.** Bought OBDC at about 76% of its NAV after comparing seven BDCs.
- **Added data center power.** Bought ETN, which sells the electrical gear data centers need without being a pure AI stock.
- **Added to health care** (XLV) and bought back a **small, speculative NBIS** position at a much lower price than before.

**December 4, 2026**

AI and chip stocks sold off (Nvidia fell about 8% on a report that its quarterly filing will be late), and the November jobs report was weak. I used it to add to the parts of the portfolio that are furthest below target, not to buy more AI.

- **Added to the index core** (VOO) with the S&P about 6% below its high.
- **Added to Alphabet** (GOOGL), about 19x next year's earnings and 30% off its high.
- **Started a small Snowflake position** (SNOW). I set a $300 entry before its earnings and waited for the post-earnings jump to fade.
- **Added to international** (VEA), still my biggest gap versus target.
- No options. The Fed is expected to raise rates on December 9, so I'm keeping cash for the rest of my credit and financials buys after that.

**December 7, 2026**

- **Added to international** again (VEA) on a down day. It's still my biggest gap versus target.
- **Bought one Anthropic (ANT) call option**, a $135 call expiring February 19, 2027. It's bigger than my usual option size, so I set the exit before I bought: a sell order at $19, out if it loses half, and out by January 15 either way.

**December 11, 2026**

The Fed raised rates a quarter point on December 9, to 4.00% to 4.25%, and said more hikes are likely. I waited for that meeting before finishing my financials buys.

- **Finished my APO and KKR positions.** I bought the second half of each, about 10% and 8% below my first buys on December 1.
- **Added to JPMorgan** (JPM), the biggest US bank. It reports earnings January 14.
- **Added dividend income.** Added to SCHD (US dividend stocks) and started SCHY, about 100 high-dividend stocks outside the US. SCHY helps two targets at once: international and income.

## Where I want to be by the end of 2027

| | Now | Target |
|---|---:|---:|
| US index funds | 13.7% | 30% |
| International funds | 1.7% | 15% |
| Credit & income | 8.1% | 15% |
| Individual stocks | about 66% | 25% |
| Bonds | 0.4% | 5% |
| Cash and cash-like | about 10% | 10% |
| Number of positions | 111 | 40 or fewer |

New money goes to whatever is furthest below its target first. Positions went up this week because I added new areas before trimming old ones. Cutting the count down starts at my January review.

## Track record vs VOO

If my picks can't beat the S&P 500, I should just own more of it. So every quarter I compare my return to VOO's. New deposits don't count as gains.

<!-- PERF:START -->
Starting point gets recorded on December 31, 2026. The first comparison comes at the end of March 2027.
<!-- PERF:END -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/sleeves_dark.png">
  <img alt="Bar chart of portfolio weight by sleeve" src="charts/sleeves_light.png" width="720">
</picture>

## Snapshot

<!-- TABLES:START -->
<!-- generated by scripts/build.py from snapshot 2026-12-02 -->

| Positions | Invested | Cash | Unrealized return on current holdings | Winners / losers | Top 10 weight |
|---|---|---|---|---|---|
| 111 | 91.5% | 8.5% | +3.1% | 59 / 52 | 41.7% |

### Sleeves

| Sleeve | Positions | Weight | Return |
|---|---:|---:|---:|
| Mega-cap tech & platforms | 13 | 23.4% | +7.4% |
| Semis & AI infrastructure | 19 | 14.0% | -2.4% |
| Core index & factor | 7 | 13.7% | +10.2% |
| Defense & aerospace | 14 | 8.9% | +1.7% |
| Credit & income | 4 | 8.1% | +0.1% |
| Healthcare & biotech | 11 | 4.8% | +3.0% |
| Power, grid & energy | 14 | 4.5% | -11.1% |
| Defensive, income & fixed income | 11 | 4.1% | +3.3% |
| Cybersecurity | 5 | 3.2% | +13.0% |
| Financials | 5 | 2.9% | +2.8% |
| International | 1 | 1.7% | +0.1% |
| Materials & critical minerals | 3 | 1.0% | -16.2% |
| Tactical (leveraged ETFs & options) | 2 | 0.8% | +26.6% |
| Industrials & other | 1 | 0.2% | -9.9% |
| Quantum & crypto-linked | 1 | 0.0% | -76.8% |
| Cash (high-yield sweep) |  | 8.5% |  |
| Crypto | 3 | 0.0% |  |

### Top 15 positions

| # | Ticker | Name | Sleeve | Weight | Return |
|---:|---|---|---|---:|---:|
| 1 | META | Meta Platforms | Mega-cap tech & platforms | 6.1% | +10.5% |
| 2 | VOO | Vanguard S&P 500 ETF | Core index & factor | 5.8% | +14.2% |
| 3 | JAAA | Janus Henderson AAA CLO ETF | Credit & income | 5.0% | +0.0% |
| 4 | SPY | SPDR S&P 500 ETF Trust | Core index & factor | 5.0% | +14.8% |
| 5 | TTWO | Take-Two Interactive Software | Mega-cap tech & platforms | 4.1% | +5.6% |
| 6 | SPCX | SpaceX | Defense & aerospace | 3.8% | -1.2% |
| 7 | GOOGL | Alphabet Class A | Mega-cap tech & platforms | 3.5% | -6.6% |
| 8 | AMZN | Amazon | Mega-cap tech & platforms | 3.2% | +16.2% |
| 9 | NVDA | NVIDIA | Semis & AI infrastructure | 2.9% | -18.2% |
| 10 | MSFT | Microsoft | Mega-cap tech & platforms | 2.2% | +16.7% |
| 11 | AMD | AMD | Semis & AI infrastructure | 1.9% | +40.3% |
| 12 | AVGO | Broadcom | Semis & AI infrastructure | 1.8% | -5.7% |
| 13 | VEA | Vanguard FTSE Developed Markets ETF | International | 1.7% | +0.1% |
| 14 | BOXX | Alpha Architect 1-3 Month Box ETF | Defensive, income & fixed income | 1.5% | +0.3% |
| 15 | PANW | Palo Alto Networks | Cybersecurity | 1.4% | +11.3% |
<!-- TABLES:END -->

Full position list: [`data/holdings_2026-12-02.csv`](data/holdings_2026-12-02.csv). The November 8 snapshot is still in `data/` so you can compare.

Returns are current price vs. my average cost on stocks I still own. Stuff I already sold is in the trades section below. The only option I hold right now is the ANT call from December 7.

## Theses

Why I own each position, the numbers I watch, the risks, and what would make me sell. I write the sell trigger before I buy.

| Ticker | What it is | Sleeve |
|---|---|---|
| [JAAA](theses/JAAA.md) | AAA CLO ETF | Credit & income |
| [JBBB](theses/JBBB.md) | BBB to B CLO ETF | Credit & income |
| [ARCC](theses/ARCC.md) | Business development company | Credit & income |
| [APO](theses/APO.md) | Asset manager + insurer (Athene) | Financials |
| [KKR](theses/KKR.md) | Asset manager + insurer (Global Atlantic) | Financials |
| [OBDC](theses/OBDC.md) | Business development company | Credit & income |
| [VOO](theses/VOO.md) | S&P 500 index fund | Core index & factor |
| [META](theses/META.md) | Ads + AI | Mega-cap tech & platforms |
| [GOOGL](theses/GOOGL.md) | Search + Google Cloud | Mega-cap tech & platforms |
| [SPCX](theses/SPCX.md) | Starlink + rockets | Defense & aerospace |
| [NVDA](theses/NVDA.md) | AI chips | Semis & AI infrastructure |
| [VEA](theses/VEA.md) | Developed markets ex-US | International |
| [ETN](theses/ETN.md) | Electrical gear for data centers | Power, grid & energy |
| [NBIS](theses/NBIS.md) | AI cloud (my one speculative bet) | Semis & AI infrastructure |

That covers my biggest positions and everything I bought this week. I'm adding the rest over time. If you want to see how a CLO works from the inside, I also built a [CLO waterfall model](https://github.com/aseth23/clo-waterfall-model).

## Trades

- [`trades/trade_log.csv`](trades/trade_log.csv): my buys and sells for everything I currently hold, one line per stock per day. I'm filling in the reason column as I go.
- [`trades/exits.csv`](trades/exits.csv): my 10 biggest positions that I fully sold, plus the leveraged ETFs I sold on December 1, 2026, with the rough return on each and why I sold.

Right now this covers March 2025 to March 2026, plus everything I bought and sold from December 1 to 11, 2026. Option trades are described in the README, not the CSV. I'm adding April to November 2026 next.

**Options:** in 2025 I traded a lot of short-term options and did some day trading. I didn't list every one of those trades here, but overall they lost money. The main thing I learned is that I can't hold options the way I hold shares. Now I take profits fast. If I have 3 contracts and they're all up, I sell half.

## What I got wrong

I'd rather show this than hide it.

- **I held leveraged ETFs for months.** These are built to be held for a day. Because they reset daily, they lose value when a stock moves up and down, even if it ends up flat. Most of mine lost 45% to 80% before I sold them.
- **I copied portfolios too late.** Autopilot portfolios copy public filings, and those come out weeks or months after the trades. Two of the ones I followed were down about 26% and 31% when I stopped them, while the market barely moved. Now I do my own research before I buy anything.
- **I traded short-term options in 2025.** Overall they lost money. Now I only use options around a specific dated event, keep them small, and take profits fast. My TTWO call around the GTA 6 launch is the one that worked.
- **I chased AI stocks after big runs.** I bought NBIS near $230 and some NVDA and INTC well above where they trade now. The lesson is to look at what I'm paying, not just how good the story sounds.
- **I owned too many tiny positions.** At one point I had 135. A lot of them were too small to matter and I couldn't explain why I owned them. I'm working that number down.

## What's in here

```
data/      holdings and sleeve breakdowns (percentages only)
trades/    trade log and exits
charts/    allocation chart
theses/    write-ups on individual positions
scripts/   Python scripts that turn my Robinhood exports into these files
```

I rebuild everything with `python scripts/build.py <snapshot file>` whenever I update it, and run `python scripts/performance.py <private file>` each quarter for the VOO comparison. The raw files with dollar amounts stay on my computer, outside this repo.
