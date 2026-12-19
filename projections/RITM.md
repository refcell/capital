# RITM Projection

Date: 2026-12-17
Company: Rithm Capital Corp.
Ticker: NYSE: RITM
Model: `models/RITM/2026-12-17.xlsx`, rendered by `python3 -m capital.workbook RITM 2026-12-17` from `data/RITM/2026-12-17/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_RITM.py`
Report: `research/RITM.md`
Price: $7.77 at the December 16, 2026 close, a 52-week low (558.4M shares; market cap $4.34B; book $12.51 and tangible book $11.33 a share at September 30, 2026; $1.00 dividend, 12.9% yield). The stock closed at $8.05 on December 17.

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is the S&P Global revenue definition used by the consensus ($6,148M consensus for 2026), grown at each case's rate; it is shown for comparison only and does not drive value. Net income is GAAP net income attributable to common stockholders, after preferred dividends of about $167M a year, and is set each year as a case ROE on average common equity; it includes MSR and hedge marks, depreciation and deferred taxes, which Rithm's non-GAAP earnings available for distribution (EAD) leave out. Pre-tax income is net income plus preferred dividends grossed up at a 20% tax rate, for comparison only. Free cash flow is not meaningful for a mortgage company whose operating cash flow swings with loans held for sale, so the yield column is the earnings yield (net income to common over that year's market cap). Book rolls forward by net income less dividends and buybacks plus $40M a year of share-based compensation, from an estimated $6,871M ($12.29 a share) at year-end 2026, which includes a $214M after-tax mark for the fall in rates since September 30.

Through 2029 the stock price is year-end book per share times a P/B moving linearly from today's 0.632x (on year-end 2026e book) to each case's 2029 exit P/B. The call's December 31, 2029 value is the year-3 price plus dividends paid in 2027-2029. Rows after 2029 are extrapolated: ROE moves linearly to the case's 2036 ROE, dividends keep their 2029 share of income (capped at 100%), buybacks stop, and the 2036 price is an explicit year-10 terminal P/E on 2036 GAAP EPS; 2031 interpolates geometrically between 2029 and 2036. CAGR is price only, before dividends of 8-13% a year at these prices.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| S&P Global via StockAnalysis | 2026-12-17 | 2026 | $6,148M ($5,999-6,324M) | $2.32 EAD ($2.21-2.44) | $12.30 mean, $12.25 median ($10-14) | 10 targets, 11 EPS | Normalized EPS = EAD, non-GAAP; 7 Strong Buy, 3 Buy |
| S&P Global via StockAnalysis | 2026-12-17 | 2027 | $6,360M | $2.33 EAD | — | — | Range paywalled |
| Rithm (Q3 call) | 2026-10-23 | 2027-2028 | — | — | — | — | About $125M of Newrez savings from 2027; AUM $75-80B by end-2028; no earnings guidance |
| This projection (base) | 2026-12-17 | 2027 | $6,363M | $1.02 GAAP | — | — | GAAP ROE 8.5%; $1.00 dividend |
| This projection (base) | 2026-12-17 | 2029 | $6,882M | $1.24 GAAP | $12.60 value | — | Book $12.80 x 0.75x plus $3.00 of dividends |

Every row after 2027 is extrapolated: no consensus is visible beyond 2027 and the 2027 range is paywalled. Consensus is on EAD, which ran $1.31 a share above GAAP EPS in 2025 ($2.35 against $1.04); the projection's GAAP EPS is not comparable to it.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 EAD / GAAP EPS | $0.55 / $0.38 | Q2 $0.60 / $0.04; MSR marks +$121M in Q3, -$393M in Q2 |
| 9M 2026 EAD / GAAP EPS | $1.66 / $0.54 | Implied Q4 EAD $0.66 consensus |
| GAAP ROE on common equity | About 5% (2026e) | About 14%, 16%, 9%, 14%, 8% in 2021-2025 |
| Book per share | $12.51 (Sep 30, 2026) | $12.00 Dec 2022; $12.66 Dec 2025; our year-end 2026e $12.29 |
| Book sensitivity to rates (pre-tax) | -$488M for -50bp; +$410M for +50bp | Was -$186M / -$41M at end-2025 |
| Preferred dividends | About $167M a year | After the Series D reset to 10.903% on November 15, 2026 |
| Buybacks / ATM issuance | None in 9M 2026 | $200M common authorization unused; $750M ATM |
| P/B / P/TBV | 0.62x / 0.69x | Own month-end P/B Dec 2022-Nov 2026: min 0.68x, p25 0.76x, median 0.86x |

## Bear Projection

Terminal P/E anchor: 6x 2036 GAAP EPS. A 2020-style 2027: a rate rally into recession costs about $0.7B of MSR and hedge marks after tax, transition, non-QM and consumer-loan losses rise, and Elecor writes down San Francisco office; GAAP ROE is -6% / 3% / 5% and the dividend is cut to $0.15 a quarter from Q2 2027. Book per share ends 2029 at $10.58, and at 0.45x, AGNC's lowest month-end P/B since 2019, plus $1.90 of dividends the value is $6.66. After 2029 ROE rises to 6%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Earnings Yield | GAAP EPS | Dividend / Share | Book / Share | Stock Price | P/E | P/B | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 5,656 | -8.0% | -279 | -390 | -10.9% | -0.68 | 0.70 | $10.90 | $6.23 | n/m | 0.57x | -19.8% |
| 2 | 2028 | 5,543 | -2.0% | 436 | 182 | +5.8% | 0.32 | 0.60 | $10.64 | $5.43 | 17.2x | 0.51x | -16.4% |
| 3 | 2029 | 5,654 | +2.0% | 585 | 301 | +10.9% | 0.52 | 0.60 | $10.58 | $4.76 | 9.2x | 0.45x | -15.1% |
| 5 | 2031 | 5,882 | +2.0% | 609 | 320 | +12.3% | 0.55 | 0.56 | $10.61 | $4.45 | 8.2x | 0.42x | -10.6% |
| 10 | 2036 | 6,495 | +2.0% | 678 | 375 | +16.7% | 0.62 | 0.64 | $10.68 | $3.74 | 6.0x | 0.35x | -7.0% |

## Base Projection

Terminal P/E anchor: 8x 2036 GAAP EPS, near the 7.8x the 2029 exit implies. GAAP ROE returns to 8.5% / 9.5% / 10.0%, near the 9.5% a year of book-plus-dividend return since 2022, with $125M of Newrez savings in 2027-2028 and slow growth in AUM and Elecor leasing; the $1.00 dividend holds and there are no buybacks or issues. Book per share reaches $12.80 at end-2029, and at 0.75x, just below the stock's own p25 of 0.76x and what a 10% ROE supports at a 13% cost of equity ($11.09 at today's 0.632x), plus $3.00 of dividends the value is $12.60. After 2029 ROE rises to 10.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Earnings Yield | GAAP EPS | Dividend / Share | Book / Share | Stock Price | P/E | P/B | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 6,363 | +3.5% | 942 | 587 | +12.3% | 1.02 | 1.00 | $12.34 | $8.29 | 8.1x | 0.67x | +6.7% |
| 2 | 2028 | 6,618 | +4.0% | 1,041 | 666 | +12.9% | 1.15 | 1.00 | $12.53 | $8.90 | 7.7x | 0.71x | +7.0% |
| 3 | 2029 | 6,882 | +4.0% | 1,106 | 717 | +12.9% | 1.24 | 1.00 | $12.80 | $9.60 | 7.8x | 0.75x | +7.3% |
| 5 | 2031 | 7,444 | +4.0% | 1,155 | 757 | +12.6% | 1.29 | 1.04 | $13.35 | $10.20 | 7.9x | 0.76x | +5.6% |
| 10 | 2036 | 9,057 | +4.0% | 1,326 | 894 | +12.5% | 1.49 | 1.20 | $14.84 | $11.89 | 8.0x | 0.80x | +4.3% |

