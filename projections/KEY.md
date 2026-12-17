# KEY Projection

Date: 2026-12-15
Company: KeyCorp
Ticker: NYSE: KEY
Model: `models/KEY/2026-12-15.xlsx`, rendered by `python3 -m capital.workbook KEY 2026-12-15` from `data/KEY/2026-12-15/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_KEY.py`
Report: `research/KEY.md`
Price: $17.59 at the December 14, 2026 close (1,058.2M shares at September 30, 2026; market cap $18.6B; book value $15.01 and tangible book value $12.35 a share, about $16.00 before AOCI)

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is total taxable-equivalent revenue, the definition the company and the S&P Global consensus use ($7,513M in 2025, $8,096M consensus for 2026), grown at each case's rate; it is shown for comparison only and does not drive value. Net income to common each year is the case's core ROTCE (return on tangible common equity excluding AOCI) on average core tangible common equity; pre-tax income grosses net income to common plus $86M of preferred dividends up at a 22% tax rate. Each case's core ROTCE is set so that net income equals its revenue less expenses and provision, starting from S&P Global's 2026 pre-provision net revenue of $3,154M (`bridge()` in the build script prints the check). EPS is GAAP diluted EPS from continuing operations. A bank has no meaningful free cash flow, so the cash-yield column is the dividend yield at that year's price. Tangible common equity rolls forward by income, less dividends and buybacks (plus 1% excise tax), plus share-based compensation, plus each case's AOCI path, from $13,817M ($13.20 a share; $16.26 before AOCI) at year-end 2026e.

Through 2029 the stock price is year-end tangible book per share times a P/TBV moving linearly from today's 1.42x to each case's 2029 exit P/TBV. The call's December 31, 2029 value is the year-3 price plus dividends paid in 2027-2029. Rows after 2029 are extrapolated: core ROTCE moves linearly to the case's 2036 level, dividends and buybacks keep their 2029 share of income, buybacks are priced at tangible book times the exit P/TBV, AOCI pulls to par by $300M a year, and the 2036 price is an explicit year-10 terminal P/E on 2036 EPS; 2031 interpolates geometrically between 2029 and 2036. CAGR is price only, before dividends of 3-5% a year.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| S&P Global via StockAnalysis | 2026-12-16 | 2026 | $8,096M | $1.89 ($1.86-1.92) | $24.90 mean, $24 median ($22-43) | 21 targets, 17 EPS | Normalized EPS; consensus rating Buy. Raymond James initiated at Hold, $12, on December 14, likely after the aggregate |
| S&P Global via StockAnalysis | 2026-12-16 | 2027 | $8,695M | $2.18 | — | — | Range paywalled |
| KEY guidance | 2026-10-20 / 2026-12-07 | 2026 / 4Q27 | Revenue up about 8% in 2026 | — | — | — | NII up about 10%, fees up about 4%, NCOs 37-39bp; 4Q27 NIM 3.25%+ and ROTCE 17-19% |
| This projection (base) | 2026-12-15 | 2027 | $8,622M | $2.12 | — | — | Core ROTCE 12.7% (15.2% reported); expenses +4%, NCOs 40bp; $800M of buybacks |
| This projection (base) | 2026-12-15 | 2029 | $9,461M | $2.60 | $29.21 value | — | Tangible book $18.98 x 1.40x plus $2.64 of dividends |

Every row after 2027 is extrapolated: no consensus is visible beyond 2027 and the revision history is paywalled.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 diluted EPS | $0.51 | $0.41 a year earlier; about $0.02 from a reserve release |
| 9M 2026 diluted EPS | $1.39 | No selected items; consensus Q4 $0.50 gives $1.89 |
| ROTCE, Q3 2026 | 15.1% reported, about 12.5% before AOCI | Adjusted ROTCE 11.0% in 2024, 11.7% in 2025 |
| 4Q27 run-rate at the 18% target midpoint | About $2.65 a share annualized | Consensus 2027 of $2.18 sits below it |
| Buybacks | $1,047M in 9M 2026 | $1.3B planned for 2026 |
| Net charge-offs | 0.32% in Q3 | 2026 guide 37-39bp |
| CET1 / marked CET1 | 11.1% / 9.0% | Target 9.5-10% marked |
| P/TBV (reported / before AOCI) | 1.42x / 1.10x | Own 2023-2026 range 0.95x-1.71x, median 1.46x |

## Bear Projection

Terminal P/E anchor: 9.0x 2036 EPS, near KEY's ten-year p25 of 8.9x. A credit-cycle 2027: NCOs of 1.0% (about 2.5x the 2026 guide) / 0.6% / 0.45% with a $300M reserve build in 2027 and expenses held to 2-3% growth, so core ROTCE falls to 5.9% / 8.9% / 9.7%, AOCI worsens by $600M in 2027 before recovering $300M a year, buybacks stop in 2027 and resume at $200M and $500M at about $14, and the dividend stays at $0.82. Tangible book per share ends 2029 at $15.22, and at 0.95x, KEY's May-June 2023 low, plus $2.46 of dividends the value is $16.92. After 2029 core ROTCE rises to 11.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Dividend Yield | EPS | TBV/Share | Stock Price | P/E | P/TBV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 7,934 | -2.0% | 1,409 | 1,013 | 5.0% | 0.96 | $12.87 | $16.29 | 17.0x | 1.27x | -7.4% |
| 2 | 2028 | 8,013 | +1.0% | 2,124 | 1,571 | 5.3% | 1.49 | $13.92 | $15.42 | 10.4x | 1.11x | -6.4% |
| 3 | 2029 | 8,254 | +3.0% | 2,382 | 1,772 | 5.7% | 1.71 | $15.22 | $14.46 | 8.4x | 0.95x | -6.3% |
| 5 | 2031 | 8,756 | +3.0% | 2,619 | 1,956 | 5.5% | 2.02 | $18.16 | $17.50 | 8.7x | 0.96x | -0.1% |
| 10 | 2036 | 10,151 | +3.0% | 3,435 | 2,593 | 5.3% | 3.13 | $27.59 | $28.19 | 9.0x | 1.02x | +4.8% |

