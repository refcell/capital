# GRBK Projection

Date: 2026-12-07
Company: Green Brick Partners, Inc.
Ticker: NYSE: GRBK
Model: `models/GRBK/2026-12-07.xlsx`, rendered by `python3 -m capital.workbook GRBK 2026-12-07` from `data/GRBK/2026-12-07/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_GRBK.py`
Report: `research/GRBK.md`
Price: $56.05 at the December 4, 2026 close (42.43M shares at October 22, 2026; market cap $2.38B; net homebuilding debt $214.4M and $47.6M of Series A preferred; EV $2.64B). The December 7 close was $54.87, a 52-week low, and is not yet in the committed price file.

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is total revenue on the restated basis (closing-cost incentives deducted from revenue): residential revenue (deliveries times average sales price) plus financial services revenue. Green Brick reports no operating income line and capitalizes interest into inventory, so operating income here is homebuilding gross profit less SG&A and impairments plus financial services pretax income, before $3-5M of other and joint-venture income. Net income is attributable to common after a 21.5% tax, 5% to noncontrolling interests and $2.875M of preferred dividends. FCF is net income to common times 1.0 / 0.65 / 0.5 in bear / base / bull, because land and development spending runs through operating cash flow; FCF yield is FCF over that year's market cap. Through 2029 the stock price is end-year book value per share times a P/B that moves linearly from today's 1.19x (on year-end 2026e book of $47.20) to each case's 2029 exit P/B; the year-3 (2029) price equals the call's December 31, 2029 value. The year-10 (2036) price is the case's terminal P/E on 2036 EPS; 2031 interpolates geometrically between 2029 and 2036.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| GNG Research | 2026-12-06 | 2026 | $1.86B ($1.84-1.88B) | $5.79 ($5.73-5.85) | $62 (all Hold) | 3 revenue, 2 EPS | GAAP diluted EPS; target traces to B. Riley, June 2025 |
| GNG Research | 2026-12-06 | 2027 | $1.86B ($1.76-2.03B) | $5.57 ($4.92-6.21) | — | 3 revenue, 2 EPS | EPS down 3.8% |
| S&P Global (Q3 call transcript) | 2026-10-26 | 2026 | $1.916B | $6.14 | — | — | Before the Q3 miss |
| This projection (base) | 2026-12-07 | 2026 | $1.854B | $5.67 | — | — | Q4 at $1.23 on 980 deliveries, 27.5% margin |
| This projection (base) | 2026-12-07 | 2027 | $1.778B | $5.17 | — | — | ASP $438K, gross margin 27.0% |
| This projection (base) | 2026-12-07 | 2029 | $2.049B | $6.84 | $70.61 value | — | Book $64.20 x 1.10x |

Every row after 2027 is extrapolated: no consensus is visible beyond 2027, and StockAnalysis has no forecast page for GRBK.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 revenue | $448.2M | Deliveries 978 at $446.7K; missed $467.0M consensus |
| Q3 2026 homebuilding gross margin | 28.0% | Down 410 bps; incentives 9.9% on closings, 11% on new orders |
| Q3 2026 diluted EPS | $1.35 | Down 24%; missed $1.43 |
| Backlog at September 30, 2026 | 629 homes, $379.3M | Value down 17% y/y |
| 9M 2026 operating cash flow | -$5.1M | Inventory up $238.3M; 2026 land plan $780M |
| Book value per common share | $46.10 | Up 14% y/y; no common dividend |
| Net homebuilding debt to capital | 9.6% | Liquidity $325M |
| P/B at $56.05 | 1.19x year-end 2026e | Own ten-year p10 1.00x, median 1.44x |

## Bear Projection

