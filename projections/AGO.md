# AGO Projection

Date: 2026-12-11
Company: Assured Guaranty Ltd.
Ticker: NYSE: AGO
Model: `models/AGO/2026-12-11.xlsx`, rendered by `python3 -m capital.workbook AGO 2026-12-11` from `data/AGO/2026-12-11/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_AGO.py`
Report: `research/AGO.md`
Price: $65.66 at the December 10, 2026 close, a 52-week low (43.96M shares at September 30, 2026; market cap $2.89B; $1.71B of senior debt; GAAP book $122.91, adjusted operating book $131.99 and adjusted book value $192.60 a share)

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is the S&P Global revenue definition used by the consensus ($832M in 2025, $894.6M consensus for 2026), grown at each case's rate; it is shown for comparison only and does not drive value. Operating income is AGO's adjusted operating income (non-GAAP, the basis of consensus): net income attributable to AGL without realized investment gains and losses, non-credit fair value marks, FX remeasurement and Assured Life Re hedge marks. Pre-tax is adjusted operating income grossed up at a 15% tax rate. An insurer has no meaningful free cash flow, so the cash-flow column is operating cash flow at 90% of adjusted operating income (TTM: $361M), and its yield is over that year's market cap. Adjusted operating income each year is a case ROE on average adjusted operating equity, less after-tax credit losses in the bear. Equity rolls forward by income, less dividends and buybacks, plus $20M a year of share-based compensation, from $5,870M ($133.54 a share) at year-end 2026e.

Through 2029 the stock price is year-end adjusted operating book per share times a P/B moving linearly from today's 0.497x to each case's 2029 exit P/B. The call's December 31, 2029 value is the year-3 price plus dividends paid in 2027-2029. Rows after 2029 are extrapolated: ROE moves linearly to the case's 2036 ROE, dividends and buybacks keep their 2029 share of income, buybacks are priced at book times the exit P/B, and the 2036 price is an explicit year-10 terminal P/E on 2036 adjusted EPS; 2031 interpolates geometrically between 2029 and 2036. CAGR is price only, before dividends of 2-3% a year.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| S&P Global via StockAnalysis | 2026-11-18 | 2026 | $894.6M ($782.6M-1.0B) | $7.49 ($7.40-7.57) | $91 mean and median ($85-97) | 3 targets, 2 EPS | Adjusted operating EPS; consensus rating Strong Buy |
| S&P Global via StockAnalysis | 2026-11-18 | 2027 | $878.9M | $7.27 | — | — | Range paywalled |
| AGO guidance | 2026-11-06 | 2026 | — | — | — | — | Financial guaranty PVP above $400M; no earnings guidance |
| AGO scheduled earned premium | 2026-09-30 | 2027 / 2028 / 2029 | $303M / $280M / $257M | — | — | — | Existing book only, plus $40M / $38M / $35M of discount accretion |
| This projection (base) | 2026-12-11 | 2027 | $895M | $7.38 | — | — | ROE 5.4%; $150M of buybacks |
| This projection (base) | 2026-12-11 | 2029 | $968M | $10.04 | $100.53 value | — | Adjusted operating book $164.22 x 0.58x plus dividends |

Every row after 2027 is extrapolated: no consensus is visible beyond 2027, the 2027 range is paywalled, and only two analysts publish EPS.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 adjusted operating EPS | $1.94 | $2.57 a year earlier, which had a $30M RMBS recovery benefit |
| 9M 2026 adjusted operating EPS | $5.68 | Includes $42M of asset management income, $2M of it in Q3 |
| Adjusted operating ROE | 5.9% (9M 2026) | 7.7% in 2025, about 11.2% in 2023 |
| Implied Q4 2026 | About $1.81 | Consensus $7.49 less 9M $5.68 |
| Buybacks | $130M in 9M 2026, $10M in Q3 | $500M in each of 2024 and 2025 |
| Adjusted operating book per share | $131.99 | A record; $126.78 at year-end 2025 |
| BIG net par | $8.0B, 2.9% of par | Thames $2.4B (B), Brightline $1.1B (CCC), PREPA $0.36B (CCC) |
| P/B (GAAP / adjusted operating / ABV) | 0.53x / 0.50x / 0.34x | Own ten-year GAAP P/B median 0.66x, p10 0.49x |

## Bear Projection

Terminal P/E anchor: 8x 2036 adjusted EPS, below AGO's ten-year median P/E of 8.9x. Thames Water and Brightline cost $250M and $200M of after-tax losses in 2027 and 2028 on top of a 5.0-5.2% core ROE; buybacks stop until $40M in 2029 at about $55; the dividend stays at $1.52. Book per share ends 2029 at $139.12, and at 0.38x, below the ten-year p10 of 0.49x (the 2020 low was about 0.28x), plus $4.56 of dividends the value is $57.43. After 2029 ROE rises to 5.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Pre-Tax Operating Income ($M) | Adj. Operating Income ($M) | Operating Cash Flow ($M) | OCF Yield | Adj. EPS | Adj. Op. BV/Share | Stock Price | P/E | P/B (Adj. Op.) | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 859 | -4.0% | 51 | 43 | 39 | +1.4% | 0.98 | $132.55 | $60.75 | 62.1x | 0.46x | -7.5% |
| 2 | 2028 | 859 | +0.0% | 111 | 94 | 85 | +3.4% | 2.11 | $132.72 | $55.63 | 26.3x | 0.42x | -8.0% |
| 3 | 2029 | 876 | +2.0% | 369 | 313 | 282 | +12.0% | 7.02 | $139.12 | $52.87 | 7.5x | 0.38x | -7.0% |
| 5 | 2031 | 911 | +2.0% | 396 | 337 | 303 | +11.6% | 7.70 | $153.14 | $59.88 | 7.8x | 0.39x | -1.8% |
| 10 | 2036 | 1,006 | +2.0% | 497 | 423 | 380 | +11.3% | 10.22 | $195.48 | $81.74 | 8.0x | 0.42x | +2.2% |

