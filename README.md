# My Stock Portfolio

This is my real-money Robinhood portfolio. I started investing in March 2025 and I'm putting it here to show how I actually invest: what I own, what I've bought and sold, and what's worked and what hasn't. I only show percentages here, not dollar amounts.

As of December 30, 2026 (holdings and trades, priced around midday). Not investment advice.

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
- **Tactical:** two option trades (an NVDA call and a SpaceX call). I sold my last leveraged ETFs on December 22.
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
- **Bought one Anthropic (ANT) call option**, a $135 call expiring February 19, 2027. On December 4, when AI stocks sold off and Nvidia fell about 8%, Anthropic closed up about 4%. To me that showed it's one of the key players in AI. It's bigger than my usual option size, so I set the exit before I bought: a sell order at $19, out if it loses half, and out by January 15 either way.

**December 11, 2026**

I planned for this Fed meeting ahead of time. On December 2, my APO and KKR write-ups said I'd buy the second half of each after the December 9 meeting. On December 4, I wrote here that the Fed was expected to raise rates and that I was keeping cash until after it ([see the December 4 update](https://github.com/aseth23/equity-portfolio/commit/8b1fc37)). Futures were pricing a hike as close to certain, so I wasn't trying to predict the decision. I just didn't want to buy rate-sensitive financials right before it. The Fed raised a quarter point to 4.00% to 4.25% and said more hikes are likely.

- **Finished my APO and KKR positions.** I bought the second half of each, about 10% and 8% below my first buys on December 1. Waiting got me a better price on both.
- **Added to JPMorgan** (JPM), the biggest US bank. It reports earnings January 14.
- **Added dividend income.** Added to SCHD (US dividend stocks) and started SCHY, about 100 high-dividend stocks outside the US. SCHY helps two targets at once: international and income.

**December 14, 2026**

- **Sold my ANT call option** for about a 21% gain, one week after I bought it. That was below my $19 target. The call had been down a lot before that, so once it was up I got nervous that it would drop again and took the gain. On December 18 the stock closed high enough that my $19 order would have filled. I kept the shares.

**December 22, 2026**

Congress sent a bill limiting AI chip exports to China to the president, and chip stocks fell. NVDA was down more than 4%, while most other sectors were up.

- **Bought an NVDA call option** ($150 strike, expires April 16, 2027). I think earnings stay strong and the leadership scandal fades. The expiration covers the next earnings report, expected in late February. It's bigger than my usual option size, so I set the exits up front: I sell if it's up 50% or down 50%, and before that report I decide whether to hold through it. I looked at a simulation first, using the odds built into the option's own price. It gave about a 1 in 4 chance of a profit if I held to expiration and about 44% with those exits. So the price isn't a bargain. It only works if I'm right about Nvidia.
- **Sold my last two leveraged ETFs** (TQQQ and AMZU). Both were up, about 35% and 10%, but they broke my no-leverage rule.
- **Cleared out two tiny leftover positions** (BTDR and TE). I'm down to 107 positions from 113.

**December 24, 2026**

- **Started a bond position.** Bought IEI (3 to 7 year Treasuries), the first step toward my 5% bond target. It's there for protection if the economy turns down.
- **Added to the index core** (VOO) and **to international** (SCHY). Both are still below target.
- **Stopped one more Autopilot portfolio** (Actively Managed).

**December 28, 2026**

- **Started a small Omada Health position** (OMDA) after it fell below the $11 price alert I had set.

**December 30, 2026**

- **Bought a SpaceX call option** ($155 strike, expires February 5, 2027). The stock was down about 3% after a New York Times report about how its Grok chatbot was trained, and I saw that as a buying opportunity. I already own the shares. This one doesn't fit my usual rules: it's shorter than I normally go, and it's my second option open at the same time. I put in the sell order at +50% the same day, and I'll sell by hand if it's down 50%.

## Where I want to be by the end of 2027

| | Now | Target |
|---|---:|---:|
| US index funds | 15.4% | 30% |
| International funds | 3.7% | 15% |
| Credit & income | 7.9% | 15% |
| Individual stocks | about 61% | 25% |
| Bonds | 1.6% | 5% |
| Cash and cash-like | about 3.5% | 10% |
| Number of positions | 108 | 40 or fewer |

New money goes to whatever is furthest below its target first. I started cutting the position count in December, and the bigger cleanup comes at my January review. Cash is about 3.5% counting BOXX, a short-term Treasury-like ETF, so it is still well below target.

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
<!-- generated by scripts/build.py from snapshot 2026-12-30 -->

| Positions | Invested | Cash | Unrealized return on current holdings | Winners / losers | Top 10 weight |
|---|---|---|---|---|---|
| 108 | 98.0% | 2.0% | +2.3% | 46 / 60 | 43.5% |

### Sleeves

