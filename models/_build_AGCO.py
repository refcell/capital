#!/usr/bin/env python3
"""AGCO 2026-12-09 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/AGCO/2026-12-09/inputs.json (Q3 2026 10-Q and earnings release, the Q2 2026 and
Q4 2025 releases, the FY2025 10-K, the Q3 2026 call transcript, the StockAnalysis
consensus page and the December 8, 2026 close). Prints the bear/base/bull values that
go into call.json and the projection tables in projections/AGCO.md. The workbook itself
is rendered by `python3 -m capital.workbook AGCO 2026-12-09`.

Method (P/E on 2029 adjusted EPS, value at December 31, 2029, undiscounted):
  value per share = 2029 adjusted diluted EPS x exit P/E + dividends paid 2027-2029.
Adjusted EPS is AGCO's non-GAAP measure (excludes restructuring, PTx Trimble acquired
intangible amortization, impairments, divestiture items and discrete tax items); it is
the basis of guidance and of the S&P Global consensus.

Earnings each year:
  revenue grows at the case's rate from FY2026e of $9,900M (guidance $9.8-10.0B);
  adjusted operating income = prior year + incremental margin x change in revenue
    + one-off items (2027: +$40M carryover of cost savings, -$35M of IEEPA tariff
    refunds recognized in 2026 that do not repeat; the bear adds -$40M of LatAm
    under-absorption and European price pressure);
  adjusted net income = (adjusted operating income - below-the-line drag) x (1 - tax)
    + equity in affiliates and the noncontrolling-interest add-back.
The drag (net interest plus other expense: receivables-sale discounts, FX, pension) is
backed out of 2026 guidance: $693M of adjusted operating income (7.0% of $9.9B), a 32%
tax rate (guided 31-33%), about $52M of affiliate income and NCI add-back (9M 2026:
$32.1M + $6.7M) and adjusted EPS of $5.50 on 70.6M average diluted shares give about
$198M. 9M 2026 adjusted drag was $117M ($46.9M interest + $70.0M other).

Shares: 68.95M outstanding on October 26, 2026; no Q4 buyback assumed; buybacks at the
case's price thereafter less 0.25M shares a year issued to employees; diluted adds 0.15M.
Net debt: $2,261.7M at September 30, 2026 ($536.1M + $2,140.7M borrowings less $415.1M
cash); Q4 free cash flow of about $720M (full-year target 75-100% of adjusted net income,
9M -$380.6M) takes it to about $1,560M at year-end 2026; then net debt moves by
-FCF + dividends + buybacks. The $290.4M PTx Trimble redeemable noncontrolling interest
sits outside net debt and is added to EV.

Rows after 2029 extrapolate: revenue growth moves linearly to the case's 2036 rate,
adjusted net margin moves linearly to the case's 2036 margin, shares fall by the case's
net buyback rate, and the 2036 price is the case's terminal P/E times 2036 EPS; 2030-2035
prices interpolate geometrically between the 2029 price and 2036. 2027-2028 prices are
EPS times a P/E moving linearly from 17.8x (today's price on 2026e adjusted EPS) to the
exit P/E.
"""

PRICE = 97.66  # AGCO close 2026-12-08
SHARES_1026 = 68.9508  # M shares outstanding, 10-Q cover, October 26, 2026
DIL = 0.15  # M dilutive shares (Q3 2026: 69.5 diluted vs 69.4 basic)
ISSUE = 0.25  # M shares a year issued to employees and directors
DIV_2026 = 1.20  # $0.30 a quarter

# FY2026 estimate, common to all cases (October 29, 2026 guidance)
REV_2026 = 9900.0
EBIT_2026 = 0.070 * REV_2026
EPS_2026 = 5.50
SHARES_AVG_2026 = 70.6  # Q1 72.7, Q2 71.2, Q3 69.5, Q4 ~69.1 diluted
TAX_2026 = 0.32
AFF_2026 = 52.0
NI_2026 = EPS_2026 * SHARES_AVG_2026
DRAG_2026 = EBIT_2026 - (NI_2026 - AFF_2026) / (1 - TAX_2026)
GAAP_GAP_2026 = 0.95  # adjusted less GAAP EPS, 2026e (9M: $3.42 vs $2.59; PTx amortization ~$0.63 a year)
NET_DEBT_0930 = 536.1 + 2140.7 - 415.1
FCF_Q4_2026 = 720.0
NET_DEBT_2026 = NET_DEBT_0930 - FCF_Q4_2026 + 0.30 * SHARES_1026
RNCI = 290.4  # PTx Trimble redeemable noncontrolling interest
STREET_EPS = {2026: 5.49, 2027: 7.14}
STREET_REV = {2026: 9940.0, 2027: 10430.0}

