# Strategy Inc (Nasdaq: MSTR) Investment Research

Date: 2026-12-03
Ticker: Nasdaq: MSTR (preferred: STRF, STRC, STRK, STRD on Nasdaq; STRE on the Luxembourg Stock Exchange)
Company: Strategy Inc (formerly MicroStrategy)
Sector / industry: Financials / bitcoin treasury company: 852,500 bitcoin funded with class A common stock, convertible notes and five series of perpetual preferred stock, plus an enterprise analytics software business with about $500 million of revenue
Research status: Initial, written the day bitcoin fell about 12% to near $52,000 on a post-quantum cryptography advisory, three days after MSCI removed MSTR from its indexes
Primary valuation lens: Value at December 31, 2029: net asset value (NAV) per diluted share times a price/NAV multiple. NAV is bitcoin held times the case's end-2029 bitcoin price, plus the USD Reserve and USD Cash, plus the software business at 1.0-2.0x revenue, less convertible notes at face and preferred stock at notional. The NAV path pays the preferred dividends and handles the 2027-2029 note puts year by year; undiscounted
Current stance: Watch, positive bias. The stock trades at about 1.0x NAV, so it is leveraged bitcoin with a $1.35 billion-a-year dividend bill; a recovery to about $70,000 bitcoin by 2029 is worth about $94, and the probability-weighted $107.30 implies 14.8% a year, just under the 15% Own line
Call data: `data/MSTR/2026-12-03/call.json`

Price snapshot: Strategy closed at $70.96 on 2026-12-03, down 15.5% on the day, as bitcoin fell from about $58,900 to about $52,100. Using 432.7 million diluted shares (402.7 million class A and 19.6 million class B at October 25, 2026 from the 10-Q cover, plus 7.5 million class A shares sold under the ATM through November 29, plus about 2.9 million for options and units), market capitalization was approximately $30.70 billion. Enterprise value on Strategy's own definition was approximately $45.20 billion: market capitalization, plus $6.71 billion of convertible notes at face, plus $12.30 billion of preferred stock at notional, less $4.52 billion of USD assets (a $3.71 billion USD Reserve held for dividends and interest, and $0.81 billion of USD Cash, at November 29). The preferred stock is perpetual and ranks ahead of the common, so this report treats it as a fixed claim like debt. The committed price file (`data/prices/MSTR.csv`) ends at the December 2 close of $83.97; the December 3 close comes from the saved Yahoo Finance chart.

This is investment research, not personalized financial advice.

## Pitch

| Price (date) | Shares | Market cap | Net debt | EV | FY1 / FY2 EPS | FY1 / FY2 P/E | FY1 / FY2 P/FCF | FY1 / FY2 EV/EBIT |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $70.96 (2026-12-03) | 432.7M diluted | $30.70B | $2.19B notes less USD assets; $14.49B including preferred | $45.20B | -$17.35 Street / n.m. | n.m. | n.m. (carry about -$1.2B a year) | n.m. |

FY1 is 2026 and FY2 is 2027. Earnings are not a usable denominator: since 2025 Strategy marks its bitcoin to market through operating income, so quarterly results swing by tens of billions of dollars with the bitcoin price (Q3 2026 net income was $19.53 billion; the nine months to September were a $1.23 billion loss). The Street's -$17.35 2026 EPS (StockAnalysis, S&P Global) is a bitcoin mark, not an earnings estimate. The relevant multiples are price/NAV (1.00x) and EV over bitcoin value (1.02x).

- **Idea:** The world's largest corporate bitcoin holder now trades at its net asset value for the first time in years. At that price it is a closed-end bitcoin fund with about 1.45x leverage and a perpetual 11% dividend bill on its preferred stock, and its value over the next three years is a bitcoin forecast plus the cost of carrying $19 billion of senior claims.
- **Consensus view:** The sell side is still Strong Buy with a $222 mean target, built on bitcoin recovering and the premium to NAV returning so Strategy can keep issuing stock accretively. The tape says the opposite: MSTR fell 39% in November into MSCI's index removal and another 15.5% on December 3, and the bear (Monness, $59) argues that dividends and STRC buybacks are now funded by selling common below its bitcoin value.
- **Our variant view:** Both readings overstate it. At 1.0x NAV the market prices neither a premium recovery nor a collapse. The USD assets cover about 3.3 years of dividends and interest, so forced bitcoin sales need both a deeper bear market and the 2028 note puts to arrive together. The cost is real but slow: at a flat $52,100 bitcoin, three years of dividends cut NAV to about $60 a share; at $70,000 the same mechanics give about $94.
- **Trigger:** Q4 2026 results around February 4, 2027, with the 2027 capital plan: how the $1.01 billion of 2028 notes put on September 15, 2027 and the $4.90 billion put in 2028 will be met.
- **Why the opportunity exists:** Technical and behavioral. MSCI's removal (an estimated $2.8 billion of forced selling), $6.2 billion of November outflows from U.S. spot bitcoin ETFs and a quantum-security scare hit in the same week. The discount to the Street is large, but the discount to NAV is zero, so the opportunity is a bitcoin view, not a mispricing of the company.

| Scenario | Value / share | Probability | Basis |
|---|---:|---:|---|
| Bear | $21.73 | 35% | Bitcoin falls to $35,000 by end-2029; the notes are repaid in cash, about 152,000 bitcoin are sold to pay dividends and notes; NAV $28.98 at 0.75x |
| Base | $94.38 | 45% | Bitcoin recovers to $70,000; the notes are refinanced into preferred at 11%; holdings stay at 852,500; NAV $94.38 at 1.0x |
| Bull | $286.10 | 20% | Bitcoin reaches $130,000; the premium returns and $11B of new capital buys about 107,000 bitcoin; NAV $220.07 at 1.3x |
| Probability-weighted | $107.30 | 100% | +51.2% total, +14.8% a year over 3 years |