| Sleeve | Positions | Weight | Return |
|---|---:|---:|---:|
| Mega-cap tech & platforms | 14 | 23.3% | +7.0% |
| Core index & factor | 7 | 15.4% | +7.4% |
| Semis & AI infrastructure | 17 | 12.4% | -6.5% |
| Defense & aerospace | 14 | 9.1% | +3.9% |
| Credit & income | 4 | 7.9% | -1.2% |
| Defensive, income & fixed income | 12 | 5.7% | +1.9% |
| Healthcare & biotech | 11 | 4.5% | -1.8% |
| Power, grid & energy | 13 | 4.3% | -12.1% |
| Financials | 4 | 3.9% | -0.3% |
| International | 2 | 3.7% | -2.4% |
| Cybersecurity | 4 | 3.7% | +41.4% |
| Tactical (leveraged ETFs & options) | 2 | 2.8% | +1.7% |
| Materials & critical minerals | 3 | 0.9% | -20.3% |
| Industrials & other | 1 | 0.2% | -6.7% |
| Cash (high-yield sweep) |  | 2.0% |  |
| Crypto | 3 | 0.0% |  |

### Top 15 positions

| # | Ticker | Name | Sleeve | Weight | Return |
|---:|---|---|---|---:|---:|
| 1 | VOO | Vanguard S&P 500 ETF | Core index & factor | 7.9% | +8.7% |
| 2 | META | Meta Platforms | Mega-cap tech & platforms | 6.3% | +20.4% |
| 3 | JAAA | Janus Henderson AAA CLO ETF | Credit & income | 4.9% | -0.0% |
| 4 | SPY | SPDR S&P 500 ETF Trust | Core index & factor | 4.9% | +13.5% |
| 5 | SPCX | SpaceX | Defense & aerospace | 4.4% | +6.5% |
| 6 | GOOGL | Alphabet Class A | Mega-cap tech & platforms | 3.6% | -9.8% |
| 7 | TTWO | Take-Two Interactive Software | Mega-cap tech & platforms | 3.4% | -9.5% |
| 8 | AMZN | Amazon | Mega-cap tech & platforms | 3.1% | +20.3% |
| 9 | VEA | Vanguard FTSE Developed Markets ETF | International | 2.8% | -3.3% |
| 10 | NVDA | NVIDIA | Semis & AI infrastructure | 2.3% | -29.2% |
| 11 | MSFT | Microsoft | Mega-cap tech & platforms | 1.9% | +10.2% |
| 12 | AVGO | Broadcom | Semis & AI infrastructure | 1.9% | +9.8% |
| 13 | PANW | Palo Alto Networks | Cybersecurity | 1.8% | +47.3% |
| 14 | AMD | AMD | Semis & AI infrastructure | 1.6% | +31.7% |
| 15 | JPM | JPMorgan Chase | Financials | 1.6% | +1.2% |
<!-- TABLES:END -->

Full position list: [`data/holdings_2026-12-30.csv`](data/holdings_2026-12-30.csv). The November 8, December 2, December 11 and December 22 snapshots are still in `data/` so you can compare.

Returns are current price vs. my average cost on stocks I still own. Stuff I already sold is in the trades section below. I hold two options right now: the NVDA call from December 22 and the SpaceX call from December 30.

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
| [JPM](theses/JPM.md) | Biggest US bank | Financials |
| [SNOW](theses/SNOW.md) | Cloud data platform | Mega-cap tech & platforms |
| [SCHD](theses/SCHD.md) | US dividend stocks | Defensive, income & fixed income |
| [SCHY](theses/SCHY.md) | High-dividend stocks outside the US | International |
| [XLV](theses/XLV.md) | US health care stocks | Healthcare & biotech |

That covers my biggest positions and everything I bought in December. I'm adding the rest over time. If you want to see how a CLO works from the inside, I also built a [CLO waterfall model](https://github.com/aseth23/clo-waterfall-model).

## Trades

- [`trades/trade_log.csv`](trades/trade_log.csv): my buys and sells for everything I currently hold, plus positions I've closed since December 1, 2026. One line per stock per day. I'm filling in the reason column as I go.
- [`trades/exits.csv`](trades/exits.csv): my 10 biggest positions that I fully sold, plus the leveraged ETFs I sold in December 2026, with the rough return on each and why I sold.

It covers my whole history, March 2025 to December 30, 2026. It includes trades my Autopilot portfolios made, so most rows don't have a reason. I write a reason for trades I make myself. Option trades are described in the README, not the CSV.

**Options:** in 2025 I traded a lot of short-term options and did some day trading. I didn't list every one of those trades here, but overall they lost money. The main thing I learned is that I can't hold options the way I hold shares. Now I take profits fast. If I have 3 contracts and they're all up, I sell half.

## What I got wrong

I'd rather show this than hide it.

- **I held leveraged ETFs for months.** These are built to be held for a day. Because they reset daily, they lose value when a stock moves up and down, even if it ends up flat. Most of mine lost 45% to 80% before I sold them.
- **I copied portfolios too late.** Autopilot portfolios copy public filings, and those come out weeks or months after the trades. Two of the ones I followed were down about 26% and 31% when I stopped them, while the market barely moved. Now I do my own research before I buy anything.
- **I traded short-term options in 2025.** Overall they lost money. Now I only use options around a specific dated event, keep them small, and take profits fast. My TTWO call around the GTA 6 launch is the one that worked.
- **I chased AI stocks after big runs.** I bought NBIS near $230 and some NVDA and INTC well above where they trade now. The lesson is to look at what I'm paying, not just how good the story sounds.
- **I sold my ANT call on nerves.** I set a $19 target when I bought it, then sold at a 21% gain because I was scared of giving it back. Four days later it would have hit the target. Making money doesn't mean I followed my plan. On my next option I set the exits up front and put the sell order in the same day.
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
