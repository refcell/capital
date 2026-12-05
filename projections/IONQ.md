# IONQ Projection

Date: 2026-12-04
Company: IonQ, Inc.
Ticker: NYSE: IONQ
Model: `models/IONQ/2026-12-04.xlsx`, rendered by `python3 -m capital.workbook IONQ 2026-12-04` from `data/IONQ/2026-12-04/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_IONQ.py`
Report: `research/IONQ.md`
Price: $30.99 at the December 4, 2026 close (494.2M shares including 29.5M prefunded warrants; 526.8M diluted with RSUs, PSUs expected to vest, options and Elisity RSUs; diluted market cap $16.32B; end-2026e net cash $3.39B after an assumed $200M Q4 burn; EV $12.94B).

This is investment research support, not personalized financial advice.

Years are calendar years; dollars in millions except per share. Revenue is total company revenue (IonQ Platform plus SkyWater external foundry revenue). Operating income is adjusted EBITDA less stock compensation and D&A, so it is a GAAP-like figure without warrant marks or deal costs; net income adds 3.5% interest on net cash and a 15% tax once pretax income is positive. FCF is adjusted EBITDA plus interest, less capex, other cash items and cash tax; FCF yield is FCF over that year's market cap. Through 2029 the stock price is the sum-of-the-parts value (Platform EV/Sales plus SkyWater EV/Sales plus net cash, over diluted shares), with multiples moving linearly from today's implied levels (about 39x Platform sales, 2.5x SkyWater) to each case's 2029 multiples; the year-3 (2029) price equals the call's December 31, 2029 value. The year-10 (2036) price is the case's terminal P/E on 2036 EPS; 2031 interpolates geometrically between 2029 and 2036. P/E is n.m. while EPS is negative.

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| StockAnalysis (S&P Global) | 2026-11-08 | 2026 | $510.5M | -$1.31 | $54.28 mean ($40-$70; median $50) | 14 targets; 12 on 2026 estimates | EPS is non-GAAP adjusted |
| StockAnalysis (S&P Global) | 2026-11-08 | 2027 | $874.1M | -$1.42 | — | — | Headline figures; detail behind the Pro paywall |
| Company guidance | 2026-11-05 | 2026 | $505-515M | — | — | — | Raised from $450-460M; quantum computing revenue +110% |
| This projection (base) | 2026-12-04 | 2027 | $890M | -$2.41 (GAAP-like, incl. stock pay) | — | — | 2% above consensus revenue |
| This projection (base) | 2026-12-04 | 2029 | $1,210M | -$1.64 | $22.70 value | — | Platform 14x, SkyWater 2.5x |

Every row after 2027 is extrapolated: there is no visible consensus beyond 2027. The model's EPS is lower than the Street's adjusted EPS because it deducts stock compensation (about $550M a year in the base).

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Q3 2026 revenue | $173.8M | Platform $90.3M, SkyWater external $83.5M (two months) |
| Q3 2026 pro forma revenue | $215.8M vs $217.3M | All 2026 acquisitions in both years: flat; implies SkyWater down about 25% |
| 2026 revenue guide midpoint | $510M | Implies Q4 about $191.5M |
| Q3 2026 adjusted EBITDA | -$133.6M | About -$480M for 2026 |
| Stock compensation, 9M 2026 | $417.3M | More than 9M revenue of $318.5M |
| Operating cash flow, 9M 2026 | -$570.3M | Capex only $34.9M before a full year of SkyWater |
| RPO at September 30, 2026 | $1,168.0M | About 50% within 12 months; includes unfunded orders |
| Net cash, end-2026e | $3,386.8M | $6.43 a diluted share |
| Implied Platform EV / 2026 Platform revenue | about 39x | SkyWater at 2.5x a $500M run rate |

## Bear Projection