YEARS = list(range(2027, 2037))
HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        g=[-0.03, 0.02, 0.04], inc=[0.30, 0.25, 0.25], oneoff=[40 - 35 - 40, 0, 0],
        drag=205.0, tax=[0.32, 0.32, 0.32], aff=30.0,
        buyback=100.0, bb_price=66.0, fcf_conv=0.80, dps=[1.20, 1.20, 1.20], pe=12.0,
        g_2036=0.025, nm_2036=0.048, pe_2036=10.0,
    ),
    "base": dict(
        weight=0.50,
        g=[0.03, 0.08, 0.07], inc=[0.25, 0.28, 0.28], oneoff=[40 - 35, 0, 0],
        drag=195.0, tax=[0.32, 0.32, 0.32], aff=35.0,
        buyback=250.0, bb_price=118.0, fcf_conv=0.90, dps=[1.20, 1.20, 1.20], pe=11.5,
        g_2036=0.035, nm_2036=0.068, pe_2036=11.0,
    ),
    "bull": dict(
        weight=0.20,
        g=[0.07, 0.11, 0.10], inc=[0.30, 0.32, 0.32], oneoff=[40 - 35, 0, 0],
        drag=190.0, tax=[0.31, 0.31, 0.31], aff=40.0,
        buyback=300.0, bb_price=145.0, fcf_conv=0.85, dps=[1.20, 1.20, 1.20], pe=10.0,
        g_2036=0.03, nm_2036=0.080, pe_2036=11.0,
    ),
}


def run(c):
    rows = []
    rev, ebit, nd = REV_2026, EBIT_2026, NET_DEBT_2026
    sh_end = SHARES_1026
    pe0 = PRICE / EPS_2026
    for i, y in enumerate(range(2027, HORIZON + 1)):
        new_rev = rev * (1 + c["g"][i])
        ebit = ebit + c["inc"][i] * (new_rev - rev) + c["oneoff"][i]
        rev = new_rev
        ni = (ebit - c["drag"]) * (1 - c["tax"][i]) + c["aff"]
        bb_sh = c["buyback"] / c["bb_price"]
        sh_start, sh_end = sh_end, sh_end - bb_sh + ISSUE
        sh_avg = (sh_start + sh_end) / 2 + DIL
        eps = ni / sh_avg
        fcf = c["fcf_conv"] * ni
        div = c["dps"][i] * sh_avg
        nd = nd - fcf + div + c["buyback"]
        pe = pe0 + (c["pe"] - pe0) * (i + 1) / 3
        rows.append(dict(year=y, rev=rev, g=c["g"][i], ebit=ebit, ni=ni, eps=eps, fcf=fcf,
                         shares=sh_avg, sh_end=sh_end, nd=nd, pe=pe, price=eps * pe, dps=c["dps"][i]))
    last = rows[-1]
    value = last["eps"] * c["pe"] + sum(c["dps"])
    # extrapolation 2030-2036
    g0, nm0 = last["g"], last["ni"] / last["rev"]
    net_bb = (c["buyback"] / c["bb_price"] - ISSUE) / last["sh_end"]
    rev, sh = last["rev"], last["shares"]
    ext = []
    for k, y in enumerate(range(2030, 2037), start=1):
        f = k / 7
        g = g0 + (c["g_2036"] - g0) * f
        nm = nm0 + (c["nm_2036"] - nm0) * f
        rev *= 1 + g
        sh *= 1 - net_bb
        ni = rev * nm
        ext.append(dict(year=y, rev=rev, g=g, ni=ni, eps=ni / sh, shares=sh,
                        ebit=(ni - c["aff"]) / (1 - c["tax"][-1]) + c["drag"],
                        fcf=c["fcf_conv"] * ni))
    p29, p36 = last["price"], ext[-1]["eps"] * c["pe_2036"]
    for k, r in enumerate(ext, start=1):
        r["price"] = p29 * (p36 / p29) ** (k / 7)
        r["pe"] = r["price"] / r["eps"]
    return rows, ext, value


def cagr(v, p=PRICE, yrs=3):
    return (v / p) ** (1 / yrs) - 1


