#!/usr/bin/env python3
"""AGO 2026-12-11 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/AGO/2026-12-11/inputs.json and sources/ (Q3 2026 earnings release, financial
supplement and 10-Q, the December 31, 2025 financial supplement, the Q3 2026 call
transcript, the StockAnalysis consensus page and the December 10, 2026 close). Prints
the bear/base/bull values that go into call.json and the projection tables in
projections/AGO.md. The workbook itself is rendered by
`python3 -m capital.workbook AGO 2026-12-11`.

Method (P/B on adjusted operating shareholders' equity, value at December 31, 2029,
undiscounted):
  value per share = 2029 year-end adjusted operating equity per share x exit P/B
                    + dividends paid 2027-2029.
Adjusted operating shareholders' equity (AOE) is GAAP equity attributable to AGL without
the unrealized gains and losses on the investment portfolio in AOCI, the non-credit fair
value of credit derivatives and CCS, and the Assured Life Re hedge marks. It was $5,802M,
$131.99 a share, at September 30, 2026 against GAAP equity of $5,403M ($122.91). The
company's own valuation measure, adjusted book value (ABV, $192.60), adds deferred
premium revenue net of expected losses; it is used as a cross-check, not as the base.

Equity each year:
  adjusted operating income (AOI) = core adjusted operating ROE x average AOE
                                    - after-tax credit losses beyond the run rate (bear);
  AOE(end) = AOE(start) + AOI - dividends - buybacks + share-based compensation.
Shares fall by buybacks at the case's price and rise by 0.30M a year issued to staff
(9M 2026: 0.33M). Diluted average adds 0.30M (Q3 2026: 44.3M diluted vs 44.0M basic).

Starting point, year-end 2026e: AOE $5,802M at September 30 plus Q4 AOI of about $80M
(consensus FY2026 $7.49 less 9M $5.68 = $1.81 on 44.2M diluted shares), less $17M of
dividends, plus $5M of share-based compensation, no Q4 buyback (none through November 4).

Rows after 2029 extrapolate: ROE moves linearly to the case's 2036 ROE and the 2036 price is the case's terminal P/E times 2036 adjusted EPS; 2030-2035
prices interpolate geometrically between the 2029 price and 2036.
After 2029 dividends and buybacks keep the case's 2029 share of AOI, and buybacks are
priced at that year's AOE per share times the case's exit P/B. 2027-2028 prices are
year-end AOE per share times a P/B moving linearly from today's 0.497x to the exit P/B.
"""

PRICE = 65.66  # AGO close 2026-12-10
SHARES_0930 = 43.956811  # M shares outstanding, September 30, 2026 (10-Q equity statement)
AOE_0930 = 5802.0  # $M adjusted operating shareholders' equity, September 30, 2026
GAAP_BV_PS = 122.91
ABV_PS = 192.60
AOI_Q4 = 80.0
DIV_Q4 = 17.0
SBC = 5.0  # Q4 2026; 20/yr after
SBC_YR = 20.0
ISSUE = 0.30  # M shares a year
DIL = 0.30
DPS_2026 = 1.52  # $0.38 a quarter
STREET_EPS = {2026: 7.49, 2027: 7.27}
STREET_REV = {2026: 894.58, 2027: 878.89}  # S&P Global revenue definition
REV_2026 = 894.58
TAX = 0.15  # adjusted operating effective tax rate, 2025 about 17%; 9M 2026 7.4% (one-offs)
OCF_CONV = 0.90  # operating cash flow / AOI; TTM OCF $361M

AOE_2026 = AOE_0930 + AOI_Q4 - DIV_Q4 + SBC
SH_2026 = SHARES_0930
AOE_PS_2026 = AOE_2026 / SH_2026
PB0 = PRICE / (AOE_0930 / SHARES_0930)

HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        roe=[0.050, 0.050, 0.052], loss=[250.0, 200.0, 0.0],
        dps=[1.52, 1.52, 1.52], buyback=[0.0, 0.0, 40.0], bb_price=55.0,
        rev_g=[-0.04, 0.00, 0.02], pb=0.38,
        roe_2036=0.055, pe_2036=8.0,
    ),
    "base": dict(
        weight=0.50,
        roe=[0.054, 0.059, 0.064], loss=[0.0, 0.0, 0.0],
        dps=[1.64, 1.76, 1.88], buyback=[150.0, 150.0, 150.0], bb_price=72.0,
        rev_g=[0.00, 0.04, 0.04], pb=0.58,
        roe_2036=0.068, pe_2036=9.0,
    ),
    "bull": dict(
        weight=0.20,
        roe=[0.062, 0.072, 0.080], loss=[0.0, 0.0, 0.0],
        dps=[1.68, 1.84, 2.04], buyback=[250.0, 350.0, 350.0], bb_price=85.0,
        rev_g=[0.04, 0.08, 0.07], pb=0.68,
        roe_2036=0.085, pe_2036=10.0,
    ),
}


def run(c):
    rows = []
    aoe, sh, rev = AOE_2026, SH_2026, REV_2026
    for i, y in enumerate(range(2027, HORIZON + 1)):
        bb = c["buyback"][i]
        sh_start = sh
        sh = sh - bb / c["bb_price"] + ISSUE
        sh_avg = (sh_start + sh) / 2 + DIL
        div = c["dps"][i] * (sh_start + sh) / 2
        # ROE on average equity: solve AOI = roe x (aoe + aoe_end) / 2 approximately
        aoe_end_guess = aoe
        for _ in range(20):
            core = c["roe"][i] * (aoe + aoe_end_guess) / 2
            aoi = core - c["loss"][i]
            aoe_end_guess = aoe + aoi - div - bb + SBC_YR
        aoe_end = aoe_end_guess
        rev = rev * (1 + c["rev_g"][i])
        eps = aoi / sh_avg
        pb = PB0 + (c["pb"] - PB0) * (i + 1) / 3
        bvps = aoe_end / sh
        rows.append(dict(year=y, rev=rev, g=c["rev_g"][i], aoi=aoi, pretax=aoi / (1 - TAX), eps=eps,
                         fcf=OCF_CONV * aoi, shares=sh_avg, sh_end=sh, aoe=aoe_end, bvps=bvps,
                         roe=aoi / ((aoe + aoe_end) / 2), pb=pb, price=bvps * pb, div=div, bb=bb,
                         dps=c["dps"][i]))
        aoe = aoe_end
    last = rows[-1]
    value = last["bvps"] * c["pb"] + sum(c["dps"])
    # extrapolation 2030-2036
    roe0 = last["roe"]
    div_pay, bb_pay = last["div"] / last["aoi"], last["bb"] / last["aoi"]
    aoe, sh, rev = last["aoe"], last["sh_end"], last["rev"]
    g_rev = last["g"]
    ext = []
    for k, y in enumerate(range(2030, 2037), start=1):
        roe = roe0 + (c["roe_2036"] - roe0) * k / 7
        aoi = roe * aoe
        bb = bb_pay * aoi
        sh_start = sh
        sh = sh - bb / (aoe / sh * c["pb"]) + ISSUE  # buybacks at book x the case's exit P/B
        aoe = aoe + aoi * (1 - div_pay) - bb + SBC_YR
        rev *= 1 + g_rev
        sh_avg = (sh_start + sh) / 2 + DIL
        ext.append(dict(year=y, rev=rev, g=g_rev, aoi=aoi, pretax=aoi / (1 - TAX), eps=aoi / sh_avg,
                        fcf=OCF_CONV * aoi, shares=sh_avg, bvps=aoe / sh, roe=roe))
    p29, p36 = last["price"], ext[-1]["eps"] * c["pe_2036"]
    for k, r in enumerate(ext, start=1):
        r["price"] = p29 * (p36 / p29) ** (k / 7)
        r["pe"] = r["price"] / r["eps"]
        r["pb"] = r["price"] / r["bvps"]
    for r in rows:
        r["pe"] = r["price"] / r["eps"]
    return rows, ext, value


def cagr(v, p=PRICE, yrs=3):
    return (v / p) ** (1 / yrs) - 1 if v > 0 else float("nan")