## Base Projection

Terminal P/E anchor: 10.5x 2036 EPS, between KEY's ten-year p25 of 8.9x and median of 11.5x. Management's plan arrives late and short: about $20B of low-yielding fixed-rate assets and $10B of forward-starting swaps reprice through 2028, expenses grow 4%, NCOs stay near 40bp, core ROTCE reaches 12.7% / 13.1% / 13.3% (reported 15.2% / 15.0% / 14.7%, well below the 17-19% target), AOCI pulls to par by $500-600M a year (an assumption; at $300M a year the value is $28.00), buybacks run $0.8B / $1.0B / $1.1B at about $21, and dividends rise to $0.84 / $0.88 / $0.92. Tangible book per share compounds to $18.98 at the end of 2029, and at 1.40x, between KEY's 2023-2026 p25 of 1.36x and median of 1.46x, plus $2.64 of dividends the value is $29.21. After 2029 core ROTCE moves to 13.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Dividend Yield | EPS | TBV/Share | Stock Price | P/E | P/TBV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 8,622 | +6.5% | 2,937 | 2,204 | 4.0% | 2.12 | $14.91 | $21.11 | 9.9x | 1.42x | +20.0% |
| 2 | 2028 | 9,053 | +5.0% | 3,135 | 2,360 | 3.7% | 2.36 | $16.85 | $23.72 | 10.1x | 1.41x | +16.1% |
| 3 | 2029 | 9,461 | +4.5% | 3,291 | 2,481 | 3.5% | 2.60 | $18.98 | $26.57 | 10.2x | 1.40x | +14.7% |
| 5 | 2031 | 10,331 | +4.5% | 3,473 | 2,623 | 3.4% | 3.00 | $22.93 | $31.04 | 10.3x | 1.35x | +12.0% |
| 10 | 2036 | 12,875 | +4.5% | 4,131 | 3,136 | 3.3% | 4.36 | $34.46 | $45.78 | 10.5x | 1.33x | +10.0% |

## Bull Projection

Terminal P/E anchor: 11.5x 2036 EPS, KEY's ten-year median. Management nearly hits its 17-19% 4Q27 ROTCE target and the Fed's hikes stop: expenses grow 3.5% and NCOs run 35bp, so core ROTCE is 13.7% / 15.2% / 16.3% (reported 16.3% / 17.0% / 17.4%), AOCI recovers $700-900M a year, buybacks run $1.3B / $1.5B / $1.5B at about $24, and dividends rise to $0.86 / $0.92 / $0.98. Tangible book per share reaches $20.04, and at 1.75x, above KEY's 2023-2026 high of 1.71x and justified only by a 17.4% reported ROTCE against 11-15% in those years, plus $2.76 of dividends the value is $37.83. After 2029 core ROTCE eases to 16.0%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Dividend Yield | EPS | TBV/Share | Stock Price | P/E | P/TBV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 8,744 | +8.0% | 3,127 | 2,353 | 3.7% | 2.28 | $15.08 | $23.11 | 10.1x | 1.53x | +31.4% |
| 2 | 2028 | 9,356 | +7.0% | 3,527 | 2,665 | 3.2% | 2.73 | $17.31 | $28.41 | 10.4x | 1.64x | +27.1% |
| 3 | 2029 | 9,917 | +6.0% | 3,889 | 2,948 | 2.8% | 3.21 | $20.04 | $35.07 | 10.9x | 1.75x | +25.9% |
| 5 | 2031 | 11,143 | +6.0% | 4,087 | 3,102 | 2.7% | 3.73 | $24.46 | $41.41 | 11.1x | 1.69x | +18.7% |
| 10 | 2036 | 14,911 | +6.0% | 4,815 | 3,670 | 2.6% | 5.45 | $36.54 | $62.71 | 11.5x | 1.72x | +13.6% |

## Probability-Weighted View

| Case | 2029 Value (price plus 2027-2029 dividends) | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $16.92 | 30% | $5.08 |
| Base | $29.21 | 50% | $14.61 |
| Bull | $37.83 | 20% | $7.57 |
| Fair value | $27.25 | 100% | +15.7% a year over 3 years |

Base sensitivity to the 2029 exit P/TBV: 1.10x / 1.20x / 1.30x / 1.50x give $23.52 / $25.42 / $27.32 / $31.11. With no required return the price pays 0.79x for base 2029 tangible book; at a 10% required return it pays 1.09x. Weights of 40/45/15 give $25.59 (13.3% a year), 35/45/20 give $26.64 (14.8%), 25/50/25 give $28.30 (17.2%) and 50/40/10 give $23.93 (10.8%). The weighted value implies 15% a year from a price of about $17.92 and 0% a year from about $27.25. Weighted components sum to $27.26 because of rounding.
