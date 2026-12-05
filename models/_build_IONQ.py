#!/usr/bin/env python3
"""IONQ 2026-12-04 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/IONQ/2026-12-04/inputs.json (Q3 2026 10-Q and release, the October 2026
offering prospectus and 8-Ks, the Elisity closing 8-K, StockAnalysis consensus,
and the December 4, 2026 close). Prints the bear/base/bull values that go into
call.json and the projection tables in projections/IONQ.md. The workbook itself
is rendered by `python3 -m capital.workbook IONQ 2026-12-04`.

Method (sum of the parts, value at December 31, 2029, undiscounted):
  value per share = (IonQ Platform revenue x Platform EV/Sales
                     + SkyWater external revenue x foundry EV/Sales
                     + net cash at end-2029) / diluted shares at end-2029.
Platform includes computing, networking, sensing, space and security (Elisity
from November 2026). SkyWater is external foundry revenue only.

Cash path: start from September 30, 2026 cash and investments ($1,662.4M) plus
the October 16 offering ($1,990.0M net), less an assumed $200M fourth-quarter
burn, less $65.6M of debt. Each year: FCF = adjusted EBITDA + interest on the
prior year's net cash - capex - other cash items (working capital, integration,
cash severance, cash taxes); nine-month 2026 operating cash flow was $220M below
adjusted EBITDA less net interest, mostly working capital and deal costs. SkyWater
revenue: the 10-Q pro forma note (Q3 2026 $215.8M vs Q3 2025 $217.3M with all 2026
acquisitions included) implies SkyWater's quarterly revenue fell from about $170M
to about $125M year on year, so the bear and base hold it near today's run rate.
Strategic investments ($150.5M at cost) are left out.

Shares: 432.46M outstanding at October 28, 2026 + 32.23M Elisity closing shares
(November 3) + 29.5M prefunded warrants ($0.0001) = 494.2M; plus 18.5M RSUs,
8.4M PSUs expected to vest and 2.8M options at September 30 (10-Q note 17) and
about 2.9M RSUs (~$100M) granted to Elisity employees = 527.0M diluted. Stock awards and the Elisity earnout add
shares by case. The 179.1M out-of-the-money warrants (100.0M Series C at $69.46,
36.0M Series A at $99.88, 43.0M Series B at $155.00) are exercised for cash only
in a year when the pre-exercise price is above the strike.

Rows after 2029 extrapolate: revenue growth decays to the case's 2036 rate,
adjusted EBITDA margin moves linearly to the case's 2036 margin, and the 2036
price is the case's terminal P/E times 2036 EPS; 2030-2035 prices interpolate
geometrically between 2029 and 2036.
"""

PRICE = 30.99  # IONQ close 2026-12-04
SHARES_BASIC = 432.4627 + 32.2333 + 29.5  # M, incl. prefunded warrants
SHARES_DIL0 = SHARES_BASIC + 18.5155 + 8.3589 + 2.7839 + 2.9  # RSUs, PSUs expected to vest, options (10-Q note 17), ~$100M Elisity RSUs
CASH_0930 = 209.454 + 788.458 + 664.482  # cash, short- and long-term investments, $M
OFFERING = 1990.0
Q4_BURN = 200.0
DEBT = 65.61
NET_CASH0 = CASH_0930 + OFFERING - Q4_BURN - DEBT
REV_2026 = 510.0  # guidance midpoint $505-515M
SKY_2026 = 83.516 + 125.0  # Aug-Sep actual + Q4 estimate (external)
PLAT_2026 = REV_2026 - SKY_2026
SKY_RUN = 500.0  # SkyWater external revenue run rate used for today's implied multiple
INT_YIELD = 0.035
TAX = 0.15  # cash/book tax once profitable, with NOLs
WARRANTS = [(100.0, 69.46), (36.04253, 99.88), (43.0108, 155.00)]
YEARS = list(range(2027, 2037))
HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        plat=[330, 380, 440], sky=[440, 420, 420],
        adj_ebitda=[-500, -430, -340], sbc=[480, 450, 420], da=[470, 450, 430],
        capex=[170, 160, 150], other=[180, 150, 130],
        add_shares=[25, 27, 28],  # stock awards (more shares at lower prices); no earnout
        m_plat=5.0, m_sky=1.5,
        g_2030=0.10, g_2036=0.06, ebitda_m_2036=0.20, sbc_2036=0.08, da_2036=0.07, capex_pct=0.08,
        dil_after=0.02, pe_2036=15.0,
    ),
    "base": dict(
        weight=0.45,
        plat=[400, 530, 700], sky=[490, 500, 510],
        adj_ebitda=[-400, -250, -80], sbc=[550, 520, 500], da=[480, 470, 450],
        capex=[180, 170, 160], other=[150, 120, 110],
        add_shares=[17, 18, 17.1],  # stock awards plus 2.1M of the Elisity earnout
        m_plat=14.0, m_sky=2.5,
        g_2030=0.25, g_2036=0.13, ebitda_m_2036=0.30, sbc_2036=0.08, da_2036=0.08, capex_pct=0.08,
        dil_after=0.015, pe_2036=25.0,
    ),
    "bull": dict(
        weight=0.25,
        plat=[470, 700, 1050], sky=[510, 550, 600],
        adj_ebitda=[-330, -150, 60], sbc=[600, 600, 600], da=[490, 480, 470],
        capex=[190, 190, 180], other=[130, 100, 90],
        add_shares=[13, 12, 15.3],  # stock awards plus the full 4.27M earnout
        m_plat=24.0, m_sky=3.5,
        g_2030=0.40, g_2036=0.18, ebitda_m_2036=0.38, sbc_2036=0.07, da_2036=0.07, capex_pct=0.08,
        dil_after=0.01, pe_2036=30.0,
    ),
}