Terminal P/E anchor: 15x 2036 EPS. Quantum computing stays a government-and-research market: Platform revenue grows about 13% a year to $440M in 2029 and SkyWater's external revenue keeps shrinking to $420M; adjusted EBITDA is still -$340M in 2029; the multiples fall to 5x Platform and 1.5x SkyWater sales. The December 2029 value is $7.07, of which $2.40 is net cash. Breakeven arrives only in the 2030s, so the 2036 price rests on thin EPS and sits close to cash per share.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 770 | +51.0% | -1,450 | -1,331 | -731 | -5.8% | -2.41 | $22.99 | n.m. | -24.1% |
| 2 | 2028 | 800 | +3.9% | -1,330 | -1,237 | -647 | -7.2% | -2.14 | $15.47 | n.m. | -28.4% |
| 3 | 2029 | 860 | +7.5% | -1,190 | -1,120 | -550 | -12.8% | -1.85 | $7.07 | n.m. | -38.1% |
| 5 | 2031 | 1,034 | +9.3% | -1,007 | -968 | -276 | -9.3% | -1.53 | $4.69 | n.m. | -31.0% |
| 10 | 2036 | 1,473 | +6.0% | 74 | 78 | 181 | +15.5% | 0.11 | $1.68 | 15.0x | -25.1% |

## Base Projection

Terminal P/E anchor: 25x 2036 EPS. Revenue tracks consensus ($890M in 2027) and reaches $1.21B in 2029, with the Platform growing about 32% a year to $700M and SkyWater holding near its run rate at $510M; adjusted EBITDA loss narrows to -$80M in 2029 and turns positive in 2031; about $1.3B of cash is used by 2029. The December 2029 value is $22.70: Platform at 14x sales ($9.80B), SkyWater at 2.5x ($1.28B), plus $2.06B of net cash, over 578.9M shares.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 890 | +74.5% | -1,430 | -1,311 | -611 | -3.8% | -2.41 | $29.80 | n.m. | -3.5% |
| 2 | 2028 | 1,030 | +15.7% | -1,240 | -1,143 | -443 | -2.9% | -2.03 | $27.37 | n.m. | -5.8% |
| 3 | 2029 | 1,210 | +17.5% | -1,030 | -948 | -268 | -2.0% | -1.64 | $22.70 | n.m. | -9.6% |
| 5 | 2031 | 1,860 | +23.0% | -1,057 | -987 | -7 | -0.1% | -1.65 | $22.74 | n.m. | -5.9% |
| 10 | 2036 | 4,073 | +13.0% | 570 | 587 | 913 | +6.2% | 0.91 | $22.86 | 25.0x | -3.0% |

Operating income stays negative until the mid-2030s because stock compensation (falling from about 40% to 8% of revenue) and acquisition D&A are deducted; adjusted EBITDA turns positive in 2031.

## Bull Projection

Terminal P/E anchor: 30x 2036 EPS. Commercial quantum computing arrives: the Platform grows about 50% a year to $1.05B in 2029, SkyWater reaches $600M as quantum foundry work offsets CMOS, adjusted EBITDA is positive in 2029, and the market still pays 24x Platform and 3.5x SkyWater sales. The December 2029 value is $52.36, below the $69.46 Series C strike. By 2036 the Series C and Series A warrants are in the money and are exercised (136.0M shares, about $10.5B of cash), which the 2036 EPS and net cash include.

| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Operating Income ($M) | Net Income ($M) | FCF ($M) | FCF Yield | EPS | Stock Price | P/E | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 980 | +92.2% | -1,420 | -1,301 | -531 | -2.6% | -2.41 | $37.44 | n.m. | +19.1% |
| 2 | 2028 | 1,250 | +27.6% | -1,230 | -1,130 | -340 | -1.4% | -2.05 | $44.41 | n.m. | +18.8% |
| 3 | 2029 | 1,650 | +32.0% | -1,010 | -922 | -122 | -0.4% | -1.63 | $52.36 | n.m. | +18.5% |
| 5 | 2031 | 3,149 | +36.3% | -1,161 | -1,074 | 259 | +0.7% | -1.86 | $63.31 | n.m. | +15.1% |
| 10 | 2036 | 9,698 | +18.0% | 2,328 | 2,524 | 2,792 | +3.7% | 3.39 | $101.77 | 30.0x | +12.5% |

## Probability-Weighted View

| Case | 2029 Value | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $7.07 | 30% | $2.12 |
| Base | $22.70 | 45% | $10.22 |
| Bull | $52.36 | 25% | $13.09 |
| Fair value | $25.43 | 100% | -6.4% a year over 3 years |

Base sensitivity to the 2029 Platform multiple: 10x / 14x / 18x / 24x give $17.86 / $22.70 / $27.54 / $34.79; the base equals today's price at about 20.9x. The weighted value implies 15% a year from a price of about $16.72, and 0% a year from $25.43.