Rating scale (rule in `capital/config.py`, horizon 3 years, benchmark SPY): **Own** if the probability-weighted value implies at least 15% a year, **Avoid** if below 0% a year, **Watch** in between. The rule gives Watch at 14.8% a year and the published stance is Watch with a positive bias. The value is dated December 31, 2029, 3.08 years after the price; over that span it implies 14.4% a year. The stock clears the 15% line at any price below about $70.55, so the stance is on the line, and it would flip to Own on a small further fall with bitcoin unchanged. The base case alone implies 10.0% a year; the weighted value depends on the bull case's 20% weight, and the bear alone is a 69% loss.

## 1. Thesis In One Page

### The Setup

Strategy turned a slow-growing analytics software company into a leveraged bitcoin vehicle. Since 2020 it has bought bitcoin with every kind of capital the market would give it: at-the-market (ATM) sales of class A common, zero- and low-coupon convertible notes, and since 2025 five series of perpetual preferred stock that the company calls "digital credit." It held 852,500 bitcoin on November 29, 2026, acquired for $64.30 billion at an average of $75,424 each. At about $52,100 that stack is worth about $44.4 billion, roughly $19.9 billion below cost.

For most of 2024 and 2025 the common traded at a large premium to the value of its bitcoin, and that premium was the engine: selling stock above NAV and buying bitcoin raised bitcoin per share, which management reports as "BTC Yield." In 2026 the engine stopped. Bitcoin fell from about $87,500 at the end of 2025 to about $52,100, the premium disappeared, BTC Yield was -3.7% for the year through October 25, and the company spent the autumn defending its largest preferred series, STRC, which pays 12% and traded below its $100 stated amount. It repurchased about $3.1 billion of STRC from January to November 29, partly with money raised by selling common.

Then came a bad week. MSCI removed MSTR from its USA, World and ACWI indexes at the November 30 close under a new screen for "non-operating" companies, after the stock had already fallen 39% in November. On December 3 bitcoin fell about 12%, to its lowest since August 2024, after U.S. security agencies urged a faster move to post-quantum cryptography. MSTR closed at $70.96.

### The Core Debate

| Question | Bull view | Bear view | Evidence to watch | Current lean |
|---|---|---|---|---|
| Is the model broken? | No. The discount is cyclical; Strategy bottomed at 0.52x bitcoin value in May 2022 and recovered | Yes. Without a premium, every common sale to fund dividends or STRC buybacks dilutes bitcoin per share | Weekly 8-Ks: ATM sales while price/NAV is below 1.0x | Neither: at 1.0x NAV the stock is a leveraged bitcoin fund, which is a sustainable thing to be if bitcoin rises |
| Can it pay the preferred dividends? | Yes. $4.52B of USD assets covers about 3.3 years | Only by selling bitcoin or common once the reserve is gone | USD Reserve balance in weekly 8-Ks | Yes until 2028 at least; the risk is 2028-2029 |
| What about $6.71B of convertible notes? | Refinanced like before | All are far out of the money ($149.77-$672.40 conversion prices) and puttable in 2027-2029 | Q4 call, new note or preferred deals | The biggest single test; base assumes refinancing at 11% |
| Does quantum computing break bitcoin? | Migration to post-quantum signatures is a solvable engineering task | A contentious migration and exposed old coins can cap the price for years | BIP-360-style proposals, exchange and custody plans | A real new tail risk that raises the bear weight |
| Will the premium come back? | Yes, in the next bull market | Index exclusion and ETFs make it a closed-end fund forever | Price/NAV across a bitcoin rally | Only in the bull case |

### Current View

The stance is Watch with a positive bias, and the reason is simple: at 1.0x NAV there is nothing to collect except bitcoin's own return. If bitcoin is worth $70,000 at the end of 2029, a modest recovery to about its 200-week moving average, the stock is worth about $94, 10% a year. The weighted value reaches $107.30 only by giving a 20% chance to a new bitcoin cycle high with a premium, against a 35% chance that bitcoin falls to $35,000 and Strategy sells a sixth of its coins to pay the bills. That spread is honest for an asset whose price this report cannot forecast better than the market. The stock becomes an Own below about $70.55 with bitcoin unchanged, or at a price/NAV below about 0.85x with the USD Reserve intact.

## 2. Company Story

### Origin And Evolution

MicroStrategy was founded in 1989 by Michael Saylor and Sanju Bansal and sold business intelligence software for three decades. Revenue was about $480-510 million a year from 2019 to 2023 (SEC filings), with gross margins near 80% and small or negative operating profit. In August 2020 the board adopted bitcoin as its primary treasury reserve asset and began buying with cash on hand, then with convertible notes and ATM equity. The company renamed itself Strategy in 2025 and describes itself as "the world's first and largest Bitcoin Treasury Company."

The balance sheet tells the story. Total assets were $916.6 million at the end of 2019, $25.8 billion at the end of 2024 and $61.6 billion at the end of 2025 (XBRL facts from the 10-Ks). Bitcoin held went from 447,470 at January 1, 2025 to 672,500 at January 1, 2026 and 852,500 at November 29, 2026. Strategy raised $21.23 billion of capital in 2026 through October 25, which its Q3 release calls the fourth-largest equity issuance in the U.S.

### Why The Company Matters

Strategy holds about 4% of all bitcoin that will ever exist and its securities are the largest listed vehicle for leveraged bitcoin exposure. Its preferred series (about $12.3 billion of notional) are a new asset class of bitcoin-backed income securities; the Q3 release says digital credit has "$16 billion in notional value across ten publicly listed securities" with Strategy holding "84% market share." If Strategy is ever forced to sell bitcoin in size, the market will notice; if it keeps buying, it remains one of the largest marginal buyers. That makes it a bellwether for the whole treasury-company sector.

### Key Milestones