def implied_today():
    ev = SHARES_DIL0 * PRICE - NET_CASH0
    return ev, (ev - SKY_RUN * 2.5) / PLAT_2026


def run(name, c):
    _, m_plat0 = implied_today()
    rows = []
    net_cash = NET_CASH0
    shares = SHARES_DIL0
    rev_prev = REV_2026
    exercised = set()
    for i, y in enumerate(YEARS):
        interest = INT_YIELD * net_cash
        if y <= HORIZON:
            plat, sky = c["plat"][i], c["sky"][i]
            rev = plat + sky
            ebitda, sbc, da = c["adj_ebitda"][i], c["sbc"][i], c["da"][i]
            capex, other = c["capex"][i], c["other"][i]
            shares += c["add_shares"][i]
        else:
            k = (y - 2030) / (2036 - 2030)
            g = c["g_2030"] + (c["g_2036"] - c["g_2030"]) * k
            rev = rev_prev * (1 + g)
            plat = sky = None
            t = (y - HORIZON) / (2036 - HORIZON)
            m29 = rows[2]["ebitda"] / rows[2]["rev"]
            ebitda = rev * (m29 + (c["ebitda_m_2036"] - m29) * t)
            s29, d29 = rows[2]["sbc"] / rows[2]["rev"], rows[2]["da"] / rows[2]["rev"]
            sbc = rev * (s29 + (c["sbc_2036"] - s29) * t)
            da = rev * (d29 + (c["da_2036"] - d29) * t)
            capex, other = rev * c["capex_pct"], 0.0
            shares *= 1 + c["dil_after"]
        op = ebitda - sbc - da
        pretax = op + interest
        tax = TAX * pretax if pretax > 0 else 0.0
        ni = pretax - tax
        fcf = ebitda + interest - capex - other - tax
        net_cash += fcf
        rows.append(dict(year=y, rev=rev, plat=plat, sky=sky, growth=rev / rev_prev - 1, ebitda=ebitda,
                         sbc=sbc, da=da, op=op, ni=ni, fcf=fcf, net_cash=net_cash, shares=shares))
        rev_prev = rev
    # prices 2027-2029: multiples move linearly from today's implied to the case's 2029 multiples
    for r in rows[:3]:
        t = (r["year"] - 2026) / 3
        mp = m_plat0 + (c["m_plat"] - m_plat0) * t
        ms = 2.5 + (c["m_sky"] - 2.5) * t
        r["m_plat"], r["m_sky"] = mp, ms
        ev = r["plat"] * mp + r["sky"] * ms
        r["ev"] = ev
        r["price"] = (ev + r["net_cash"]) / r["shares"]
        for n, (wn, strike) in enumerate(WARRANTS):
            if r["price"] > strike and n not in exercised:
                raise SystemExit(f"{name} {r['year']}: price {r['price']:.2f} above warrant strike {strike}; model exercise")
    # 2036 price from terminal P/E; exercise warrants that are in the money (cash in, shares out)
    last = rows[-1]
    sh, ni = last["shares"], last["ni"]
    for wn, strike in WARRANTS:
        if ni / sh * c["pe_2036"] > strike:
            sh += wn
            ni += wn * strike * INT_YIELD * (1 - TAX)
            last["net_cash"] += wn * strike
            last["warrants"] = last.get("warrants", 0) + wn
    last["shares"], last["ni"] = sh, ni
    last["eps"] = ni / sh
    last["price"] = last["eps"] * c["pe_2036"]
    p29 = rows[2]["price"]
    for r in rows[3:-1]:
        t = (r["year"] - HORIZON) / (2036 - HORIZON)
        r["price"] = p29 * (last["price"] / p29) ** t if last["price"] > 0 else None
    for r in rows:
        r["eps"] = r["ni"] / r["shares"]
        if r.get("price"):
            r["mcap"] = r["price"] * r["shares"]
            r["fcf_yield"] = r["fcf"] / r["mcap"]
            r["pe"] = r["price"] / r["eps"] if r["eps"] > 0 else None
            r["cagr"] = (r["price"] / PRICE) ** (1 / (r["year"] - 2026 + 1 / 12)) - 1
    return rows


