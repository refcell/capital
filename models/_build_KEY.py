#!/usr/bin/env python3
"""KEY 2026-12-15 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/KEY/2026-12-15/inputs.json and sources/ (Q3 2026 earnings release, financial
supplement, presentation and 10-Q; the December 7, 2026 Goldman Sachs conference slides
and December 8 transcript; the Series D and Series E redemption notices; the StockAnalysis
consensus pages; the Federal Reserve's December 10, 2026 capital rule; and the December 14,
2026 close). Prints the bear/base/bull values that go into call.json and the projection
tables in projections/KEY.md. The workbook itself is rendered by
`python3 -m capital.workbook KEY 2026-12-15`.

Method (P/TBV on tangible book value per share, value at December 31, 2029, undiscounted):
  value per share = 2029 year-end tangible book value per share x exit P/TBV
                    + common dividends paid 2027-2029.
Tangible common equity (TCE) is Key shareholders' equity less goodwill and intangibles and
preferred stock (net of capital surplus): $13,068M at September 30, 2026, of which
accumulated other comprehensive loss (AOCI) was -$3,865M. The model runs earnings on TCE
excluding AOCI ("core TCE") so that rate marks do not move earnings, then adds an AOCI path
per case to reach reported TCE and tangible book value (TBV) per share, the basis the market
and, from 2028, the capital rules use.

Each year:
  net income to common = core ROTCE x average core TCE;
  each case's core ROTCE is set so that this net income matches the case's own revenue less
  expenses and provision (bridge(), printed below each case): 2026 PPNR of $3,154M (S&P
  Global operating income), expenses growing 2-3% (bear), 4% (base) or 3.5% (bull) a year,
  NCOs of 1.0% / 0.6% / 0.45% (bear, plus a $300M reserve build in 2027), 40bp (base) or
  35bp (bull) on loans growing 2% or 5%, a 1.5% reserve on loan growth, 22% tax and $86M of
  preferred dividends;
  core TCE(end) = core TCE(start) + net income - common dividends - buybacks x 1.01 (excise
                  tax) + share-based compensation;
  TCE(end) = core TCE(end) + AOCI(end).
Shares fall by buybacks at the case's price and rise by 4M a year issued to staff (9M 2026:
5.6M reissued, 2.2M withheld for tax). Diluted average adds 9M (Q3 2026: 1,064.3M diluted vs
1,055.0M basic).

Starting point, year-end 2026e: TCE $13,068M at September 30 plus Q4 net income to common of
about $528M (consensus Q4 EPS $0.50 on 1,055M diluted), less $216M of common dividends, less
$253M of Q4 buybacks (the $1.3B 2026 plan less $1,047M through September) at about $20.50,
plus $40M of share-based compensation, less about $12M of Series E redemption premium over
carrying value, plus an AOCI recovery of $665M as the 10-year Treasury fell from 5.29% on
September 30 to 4.86% on December 14 (Q3's -$1,511M AOCI came as the 10-year rose from a June
average of 4.47% to 5.29%; the estimate takes about 80% of that linear sensitivity because the
2-5 year curve, where most of the securities and swaps sit, moved less).

Rows after 2029 extrapolate: core ROTCE moves linearly to the case's 2036 level, dividends and
buybacks keep their 2029 share of income, buybacks are priced at TBV x exit P/TBV, AOCI keeps
pulling to par by $300M a year until zero, and the 2036 price is the case's terminal P/E times
2036 EPS; 2030-2035 prices interpolate geometrically between 2029 and 2036. 2027-2028 prices
are year-end TBV per share times a P/TBV moving linearly from today's to the exit P/TBV.
"""

PRICE = 17.59  # KEY close 2026-12-14
SHARES_0930 = 1058.176  # M common shares outstanding, September 30, 2026
TCE_0930 = 13068.0  # $M tangible common equity, September 30, 2026 (non-GAAP, company reconciliation)
AOCI_0930 = -3865.0  # $M accumulated other comprehensive income (loss), September 30, 2026
BVPS_0930 = 15.01
TBVPS_0930 = 12.35
NI_Q4 = 528.0
DIV_Q4 = 216.0
BB_Q4 = 253.0
BB_Q4_PRICE = 20.50
SBC_Q4 = 40.0
PREF_PREMIUM = 12.0
AOCI_Q4 = 665.0
PREF_DIV = 86.0  # $M a year of preferred dividends after the Series E redemption
SBC_YR = 150.0
ISSUE = 4.0  # M shares a year
DIL = 9.0
EXCISE = 0.01
STREET_EPS = {2026: 1.8868, 2027: 2.1766}
STREET_REV = {2026: 8095.85, 2027: 8694.77}  # S&P Global revenue definition (total TE revenue)
REV_2025 = 7513.0
REV_2026 = 8095.85
TAX = 0.22  # 2026 guided GAAP tax rate about 22%

