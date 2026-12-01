# KNTK Projection

Date: 2026-11-30
Company: Kinetik Holdings Inc.
Ticker: NYSE: KNTK
Model: `models/KNTK/2026-11-30.xlsx`, rendered by `python3 -m capital.workbook KNTK 2026-11-30` from `data/KNTK/2026-11-30/call.json` and `inputs.json`; the tables below are printed by `python3 models/_build_KNTK_2026-11-30.py`
Report: `research/updates/KNTK/2026-11-30.md` (update); initiation `research/KNTK.md`
Price: $56.38 at the November 30, 2026 close; TRGP $289.83 on the same day

This is investment research support, not personalized financial advice.

On November 29, 2026 Kinetik agreed to be acquired by Targa Resources for $26.25 in cash plus 0.1042 TRGP shares per Class A share and per Opco unit. Closing is expected in the first quarter of 2027. After closing KNTK stops trading, so this sheet does not carry the usual 1-, 2-, 3-, 5- and 10-year tables or a terminal P/E anchor; there is no KNTK share to project. The September 17 sheet's standalone tables (base $64.44 in ten years, bull $107.39) assumed Kinetik stayed independent and are withdrawn while the deal stands.

## What A KNTK Share Becomes

Per share or Opco unit at closing: $26.25 of cash plus 0.1042 TRGP shares. Elections for all cash or all stock are prorated back to those totals, and the cash election is priced on TRGP's 5-day VWAP ending the fifth trading day before closing, so every election is worth about the mixed package. Until closing, holders keep receiving the regular KNTK dividend: the agreement allows up to $0.85 a quarter in 2027, and record dates are coordinated so no quarter is paid twice or skipped. They do not receive TRGP's $1.25 quarterly dividend until they own the shares.

## Scenarios At Closing

Closing dates are weighted 45% March 31, 43% September 30 and 6% December 31, 2027; the other 6% is a break.

| Case | Weight | TRGP before dividends | Value per KNTK share | vs $56.38 |
|---|---:|---:|---:|---:|
| Bear: closes | 23.5% | $217.37 (-25%) | $50.33 | -10.7% |
| Bear: breaks on antitrust | 4.0% | n/a | $53.62 | -4.9% |
| Bear: breaks otherwise | 2.0% | n/a | $49.81 | -11.7% |
| Bear as published | 29.5% | | $50.74 | -10.0% |
| Base | 47.0% | $289.83 | $57.88 | +2.7% |
| Bull | 23.5% | $362.29 (+25%) | $65.43 | +16.1% |
| Fair value | | | $57.55 | +2.1% |

The antitrust break is $49.00 standalone, plus the $450 million reverse fee after 21% tax over 162.4 million economic shares ($2.19), plus three dividends to the August 2027 end date. Any other break is $49.00 plus one dividend. Discounted to November 30 at 4% a year over the 0.61-year expected hold, the fair value is $56.20, 0.3% below the price. TRGP's recent volatility is about 20% over four months and 27% over nine, so ±25% is about a one-standard-deviation band.

## Package Value By TRGP Price

| TRGP at closing | $220 | $240 | $260 | $280 | $289.83 | $300 | $320 | $340 | $360 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Package (ex dividends) | $49.17 | $51.26 | $53.34 | $55.43 | $56.45 | $57.51 | $59.59 | $61.68 | $63.76 |
| Cash share of package | 53% | 51% | 49% | 47% | 47% | 46% | 44% | 43% | 41% |

Each $10 move in TRGP moves the package by about $1.04. Below about $243, the package plus one dividend is worth less than the $52.35 blended break value.

## Timing

| Closing | Probability | KNTK dividends | TRGP ex-dates given up | Value at TRGP $289.83 |
|---|---:|---:|---:|---:|
| March 31, 2027 | 45% | 1 | 1 | $57.13 |
| September 30, 2027 | 43% | 3 | 3 | $58.49 |
| December 31, 2027 | 6% | 4 | 4 | $59.17 |

At an unchanged TRGP, a later close raises the value. Each quarter adds $0.81 of KNTK dividend and gives up about $0.13 (0.1042 × $1.25) of TRGP dividend. What a delay changes is how long a holder carries TRGP and antitrust risk.

## After Closing

A holder's long-run outcome is $26.25 of cash plus 0.1042 TRGP shares per KNTK share, so the three-, five- and ten-year path is Targa's, which this repo has not researched. Targa expects mid-single-digit accretion to adjusted cash flow from operations per share and about 4.0x leverage at closing, falling afterward (Rule 425 presentation, November 30). These are the buyer's projections, not Street estimates and not this repo's view.

## Source Notes

- Merger terms: 8-K Item 1.01 and Exhibit 2.1, accession 0001193125-26-481020, filed 2026-11-30, in `data/KNTK/2026-11-30/sources/`.
- Deal value and timing: joint release (Exhibit 99.1) and Targa's Rule 425 presentation and call transcript (0001193125-26-482244).
- Prices: `data/prices/KNTK.csv` and `TRGP.csv` (Yahoo Finance closes). TRGP volatility uses daily log returns over the last 60 and 120 sessions; TRGP's $1.25 quarterly dividend and late-January, April, July and October ex-dates come from the adj_close steps in the same file.
- The September 17 standalone projection relied on FY2026-FY2027 consensus and extrapolated everything after that; the merger terms supersede it.
