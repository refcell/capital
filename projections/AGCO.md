# AGCO Projection

Date: 2026-12-09
Company: AGCO Corporation
Ticker: NYSE: AGCO
Model: `models/AGCO/2026-12-09.xlsx`, rendered by `python3 -m capital.workbook AGCO 2026-12-09` from `data/AGCO/2026-12-09/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_AGCO.py`
Report: `research/AGCO.md`
Price: $97.66 at the December 8, 2026 close, a 52-week low (68.95M shares at October 26, 2026; market cap $6.73B; net debt $2,261.7M at the September 30 seasonal peak, about $1.56B at year-end 2026e; PTx Trimble redeemable noncontrolling interest $290.4M; EV $9.29B)

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is GAAP net sales. Operating income and net income are AGCO's adjusted (non-GAAP) measures, the basis of its guidance and of consensus: they exclude restructuring, PTx Trimble acquired-intangible amortization, impairments, divestiture items and discrete tax items, and adjusted EPS runs about $0.95 above GAAP in 2026. FY2026 starts at the October 29 guidance: net sales $9,900M, adjusted operating margin 7.0%, adjusted EPS $5.50. Adjusted net income is adjusted operating income less $190-205M of interest and other expense (receivable-sale losses, FX, pension), taxed at 32% (bull 31%, inside the 31-33% guide), plus $30-40M of affiliate income and the noncontrolling-interest add-back (about $35M a year at the Q3 2026 run rate, after the April finance-JV sale). FCF is adjusted net income times 0.80 / 0.90 / 0.85 in bear / base / bull (target 75-100%); FCF yield is FCF over that year's market cap. Through 2029 the stock price is adjusted EPS times a P/E that moves linearly from today's 17.8x (on 2026e EPS) to each case's 2029 exit P/E; the call's December 31, 2029 value is the year-3 price plus dividends paid in 2027-2029 ($3.60 in each case, at the current $1.20 a year). The year-10 (2036) price is the case's terminal P/E on 2036 EPS; 2031 interpolates geometrically between 2029 and 2036. CAGR is price only, before dividends of about 1.2% a year.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| S&P Global via StockAnalysis | 2026-12-08 | 2026 | $9.94B ($9.9-10.1B) | $5.49 ($5.33-5.79) | $124.33 mean, $119 median ($97-151) | 16 targets, 15 EPS | Adjusted EPS; consensus rating Buy |
| S&P Global via StockAnalysis | 2026-12-08 | 2027 | $10.43B | $7.14 | — | — | Range paywalled |
| AGCO guidance | 2026-10-29 | 2026 | $9.8-10.0B | about $5.50 | — | — | Adjusted operating margin about 7.0%; February guide was $10.4-10.7B and $5.50-6.00 |
| AGCO 2029 targets | 2024-12-19 | 2029 | — | — | — | — | 14-15% mid-cycle adjusted operating margin; $2.0B precision ag; $2.3B parts |
| This projection (base) | 2026-12-09 | 2027 | $10.20B | $6.27 | — | — | Margin 7.6%; tariff refunds of 2026 do not repeat |
| This projection (base) | 2026-12-09 | 2029 | $11.78B | $11.32 | $133.83 value | — | Margin 10.3%; 11.5x plus dividends |

Every row after 2027 is extrapolated: no consensus is visible beyond 2027, and the 2027 consensus range is paywalled.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 net sales | $2,262.5M | Down 8.6%; Europe -18.1% and Latin America -19.1% at constant currency, North America +35.1% |
| Q3 2026 adjusted operating margin | 6.1% | Down 140 bps on lower absorption; 9M 5.8% |
| Q3 2026 adjusted EPS | $1.05 | $1.35 a year earlier; GAAP $0.75 |
| Implied Q4 2026 | About $2.68B and $2.08 of adjusted EPS | Q4 is seasonally the strongest quarter (Q4 2025: $2.92B, $2.17) |
| Industry vs mid-cycle | About 83% (Europe 87%) | Below the previous trough |
| 9M 2026 free cash flow | -$380.6M | Inventories up $302.4M; Q4 release targeted |
| Shares outstanding | 68.95M | Down 5.0% since year-end 2025 on $402M of buybacks |
| P/E on 2026e adjusted EPS | 17.8x | 13.7x on consensus 2027; own ten-year median 15.4x (GAAP) |

## Bear Projection