| Date | Milestone | Why it mattered |
|---|---|---|
| Aug 2020 | Bitcoin adopted as primary treasury reserve asset | Start of the strategy |
| 2020-2024 | Convertible notes, the last of which (2032s) carry a $204.33 conversion price | Cheap, long-dated leverage while the stock was above conversion prices |
| Jan 1, 2025 | Fair-value accounting for bitcoin (ASU 2023-08) | Quarterly results now swing with the bitcoin price |
| Feb-Jul 2025 | STRK (8%, convertible), STRF (10%), STRD (10%, non-cumulative) and STRC (variable, monthly) issued | Preferred stock becomes the main funding source |
| Nov 2025 | STRE (10%, euro) listed in Luxembourg | First non-U.S. preferred |
| 2026 | $21.23B raised through Oct 25; holdings up 26%; BTC Yield -3.7% | Growth in coins, decline in coins per share |
| Jun-Nov 2026 | $1.0B, then $3.0B, then $4.0B preferred repurchase authorizations; about $3.1B of STRC bought back | Defending STRC near $100 |
| Oct 28, 2026 | Shareholders approve daily dividends on all four Nasdaq preferred series (381.4M for, 2.2M against) | STRC daily from Nov 1, 2026; STRF, STRK, STRD from Jan 1, 2027 |
| Nov 5, 2026 | CFO Andrew Kang steps down; Reza Virasteh becomes CFO on Jan 1, 2027 | Finance leadership change during the stress |
| Nov 23, 2026 | $1.0B moved from USD Reserve to USD Cash | More flexibility, less dedicated dividend cover |
| Nov 30, 2026 | MSCI removal effective | Loss of passive demand |
| Dec 3, 2026 | Bitcoin down about 12% on a post-quantum advisory; MSTR -15.5% to $70.96 | Price/NAV at about 1.0x |

## 3. Business Model

### How The Company Makes Money

Strategy has two segments. The software segment sells analytics licenses, cloud subscriptions, support and services; Q3 2026 revenue was $125.4 million (down 3%), with a 71% gross margin, and subscription revenue of $68.6 million rising as license and support revenue shrink. After sales, R&D and G&A the segment is roughly breakeven; Q3 2026 gross profit of $89.6 million against operating expenses of $92.2 million (G&A includes some bitcoin-related costs). The software business is worth perhaps $0.5-1.0 billion, under 3% of gross assets.

The bitcoin segment makes money only when bitcoin rises or when the company sells securities for more than the bitcoin they buy is worth per share. It has no operating income in the ordinary sense. Its costs are the dividends on $12.3 billion of preferred stock (about $1.35 billion a year at the current mix), about $35 million of cash interest on the notes, and issuance fees. Against that it earns interest on its USD assets: Q3 2026 interest income was $47.1 million.

### The Economic Engine

The engine has two speeds. When the common trades above NAV, every ATM sale raises bitcoin per share, and the company can also sell preferred stock and buy more bitcoin, levering the common further. That loop is self-reinforcing on the way up and was why the premium existed. When the common trades at or below NAV, ATM sales add no bitcoin per share, preferred stock becomes the only accretive source, and the preferred is only accretive if bitcoin's return beats its 8-12% dividend. In that regime the dividends are a drain, paid from the USD Reserve, then from new securities, then from bitcoin.

Strategy has moved into the second regime. In the five weeks to November 29 it sold $892.0 million of common (7.5 million shares, an average of about $119), used $541.6 million of it to repurchase STRC, $233.2 million to buy bitcoin and $117.1 million to add to USD Cash. Repurchasing STRC near par with common sold near NAV swaps a 12% perpetual dividend for shares, which helps the common if bitcoin's long-run return is below 12% and hurts it if above. It does not raise bitcoin per share.

### Unit Economics / Customer Economics

The relevant unit is bitcoin per share and its cost of carry. At November 29, 432.7 million diluted shares had a claim on 852,500 bitcoin, about 197,000 satoshis (0.00197 bitcoin) a share, but only after $19.0 billion of senior claims, offset by $4.52 billion of USD assets. Net of those claims, each share owns about 0.00136 bitcoin-equivalent at $52,100 ($70.88 of NAV), so the common moves about 1.45 times bitcoin's percentage move. The carry is about $1.38 billion a year, roughly 3.1% of the bitcoin's value at $52,100, or about $3.19 a share a year; net of interest earned on the USD assets it is about $1.23 billion in 2027.

## 4. Products, Segments, And Moat

### Product / Segment Breakdown

| Segment / security | Size | Terms | Role |
|---|---:|---|---|
| Bitcoin | 852,500 BTC; $44.4B at $52,100 | Average cost $75,424 | The asset |
| USD Reserve / USD Cash | $3.71B / $0.81B | Earns interest; Reserve dedicated to dividends and interest | About 3.3 years of carry |
| Software | About $500M revenue | 71% gross margin, roughly breakeven | Small, slowly shrinking legacy |
| Convertible notes | $6.71B face | 0-2.25% coupons; puts Sep 2027 to Jun 2029; conversion $149.77-$672.40 | Cheap debt, but all out of the money |
| STRC | About $7.31B notional | Variable, 12.00% now, paid daily | Largest preferred; the one being defended |
| STRF / STRE / STRD | $1.28B / about $0.90B / $1.40B | 10% (STRF and STRE cumulative, STRD non-cumulative) | Fixed-rate perpetual preferred |
| STRK | $1.40B | 8%, cumulative, convertible at 0.1 share ($1,000 a share) | Can be paid in stock |
| Class A / B common | 410.2M / 19.6M shares | Class B high-vote | Residual claim |

### Competitive Position

Strategy's edge was access: it could raise billions in days at a premium when no one else could. That edge has narrowed. Spot bitcoin ETFs offer unlevered exposure at low fees; dozens of smaller treasury companies copied the model in 2025 and many now trade below NAV; and the MSCI removal takes MSTR out of the passive flows that index inclusion provided. What remains is scale (no other public company holds a tenth as much bitcoin), a deep and liquid options market in MSTR, and an established preferred franchise. The preferred franchise is the more durable asset if the daily-dividend design keeps those securities trading near $100.

### Moat Assessment

There is no moat in the ordinary sense: the asset is a commodity anyone can buy. The durable advantages are the cost and duration of existing funding ($5.31 billion of notes at 0-0.625%, $3.50 billion of it zero-coupon, with first put dates from September 2027 to September 2028) and a founder-controlled governance structure that will not sell bitcoin unless it must. Neither protects NAV per share. On the moat question the honest answer is that the common is worth its NAV plus or minus a premium that depends on market appetite for leverage on bitcoin.

## 5. Financial Snapshot

Reported earnings since 2025 are dominated by the bitcoin mark, so the table shows the software business and the balance sheet. All annual figures are from the 10-K XBRL facts in `data/sec/facts/MSTR.csv`; TTM is Q4 2025 plus the nine months to September 30, 2026.