## Base Projection

Terminal P/E anchor: 9x 2036 adjusted EPS, near AGO's ten-year median of 8.9x. No large loss; ROE rises 5.4% / 5.9% / 6.4% as short-duration structured finance and Assured Life Re earn; buybacks resume at $150M a year at about $72 after a capital transaction; dividends grow about 8% a year. Book per share compounds to $164.22 at the end of 2029, and at 0.58x (about 0.62x of GAAP book, between the stock's p25 of 0.59x and median of 0.66x, a modest re-rating; $87.39 at today's 0.50x), plus $5.28 of dividends the value is $100.53. After 2029 ROE rises to 6.8%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Pre-Tax Operating Income ($M) | Adj. Operating Income ($M) | Operating Cash Flow ($M) | OCF Yield | Adj. EPS | Adj. Op. BV/Share | Stock Price | P/E | P/B (Adj. Op.) | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 895 | +0.0% | 377 | 320 | 288 | +8.9% | 7.38 | $142.02 | $74.56 | 10.1x | 0.52x | +13.6% |
| 2 | 2028 | 930 | +4.0% | 421 | 358 | 322 | +9.2% | 8.61 | $152.14 | $84.05 | 9.8x | 0.55x | +13.1% |
| 3 | 2029 | 968 | +4.0% | 470 | 400 | 360 | +9.5% | 10.04 | $164.22 | $95.25 | 9.5x | 0.58x | +13.2% |
| 5 | 2031 | 1,047 | +4.0% | 501 | 426 | 383 | +9.6% | 11.53 | $187.30 | $108.59 | 9.4x | 0.58x | +10.6% |
| 10 | 2036 | 1,273 | +4.0% | 612 | 520 | 468 | +10.0% | 16.74 | $261.25 | $150.68 | 9.0x | 0.58x | +8.7% |

## Bull Projection

Terminal P/E anchor: 10x 2036 adjusted EPS, near AGO's own p75 of 11.0x. The capital plan releases hard capital; ROE rises 6.2% / 7.2% / 8.0% (2023: about 11.2%); buybacks run $250M, then $350M a year at about $85; dividends grow about 10% a year. Book per share reaches $179.25, and at 0.68x, between the stock's median GAAP P/B of 0.66x and p75 of 0.73x, plus $5.56 of dividends the value is $127.45. After 2029 ROE rises to 8.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Pre-Tax Operating Income ($M) | Adj. Operating Income ($M) | Operating Cash Flow ($M) | OCF Yield | Adj. EPS | Adj. Op. BV/Share | Stock Price | P/E | P/B (Adj. Op.) | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 930 | +4.0% | 431 | 366 | 329 | +9.6% | 8.52 | $143.63 | $80.19 | 9.4x | 0.56x | +22.1% |
| 2 | 2028 | 1,005 | +8.0% | 504 | 428 | 385 | +9.9% | 10.78 | $158.94 | $98.41 | 9.1x | 0.62x | +22.4% |
| 3 | 2029 | 1,075 | +7.0% | 565 | 480 | 432 | +9.9% | 13.37 | $179.25 | $121.89 | 9.1x | 0.68x | +22.9% |
| 5 | 2031 | 1,231 | +7.0% | 586 | 498 | 448 | +9.7% | 16.51 | $216.22 | $153.59 | 9.3x | 0.71x | +18.5% |
| 10 | 2036 | 1,726 | +7.0% | 653 | 555 | 499 | +9.0% | 27.37 | $344.97 | $273.74 | 10.0x | 0.79x | +15.3% |

## Probability-Weighted View

| Case | 2029 Value (price plus 2027-2029 dividends) | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $57.43 | 35% | $20.10 |
| Base | $100.53 | 45% | $45.24 |
| Bull | $127.45 | 20% | $25.49 |
| Fair value | $90.83 | 100% | +11.4% a year over 3 years |

Base sensitivity to the 2029 exit P/B: 0.45x / 0.50x / 0.66x / 0.75x give $79.18 / $87.39 / $113.67 / $128.45. With no required return the price pays 0.37x for base 2029 adjusted operating book; at a 10% required return it pays 0.50x, today's multiple. Weights of 40/45/15 give $87.33 (10.0% a year), 30/50/20 give $92.98 (12.3%) and 20/50/30 give $99.99 (15.0%). The weighted value implies 15% a year from a price of about $59.72 and 0% a year from about $91.