SH_2026 = SHARES_0930 - BB_Q4 / BB_Q4_PRICE + 1.0
AOCI_2026 = AOCI_0930 + AOCI_Q4
TCE_2026 = TCE_0930 + NI_Q4 - DIV_Q4 - BB_Q4 * (1 + EXCISE) + SBC_Q4 - PREF_PREMIUM + AOCI_Q4
CORE_2026 = TCE_2026 - AOCI_2026
TBVPS_2026 = TCE_2026 / SH_2026
PTBV0 = PRICE / TBVPS_0930

HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        roe=[0.059, 0.089, 0.097], aoci=[-600.0, 300.0, 300.0],
        dps=[0.82, 0.82, 0.82], buyback=[0.0, 200.0, 500.0], bb_price=14.0,
        rev_g=[-0.02, 0.01, 0.03], ptbv=0.95,
        roe_2036=0.115, pe_2036=9.0,
    ),
    "base": dict(
        weight=0.50,
        roe=[0.127, 0.131, 0.133], aoci=[600.0, 600.0, 500.0],
        dps=[0.84, 0.88, 0.92], buyback=[800.0, 1000.0, 1100.0], bb_price=21.0,
        rev_g=[0.065, 0.050, 0.045], ptbv=1.40,
        roe_2036=0.135, pe_2036=10.5,
    ),
    "bull": dict(
        weight=0.20,
        roe=[0.137, 0.152, 0.163], aoci=[900.0, 800.0, 700.0],
        dps=[0.86, 0.92, 0.98], buyback=[1300.0, 1500.0, 1500.0], bb_price=24.0,
        rev_g=[0.080, 0.070, 0.060], ptbv=1.75,
        roe_2036=0.160, pe_2036=11.5,
    ),
}


def run(c):
    rows = []
    core, aoci, sh, rev = CORE_2026, AOCI_2026, SH_2026, REV_2026
    for i, y in enumerate(range(2027, HORIZON + 1)):
        bb = c["buyback"][i]
        sh_start = sh
        sh = sh - bb / c["bb_price"] + ISSUE
        sh_avg = (sh_start + sh) / 2
        div = c["dps"][i] * sh_avg
        end = core
        for _ in range(30):
            ni = c["roe"][i] * (core + end) / 2
            end = core + ni - div - bb * (1 + EXCISE) + SBC_YR
        aoci_start = aoci
        aoci = min(0.0, aoci + c["aoci"][i])
        tce = end + aoci
        avg_tce = (core + aoci_start + tce) / 2
        rev *= 1 + c["rev_g"][i]
        eps = ni / (sh_avg + DIL)
        ptbv = PTBV0 + (c["ptbv"] - PTBV0) * (i + 1) / 3
        tbvps = tce / sh
        rows.append(dict(year=y, rev=rev, g=c["rev_g"][i], ni=ni, pretax=(ni + PREF_DIV) / (1 - TAX), eps=eps,
                         shares=sh_avg + DIL, sh_end=sh, core=end, aoci=aoci, tce=tce, tbvps=tbvps,
                         core_tbvps=end / sh, core_roe=c["roe"][i], rep_roe=ni / avg_tce,
                         ptbv=ptbv, price=tbvps * ptbv, div=div, bb=bb, dps=c["dps"][i]))
        core = end
    last = rows[-1]
    value = last["tbvps"] * c["ptbv"] + sum(c["dps"])
    roe0 = c["roe"][-1]
    div_pay, bb_pay = last["div"] / last["ni"], last["bb"] / last["ni"]
    core, aoci, sh, rev, g_rev = last["core"], last["aoci"], last["sh_end"], last["rev"], last["g"]
    ext = []
    for k, y in enumerate(range(2030, 2037), start=1):
        roe = roe0 + (c["roe_2036"] - roe0) * k / 7
        ni = roe * core
        bb = bb_pay * ni
        tbv_now = (core + aoci) / sh
        sh_start = sh
        sh = sh - bb / (tbv_now * c["ptbv"]) + ISSUE
        core = core + ni * (1 - div_pay) - bb * (1 + EXCISE) + SBC_YR
        aoci = min(0.0, aoci + 300.0)
        rev *= 1 + g_rev
        sh_avg = (sh_start + sh) / 2 + DIL
        ext.append(dict(year=y, rev=rev, g=g_rev, ni=ni, pretax=(ni + PREF_DIV) / (1 - TAX), eps=ni / sh_avg,
                        shares=sh_avg, tbvps=(core + aoci) / sh, core_roe=roe, dps=div_pay * ni / sh_avg))
    p29, p36 = last["price"], ext[-1]["eps"] * c["pe_2036"]
    for k, r in enumerate(ext, start=1):
        r["price"] = p29 * (p36 / p29) ** (k / 7)
        r["pe"] = r["price"] / r["eps"]
        r["ptbv"] = r["price"] / r["tbvps"]
    for r in rows:
        r["pe"] = r["price"] / r["eps"]
    return rows, ext, value