### Historical Financials

| Year | Revenue ($M) | Gross profit ($M) | Operating income ($M) | Net income ($M) | Operating cash flow ($M) | Total assets ($M) | Bitcoin held at year end |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 510.8 | 418.9 | -784.5 | -535.5 | 93.8 | 3,557 | — |
| 2022 | 499.3 | 396.3 | -1,275.7 | -1,469.8 | 3.2 | 2,410 | — |
| 2023 | 496.3 | 386.3 | -115.0 | 429.1 | 12.7 | 4,763 | — |
| 2024 | 463.5 | 334.0 | -1,853.0 | -1,166.7 | -53.0 | 25,844 | 447,470 |
| 2025 | 477.2 | 327.8 | -5,444.4 | -3,848.2 | -67.2 | 61,641 | 672,500 |
| TTM Sep 2026 | 495.1 | 335.8 | -19,337.4 | -13,666.0 | -7.4 | 77,152 (Sep 30) | 847,666 (Sep 30) |

Operating losses before 2025 were impairments under the old cost-less-impairment rule; since January 1, 2025 they are fair-value marks. The TTM loss is the Q4 2025 mark (bitcoin fell from about $114,000 to about $87,500) plus the 2026 marks. The software business has generated no meaningful cash since 2022.

### Latest Period

Q3 2026 (release dated October 29, 2026): revenue $125.4 million (-3%); gross profit $89.6 million (71%); a $20.91 billion gain on digital assets as bitcoin rose from about $58,500 to about $83,550 in the quarter; net income $19.53 billion and diluted EPS of $44.75; preferred dividends of $419.6 million. For nine months: revenue $372.1 million, a net loss of $1.23 billion, and preferred dividends of $1.05 billion. The company bought only 7,218 bitcoin in Q3 (with $588.1 million of common sold) and sold 5,552 bitcoin for $348.6 million to pay dividends and buy back STRC. Year to date it has sold about $431.8 million of bitcoin.

Since September 30 bitcoin has fallen from about $83,550 to about $52,100. On 852,500 bitcoin that is a mark of roughly -$27 billion for Q4 2026 if prices hold, which will show as a large operating loss in the February release.

### Balance Sheet And Capital Structure

At September 30, 2026: digital assets $70.82 billion (847,666 bitcoin); cash and equivalents $2.50 billion and short-term investments $3.40 billion; long-term debt (including current portion) $6.72 billion carrying value; preferred stock in mezzanine equity with a liquidation preference of $14.11 billion; deferred tax liabilities $1.40 billion; stockholders' equity $55.44 billion. Since then STRC has shrunk from 90.96 million shares to about 73.1 million (83.9 million at October 25 per the 10-Q, less 10.76 million repurchased in the five weeks to November 29), cutting preferred notional to about $12.30 billion, and USD assets have fallen to $4.52 billion as they funded repurchases and dividends.

The capital stack today, at $52,100 bitcoin:

| Claim | Amount ($B) | Annual cash cost ($M) |
|---|---:|---:|
| Bitcoin (852,500) | 44.42 | — |
| USD Reserve + USD Cash | 4.52 | earns about 158 |
| Software (1.5x revenue) | 0.75 | about 0 |
| Convertible notes | -6.71 | about 35 |
| Preferred stock (notional) | -12.30 | about 1,353 |
| Common NAV | 30.67 | — |
| Per diluted share (432.7M) | $70.88 | about $3.19 of carry |

## 6. Quality Of Earnings

Reported earnings are clean in the accounting sense and useless for valuation. They are clean because fair-value accounting puts the bitcoin on the balance sheet at market every quarter, so there is no hidden gain or loss. They are useless because the quarterly number is almost entirely the bitcoin price change: the Q3 gain of $20.91 billion was 167 times quarterly revenue. Valuing the company on EPS would mean valuing it on the last quarter's bitcoin move.

What deserves scrutiny instead is cash. Operating cash flow was -$7.4 million TTM and the software segment is roughly breakeven. Preferred dividends ($1.05 billion paid in nine months) do not flow through operating cash flow; they are financing outflows funded by the USD Reserve, new securities and, in 2026, $431.8 million of bitcoin sales. The real "earnings" of the bitcoin segment are bitcoin's return less about 3.1% a year of carry on its value. Management's KPIs (BTC Yield, BTC Gain) measure bitcoin per share before the senior claims; the release itself notes that funding with preferred "has the effect of increasing" BTC Yield "while also increasing the Company's indebtedness and senior claims." The useful KPI is net NAV per share, which this report computes.

Two further points matter. First, preferred dividends are expected to be treated as return of capital for U.S. tax purposes "for the foreseeable future (i.e., ten years or more)" because the company expects no positive earnings and profits; that helps preferred demand. Second, the $1.40 billion deferred tax liability at September 30 reflected unrealized gains at about $83,550 bitcoin; below the $75,424 average cost there is no unrealized gain, so the bear and base ignore it. The bull does not: at $130,000 its 959,518 bitcoin carry a gain of about $49 billion on about $75 billion of cost, a deferred tax liability of about $10 billion at 21%, or about $22 a share of NAV. The company does not intend to sell, so the liability may never be paid and this report leaves it out of the bull value; deducting it would cut the bull to about $258 and the weighted value to about $101.60 (12.7% a year, still a Watch).

## 7. Forward Projections And Scenario Model

### Analyst Expectations And Guidance

Sixteen analysts in the S&P Global panel rate the stock Strong Buy (13), Buy (2) or Strong Sell (1), with a mean target of $222.38, a median of $211.50, a low of $59 (Monness, reiterated November 30) and a high of $435 (StockAnalysis, last updated November 30). Recent targets: Cantor $208 (November 12), Maxim $215 (November 3), B. Riley cut from $195 to $180 (November 3), Barclays $175 (November 2). Revenue consensus is $500.2 million for 2026 and $515.5 million for 2027. Management gives no earnings guidance; its stated objectives are to grow the USD Reserve, keep STRC near $100 and buy bitcoin accretively.

### Estimate Revision Trend

