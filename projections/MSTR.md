# MSTR Projection

Date: 2026-12-03
Company: Strategy Inc
Ticker: Nasdaq: MSTR
Model: `models/MSTR/2026-12-03.xlsx`, rendered by `python3 -m capital.workbook MSTR 2026-12-03` from `data/MSTR/2026-12-03/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_MSTR.py`
Report: `research/MSTR.md`
Price: $70.96 at the December 3, 2026 close (432.7M diluted shares; market cap $30.70B; EV $45.20B on Strategy's definition: market cap plus $6.71B of convertible notes at face and $12.30B of preferred at notional, less $4.52B of USD assets). Bitcoin about $52,100 at the same time; 852,500 bitcoin held at November 29.

This is investment research support, not personalized financial advice.

Years are calendar years; dollars throughout. Strategy's earnings are the quarterly mark on its bitcoin, so a P/E has no meaning here. Following the house adaptation for asset-value names (as in the SMR and ACHR sheets), the P/E column is replaced by a price/NAV multiple and the terminal anchor is a year-10 price/NAV per case, held from 2031. Stock price = NAV per diluted share x price/NAV. NAV = bitcoin held x the case's year-end bitcoin price + USD Reserve and USD Cash + software at 1.0x / 1.5x / 2.0x revenue - convertible notes at face - preferred at notional. The year-3 (2029) price equals the call's December 31, 2029 value. "Revenue" is the software segment; "Carry" is preferred dividends and note interest less interest earned on USD assets and the software result, a cash outflow; FCF yield is carry over that year's market cap (negative means cash out).

## Analyst Estimate Anchor

| Source | As Of | Year | Revenue Consensus | EPS Consensus | Target | Analysts | Notes |
|---|---|---|---:|---:|---:|---:|---|
| StockAnalysis (S&P Global) | 2026-11-30 | 2026 | $500.2M | -$17.35 | $222.38 mean ($59-$435; median $211.50) | 16 targets; 9 on estimates | EPS is the bitcoin mark; not usable |
| StockAnalysis (S&P Global) | 2026-11-30 | 2027 | $515.5M | $17.24 | — | — | Detail behind the Pro paywall |
| Company | 2026-10-29 | — | — | — | — | — | No earnings guidance; objectives: grow USD Reserve, keep STRC near $100, buy bitcoin accretively |
| This projection (base) | 2026-12-03 | 2029 | $546M | n.m. | $94.38 value | — | Bitcoin $70,000; 1.0x NAV |

Every row after 2026 is extrapolated: there is no consensus for bitcoin, and the software line is a small 0-4% growth assumption.

## Run-Rate Sanity Check

| Metric | Value | Read |
|---|---:|---|
| Bitcoin held (Nov 29, 2026) | 852,500 | Cost $64.30B, average $75,424 |
| Bitcoin value at $52,100 | $44.42B | About $19.9B below cost |
| USD Reserve + USD Cash | $3.71B + $0.81B | About 3.3 years of dividends and interest |
| Preferred notional / annual dividends | $12.30B / about $1.35B | STRC 12%, STRF/STRE/STRD 10%, STRK 8% |
| Convertible notes at face | $6.71B | Puts: $1.01B Sep 2027, $4.90B in 2028, $0.80B Jun 2029 |
| NAV per diluted share today | $70.88 | Price/NAV 1.00x |
| Bitcoin price at which common NAV is zero | about $16,100 | Today's balance sheet |
| Software revenue TTM | $495.1M | 71% gross margin, roughly breakeven |

## Method

Each year the build script pays carry from USD assets, handles the note puts (bear repays them in cash; base refinances them into preferred at 11%; bull refinances on similar terms), and when USD assets run out funds the gap by selling bitcoin at the year's average price (bear) or common at the year's price/NAV (base and bull). The bull also sells $8B of common and $3B of preferred at a premium in 2028-2029 and buys about 107,000 bitcoin. Stock awards add 0.5% to shares a year. After 2029 bitcoin grows 4% / 7% / 10% a year and the price/NAV moves to the terminal anchor by 2031.

## Bear Projection

Terminal price/NAV anchor: 0.75x. Bitcoin falls to $45,000 / $40,000 / $35,000 at end-2027/2028/2029, the notes are repaid in cash, the USD assets run out in 2028, and Strategy sells about 152,000 bitcoin by 2029 and more after, because the $12.30B of preferred still draws about $1.35B a year. The December 2029 value is $21.73: NAV $28.98 at 0.75x.

| Years Out | Year | Software Revenue ($M) | Revenue Growth YoY | Software Operating Income ($M) | Carry Net Of Interest Income ($M) | Bitcoin Price | Bitcoin Held | NAV / Share | FCF Yield | Stock Price | Price / NAV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 500 | +0.0% | -25 | -1,253 | $45,000 | 852,500 | $53.16 | -6.4% | $45.18 | 0.85x | -36.3% |
| 2 | 2028 | 500 | +0.0% | -25 | -1,328 | $40,000 | 758,973 | $40.64 | -9.3% | $32.51 | 0.80x | -32.3% |
| 3 | 2029 | 500 | +0.0% | -25 | -1,382 | $35,000 | 700,786 | $28.98 | -14.5% | $21.73 | 0.75x | -32.6% |
| 5 | 2031 | 500 | +0.0% | -25 | -1,378 | $37,856 | 625,072 | $26.74 | -15.5% | $20.06 | 0.75x | -22.3% |
| 10 | 2036 | 500 | +0.0% | -25 | -1,378 | $46,058 | 459,843 | $20.62 | -19.6% | $15.47 | 0.75x | -14.1% |

## Base Projection

Terminal price/NAV anchor: 1.00x, today's multiple. Bitcoin recovers to $60,000 / $65,000 / $70,000, the USD assets pay carry into 2029, the notes are refinanced into 11% preferred (dividend bill about $2.1B a year by 2029), and holdings stay at 852,500 bitcoin. The December 2029 value is $94.38: NAV $94.38 at 1.0x. The rising carry is why the 10-year CAGR falls below bitcoin's assumed 7% growth.

| Years Out | Year | Software Revenue ($M) | Revenue Growth YoY | Software Operating Income ($M) | Carry Net Of Interest Income ($M) | Bitcoin Price | Bitcoin Held | NAV / Share | FCF Yield | Stock Price | Price / NAV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 515 | +3.0% | 0 | -1,228 | $60,000 | 852,500 | $83.25 | -3.4% | $83.25 | 1.00x | +17.3% |
| 2 | 2028 | 530 | +3.0% | 0 | -1,377 | $65,000 | 852,500 | $89.49 | -3.5% | $89.49 | 1.00x | +12.3% |
| 3 | 2029 | 546 | +3.0% | 0 | -1,941 | $70,000 | 852,500 | $94.38 | -4.7% | $94.38 | 1.00x | +10.0% |
| 5 | 2031 | 580 | +3.0% | 0 | -2,092 | $80,143 | 852,500 | $103.35 | -4.2% | $103.35 | 1.00x | +7.8% |
| 10 | 2036 | 672 | +3.0% | 0 | -2,092 | $112,405 | 852,500 | $132.55 | -2.7% | $132.55 | 1.00x | +6.4% |

Rows after 2029 fund the carry by issuing common at 1.0x NAV, so NAV per share grows more slowly than bitcoin; at any multiple below 1.0x the same funding would dilute holders faster.

## Bull Projection

Terminal price/NAV anchor: 1.20x. Bitcoin reaches $80,000 / $110,000 / $130,000, the premium returns (1.4x in 2028, 1.3x at end-2029), Strategy raises $11B at a premium and ends 2029 with 959,518 bitcoin and 474M shares. The December 2029 value is $286.10: NAV $220.07 at 1.3x.

| Years Out | Year | Software Revenue ($M) | Revenue Growth YoY | Software Operating Income ($M) | Carry Net Of Interest Income ($M) | Bitcoin Price | Bitcoin Held | NAV / Share | FCF Yield | Stock Price | Price / NAV | CAGR From Current |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2027 | 520 | +4.0% | 16 | -1,213 | $80,000 | 852,500 | $123.10 | -2.1% | $135.41 | 1.10x | +90.8% |
| 2 | 2028 | 541 | +4.0% | 16 | -1,255 | $110,000 | 926,184 | $182.39 | -1.1% | $255.34 | 1.40x | +89.7% |
| 3 | 2029 | 562 | +4.0% | 17 | -1,518 | $130,000 | 959,518 | $220.07 | -1.1% | $286.10 | 1.30x | +59.2% |
| 5 | 2031 | 608 | +4.0% | 18 | -1,698 | $157,300 | 959,518 | $266.35 | -1.1% | $319.61 | 1.20x | +35.1% |
| 10 | 2036 | 740 | +4.0% | 22 | -1,694 | $253,333 | 959,518 | $426.13 | -0.6% | $511.36 | 1.20x | +21.8% |

## Probability-Weighted View

| Case | 2029 Value | Weight | Weighted |
|---|---:|---:|---:|
| Bear | $21.73 | 35% | $7.61 |
| Base | $94.38 | 45% | $42.47 |
| Bull | $286.10 | 20% | $57.22 |
| Fair value | $107.30 | 100% | +14.8% a year over 3 years |

Base mechanics with bitcoin flat at $40,000 / $52,100 / $70,000 / $100,000 give 2029 values of $36.15 / $59.64 / $94.38 / $152.61. Under the base mechanics the stock breaks even by 2029 at about $58,000 bitcoin and earns 15% a year at about $77,000.