def main():
    ev0, mp0 = implied_today()
    print(f"price {PRICE}  basic+prefunded {SHARES_BASIC:.1f}M  diluted {SHARES_DIL0:.1f}M")
    print(f"market cap (basic+prefunded) {SHARES_BASIC * PRICE:,.0f}  diluted {SHARES_DIL0 * PRICE:,.0f}")
    print(f"net cash end-2026e {NET_CASH0:,.1f}  EV (diluted) {ev0:,.0f}")
    print(f"EV/2026 rev {ev0 / REV_2026:.1f}x  EV/2027 consensus rev {ev0 / 874.13:.1f}x")
    print(f"implied Platform EV/2026 Platform rev {mp0:.1f}x (SkyWater at 2.5x on {SKY_RUN:.0f})")
    fv = 0.0
    results = {}
    for name, c in CASES.items():
        rows = run(name, c)
        results[name] = rows
        r = rows[2]
        fv += c["weight"] * r["price"]
        print(f"\n{name}: 2029 value ${r['price']:.2f}  weight {c['weight']:.0%}  "
              f"EV {r['ev']:,.0f} (plat {r['plat']}x{c['m_plat']} + sky {r['sky']}x{c['m_sky']})  "
              f"net cash {r['net_cash']:,.0f}  shares {r['shares']:.1f}M")
        print("yr  year   rev   growth  adjEBITDA  opInc    NI     FCF   netCash shares  EPS    price   P/E   FCFyld  CAGR")
        for n, r in enumerate(rows, 1):
            if n not in (1, 2, 3, 5, 10):
                continue
            pe = f"{r['pe']:.1f}x" if r.get("pe") else "n.m."
            print(f"{n:>2} {r['year']} {r['rev']:>7,.0f} {r['growth']:>+6.1%} {r['ebitda']:>9,.0f} {r['op']:>7,.0f} "
                  f"{r['ni']:>7,.0f} {r['fcf']:>6,.0f} {r['net_cash']:>7,.0f} {r['shares']:>6.1f} {r['eps']:>6.2f} "
                  f"{r['price']:>7.2f} {pe:>6} {r['fcf_yield']:>+6.1%} {r['cagr']:>+6.1%}"
                  + (f"  (+{r['warrants']:.1f}M warrant shares)" if r.get("warrants") else ""))
    ann = (fv / PRICE) ** (1 / 3) - 1
    print(f"\nprobability-weighted ${fv:.2f}  total {fv / PRICE - 1:+.1%}  annualized over 3 years {ann:+.1%}")
    # sensitivity: base case 2029 Platform multiple
    b = CASES["base"]
    r = results["base"][2]
    for m in (10, 14, 18, 24):
        v = (b["plat"][2] * m + b["sky"][2] * b["m_sky"] + r["net_cash"]) / r["shares"]
        print(f"base with Platform {m}x: ${v:.2f}")
    be = (PRICE * r["shares"] - r["net_cash"] - b["sky"][2] * b["m_sky"]) / b["plat"][2]
    print(f"Platform multiple at which base 2029 value equals today's price: {be:.1f}x")
    own = (fv / 1.15 ** 3)
    print(f"price at which the weighted value implies 15%/yr: ${own:.2f}")


if __name__ == "__main__":
    main()