Targets were cut in early November (B. Riley) and one analyst moved to Strong Sell in November, but the mean has not caught up with the fall from about $131 at the end of October ($146 on October 23): the $222 mean is about 3.1x today's NAV per share and would require bitcoin near $130,000 at a 1.0x multiple. Targets on this stock follow bitcoin and the premium with a lag, so the Street mean is better read as the value if the 2025 regime returns than as an estimate of 2027 value.

### Forecast Logic

The build script (`models/_build_MSTR.py`) moves the balance sheet forward one year at a time. Each year it sets the bitcoin price, pays preferred dividends at 11.0% blended on notional plus 0.5% on the notes, credits 3.5% interest on USD assets and the software segment's result, and handles the convertible-note puts ($1.01 billion in 2027, $4.90 billion in 2028, $0.80 billion in 2029). USD assets pay first. When they run out, the bear sells bitcoin at the year's average price and the base and bull sell common at the year's price/NAV multiple. The bear repays the notes in cash; the base refinances them into preferred at 11%; the bull refinances them on similar terms and sells $8 billion of common and $3 billion of preferred at a premium in 2028-2029 to buy bitcoin. Stock awards add 0.5% to shares a year.

Bitcoin prices are the main assumption, and this report has no edge on them. They are chosen to span the range a four-year-cycle history suggests: a full cycle drawdown (about 70% from the 2025 high) in the bear, a return to about the 200-week moving average in the base, and a new cycle high after the April 2028 halving in the bull. The Q3 release said bitcoin was "21% above its 200-week moving average" when it was about $81,200, which puts that average near $67,000 in late October and rising.

### Scenario Projections

| Case | Bitcoin end-2027 / 2028 / 2029 | Bitcoin held end-2029 | USD assets end-2029 | Notes / preferred end-2029 ($B) | Shares (M) | NAV/share | Price/NAV | Value | Weight |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| Bear | $45,000 / $40,000 / $35,000 | 700,786 | $0 | 0 / 12.30 | 439.2 | $28.98 | 0.75x | $21.73 | 35% |
| Base | $60,000 / $65,000 / $70,000 | 852,500 | $0 | 0 / 19.01 | 439.5 | $94.38 | 1.00x | $94.38 | 45% |
| Bull | $80,000 / $110,000 / $130,000 | 959,518 | $0.54B | 6.71 / 15.30 | 474.3 | $220.07 | 1.30x | $286.10 | 20% |

The bear sells about 93,500 bitcoin in 2028 (when $4.90 billion of notes are put and the USD assets run out) and about 58,200 in 2029. The base keeps every coin but swaps $6.71 billion of near-zero-coupon notes for 11% preferred, so its dividend bill rises from about $1.35 billion to about $2.09 billion a year by 2029; the USD assets run out during 2029 and a small sale of shares at 1.0x NAV covers the rest. The bull's premium makes new issuance accretive: $8 billion of common at 1.4x and 1.3x NAV and $3 billion of preferred buy about 107,000 bitcoin.

### What The Current Price Implies

At $70.96 and 1.0x NAV, the price is worth exactly today's bitcoin, USD assets and software less the senior claims. Holding the base mechanics, bitcoin has to be about $58,000 at the end of 2029 for the stock to be worth $70.96 then (zero return), because three years of carry cost about $11 a share. To earn 15% a year the stock needs about $108 in 2029, which at 1.0x NAV means bitcoin near $77,000, a 48% rise from $52,100. The common's NAV is zero at about $16,100 bitcoin today; the bear's end-2029 NAV is zero at about $16,800.

### Projection Takeaway

This is a leveraged bitcoin position with a slow leak. The leak is about $3 a share a year now and rises if the notes are refinanced into preferred. The leverage is about 1.45x. Over three years the stock needs bitcoin to beat roughly $58,000 to break even and roughly $77,000 to earn the 15% hurdle. The probability-weighted value of $107.30 sits just below that hurdle because a 35% bear weight is set against a 20% bull weight.

## 8. Management, Governance, And Capital Allocation

Michael Saylor is Executive Chairman and the architect and public face of the strategy; Phong Le is President and CEO and, since Andrew Kang stepped down as CFO on November 5, 2026, also principal financial officer. Reza Virasteh, EVP of Operations, becomes EVP and CFO on January 1, 2027, as co-principal financial officer with Le, who keeps "responsibility for the financial management of the Company's bitcoin strategy." A CFO change in the middle of a funding squeeze is worth noting but does not change the strategy; the bitcoin decisions sit with Saylor and Le.

Saylor beneficially owns almost all of the 19.6 million class B shares, which carry ten votes each and held about 32.8% of the total vote at September 30, 2026 (10-Q). That is not a majority, but it is a blocking stake no activist can work around, so outside holders cannot realistically force a change of policy. The policy is to buy and hold bitcoin and to fund the preferred dividends without selling it if possible. The board has nevertheless authorized bitcoin sales to fund the USD Reserve (up to $1.25 billion), dividends and interest, and repurchases, and the company used that authority in Q2 and Q3 2026. It also has a $1.0 billion MSTR repurchase program it has not used; the release says it "may consider repurchasing MSTR when management believes it is trading below intrinsic value." At 1.0x NAV that point is close.

Capital allocation in 2026 deserves a mixed grade. Building a $4.8 billion USD Reserve before the bitcoin drawdown deepened was prudent and is the main reason forced selling is not imminent. Defending STRC with $3.1 billion of buybacks, partly funded by common sold near NAV, protected the preferred franchise at the expense of the common's bitcoin per share, and moving $1.0 billion from the Reserve to USD Cash on November 23 reduced dedicated dividend cover. The daily-dividend amendment (approved 381.4 million to 2.2 million) is clever product design for income buyers but does not change the total dividend bill.

## 9. Market Debate And Variant Perception

### What Bulls Believe

Bulls (most of the Street) believe bitcoin is early in a long adoption curve, that the 2026 drawdown is a normal mid-cycle bear market, and that Strategy's scale, preferred franchise and willingness to hold through drawdowns will let it compound bitcoin per share again once the premium returns. Saylor's line in the Q3 release, "We're at the beginning of the next bitcoin bull market," is the purest version. Standard Chartered's Geoff Kendrick, quoted on December 3, sees no forced selling and cites about $5 billion of reserves. JPMorgan called the record-low valuation relative to bitcoin a sign of "capitulation."