def main():
    mc = PRICE * SHARES_0930
    print(f"Market cap ${mc:,.1f}M at ${PRICE}; P/B GAAP {PRICE / GAAP_BV_PS:.3f}x, "
          f"P/adjusted operating BV {PB0:.3f}x, P/ABV {PRICE / ABV_PS:.3f}x")
    print(f"P/E on consensus 2026 {PRICE / STREET_EPS[2026]:.1f}x, 2027 {PRICE / STREET_EPS[2027]:.1f}x")
    print(f"Year-end 2026e AOE ${AOE_2026:,.0f}M, {SH_2026:.2f}M shares, ${AOE_PS_2026:.2f} a share")
    out = {}
    for name, c in CASES.items():
        rows, ext, value = run(c)
        out[name] = (rows, ext, value)
        r29 = rows[-1]
        print(f"\n== {name.upper()} (weight {c['weight']:.0%}) ==")
        for r in rows:
            print(f"  {r['year']}: AOI ${r['aoi']:,.0f}M (ROE {r['roe']:.1%}), EPS ${r['eps']:.2f}, "
                  f"div ${r['div']:,.0f}M, buyback ${r['bb']:,.0f}M, shares {r['sh_end']:.2f}M, "
                  f"AOE ${r['aoe']:,.0f}M = ${r['bvps']:.2f}/sh, price ${r['price']:.2f} at {r['pb']:.3f}x "
                  f"({r['pe']:.1f}x EPS)")
        print(f"  2029 AOE/share ${r29['bvps']:.2f} x {c['pb']}x = ${r29['bvps'] * c['pb']:.2f} + dividends "
              f"${sum(c['dps']):.2f} = ${value:.2f} ({cagr(value):+.1%} a year); "
              f"revenue CAGR {(r29['rev'] / REV_2026) ** (1 / 3) - 1:+.1%}")
    fv = sum(CASES[n]["weight"] * out[n][2] for n in CASES)
    print(f"\nWeighted value ${fv:.2f} ({cagr(fv):+.1%} a year from ${PRICE}); "
          f"15% a year from ${fv / 1.15 ** 3:.2f}; 0% from ${fv:.2f}")
    vals = {n: out[n][2] for n in CASES}
    for w in [(0.40, 0.45, 0.15), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)]:
        v = sum(wi * vals[n] for wi, n in zip(w, CASES))
        print(f"  weights {'/'.join(f'{x:.0%}' for x in w)}: ${v:.2f} ({cagr(v):+.1%} a year)")
    b29 = out["base"][0][-1]
    for pb in (0.45, 0.50, 0.66, 0.75):
        v = b29["bvps"] * pb + sum(CASES["base"]["dps"])
        print(f"  base at {pb}x: ${v:.2f} ({cagr(v):+.1%})")
    implied = (PRICE - sum(CASES["base"]["dps"])) / b29["bvps"]
    print(f"  at no required return the price implies {implied:.3f}x base 2029 AOE/share")
    implied10 = (PRICE * 1.10 ** 3 - sum(CASES["base"]["dps"])) / b29["bvps"]
    print(f"  at a 10% required return the price implies {implied10:.3f}x base 2029 AOE/share")
    print(f"  base 2027 EPS ${out['base'][0][0]['eps']:.2f} vs consensus ${STREET_EPS[2027]}")
    print(f"  ABV cross-check: 2029 base value / today's ABV {vals['base'] / ABV_PS:.2f}x")
    for name in CASES:
        rows, ext, value = out[name]
        print(f"\n### {name} projection (2036 P/E {CASES[name]['pe_2036']}x)")
        print("| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Pre-Tax Operating Income ($M) | "
              "Adj. Operating Income ($M) | Operating Cash Flow ($M) | FCF Yield | Adj. EPS | Adj. Op. BV/Share | "
              "Stock Price | P/E | P/B (Adj. Op.) | CAGR From Current |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for r in rows + ext:
            n = r["year"] - 2026
            if n not in (1, 2, 3, 5, 10):
                continue
            mcap = r["price"] * r["shares"]
            print(f"| {n} | {r['year']} | {r['rev']:,.0f} | {r['g']:+.1%} | {r['pretax']:,.0f} | {r['aoi']:,.0f} | "
                  f"{r['fcf']:,.0f} | {r['fcf'] / mcap:+.1%} | {r['eps']:.2f} | ${r['bvps']:.2f} | "
                  f"${r['price']:.2f} | {r['pe']:.1f}x | {r['pb']:.2f}x | {cagr(r['price'], yrs=n):+.1%} |")


if __name__ == "__main__":
    main()
