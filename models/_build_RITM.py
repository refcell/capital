#!/usr/bin/env python3
"""RITM 2026-12-17 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/RITM/2026-12-17/inputs.json and sources/ (the Q3 2026 earnings release and 10-Q, the
FY2025, FY2023 and FY2020 10-K excerpts, the Q3 2026 call transcript, the December 17,
2026 dividend declaration, the StockAnalysis consensus and peer pages, the Treasury yields
to December 14 and the December 16 close). Prints the bear/base/bull values that go into
call.json and the projection tables in projections/RITM.md. The workbook itself is
rendered by `python3 -m capital.workbook RITM 2026-12-17`.

Method (P/B on common book value, value at December 31, 2029, undiscounted):
  value per share = 2029 year-end common book value per share x exit P/B
                    + common dividends paid 2027-2029.
Common book is total equity less preferred stock (carrying value) and non-controlling
interests, the company's own definition: $6,987.1M, $12.51 a share, at September 30, 2026.
Tangible common book (less $316.6M of goodwill and $344.2M of intangibles) is $11.33.

Each year:
  net income to common = GAAP ROE x average common equity. The ROE is all-in GAAP: it
  includes MSR and hedge marks, real-estate depreciation, deferred taxes and preferred
  dividends ($167M a year after the Series D reset to 10.903% on November 15, 2026), the
  items management's "earnings available for distribution" (EAD) leaves out. Reference
  points: GAAP ROE on average common equity was about 14% in 2021, 16% in 2022, 9% in 2023,
  14% in 2024, 8% in 2025 and about 5% in 2026e; book value per share plus dividends
  returned about 9.5% a year from December 2022 ($12.00) to September 2026 ($12.51).
  common equity(end) = common equity(start) + net income - common dividends - buybacks
                       + $40M a year of share-based compensation.
Shares rise by 3M a year issued to staff (2.5M in the nine months to September 2026) and
fall by buybacks at the case's price. Diluted average adds 14M (Q3 2026: 572.8M diluted
vs 558.4M basic).

Starting point, year-end 2026e: common equity of $6,987.1M at September 30 plus Q4 GAAP
income to common before rate marks of about $227M (consensus Q4 EAD $0.664 on 572.8M
diluted shares = $380M, less about $86M of depreciation and amortization, $27M of
transaction and other costs and $40M of deferred taxes, the Q3 run rate of those
items excluding the mark-driven deferred tax), less $139.6M of dividends, plus $10M of
share-based compensation, less a rate mark of $214M after tax. The mark uses the 10-Q's
parallel-shift table (-25bp: -$234.4M, -50bp: -$488.4M pre-tax) at an effective -30bp,
the average of the 2-year's -16bp and the 10-year's -43bp moves from September 30 to
December 14, interpolated to -$285M pre-tax and taxed at 25% (the MSRs sit in taxable
subsidiaries). This is an estimate: management said on October 23 that book was "roughly
unchanged" quarter to date, and at the full -43bp the after-tax mark is about -$313M.

Rows after 2029 extrapolate: ROE moves linearly to the case's 2036 ROE, dividends keep their
2029 share of income (capped at 100%), buybacks stop, and the 2036 price is the case's
terminal P/E times 2036 GAAP EPS; 2030-2035 prices interpolate geometrically between 2029
and 2036. 2027-2028 prices are year-end book per share times a P/B moving linearly from
today's 0.632x (on year-end 2026e book) to the exit P/B.
"""