### What Bears Believe

Bears believe the treasury-company model only worked with a premium and that the preferred stock has turned Strategy into a high-yield borrower against a non-yielding asset. They point to the negative 2026 BTC Yield, the weekly sales of common to buy back STRC, the MSCI exclusion that removes a permanent buyer, $6.2 billion of spot ETF outflows in November, and now a quantum-security question that bitcoin's developers have not answered. Monness's $59 target is the clearest published bear call.

### What The Market May Be Missing

The market's reaction to the last week treats MSTR as a more fragile version of bitcoin, and the bull case treats it as a better one. The numbers say it is about 1.45x bitcoin with a slow leak and a liquidity runway. The runway matters more than either side credits: $4.52 billion of USD assets cover about 3.3 years of dividends and interest, and the first large cash call is the $1.01 billion put on September 15, 2027. The runway is also shrinking faster than dividends alone explain: USD assets fell from $5.07 billion on October 25 to $4.52 billion on November 29 as Strategy spent USD Cash on STRC buybacks, and $893.3 million of buyback authorization remains. If buybacks keep drawing on USD Cash, the runway falls toward two years; the kill criteria below track that. Forced bitcoin selling requires bitcoin to stay low through 2028 and the notes to be impossible to refinance. That is a real possibility, which is why the bear carries 35%, but it is a 2028 problem, not a 2027 one. The leak matters more than the bulls credit: at a flat bitcoin price the base mechanics lose about 16% of NAV per share by 2029.

### Prior Research And Public Debate

The live debate this week is about NAV. BitcoinTreasuries' December 3 piece makes the same calculation as this report, using Strategy's dashboard figures ($6.71 billion of debt, $12.25 billion of preferred, $4.53 billion of dollar assets), and finds the market capitalization about $185 million below NAV in the premarket. It also records the history: Strategy traded at 0.52x its bitcoin on May 12, 2022 and about 0.60x on June 26, 2026. Bitcoin Magazine notes there was "no company-specific news or SEC filing behind the move," which tracked bitcoin "almost tick for tick." The quantum advisory itself said the advances "posed no immediate, widespread threat," and identified no attack on bitcoin.

## 10. Bull Case

Bitcoin follows its four-year rhythm: the 2026 bear market ends in the first half of 2027, the April 2028 halving tightens supply, and bitcoin reaches $80,000 at the end of 2027, $110,000 at the end of 2028 and $130,000 at the end of 2029, just above the 2025 high (about $126,000 in early October 2025). Spot ETF flows turn positive, the quantum question gets a credible migration path, and leverage on bitcoin is wanted again. MSTR's price/NAV rises to 1.1x in 2027 and 1.4x in 2028, so Strategy's machine restarts: it sells $5 billion of common and $2 billion of preferred in 2028 and $3 billion and $1 billion in 2029 at a premium and buys about 107,000 bitcoin, ending 2029 with 959,518. The convertible notes are rolled into new notes on similar terms. NAV is $220.07 a share and the stock trades at 1.3x, $286.10. This is roughly where the Street's targets point, but it requires both a new bitcoin high and a premium.

## 11. Bear Case

Bitcoin's quantum problem becomes a slow argument over a soft fork to new signature types and over what to do with old coins whose public keys are already exposed. Prices grind lower as ETFs keep bleeding: $45,000 at the end of 2027, $40,000 in 2028 and $35,000 in 2029, about a 70% drawdown from the 2025 high, the same shape as 2018 and 2022. The USD assets pay dividends through 2027 and the $1.01 billion put in September 2027. In 2028, $4.90 billion of notes are put; with the stock far below every conversion price and no appetite for new paper, Strategy repays them in cash, exhausts the USD assets and sells about 93,500 bitcoin near $42,500. In 2029 it sells another 58,200 to pay the $0.80 billion put and $1.35 billion of dividends. It ends 2029 with 700,786 bitcoin, no USD assets and $12.30 billion of preferred still drawing 11%. NAV is $28.98 a share; a vehicle with a perpetual 11% bill on a falling, non-yielding asset trades at 0.75x, so the stock is worth $21.73, a 69% loss. It does not go to zero: common NAV is positive above about $16,800 bitcoin in 2029.

## 12. Base Case

Bitcoin stops falling in 2027 and recovers slowly, to $60,000 at the end of 2027, $65,000 at the end of 2028 and $70,000 at the end of 2029, back near its 200-week moving average and below its 2026 average of about $73,300, with no new high. The USD assets pay dividends and interest through 2028 as designed. The convertible notes are put in 2027-2029 and refinanced into preferred at about 11%, which keeps every coin but raises the dividend bill from about $1.35 billion to about $2.09 billion a year by 2029. The USD assets last into 2029, and a small sale of shares at NAV covers the rest. Strategy holds 852,500 bitcoin and $19.0 billion of preferred at the end of 2029, NAV is $94.38 a share, and the stock trades at 1.0x, where it trades today: $94.38, 10.0% a year. This is the most likely outcome because it needs only a partial bitcoin recovery and no change in how the market prices the company.

## 13. Valuation

### Current Multiples