Terminal P/E anchor: 8x 2036 EPS. Texas oversupply: incentives rise to 13-14% of revenue, deliveries fall to 3,650-3,800, homebuilding gross margin falls to 23-24%, and $120M of inventory impairments land in 2027-2028. Book still grows to $55.05 a share by 2029 because the company keeps earning and pays no dividend, but at a 7.1% ROE the market pays 0.85x book. Net margin recovers only to 8.5% by 2036 and revenue grows 3% a year after 2029.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 1,608 | -13.2% | 119 | 88 | 88 | +4.0% | 2.08 | $52.81 | 25.4x | -5.3% |
| 2 | 2028 | 1,551 | -3.6% | 133 | 98 | 98 | +4.8% | 2.36 | $49.44 | 20.9x | -5.8% |
| 3 | 2029 | 1,636 | +5.5% | 207 | 154 | 154 | +8.1% | 3.76 | $46.80 | 12.5x | -5.7% |
| 5 | 2031 | 1,802 | +4.8% | 222 | 165 | 165 | +9.4% | 4.17 | $44.98 | 10.8x | -4.2% |
| 10 | 2036 | 2,163 | +3.0% | 247 | 184 | 184 | +12.7% | 5.09 | $40.74 | 8.0x | -3.1% |

The 2027-2028 P/Es are high because earnings are depressed by impairments, not because the price is generous.

## Base Projection

Terminal P/E anchor: 9x 2036 EPS, GRBK's own ten-year median. Incentives stay near 10-11% through 2027 and ease slowly; deliveries grow to 4,350 in 2029 at a $455K ASP; gross margin is 27.0% / 27.5% / 28.0%; financial services pretax income reaches $35M; $60M a year of buybacks. ROE settles near 11% and book reaches $64.20 a share, valued at 1.10x. After 2029 revenue growth fades to 5% and net margin to 13.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 1,778 | -4.1% | 292 | 218 | 142 | +5.7% | 5.17 | $60.16 | 11.6x | +6.7% |
| 2 | 2028 | 1,907 | +7.2% | 331 | 247 | 161 | +6.1% | 5.97 | $65.01 | 10.9x | +7.4% |
| 3 | 2029 | 2,049 | +7.5% | 371 | 277 | 180 | +6.4% | 6.84 | $70.61 | 10.3x | +7.8% |
| 5 | 2031 | 2,344 | +6.8% | 425 | 317 | 206 | +6.8% | 8.14 | $79.71 | 9.8x | +7.2% |
| 10 | 2036 | 3,093 | +5.0% | 560 | 418 | 271 | +7.4% | 11.99 | $107.93 | 9.0x | +6.7% |

## Bull Projection

Terminal P/E anchor: 10x 2036 EPS. Mortgage rates fall and Texas absorbs supply: incentives fall toward 6-7%, deliveries reach 4,800 in 2029 as Austin and Houston scale, ASP $485K, and gross margin recovers to 30.5% (2025 restated: 31.4%). ROE reaches 14.9% and book $68.64 a share, valued at 1.50x, near GRBK's ten-year median P/B and below D.R. Horton's 1.76x today. After 2029 revenue growth fades to 7% and net margin to 16.5%.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 1,876 | +1.2% | 345 | 258 | 129 | +4.6% | 6.13 | $67.88 | 11.1x | +19.3% |
| 2 | 2028 | 2,137 | +13.9% | 425 | 318 | 159 | +4.7% | 7.71 | $83.21 | 10.8x | +20.9% |
| 3 | 2029 | 2,412 | +12.9% | 512 | 383 | 191 | +4.7% | 9.50 | $102.96 | 10.8x | +21.8% |
| 5 | 2031 | 3,004 | +11.2% | 645 | 482 | 241 | +5.0% | 12.54 | $128.18 | 10.2x | +17.7% |
| 10 | 2036 | 4,552 | +7.0% | 1,006 | 751 | 376 | +5.1% | 22.17 | $221.67 | 10.0x | +14.6% |

## Probability-Weighted View

| Case | 2029 Value | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $46.80 | 30% | $14.04 |
| Base | $70.61 | 50% | $35.31 |
| Bull | $102.96 | 20% | $20.59 |
| Fair value | $69.94 | 100% | +7.7% a year over 3 years |

Base sensitivity to the 2029 exit P/B: 0.9x / 1.0x / 1.3x / 1.45x give $57.78 / $64.20 / $83.45 / $93.08; the base equals today's price at 0.87x. Weights of 40/45/15 give $65.94 (5.6% a year) and 25/50/25 give $72.75 (9.1%). The weighted value implies 15% a year from a price of about $46 and 0% a year from about $70.