PPNR_2026 = 3153.6  # $M S&P Global 2026 operating income (PPNR), stockanalysis-forecast-data-2026-12-16.txt
LOANS_0930 = 112993.0  # $M period-end loans, September 30, 2026
BRIDGE = {  # expense growth, NCO rate, extra reserve build ($M), loan growth, per year 2027-2029
    "bear": dict(exp_g=[0.02, 0.02, 0.03], nco=[0.010, 0.006, 0.0045], build=[300.0, 0.0, 0.0], loan_g=0.02),
    "base": dict(exp_g=[0.04, 0.04, 0.04], nco=[0.004, 0.004, 0.004], build=[0.0, 0.0, 0.0], loan_g=0.05),
    "bull": dict(exp_g=[0.035, 0.035, 0.035], nco=[0.0035, 0.0035, 0.0035], build=[0.0, 0.0, 0.0], loan_g=0.05),
}


def bridge(name, rows):
    """Net income to common implied by the case's revenue, expenses and provision, against the ROTCE path."""
    b = BRIDGE[name]
    exp, loans, out = REV_2026 - PPNR_2026, LOANS_0930 * 1.0125, []
    for i, r in enumerate(rows):
        exp *= 1 + b["exp_g"][i]
        prev, loans = loans, loans * (1 + b["loan_g"])
        prov = b["nco"][i] * (prev + loans) / 2 + 0.015 * (loans - prev) + b["build"][i]
        ni = (r["rev"] - exp - prov) * (1 - TAX) - PREF_DIV
        out.append((r["year"], r["rev"] - exp, prov, ni, r["ni"]))
    return out


def cagr(v, p=PRICE, yrs=3):
    return (v / p) ** (1 / yrs) - 1 if v > 0 else float("nan")