Terminal P/E anchor: 10x 2036 adjusted EPS. The downturn runs through 2028: European farm income stays depressed after the 2026 drought, Brazilian credit stays tight and AGCO keeps underproducing in Latin America. Revenue falls 3% in 2027 and recovers to $10.19B in 2029; the adjusted operating margin dips to 5.9% and returns to 7.0%. Buybacks shrink to $100M a year at about $66. At 12.0x 2029 EPS of $5.71 plus $3.60 of dividends the value is $72.16. After 2029 revenue growth fades to 2.5% and the net margin rises to 4.8%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Operating Income ($M) | Adj. Net Income ($M) | FCF ($M) | FCF Yield | Adj. EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 9,603 | -3.0% | 569 | 277 | 222 | +5.1% | 4.05 | $64.18 | 15.8x | -34.3% |
| 2 | 2028 | 9,795 | +2.0% | 617 | 310 | 248 | +5.7% | 4.61 | $64.23 | 13.9x | -18.9% |
| 3 | 2029 | 10,187 | +4.0% | 715 | 377 | 301 | +6.7% | 5.71 | $68.56 | 12.0x | -11.1% |
| 5 | 2031 | 10,950 | +3.6% | 807 | 439 | 352 | +7.1% | 6.93 | $77.57 | 11.2x | -4.5% |
| 10 | 2036 | 12,650 | +2.5% | 1,054 | 607 | 486 | +8.0% | 10.56 | $105.63 | 10.0x | +0.8% |

## Base Projection

Terminal P/E anchor: 11x 2036 adjusted EPS, below AGCO's ten-year median of 15.4x on GAAP EPS and near CNH's 12.3x median. A slow recovery: production matches retail in North America and Europe in 2027, Europe restocks and returns toward mid-cycle by 2029. Revenue grows 3%, 8% and 7% to $11.78B, still 18% below 2023; 25-28% incremental margins take the adjusted operating margin to 10.3%; $250M a year of buybacks at about $118. At 11.5x 2029 EPS of $11.32 plus $3.60 of dividends the value is $133.83. After 2029 revenue growth fades to 3.5% and the net margin to 6.8%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Operating Income ($M) | Adj. Net Income ($M) | FCF ($M) | FCF Yield | Adj. EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 10,197 | +3.0% | 772 | 428 | 385 | +5.7% | 6.27 | $98.29 | 15.7x | +0.6% |
| 2 | 2028 | 11,013 | +8.0% | 1,001 | 583 | 525 | +6.6% | 8.79 | $119.44 | 13.6x | +10.6% |
| 3 | 2029 | 11,784 | +7.0% | 1,217 | 730 | 657 | +7.8% | 11.32 | $130.23 | 11.5x | +10.1% |
| 5 | 2031 | 13,303 | +6.0% | 1,389 | 847 | 762 | +8.1% | 13.95 | $154.59 | 11.1x | +9.6% |
| 10 | 2036 | 16,576 | +3.5% | 1,801 | 1,127 | 1,014 | +8.2% | 21.57 | $237.31 | 11.0x | +9.3% |

## Bull Projection

Terminal P/E anchor: 11x 2036 adjusted EPS. A real replacement cycle as grain prices and rates ease: revenue grows 7%, 11% and 10% to $12.93B, 30-32% incremental margins take the adjusted operating margin to 12.8% (still below the 14-15% mid-cycle target), and buybacks run $300M a year at about $145. At a near-peak 10.0x 2029 EPS of $16.28 plus $3.60 of dividends the value is $166.39. After 2029 revenue growth fades to 3% as the cycle matures and the net margin settles at 8.0%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Operating Income ($M) | Adj. Net Income ($M) | FCF ($M) | FCF Yield | Adj. EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 10,593 | +7.0% | 906 | 534 | 454 | +5.6% | 7.83 | $118.80 | 15.2x | +21.6% |
| 2 | 2028 | 11,758 | +11.0% | 1,279 | 791 | 673 | +6.8% | 11.92 | $150.04 | 12.6x | +23.9% |
| 3 | 2029 | 12,934 | +10.0% | 1,655 | 1,051 | 893 | +8.5% | 16.28 | $162.79 | 10.0x | +18.6% |
| 5 | 2031 | 15,226 | +8.0% | 1,917 | 1,232 | 1,047 | +8.7% | 20.22 | $198.26 | 9.8x | +15.2% |
| 10 | 2036 | 19,424 | +3.0% | 2,384 | 1,554 | 1,321 | +7.7% | 29.50 | $324.53 | 11.0x | +12.8% |

## Probability-Weighted View

| Case | 2029 Value (price plus 2027-2029 dividends) | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $72.16 | 30% | $21.65 |
| Base | $133.83 | 50% | $66.92 |
| Bull | $166.39 | 20% | $33.28 |
| Fair value | $121.84 | 100% | +7.7% a year over 3 years |

Base sensitivity to the 2029 exit P/E: 9x / 10x / 13x / 15x give $105.52 / $116.85 / $150.82 / $173.47. With no required return the price implies 2029 adjusted EPS of $8.18 at 11.5x, a 7.8% adjusted operating margin on base revenue; at a 10% required return it implies $10.99, a 10.1% margin, close to the base case's 10.3%. A bear at 14x ($83.58) lifts the weighted value to $125.27. Weights of 40/45/15 give $114.05 (5.3% a year) and 20/50/30 give $131.26 (10.4%). The weighted value implies 15% a year from a price of about $80 and 0% a year from about $122.