PRICE = 7.77  # RITM close 2026-12-16
SHARES_0930 = 558.407031  # M common shares, September 30, 2026 (unchanged at October 28)
CE_0930 = 6987.147  # $M equity attributable to common stock, September 30, 2026
BVPS_0930 = 12.51
GOODWILL = 316.643
INTANGIBLES = 344.199
PREF_DIV = 167.0  # $M a year: Q4 2026 declared $41.8M (A $2.74M, B $7.24M, C $9.54M, D $12.68M, E $4.16M, F $5.47M)
Q4_CORE = 227.0  # $M Q4 2026e GAAP income to common before rate marks
Q4_MARK_PRETAX = -285.2  # $M, 10-Q sensitivity at an effective -30bp
Q4_MARK_FULL_PRETAX = -417.3  # $M at the 10-year's full -43bp
MARK_TAX = 0.25
DIV_Q4 = 139.6
SBC_Q4 = 10.0
SBC_YR = 40.0
ISSUE = 3.0  # M shares a year
DIL = 14.0
TAX = 0.20  # for the pre-tax column only: (income to common + preferred dividends) / (1 - 20%)
STREET_EAD = {2026: 2.3233, 2027: 2.3299}  # S&P Global normalized EPS = EAD, 11 estimates for 2026
STREET_REV = {2026: 6147.99, 2027: 6360.12}  # S&P Global revenue definition
REV_2026 = 6147.99
EAD_9M_2026 = 0.51 + 0.60 + 0.55
GAAP_EPS_9M_2026 = 0.54
DILUTED_Q3 = 572.817609

Q4_MARK = Q4_MARK_PRETAX * (1 - MARK_TAX)
CE_2026 = CE_0930 + Q4_CORE + Q4_MARK - DIV_Q4 + SBC_Q4
SH_2026 = SHARES_0930 + ISSUE / 4
BVPS_2026 = CE_2026 / SH_2026
PB0 = PRICE / BVPS_2026
HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        # 2027: a 2020-style year. A recession pulls mortgage rates down about 100bp (the
        # 10-Q table gives about -$0.98B pre-tax at -100bp by extension, about -$0.73B after
        # tax), RTL, non-QM and consumer-loan losses rise, and Elecor writes down
        # San Francisco office; core earnings of about $0.5B do not cover it.
        roe=[-0.060, 0.030, 0.050],
        dps=[0.70, 0.60, 0.60],  # cut to $0.15 a quarter from Q2 2027 (2020: $0.50 to $0.05)
        buyback=[0.0, 0.0, 0.0], bb_price=6.0,
        rev_g=[-0.08, -0.02, 0.02], pb=0.45,
        roe_2036=0.060, pe_2036=6.0,
    ),
    "base": dict(
        weight=0.50,
        # Origination volumes stay low (October about 25% below September), the MSR book
        # earns its run-off, $125M of Newrez savings arrive 2027-2028, AUM grows toward the
        # $75-80B goal for 2028, Elecor leases up slowly; GAAP ROE returns to the 2022-2026
        # economic-return average of about 9.5%.
        roe=[0.085, 0.095, 0.100],
        dps=[1.00, 1.00, 1.00],
        buyback=[0.0, 0.0, 0.0], bb_price=9.0,
        rev_g=[0.035, 0.04, 0.04], pb=0.75,
        roe_2036=0.105, pe_2036=8.0,
    ),
    "bull": dict(
        weight=0.20,
        # Rates stay high so the MSR and $15B of escrow earn more, savings land early,
        # asset management fee earnings scale with AUM past $75B, and San Francisco office
        # leases up; GAAP ROE climbs to 2024's level.
        roe=[0.110, 0.120, 0.130],
        dps=[1.00, 1.00, 1.10],
        buyback=[0.0, 100.0, 100.0], bb_price=11.0,
        rev_g=[0.06, 0.07, 0.07], pb=0.95,
        roe_2036=0.125, pe_2036=9.0,
    ),
}


