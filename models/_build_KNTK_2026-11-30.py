#!/usr/bin/env python3
"""KNTK 2026-11-30 scenario values and projection tables (Q3 2026 and Targa merger update).

Reads nothing from the network. Inputs are from the merger 8-K and Exhibit 2.1
(accession 0001193125-26-481020, filed 2026-11-30), the joint press release
(Exhibit 99.1), Targa's Rule 425 investor presentation and call transcript
(0001193125-26-482244), the Q3 2026 release and 10-Q (0001692787-26-000142,
0001692787-26-000146) and the committed closes in data/prices/KNTK.csv and
TRGP.csv, as recorded in data/KNTK/2026-11-30/. Prints the bear / base / bull
values that go into call.json, the sensitivities quoted in the update note and
the tables in projections/KNTK.md. The workbook is rendered by
`python3 -m capital.workbook KNTK 2026-11-30`. The September initiation's
script is models/_build_KNTK.py and is left as it was.

Method: value per KNTK share (or Opco unit) at closing, undiscounted =
  $26.25 cash + 0.1042 x TRGP price at closing
  + KNTK quarterly dividends paid before closing.
Holders may elect all cash or all stock, prorated back to the same totals, so
the mixed consideration is the value of every election at closing (the cash
election is fixed at the 5-day VWAP ending five trading days before closing,
which this model treats as the closing price).

Closing timing, weighted by this call's claims (closes-by-0331 0.45,
closes-by-0930 0.88): 45% on March 31, 2027 (both companies guide to Q1 2027),
43% on September 30, 2027 (a second request or a slow S-4), 6% on December 31,
2027; the other 6% is a break. Before closing a holder keeps the regular KNTK
dividend, held at $0.81 a quarter (the agreement allows up to $0.85 in 2027,
section 6.1(b)(i); section 6.24 coordinates record dates so no quarter is paid
twice or skipped): 1, 3 or 4 payments. A holder does not get TRGP's dividends
before closing, and TRGP's price falls by about $1.25 at each ex-date (late
January, April, July and October in data/prices/TRGP.csv), so the TRGP price at
closing is the scenario price less $1.25 for each ex-date before closing (1, 3
or 4).

TRGP at closing: bear 25% below, base equal to, bull 25% above the November 30,
2026 close of $289.83, before those dividend drops. TRGP's daily log returns
over the last 60 and 120 sessions annualize to about 34%, about 20% over four
months and 27% over nine; a 25/50/25 split at +/-25% has a standard deviation
of 17.7%, about one sigma at the probability-weighted closing date.

Deal break: 6%, a judgment, not a measured rate. Kinetik holders with more
than 50% of the voting power (release; the 8-K says approximately 50%) signed
support agreements; whether they also hold a majority of the separately voting
Class C is not disclosed. Targa has committed financing. HSR is the open risk:
Targa already runs about 11.1 Bcf/d of Permian processing (its presentation),
the deal adds about 25%, and Targa need not agree to any divestiture. 4 points
antitrust: Targa pays a $450M reverse fee to Kinetik Holdings Inc. at the end
date (August 29, 2027) or on a final order; taxed at 21% and spread over the
162.4M economic shares that is $2.19 (if it stayed at the Class A level it
would be about $4.42 a Class A share), and the holder collects three dividends
(January, April and July 2027) while waiting. 2 points other (vote, a material
adverse effect, a superior bid that falls through): no fee, decided by about
March 2027, one dividend. Both break values start from $49.00 standalone (the
November 6 post-Q3 close was $48.77, before the press reports that preceded the
deal). A Targa affiliate's suit against Kinetik affiliates over a raw-product
purchase agreement (8-K Item 1.01) is dismissed only if the deal closes and is
not valued. The break is folded into the bear's weight and value, as the PSNL
call did.

Values are undiscounted, as other calls in this repo are; main() also prints the
fair value discounted to November 30, 2026 at 4% a year.
"""

from __future__ import annotations