def main():
    mc = PRICE * SHARES_0930
    print(f"Market cap ${mc:,.0f}M at ${PRICE} on {SHARES_0930:,.1f}M shares; P/B {PRICE / BVPS_0930:.2f}x, "
          f"P/TBV {PTBV0:.3f}x, P/TBV ex-AOCI {PRICE / ((TCE_0930 - AOCI_0930) / SHARES_0930):.3f}x "
          f"(core TBV ${(TCE_0930 - AOCI_0930) / SHARES_0930:.2f})")
    print(f"P/E on consensus 2026 {PRICE / STREET_EPS[2026]:.1f}x, 2027 {PRICE / STREET_EPS[2027]:.1f}x; "
          f"dividend yield {0.82 / PRICE:.1%}")
    print(f"Year-end 2026e: TCE ${TCE_2026:,.0f}M (AOCI ${AOCI_2026:,.0f}M, core ${CORE_2026:,.0f}M), "
          f"{SH_2026:,.1f}M shares, TBV ${TBVPS_2026:.2f}, core TBV ${CORE_2026 / SH_2026:.2f}")
    out = {}
    for name, c in CASES.items():
        rows, ext, value = run(c)
        out[name] = (rows, ext, value)
        r29 = rows[-1]
        print(f"\n== {name.upper()} (weight {c['weight']:.0%}) ==")
        for r in rows:
            print(f"  {r['year']}: NI ${r['ni']:,.0f}M (core ROTCE {r['core_roe']:.1%}, reported {r['rep_roe']:.1%}), "
                  f"EPS ${r['eps']:.2f}, div ${r['div']:,.0f}M, buyback ${r['bb']:,.0f}M, shares {r['sh_end']:,.1f}M, "
                  f"AOCI ${r['aoci']:,.0f}M, TBV ${r['tbvps']:.2f} (core ${r['core_tbvps']:.2f}), "
                  f"price ${r['price']:.2f} at {r['ptbv']:.2f}x ({r['pe']:.1f}x EPS)")
        print(f"  2029 TBV ${r29['tbvps']:.2f} x {c['ptbv']}x = ${r29['tbvps'] * c['ptbv']:.2f} + dividends "
              f"${sum(c['dps']):.2f} = ${value:.2f} ({cagr(value):+.1%} a year); exit P/E on 2029 EPS "
              f"{r29['tbvps'] * c['ptbv'] / r29['eps']:.1f}x; revenue CAGR {(r29['rev'] / REV_2026) ** (1 / 3) - 1:+.1%}")
        for y, ppnr, prov, ni_b, ni_m in bridge(name, rows):
            print(f"  bridge {y}: PPNR ${ppnr:,.0f}M - provision ${prov:,.0f}M -> NI to common ${ni_b:,.0f}M "
                  f"vs ROTCE path ${ni_m:,.0f}M ({ni_m / ni_b - 1:+.1%})")
    fv = sum(CASES[n]["weight"] * out[n][2] for n in CASES)
    print(f"\nWeighted value ${fv:.2f} ({cagr(fv):+.1%} a year from ${PRICE}); "
          f"15% a year from ${fv / 1.15 ** 3:.2f}; 0% from ${fv:.2f}")
    vals = {n: out[n][2] for n in CASES}
    for w in [(0.40, 0.45, 0.15), (0.35, 0.45, 0.20), (0.25, 0.50, 0.25), (0.50, 0.40, 0.10)]:
        v = sum(wi * vals[n] for wi, n in zip(w, CASES))
        print(f"  weights {'/'.join(f'{x:.0%}' for x in w)}: ${v:.2f} ({cagr(v):+.1%} a year)")
    b29 = out["base"][0][-1]
    for pt in (1.10, 1.20, 1.30, 1.50, 1.65):
        v = b29["tbvps"] * pt + sum(CASES["base"]["dps"])
        print(f"  base at {pt}x TBV: ${v:.2f} ({cagr(v):+.1%})")
    slow = dict(CASES["base"], aoci=[300.0, 300.0, 300.0])
    v = run(slow)[2]
    print(f"  base with AOCI recovering $300M a year: ${v:.2f} ({cagr(v):+.1%}); weighted "
          f"${sum(CASES[n]['weight'] * (v if n == 'base' else vals[n]) for n in CASES):.2f}")
    core29 = b29["core_tbvps"]
    print(f"  base exit on tangible book before AOCI: {b29['tbvps'] * CASES['base']['ptbv'] / core29:.2f}x "
          f"(today {PRICE / ((TCE_0930 - AOCI_0930) / SHARES_0930):.2f}x)")
    v = core29 * 1.20 + sum(CASES["base"]["dps"])
    print(f"  base at 1.20x tangible book before AOCI: ${v:.2f}; weighted "
          f"${sum(CASES[n]['weight'] * (v if n == 'base' else vals[n]) for n in CASES):.2f}")
    implied = (PRICE - sum(CASES["base"]["dps"])) / b29["tbvps"]
    print(f"  at no required return the price implies {implied:.2f}x base 2029 TBV")
    implied10 = (PRICE * 1.10 ** 3 - sum(CASES["base"]["dps"])) / b29["tbvps"]
    print(f"  at a 10% required return the price implies {implied10:.2f}x base 2029 TBV")
    print(f"  base 2027 EPS ${out['base'][0][0]['eps']:.2f} vs consensus ${STREET_EPS[2027]:.2f}; "
          f"bear ${out['bear'][0][0]['eps']:.2f}, bull ${out['bull'][0][0]['eps']:.2f}")
    for name in CASES:
        rows, ext, value = out[name]
        print(f"\n### {name} projection (2036 P/E {CASES[name]['pe_2036']}x)")
        print("| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | "
              "Dividend Yield | EPS | TBV/Share | Stock Price | P/E | P/TBV | CAGR From Current |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for r in rows + ext:
            n = r["year"] - 2026
            if n not in (1, 2, 3, 5, 10):
                continue
            print(f"| {n} | {r['year']} | {r['rev']:,.0f} | {r['g']:+.1%} | {r['pretax']:,.0f} | {r['ni']:,.0f} | "
                  f"{r['dps'] / r['price']:.1%} | {r['eps']:.2f} | ${r['tbvps']:.2f} | ${r['price']:.2f} | "
                  f"{r['pe']:.1f}x | {r['ptbv']:.2f}x | {cagr(r['price'], yrs=n):+.1%} |")


if __name__ == "__main__":
    main()