def main():
    print(f"FY2026e: revenue ${REV_2026:,.0f}M, adj EBIT ${EBIT_2026:,.0f}M (7.0%), adj NI ${NI_2026:,.1f}M, "
          f"adj EPS ${EPS_2026:.2f}; implied drag ${DRAG_2026:,.0f}M; GAAP EPS about ${EPS_2026 - GAAP_GAP_2026:.2f}")
    print(f"Net debt: ${NET_DEBT_0930:,.1f}M at 2026-09-30, about ${NET_DEBT_2026:,.0f}M at year-end 2026e")
    mc = PRICE * SHARES_1026
    ev = mc + NET_DEBT_0930 + RNCI
    print(f"Market cap ${mc:,.1f}M; EV ${ev:,.1f}M (net debt ${NET_DEBT_0930:,.1f}M + PTx RNCI ${RNCI}M)")
    print(f"P/E on 2026e adj EPS {PRICE / EPS_2026:.1f}x; on consensus 2027 {PRICE / STREET_EPS[2027]:.1f}x; "
          f"EV/adj EBIT 2026e {ev / EBIT_2026:.1f}x")
    out = {}
    for name, c in CASES.items():
        rows, ext, value = run(c)
        out[name] = (rows, ext, value)
        r29 = rows[-1]
        rc = (r29["rev"] / REV_2026) ** (1 / 3) - 1
        print(f"\n== {name.upper()} (weight {c['weight']:.0%}) ==")
        for r in rows:
            print(f"  {r['year']}: rev ${r['rev']:,.0f}M ({r['g']:+.1%}), adj EBIT ${r['ebit']:,.0f}M "
                  f"({r['ebit'] / r['rev']:.1%}), adj NI ${r['ni']:,.0f}M, shares {r['shares']:.2f}M, "
                  f"adj EPS ${r['eps']:.2f}, FCF ${r['fcf']:,.0f}M, net debt ${r['nd']:,.0f}M "
                  f"({r['nd'] / (r['ebit'] + 260):.1f}x EBITDA), price ${r['price']:.2f} at {r['pe']:.1f}x")
        print(f"  revenue CAGR 2026-2029 {rc:+.1%}; 2029 adj EPS ${r29['eps']:.2f} x {c['pe']}x = "
              f"${r29['eps'] * c['pe']:.2f} + dividends ${sum(c['dps']):.2f} = ${value:.2f} ({cagr(value):+.1%} a year)")
    fv = sum(CASES[n]["weight"] * out[n][2] for n in CASES)
    print(f"\nWeighted value ${fv:.2f} ({cagr(fv):+.1%} a year from ${PRICE}); "
          f"15% a year from ${fv / 1.15 ** 3:.2f}; 0% from ${fv:.2f}")
    vals = {n: out[n][2] for n in CASES}
    for w in [(0.40, 0.45, 0.15), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)]:
        v = sum(wi * vals[n] for wi, n in zip(w, CASES))
        print(f"  weights {'/'.join(f'{x:.0%}' for x in w)}: ${v:.2f} ({cagr(v):+.1%} a year)")
    rows, _, _ = out["base"]
    b29 = rows[-1]
    for pe in (9.0, 10.0, 13.0, 15.0):
        v = b29["eps"] * pe + sum(CASES["base"]["dps"])
        print(f"  base at {pe}x: ${v:.2f} ({cagr(v):+.1%})")
    br = out["bear"][0][-1]
    for pe in (14.0, 16.0):
        v = br["eps"] * pe + sum(CASES["bear"]["dps"])
        w = 0.3 * v + 0.5 * vals["base"] + 0.2 * vals["bull"]
        print(f"  bear at {pe}x: ${v:.2f} ({cagr(v):+.1%}); weighted ${w:.2f} ({cagr(w):+.1%})")
    implied_eps = (PRICE - sum(CASES["base"]["dps"])) / CASES["base"]["pe"]
    c = CASES["base"]
    implied_ebit = (implied_eps * b29["shares"] - c["aff"]) / (1 - c["tax"][-1]) + c["drag"]
    eps10 = (PRICE * 1.10 ** 3 - sum(c["dps"])) / c["pe"]
    ebit10 = (eps10 * b29["shares"] - c["aff"]) / (1 - c["tax"][-1]) + c["drag"]
    print(f"  at a 10% required return the price needs 2029 adj EPS of ${eps10:.2f} at 11.5x: adj operating "
          f"income ${ebit10:,.0f}M, {ebit10 / b29['rev']:.1%} of base 2029 revenue")
    print(f"  price implies 2029 adj EPS of ${implied_eps:.2f} at the base 11.5x: adj operating income "
          f"${implied_ebit:,.0f}M, {implied_ebit / b29['rev']:.1%} of base 2029 revenue, "
          f"{implied_ebit / out['bear'][0][-1]['rev']:.1%} of bear revenue")
    print(f"  base 2027 vs consensus: EPS ${rows[0]['eps']:.2f} vs ${STREET_EPS[2027]}, "
          f"revenue ${rows[0]['rev']:,.0f}M vs ${STREET_REV[2027]:,.0f}M")
    # projection tables
    for name in CASES:
        rows, ext, value = out[name]
        print(f"\n### {name} projection (2036 P/E {CASES[name]['pe_2036']}x)")
        print("| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Adj. Operating Income ($M) | Adj. Net Income ($M) | FCF ($M) | FCF Yield | Adj. EPS | Stock Price | P/E | CAGR From Current |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        allr = rows + ext
        for r in allr:
            n = r["year"] - 2026
            if n not in (1, 2, 3, 5, 10):
                continue
            mcap = r["price"] * r["shares"]
            print(f"| {n} | {r['year']} | {r['rev']:,.0f} | {r['g']:+.1%} | {r['ebit']:,.0f} | {r['ni']:,.0f} | "
                  f"{r['fcf']:,.0f} | {r['fcf'] / mcap:+.1%} | {r['eps']:.2f} | ${r['price']:.2f} | {r['pe']:.1f}x | "
                  f"{cagr(r['price'], yrs=n):+.1%} |")


if __name__ == "__main__":
    main()