PRICE = 56.38            # KNTK close 2026-11-30 (data/prices/KNTK.csv)
UNAFFECTED = 54.70       # KNTK close 2026-11-25, before the press reports
TRGP = 289.83            # TRGP close 2026-11-30 (data/prices/TRGP.csv)
TRGP_REF = 285.53        # TRGP close 2026-11-25; the release's $56.00 headline
TRGP_DPS = 1.25          # TRGP quarterly dividend since April 2026 (adj_close steps)
CASH = 26.25
RATIO = 0.1042
DPS = 0.81               # regular quarterly KNTK dividend, last paid 2026-10-30
DPS_CAP_2027 = 0.85      # merger agreement 6.1(b)(i)
ECON_SHARES = 162.396    # Class A 80.5M + Class C / Opco units 81.9M at 2026-09-30
CLASS_A = 80.459
NET_DEBT = 3942.976      # company-defined Net Debt at 2026-09-30 ($M)
DEAL_EV = 13300.0        # joint release, including about $4.1B of net debt
ADJ_EBITDA_2026 = 1100.0 # "high end of" the $1.04-1.10B guide
ADJ_EBITDA_MID = 1070.0
REVERSE_FEE = 450.0      # $M, payable by Targa on an antitrust failure
COMPANY_FEE = 250.0      # $M, payable by Kinetik on a change of recommendation
TAX = 0.21
STANDALONE = 49.00
P_ANTITRUST = 0.04
P_OTHER = 0.02
MOVE = 0.25
RATE = 0.04
# closing date: (label, probability, years from 2026-11-30, KNTK dividends, TRGP ex-dates)
TIMING = [("2027-03-31", 0.45, 0.33, 1, 1), ("2027-09-30", 0.43, 0.83, 3, 3), ("2027-12-31", 0.06, 1.08, 4, 4)]


def package(trgp: float) -> float:
    return CASH + RATIO * trgp


def closing_value(move: float, timing=TIMING, dps: float = DPS) -> float:
    """Value per share if the deal closes, averaged over closing dates."""
    tot = sum(t[1] for t in timing)
    return sum(p * (package(TRGP * (1 + move) - TRGP_DPS * ex) + n * dps) for _, p, _, n, ex in timing) / tot


def break_values(fee_share: float | None = None) -> tuple[float, float]:
    fee = REVERSE_FEE * (1 - TAX) / ECON_SHARES if fee_share is None else fee_share
    return STANDALONE + fee + 3 * DPS, STANDALONE + DPS


def cases(p_antitrust: float = P_ANTITRUST, p_other: float = P_OTHER, move: float = MOVE, timing=TIMING,
          fee_share: float | None = None, dps: float = DPS):
    p_break = p_antitrust + p_other
    close = 1 - p_break
    anti, other = break_values(fee_share)
    brk = (p_antitrust * anti + p_other * other) / p_break if p_break else 0.0
    bear_close = closing_value(-move, timing, dps)
    w_bear = close * 0.25 + p_break
    return {
        "bear": dict(value=(close * 0.25 * bear_close + p_break * brk) / w_bear, weight=w_bear, close_value=bear_close),
        "base": dict(value=closing_value(0.0, timing, dps), weight=close * 0.5),
        "bull": dict(value=closing_value(move, timing, dps), weight=close * 0.25),
        "break": brk, "anti": anti, "other": other, "p_break": p_break,
    }


def fair(c) -> float:
    return sum(c[k]["value"] * c[k]["weight"] for k in ("bear", "base", "bull"))


def horizon() -> float:
    return sum(p * y for _, p, y, _, _ in TIMING) + (P_ANTITRUST * 0.75 + P_OTHER * 0.33)