| Metric | Value | Read |
|---|---:|---|
| Price / NAV (common NAV $70.88) | 1.00x | Parity; BitcoinTreasuries' gross measure (market cap over bitcoin value) was about 0.60x in June 2026 and 0.52x in May 2022 |
| EV / bitcoin value (Strategy's mNAV) | 1.02x | EV $45.20B against $44.42B of bitcoin |
| Market cap / bitcoin value | 0.69x | Ignores $14.5B of net senior claims, so it overstates the discount |
| Bitcoin per diluted share | 0.00197 | 197,000 satoshis |
| Price / book (September 30 equity $131 a share) | 0.54x | Book marked at about $83,550 bitcoin; stale |
| USD assets / annual dividends and interest | 3.3 years | $4.52B against about $1.38B |
| Senior claims / bitcoin value | 43% | $19.0B against $44.4B |
| EV / software revenue | n.m. | The software is under 3% of assets |

### Primary Valuation Framework

The primary lens is NAV per diluted share at the end of 2029 times a price/NAV multiple, because the company's value is the bitcoin it owns less what it owes. NAV is the right base because every senior claim is fixed in dollars (notes at face, preferred at notional) while the asset floats; the multiple then captures what the market pays for the leverage and the issuance machine. Today's 1.0x is the anchor for the base. The bear's 0.75x is the discount a closed-end fund with a perpetual 11% bill and forced sales deserves; it is above the 0.52x of May 2022 measured on gross bitcoin value, which is not comparable because that measure ignores the senior claims. The bull's 1.3x is well below the 2-3x of 2024 because index exclusion and ETF competition should cap the premium.

### Scenario Valuation

| Scenario | Value / share | Probability | Weighted |
|---|---:|---:|---:|
| Bear | $21.73 | 35% | $7.61 |
| Base | $94.38 | 45% | $42.47 |
| Bull | $286.10 | 20% | $57.22 |
| Probability-weighted | $107.30 | 100% | $107.30 |

The weights put more on the bear than the bull because the new quantum overhang and the end of index demand are recent and unresolved, and because the weighted bitcoin price ($69,750 at end-2029, about 10% a year from $52,100) should not be more bullish than a market that has just sold off. Sensitivity from the build script, holding the base mechanics: bitcoin flat at $40,000 gives $36.15; flat at $52,100 gives $59.64; $70,000 gives $94.38; $100,000 gives $152.61. Each 0.1x of end-2029 price/NAV in the base is worth about $9.44 a share. At 40/45/15 weights the value is $94.08 (9.9% a year); at 30/45/25 it is $120.52 (19.3% a year). Three further checks: with bitcoin flat at $52,100 (no view on bitcoin at all) the base mechanics give $59.64, -5.6% a year, so the Watch rests on the weighted bitcoin price of $69,750 at end-2029, about 10% a year, which is this report's assumption for a volatile asset's expected return after a 40%+ drawdown, not a forecast edge. If the note puts are met by selling common at 1.0x NAV instead of new 11% preferred, the base is $95.66, so the base does not depend on the preferred market reopening. At a 0.85x end-2029 multiple the base is $80.21.

### Reverse Valuation

At $70.96, the market prices the common at exactly its NAV. Under the base mechanics, a zero return to the end of 2029 needs bitcoin at about $58,000, and the 15% hurdle needs about $77,000 at a 1.0x multiple or about $68,000 with a 1.2x multiple. Put differently, the market is not paying for the premium machine or charging for forced sales; it is pricing a leveraged bitcoin fund, and the question is only what bitcoin does.

## 14. Catalysts

| Date | Event | What it proves | Value impact |
|---|---|---|---|
| Dec 8-9, 2026 | Fed meeting | Rate path for a non-yielding asset and for STRC's 12% | Through bitcoin |
| Jan 1, 2027 | Daily dividends start on STRF, STRK, STRD | Whether preferred prices recover toward $100 so the preferred ATM can fund dividends instead of common | Small |
| About Feb 4, 2027 | Q4 2026 results and 10-K | The Q4 mark (roughly -$27B if bitcoin holds), the 2027 capital plan and the funding of the 2027-2028 puts | A funded refinancing plan without common below NAV supports the base; reliance on bitcoin sales moves 10 points to the bear (about -$7) |
| Weekly (Mondays) | 8-K updates | ATM sales, bitcoin bought or sold, STRC buybacks, USD Reserve | Feed the kill criteria |
| Sep 15, 2027 | First put on the 2028 notes ($1.01B) | How Strategy meets its first cash maturity | Paying from new financing keeps the base |
| 2028 | $4.90B of note puts; halving in April | The real funding test and the cycle | Bear versus base hinges here |

## 15. Risks And Red Flags

The biggest risk is that bitcoin stays low long enough for the 2028 note puts to land on an empty USD Reserve. Then Strategy must sell bitcoin near the lows or sell common far below NAV, and either way NAV per share falls faster than bitcoin. That is the bear case and it carries a 35% weight.

| Risk | Mechanism | Signal | Severity |
|---|---|---|---|
| Bitcoin price | 1.45x leverage on a volatile asset | Month-end bitcoin below $45,000 | High |
| Refinancing | $5.90B of puts in Sep 2027-Sep 2028, all out of the money | No new notes or preferred by mid-2027 | High |
| Carry | $1.35B a year of preferred dividends, rising if notes are refinanced as preferred | USD Reserve below $2.5B; STRC rate above 12% | Medium-high |
| Dilution below NAV | Common sold to fund buybacks or dividends at price/NAV below 1.0x | Weekly ATM sales with price below NAV | Medium |
| Quantum | A contentious signature migration or exposed early coins | Stalled post-quantum proposals; more government advisories | Medium, new |
| De-rating | Index exclusions, ETF competition, closed-end-fund discount | Price/NAV below 0.85x for two quarters | Medium |
| Governance | Founder control through class B; a strategy that never sells | Policy changes announced without holder input | Low-medium |
| Tax and accounting | Corporate alternative minimum tax on unrealized gains in a recovery; loss of return-of-capital treatment for preferred | Treasury guidance, E&P disclosures | Low near term |

## 16. What Would Change My Mind

- More bullish: MSTR below about $70.55 with bitcoin at or above $52,000, or price/NAV below 0.85x with the USD Reserve above $3 billion; either makes it an Own on the rule.
- More bullish: the 2027-2028 note puts refinanced without common sold below NAV and at a coupon below 10%, or the preferred ATM reopening at par.
- More bearish: any quarter with more than 25,000 bitcoin sold, or common sold below NAV to pay dividends.
- More bearish: a stalled or contentious bitcoin post-quantum migration, bitcoin below $45,000 at two consecutive quarter ends, or USD assets below $3.0 billion by mid-2027.

## 17. Pre-Mortem And Kill Criteria

It is December 2029 and this call lost money. The likely stories:

1. **The quantum grind.** The quantum question turned into a multi-year fork debate; bitcoin ground down to $35,000-40,000, the USD Reserve ran out in 2028 as the notes were put, and Strategy sold about 150,000 bitcoin near the lows. Early signal: a weekly 8-K showing bitcoin sold for dividends or note repayment; bitcoin below $45,000 at a quarter end; USD Reserve plus USD Cash below $2.5 billion by end-2027.
2. **Death by STRC defense.** Keeping STRC near $100 meant selling common below NAV every week, so NAV per share fell faster than bitcoin even in a flat market. Early signal: MSTR ATM sales in weeks when price/NAV is below 1.0x; negative BTC Yield again in the first half of 2027.
3. **Permanent closed-end discount.** Bitcoin recovered to $70,000 but MSTR traded at 0.7x NAV after further index exclusions and ETF competition. Early signal: price/NAV below 0.85x at two consecutive quarter ends; removal from other indexes.
4. **Expensive refinancing.** The note puts were refinanced at 11-13%, pushing the dividend bill above $2 billion a year. Early signal: new preferred or notes priced above 11%; STRC rate raised above 12%.

Kill criteria (each moves the stance to Avoid or forces a new call):

| Condition | Check by |
|---|---|
| More than 25,000 bitcoin sold in any calendar quarter (faster than even the bear, which sells nothing before 2028) | 2027-12-31 |
| USD Reserve plus USD Cash below $3.0B (the bear and base both hold about $3.9B at mid-2027; only continued buybacks from USD Cash get there) | 2027-06-30 |
| Price/NAV below 0.85x at two consecutive quarter ends while Strategy sells common under the ATM | 2027-06-30 |
| Bitcoin below $45,000 at two consecutive quarter ends (the bear path) | 2027-12-31 |

## 18. Monitoring Checklist

| Event / metric | Bullish signal | Bearish signal | Source |
|---|---|---|---|
| Weekly 8-K bitcoin line | Net purchases funded at or above NAV | Any bitcoin sold | SEC 8-Ks, Mondays |
| USD Reserve + USD Cash | Stable above $4B | Below $2.5B before September 2027 | Weekly 8-Ks |
| Price/NAV | Above 1.1x with issuance | Below 0.85x | This report's NAV method; strategy.com dashboard |
| STRC price and rate | Near $100 at 12% or lower | Rate raised, price below $95 | strategy.com/strc |
| Note refinancing | New notes at low coupons, or preferred below 10% | Bitcoin sales or 11%+ paper | 8-Ks, 424B filings |
| Bitcoin | Back above about $67,000 (200-week average) | Month-end below $45,000 | Market data |
| Quantum | Credible migration plan with broad support | Contentious fork or new advisories | Developer mailing list, agencies |
| Index status | Re-inclusion or new eligible indexes | Further removals | Index announcements |

## 19. Conclusion

Strategy is worth what its bitcoin is worth, less $19 billion of senior claims, plus or minus a premium that is gone for now. At $70.96 the stock is at 1.0x that NAV. The probability-weighted value at the end of 2029 is $107.30, 14.8% a year, so the call is Watch with a positive bias: the stock is close to an Own and would cross the line on a small further fall with bitcoin steady, but the return is a bitcoin forecast plus a slow leak, not a mispricing.

The main reason to like it is that liquidity is better than the tape suggests: $4.52 billion of USD assets cover about 3.3 years of dividends and interest, so forced selling is a 2028 risk that requires a deeper bear. The main risk is exactly that combination: bitcoin near $35,000-45,000 when $4.90 billion of notes are put in 2028. The next trigger is the Q4 2026 release around February 4, 2027, and its plan for the September 2027 and 2028 puts.

## 20. Sources

### Primary / Company

- Form 10-Q for the quarter ended September 30, 2026 (accession 0001050446-26-000060): `data/MSTR/2026-12-03/sources/10q-q3-2026.htm.gz`
- Q3 2026 earnings release, 8-K Exhibit 99.1, October 29, 2026 (0001050446-26-000047): `sources/8k-q3-2026-release-ex99-1.htm.gz`
- Weekly 8-Ks on bitcoin, ATM, repurchases and USD Reserve: October 26, November 2, 9, 16, 23 and 30, 2026 (`sources/8k-2026-*-weekly-update.htm`)
- 8-K on the October 28, 2026 special meeting and daily-dividend amendments (0001193125-26-437776)
- SEC XBRL facts, `data/sec/facts/MSTR.csv` (annual revenue, gross profit, operating income, net income, operating cash flow, assets)

### Market Data / Ownership / Sentiment

- MSTR and bitcoin daily closes: `data/prices/MSTR.csv` (through December 2) and Yahoo Finance charts saved as `sources/yahoo-chart-MSTR-2026-12-03.json`, `sources/yahoo-chart-BTC-USD-2026-12-03.json` and `sources/yahoo-chart-BTC-USD-400d-2026-12-03.json.gz`
- StockAnalysis forecast page (S&P Global, TipRanks), 16 analysts, $222.38 mean target: `sources/stockanalysis-forecast-2026-12-03.md`

### Industry / Competition / Regulation

- News excerpts on the December 3 selloff, the NSA/CISA post-quantum advisory, MSCI's removal and November ETF outflows (CNBC, Roic AI, BitcoinTreasuries, Bitcoin Magazine, crypto.news): `sources/news-excerpts-2026-12-03.txt`

### Prior Debate

- BitcoinTreasuries, "Strategy's Market Cap Sinks Below $30 Billion in Bitcoin Sell-Off," December 3, 2026 (NAV parity calculation and historical discounts)
- Monness ($59, Sell) and Cantor, Maxim, B. Riley and Barclays targets via StockAnalysis

### Access Limits

StockAnalysis blocks direct downloads, so its page was saved from a page reader; 2027-2028 estimates are behind its paywall. The weekly 8-Ks give STRC repurchases but not the exact shares outstanding of each preferred series; the STRC count is derived from the 10-Q's 83.9 million at October 25 less repurchases since. The 200-week moving average is inferred from the Q3 release's statement, not computed. The 2025 bitcoin high (about $126,000 in early October 2025) predates the saved sources and comes from general market knowledge. Bitcoin's December 3 close is taken from CNBC/Coin Metrics and Yahoo's late-evening quote, since Yahoo's daily bar for December 3 was empty when saved.