## Bull Projection

Terminal P/E anchor: 9x 2036 GAAP EPS. Rates stay high, savings land early and fee earnings scale as AUM passes $75B; GAAP ROE is 11% / 12% / 13%, close to 2024's 14%; the dividend rises to $1.10 in 2029 and Rithm buys back $100M a year in 2028-2029 at about $11. Book per share reaches $13.96, and at 0.95x, just under the stock's 2023-2026 high of 0.97x, plus $3.10 of dividends the value is $16.37. After 2029 ROE rises to 12.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | Earnings Yield | GAAP EPS | Dividend / Share | Book / Share | Stock Price | P/E | P/B | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 6,517 | +6.0% | 1,171 | 769 | +14.3% | 1.34 | 1.00 | $12.66 | $9.35 | 7.0x | 0.74x | +20.3% |
| 2 | 2028 | 6,973 | +7.0% | 1,295 | 869 | +13.6% | 1.52 | 1.00 | $13.25 | $11.19 | 7.4x | 0.84x | +20.0% |
| 3 | 2029 | 7,461 | +7.0% | 1,432 | 978 | +13.0% | 1.73 | 1.10 | $13.96 | $13.27 | 7.7x | 0.95x | +19.5% |
| 5 | 2031 | 8,542 | +7.0% | 1,510 | 1,041 | +12.2% | 1.83 | 1.16 | $15.34 | $14.95 | 8.2x | 0.97x | +14.0% |
| 10 | 2036 | 11,981 | +7.0% | 1,843 | 1,307 | +11.1% | 2.24 | 1.42 | $19.25 | $20.16 | 9.0x | 1.05x | +10.0% |

## Probability-Weighted View

| Case | 2029 Value (price plus 2027-2029 dividends) | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $6.66 | 30% | $2.00 |
| Base | $12.60 | 50% | $6.30 |
| Bull | $16.37 | 20% | $3.27 |
| Fair value | $11.57 | 100% | +14.2% a year over 3 years |

Base sensitivity to the 2029 exit P/B: 0.632x / 0.70x / 0.80x / 0.86x give $11.09 / $11.96 / $13.24 / $14.00. With no required return the price pays 0.37x for base 2029 book; at a 10% required return it pays 0.57x. Weights of 35/45/20 give $11.27 (13.2% a year), 25/55/20 give $11.87 (15.2%) and 40/45/15 give $10.79 (11.6%). The weighted value implies 15% a year from a price of about $7.61 and 0% a year from about $11.57.