def run(c):
    rows = []
    ce, sh, rev = CE_2026, SH_2026, REV_2026
    for i, y in enumerate(range(2027, HORIZON + 1)):
        bb = c["buyback"][i]
        sh_start = sh
        sh = sh - bb / c["bb_price"] + ISSUE
        sh_avg = (sh_start + sh) / 2 + DIL
        div = c["dps"][i] * (sh_start + sh) / 2
        end = ce
        for _ in range(30):
            ni = c["roe"][i] * (ce + end) / 2
            end = ce + ni - div - bb + SBC_YR
        rev *= 1 + c["rev_g"][i]
        bvps = end / sh
        pb = PB0 + (c["pb"] - PB0) * (i + 1) / 3
        rows.append(dict(year=y, rev=rev, g=c["rev_g"][i], ni=ni, pretax=(ni + PREF_DIV) / (1 - TAX),
                         eps=ni / sh_avg, shares=sh_avg, sh_end=sh, ce=end, bvps=bvps,
                         roe=ni / ((ce + end) / 2), pb=pb, price=bvps * pb, div=div, bb=bb,
                         dps=c["dps"][i]))
        ce = end
    last = rows[-1]
    value = last["bvps"] * c["pb"] + sum(c["dps"])
    roe0 = last["roe"]
    pay = min(1.0, last["div"] / last["ni"]) if last["ni"] > 0 else 1.0
    ce, sh, rev, g = last["ce"], last["sh_end"], last["rev"], last["g"]
    ext = []
    for k, y in enumerate(range(2030, 2037), start=1):
        roe = roe0 + (c["roe_2036"] - roe0) * k / 7
        ni = roe * ce
        sh_start = sh
        sh = sh + ISSUE
        ce = ce + ni * (1 - pay) + SBC_YR
        rev *= 1 + g
        sh_avg = (sh_start + sh) / 2 + DIL
        ext.append(dict(year=y, rev=rev, g=g, ni=ni, pretax=(ni + PREF_DIV) / (1 - TAX), eps=ni / sh_avg,
                        shares=sh_avg, bvps=ce / sh, roe=roe, dps=ni * pay / sh))
    p29, p36 = last["price"], ext[-1]["eps"] * c["pe_2036"]
    for k, r in enumerate(ext, start=1):
        r["price"] = p29 * (p36 / p29) ** (k / 7)
        r["pe"] = r["price"] / r["eps"]
        r["pb"] = r["price"] / r["bvps"]
    for r in rows:
        r["pe"] = r["price"] / r["eps"] if r["eps"] > 0 else float("nan")
    return rows, ext, value


def cagr(v, p=PRICE, yrs=3):
    return (v / p) ** (1 / yrs) - 1 if v > 0 else float("nan")