def main() -> None:
    hdl = package(TRGP_REF)
    print(f"headline package at TRGP ${TRGP_REF} (2026-11-25): ${hdl:.2f}; premium to the ${UNAFFECTED} "
          f"unaffected close {hdl / UNAFFECTED - 1:+.1%}")
    pk = package(TRGP)
    print(f"package at TRGP ${TRGP} (2026-11-30): ${pk:.2f} (cash ${CASH} = {CASH / pk:.0%}); KNTK ${PRICE}; "
          f"gross spread ${pk - PRICE:.2f} ({pk / PRICE - 1:+.2%})")
    print(f"deal EV ${DEAL_EV / 1000:.1f}B (release) = {DEAL_EV / ADJ_EBITDA_2026:.1f}x the high end and "
          f"{DEAL_EV / ADJ_EBITDA_MID:.1f}x the midpoint of 2026 Adjusted EBITDA guidance; at $56.45 and September net debt "
          f"{(pk * ECON_SHARES + NET_DEBT) / ADJ_EBITDA_2026:.1f}x the high end; TRGP shares {RATIO * ECON_SHARES:.1f}M")
    print(f"fees: reverse ${REVERSE_FEE / ECON_SHARES:.2f} a share pre-tax, ${REVERSE_FEE * (1 - TAX) / ECON_SHARES:.2f} "
          f"after 21% tax over economic shares, ${REVERSE_FEE * (1 - TAX) / CLASS_A:.2f} if kept at Class A; "
          f"company ${COMPANY_FEE / ECON_SHARES:.2f}")
    for label, p, y, n, ex in TIMING:
        v = package(TRGP - TRGP_DPS * ex) + n * DPS
        print(f"  close {label} (p {p}): {n} KNTK dividends, {ex} TRGP ex-dates, value at flat TRGP ${v:.2f}")

    c = cases()
    fv = fair(c)
    h = horizon()
    print(f"\nbreak values: antitrust ${c['anti']:.2f}, other ${c['other']:.2f}, blended ${c['break']:.2f}")
    for k in ("bear", "base", "bull"):
        extra = f" (closing value ${c[k]['close_value']:.2f} blended with the break)" if k == "bear" else ""
        print(f"{k}: ${c[k]['value']:.2f}, weight {c[k]['weight']:.3f}{extra}")
    print(f"weighted fair value ${fv:.2f}, {fv / PRICE - 1:+.2%}; expected horizon {h:.2f} years "
          f"({(fv / PRICE) ** (1 / h) - 1:+.1%} annualized); discounted at {RATE:.0%}: ${fv / (1 + RATE) ** h:.2f} "
          f"({fv / (1 + RATE) ** h / PRICE - 1:+.2%}); {(fv / PRICE) ** (1 / 3) - 1:+.2%} a year over the rule's 3 years")
    print(f"Own needs a price below ${fv / 1.15 ** 3:.2f}; Avoid above ${fv:.2f}")
    base = c["base"]["value"]
    for label, b in (("undiscounted", 1.0), ("discounted at 4%", (1 + RATE) ** h)):
        p_imp = (base / b - PRICE) / (base / b - c["break"] / b)
        print(f"  break odds implied by ${PRICE} against ${base:.2f} closing and ${c['break']:.2f} break, {label}: {p_imp:.1%}")
    print(f"  package plus one dividend equals the ${c['break']:.2f} break value at TRGP "
          f"${(c['break'] - DPS - CASH) / RATIO:.0f}")

    print("\nsensitivities")
    for pa, po in ((0.02, 0.01), (0.07, 0.03), (0.10, 0.05)):
        f = fair(cases(p_antitrust=pa, p_other=po))
        print(f"  break odds {pa + po:.0%}: fair value ${f:.2f} ({f / PRICE - 1:+.2%})")
    f = fair(cases(fee_share=0.0))
    print(f"  no reverse fee: ${f:.2f}")
    f = fair(cases(fee_share=REVERSE_FEE * (1 - TAX) / CLASS_A))
    print(f"  fee kept at the Class A level (${REVERSE_FEE * (1 - TAX) / CLASS_A:.2f}): ${f:.2f}")
    f = fair(cases(timing=[TIMING[0]]))
    print(f"  every close on March 31, 2027: ${f:.2f} ({f / PRICE - 1:+.2%})")
    f = fair(cases(dps=DPS_CAP_2027))
    print(f"  dividends at the $0.85 cap: ${f:.2f}")

    print("\n### Scenarios at closing (probability-weighted closing date)\n")
    print("| Case | Weight | TRGP before dividends | Value per KNTK share | vs $56.38 |")
    print("|---|---:|---:|---:|---:|")
    close = 1 - c["p_break"]
    for k, mv in (("bear", -MOVE), ("base", 0.0), ("bull", MOVE)):
        v = c[k]["close_value"] if k == "bear" else c[k]["value"]
        print(f"| {k.capitalize()} closes | {close * (0.5 if k == 'base' else 0.25):.1%} | ${TRGP * (1 + mv):.2f} | "
              f"${v:.2f} | {v / PRICE - 1:+.1%} |")
    print(f"| Breaks on antitrust | {P_ANTITRUST:.1%} | n/a | ${c['anti']:.2f} | {c['anti'] / PRICE - 1:+.1%} |")
    print(f"| Breaks otherwise | {P_OTHER:.1%} | n/a | ${c['other']:.2f} | {c['other'] / PRICE - 1:+.1%} |")
    print(f"| Bear as published | {c['bear']['weight']:.1%} | | ${c['bear']['value']:.2f} | {c['bear']['value'] / PRICE - 1:+.1%} |")
    print(f"| Fair value | | | ${fv:.2f} | {fv / PRICE - 1:+.1%} |")

    print("\n### Package value by TRGP price at closing\n")
    grid = (220, 240, 260, 280, 289.83, 300, 320, 340, 360)
    print("| TRGP at closing | " + " | ".join(f"${g:,.2f}" if g == TRGP else f"${g}" for g in grid) + " |")
    print("|---|" + "---:|" * len(grid))
    print("| Package (ex dividends) | " + " | ".join(f"${package(g):.2f}" for g in grid) + " |")
    print("| Cash share of package | " + " | ".join(f"{CASH / package(g):.0%}" for g in grid) + " |")


if __name__ == "__main__":
    main()