def main():
    mc = PRICE * SHARES_0930
    tbv = (CE_0930 - GOODWILL - INTANGIBLES) / SHARES_0930
    print(f"Market cap ${mc:,.1f}M at ${PRICE}; P/B {PRICE / BVPS_0930:.3f}x on September book ${BVPS_0930}, "
          f"P/TBV {PRICE / tbv:.3f}x on ${tbv:.2f}; dividend yield {1.00 / PRICE:.1%}")
    print(f"P/EAD on consensus 2026 {PRICE / STREET_EAD[2026]:.2f}x, 2027 {PRICE / STREET_EAD[2027]:.2f}x; "
          f"implied Q4 2026 EAD ${STREET_EAD[2026] - EAD_9M_2026:.2f}")
    q4_gaap = (Q4_CORE + Q4_MARK) / DILUTED_Q3
    print(f"Q4 2026e: core ${Q4_CORE:.0f}M, rate mark ${Q4_MARK:,.0f}M after tax "
          f"(${Q4_MARK / SHARES_0930:.2f}/sh; full -43bp ${Q4_MARK_FULL_PRETAX * (1 - MARK_TAX) / SHARES_0930:.2f}/sh); "
          f"Q4 GAAP EPS ${q4_gaap:.2f}, FY2026 GAAP EPS ${GAAP_EPS_9M_2026 + q4_gaap:.2f}")
    print(f"Year-end 2026e common equity ${CE_2026:,.1f}M, {SH_2026:.2f}M shares, ${BVPS_2026:.2f} a share; "
          f"price/book {PB0:.3f}x")
    full = CE_0930 + Q4_CORE + Q4_MARK_FULL_PRETAX * (1 - MARK_TAX) - DIV_Q4 + SBC_Q4
    print(f"  with the full -43bp mark: ${full / SH_2026:.2f} a share")
    out = {}
    for name, c in CASES.items():
        rows, ext, value = run(c)
        out[name] = (rows, ext, value)
        r29 = rows[-1]
        print(f"\n== {name.upper()} (weight {c['weight']:.0%}) ==")
        for r in rows:
            print(f"  {r['year']}: NI to common ${r['ni']:,.0f}M (ROE {r['roe']:.1%}), EPS ${r['eps']:.2f}, "
                  f"div ${r['div']:,.0f}M (${r['dps']:.2f}), buyback ${r['bb']:,.0f}M, shares {r['sh_end']:.1f}M, "
                  f"book ${r['ce']:,.0f}M = ${r['bvps']:.2f}/sh, price ${r['price']:.2f} at {r['pb']:.3f}x")
        print(f"  2029 book/share ${r29['bvps']:.2f} x {c['pb']}x = ${r29['bvps'] * c['pb']:.2f} + dividends "
              f"${sum(c['dps']):.2f} = ${value:.2f} ({cagr(value):+.1%} a year); 2029 EPS ${r29['eps']:.2f}, "
              f"implied exit P/E {r29['bvps'] * c['pb'] / r29['eps']:.1f}x; revenue CAGR "
              f"{(r29['rev'] / REV_2026) ** (1 / 3) - 1:+.1%}")
    fv = sum(CASES[n]["weight"] * out[n][2] for n in CASES)
    print(f"\nWeighted value ${fv:.2f} ({cagr(fv):+.1%} a year from ${PRICE}); "
          f"15% a year from ${fv / 1.15 ** 3:.2f}; 0% from ${fv:.2f}; at $8.05 (Dec 17) {cagr(fv, 8.05):+.1%}")
    vals = {n: out[n][2] for n in CASES}
    for w in [(0.35, 0.45, 0.20), (0.25, 0.55, 0.20), (0.25, 0.50, 0.25), (0.40, 0.45, 0.15)]:
        v = sum(wi * vals[n] for wi, n in zip(w, CASES))
        print(f"  weights {'/'.join(f'{x:.0%}' for x in w)}: ${v:.2f} ({cagr(v):+.1%} a year)")
    b29 = out["base"][0][-1]
    for pb in (0.632, 0.65, 0.70, 0.80, 0.86):
        v = b29["bvps"] * pb + sum(CASES["base"]["dps"])
        print(f"  base at {pb}x: ${v:.2f} ({cagr(v):+.1%})")
    for d in (0.0, 0.10):
        implied = (PRICE * (1 + d) ** 3 - sum(CASES["base"]["dps"])) / b29["bvps"]
        print(f"  at a {d:.0%} required return the price implies {implied:.3f}x base 2029 book")
    # Gordon: P/B = (ROE - g) / (k - g)
    for k in (0.12, 0.13, 0.14):
        g = 0.015
        print(f"  cost of equity {k:.0%}, g {g:.1%}: today's {PB0:.3f}x implies ROE {PB0 * (k - g) + g:.1%}; "
              f"base exit 0.75x needs ROE {0.75 * (k - g) + g:.1%}")
    gap = STREET_EAD[2027] - out["base"][0][0]["eps"]
    print(f"  base 2027 GAAP EPS ${out['base'][0][0]['eps']:.2f} vs consensus EAD ${STREET_EAD[2027]:.2f} "
          f"(gap ${gap:.2f}: depreciation, deferred taxes, marks, deal costs)")
    for name in CASES:
        rows, ext, value = out[name]
        print(f"\n### {name} projection (2036 P/E {CASES[name]['pe_2036']}x)")
        print("| Years Out | Year | Revenue ($M) | Revenue Growth YoY | Pre-Tax Income ($M) | Net Income to Common ($M) | "
              "Earnings Yield | GAAP EPS | Dividend / Share | Book / Share | Stock Price | P/E | P/B | CAGR From Current |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for r in rows + ext:
            n = r["year"] - 2026
            if n not in (1, 2, 3, 5, 10):
                continue
            mcap = r["price"] * r["shares"]
            pe = f"{r['pe']:.1f}x" if r["pe"] == r["pe"] else "n/m"
            print(f"| {n} | {r['year']} | {r['rev']:,.0f} | {r['g']:+.1%} | {r['pretax']:,.0f} | {r['ni']:,.0f} | "
                  f"{r['ni'] / mcap:+.1%} | {r['eps']:.2f} | {r['dps']:.2f} | ${r['bvps']:.2f} | ${r['price']:.2f} | "
                  f"{pe} | {r['pb']:.2f}x | {cagr(r['price'], yrs=n):+.1%} |")


if __name__ == "__main__":
    main()
