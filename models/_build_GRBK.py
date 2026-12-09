#!/usr/bin/env python3
"""GRBK 2026-12-07 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/GRBK/2026-12-07/inputs.json (Q3 2026 10-Q and earnings release, the Q4 2025,
Q1 and Q2 2026 releases, the April 2026 restatement 8-Ks, the Q3 2026 call transcript
and investor presentation, the GNG Research consensus page and the December 4, 2026
close). Prints the bear/base/bull values that go into call.json and the projection
tables in projections/GRBK.md. The workbook itself is rendered by
`python3 -m capital.workbook GRBK 2026-12-07`.

Method (price to book, value at December 31, 2029, undiscounted; no common dividend):
  value per share = end-2029 common book value per share x exit P/B.
Book value compounds from September 30, 2026 common equity ($2,018.2M total Green
Brick equity less $47.6M of Series A preferred = $1,970.6M on 42.743M shares, $46.10)
by net income to common less buybacks. Cross-checked against the exit P/E the value
implies on 2029 EPS.

Earnings each year: residential revenue = deliveries x average sales price (net of
closing-cost incentives, as restated in May 2026); homebuilding gross profit at the
case's gross margin; less SG&A as a share of residential revenue and any inventory
impairment; plus financial services pretax income and $3-5M of other and joint-venture
income; 21.5% tax (9M 2026: 21.3%); 5% of net income to noncontrolling interests
(9M 2026: 5.7%; 2025: 8.8%, falling as the GHO and TPG partners' shares shrink in the
mix); $2.875M a year of Series A preferred dividends. Financial services revenue is
twice its pretax income (Q3 2026: $11.2M revenue, $5.6M pretax).

Q4 2026 (all cases): about 980 deliveries at a $444K ASP (backlog of 629 homes at
$603K plus quick move-ins at Trophy's lower price), 27.5% gross margin, $52M SG&A,
$5.5M financial services income; EPS about $1.23 against a $1.32-1.33 consensus.
Buybacks of $25M in Q4 at about $62 take shares to 42.34M at year-end (the 10-Q
cover showed 42.43M on October 22).

Rows after 2029 extrapolate: revenue growth moves linearly to the case's 2036 rate,
net margin (net income to common over revenue) moves linearly to the case's 2036
margin, shares fall by the case's net buyback rate, and the 2036 price is the case's
terminal P/E times 2036 EPS; 2030-2035 prices interpolate geometrically between the
2029 value and 2036.
"""

PRICE = 56.05  # GRBK close 2026-12-04
SHARES_0930 = 42.743015  # M common shares outstanding at September 30, 2026
EQUITY_0930 = 2018.244 - 47.603  # common equity, $M (total GRBK equity less preferred)
PREF_DIV = 2.875  # $M a year, 5.75% on $50M liquidation preference
TAX = 0.215
NCI = 0.05
DIL = 0.25  # M dilutive shares on top of basic (Q3 2026: 43.204 diluted vs 42.958 basic)
ISSUE = 0.15  # M shares issued a year to employees and directors

# 9M 2026 actuals (Q3 2026 release)
REV_9M, NI_ATTR_9M, EPS_9M = 1407.702, 194.275, 4.44
# Q4 2026 estimate, common to all cases
Q4 = dict(deliv=980, asp=0.444, gm=0.275, sga=52.0, fs=5.5, other=1.5, shares_dil=43.0)
Q4_BUYBACK, Q4_BB_PRICE = 25.0, 62.0
NET_DEBT_2026 = 180.0  # net homebuilding debt at end-2026e ($214.4M at September 30)

YEARS = list(range(2027, 2037))
HORIZON = 2029

CASES = {
    "bear": dict(
        weight=0.30,
        deliv=[3700, 3650, 3800], asp=[425, 415, 420], gm=[0.240, 0.230, 0.240],
        sga=[0.125, 0.128, 0.123], impair=[80, 40, 0], fs=[18, 18, 20], other=3,
        buyback=40, bb_price=48, fcf_conv=1.0, pb=0.85,
        g_2036=0.03, nm_2036=0.085, pe_2036=8.0,
    ),
    "base": dict(
        weight=0.50,
        deliv=[3950, 4150, 4350], asp=[438, 445, 455], gm=[0.270, 0.275, 0.280],
        sga=[0.115, 0.112, 0.110], impair=[0, 0, 0], fs=[24, 30, 35], other=4,
        buyback=60, bb_price=62, fcf_conv=0.65, pb=1.10,
        g_2036=0.05, nm_2036=0.135, pe_2036=9.0,
    ),
    "bull": dict(
        weight=0.20,
        deliv=[4100, 4450, 4800], asp=[445, 465, 485], gm=[0.285, 0.295, 0.305],
        sga=[0.110, 0.106, 0.103], impair=[0, 0, 0], fs=[26, 34, 42], other=5,
        buyback=80, bb_price=75, fcf_conv=0.5, pb=1.50,
        g_2036=0.07, nm_2036=0.165, pe_2036=10.0,
    ),
}


def earnings(res_rev, gm, sga, impair, fs, other):
    gp = res_rev * gm
    op = gp - res_rev * sga - impair + fs
    pretax = op + other
    ni = pretax * (1 - TAX)
    ni_attr = ni * (1 - NCI)
    return op, pretax, ni_attr, ni_attr - PREF_DIV


def q4_2026():
    res = Q4["deliv"] * Q4["asp"]
    op, pretax, ni_attr, ni_common = earnings(res, Q4["gm"], Q4["sga"] / res, 0, Q4["fs"], Q4["other"])
    rev = res + 2 * Q4["fs"]
    return dict(rev=rev, op=op, ni_attr=ni_attr, ni_common=ni_common, eps=ni_common / Q4["shares_dil"])


def start():
    q4 = q4_2026()
    shares = SHARES_0930 - Q4_BUYBACK / Q4_BB_PRICE
    equity = EQUITY_0930 + q4["ni_common"] - Q4_BUYBACK
    return q4, shares, equity


def run(c):
    q4, shares, equity = start()
    rev_prev = REV_9M + q4["rev"]
    net_debt = NET_DEBT_2026
    rows = []
    for i, y in enumerate(YEARS):
        s0 = shares
        if y <= HORIZON:
            res = c["deliv"][i] * c["asp"][i] / 1000
            op, pretax, ni_attr, ni_common = earnings(res, c["gm"][i], c["sga"][i], c["impair"][i], c["fs"][i], c["other"])
            rev = res + 2 * c["fs"][i]
            deliv, gm = c["deliv"][i], c["gm"][i]
        else:
            t = (y - HORIZON) / (2036 - HORIZON)
            g29 = rows[2]["growth"]
            g = g29 + (c["g_2036"] - g29) * t
            rev = rev_prev * (1 + g)
            nm29 = rows[2]["ni_common"] / rows[2]["rev"]
            ni_common = rev * (nm29 + (c["nm_2036"] - nm29) * t)
            ni_attr = ni_common + PREF_DIV
            op = ni_attr / (1 - NCI) / (1 - TAX) - c["other"]
            deliv = gm = None
        shares = s0 - c["buyback"] / c["bb_price"] + ISSUE
        equity += ni_common - c["buyback"]
        fcf = ni_common * c["fcf_conv"]
        net_debt += c["buyback"] - fcf
        eps = ni_common / ((s0 + shares) / 2 + DIL)
        rows.append(dict(year=y, rev=rev, growth=rev / rev_prev - 1, deliv=deliv, gm=gm, op=op, ni_attr=ni_attr,
                         ni_common=ni_common, eps=eps, fcf=fcf, shares=shares, equity=equity, bvps=equity / shares,
                         net_debt=net_debt, roe=ni_common / (equity - (ni_common - c["buyback"]) / 2)))
        rev_prev = rev
    r29 = rows[2]
    r29["price"] = r29["bvps"] * c["pb"]
    last = rows[-1]
    last["price"] = last["eps"] * c["pe_2036"]
    # 2027-2028: P/B moves linearly from today's to the case's exit P/B
    pb0 = PRICE / (equity_0() / shares_0())
    for r in rows[:2]:
        t = (r["year"] - 2026) / 3
        r["price"] = r["bvps"] * (pb0 + (c["pb"] - pb0) * t)
    for r in rows[3:-1]:
        t = (r["year"] - HORIZON) / (2036 - HORIZON)
        r["price"] = r29["price"] * (last["price"] / r29["price"]) ** t
    for r in rows:
        r["mcap"] = r["price"] * r["shares"]
        r["fcf_yield"] = r["fcf"] / r["mcap"]
        r["pe"] = r["price"] / r["eps"]
        r["cagr"] = (r["price"] / PRICE) ** (1 / (r["year"] - 2026 + 1 / 12)) - 1
    return rows


def pb_history(ticker, since="2016-12"):
    """Month-end P/B from committed monthly closes and SEC facts: (stockholders' equity less
    preferred) over dei shares outstanding, each as last filed on or before the month end.
    No split adjustment, so use it only for names without splits in the window (GRBK, DHI, CCS)."""
    import csv
    import statistics
    eq, pref, sh = {}, {}, {}
    for r in csv.DictReader(open(f"data/sec/facts/{ticker}.csv")):
        if r["tag"] == "StockholdersEquity" and not r["start"]:
            eq.setdefault(r["end"], (r["filed"], float(r["val"])))
        elif r["tag"] == "PreferredStockValue" and not r["start"]:
            pref.setdefault(r["end"], float(r["val"]))
        elif r["tag"] == "EntityCommonStockSharesOutstanding":
            sh[r["filed"]] = float(r["val"])
    out = []
    for r in csv.DictReader(open(f"data/prices/monthly/{ticker}.csv")):
        me = r["month"] + "-28"
        known = [(f, e, v) for e, (f, v) in eq.items() if f <= me]
        shares = [(f, n) for f, n in sh.items() if f <= me]
        if r["month"] < since or not known or not shares:
            continue
        _, end, value = max(known)
        out.append((r["month"], float(r["close"]) / ((value - pref.get(end, 0)) / max(shares)[1])))
    vals = sorted(v for _, v in out)
    q = statistics.quantiles(vals, n=20, method="inclusive")
    return dict(n=len(vals), p10=q[1], p25=q[4], p50=statistics.median(vals), p75=q[14], p90=q[17], last=out[-1])


def equity_0():
    return start()[2]


def shares_0():
    return start()[1]


def main():
    q4, sh, eq = start()
    fy_eps = EPS_9M + q4["eps"]
    print(f"Q4 2026e: revenue {q4['rev']:,.1f}  NI attrib {q4['ni_attr']:.1f}  EPS {q4['eps']:.2f}")
    print(f"FY2026e: revenue {REV_9M + q4['rev']:,.1f}  NI attrib {NI_ATTR_9M + q4['ni_attr']:.1f}  EPS {fy_eps:.2f}")
    print(f"end-2026e: shares {sh:.2f}M  common equity {eq:,.1f}  BVPS {eq / sh:.2f}  P/B at price {PRICE / (eq / sh):.2f}x")
    print(f"market cap {PRICE * sh:,.0f}  P/E on FY2026e {PRICE / fy_eps:.1f}x")
    fv = 0.0
    results = {}
    for name, c in CASES.items():
        rows = run(c)
        results[name] = rows
        r = rows[2]
        fv += c["weight"] * r["price"]
        cagr = (r["rev"] / (REV_9M + q4["rev"])) ** (1 / 3) - 1
        print(f"\n{name}: 2029 value ${r['price']:.2f}  weight {c['weight']:.0%}  BVPS {r['bvps']:.2f} x {c['pb']}x  "
              f"P/E on 2029 EPS {r['pe']:.1f}x  2029 ROE {r['roe']:.1%}  rev CAGR 2026-29 {cagr:+.1%}  "
              f"net debt {r['net_debt']:,.0f}  shares {r['shares']:.2f}M")
        print("yr year     rev  growth  deliv    GM    opInc  NIcommon    EPS   FCF  BVPS   ROE   price    P/E FCFyld   CAGR")
        for n, r in enumerate(rows, 1):
            if n not in (1, 2, 3, 5, 10):
                continue
            d = f"{r['deliv']:>6,}" if r["deliv"] else "     —"
            g = f"{r['gm']:>5.1%}" if r["gm"] else "    —"
            print(f"{n:>2} {r['year']} {r['rev']:>7,.0f} {r['growth']:>+6.1%} {d} {g} {r['op']:>8,.0f} {r['ni_common']:>9,.0f} "
                  f"{r['eps']:>6.2f} {r['fcf']:>5,.0f} {r['bvps']:>5.2f} {r['roe']:>5.1%} {r['price']:>7.2f} {r['pe']:>5.1f}x "
                  f"{r['fcf_yield']:>+6.1%} {r['cagr']:>+6.1%}")
    ann = (fv / PRICE) ** (1 / 3) - 1
    print(f"\nprobability-weighted ${fv:.2f}  total {fv / PRICE - 1:+.1%}  annualized over 3 years {ann:+.1%}")
    b = results["base"][2]
    for pb in (0.9, 1.0, 1.1, 1.3, 1.45):
        print(f"base with exit P/B {pb}x: ${b['bvps'] * pb:.2f}")
    print(f"exit P/B at which base equals today's price: {PRICE / b['bvps']:.2f}x")
    for w in ((0.4, 0.45, 0.15), (0.25, 0.5, 0.25), (0.35, 0.5, 0.15)):
        v = sum(wi * results[k][2]["price"] for wi, k in zip(w, ("bear", "base", "bull")))
        print(f"weights {w}: ${v:.2f} ({(v / PRICE) ** (1 / 3) - 1:+.1%} a year)")
    print(f"price at which the weighted value implies 15%/yr: ${fv / 1.15 ** 3:.2f}")
    for t in ("GRBK", "DHI", "CCS"):
        h = pb_history(t)
        print(f"{t} P/B since 2016-12 ({h['n']} months): p10 {h['p10']:.2f}x p25 {h['p25']:.2f}x median {h['p50']:.2f}x "
              f"p75 {h['p75']:.2f}x p90 {h['p90']:.2f}x; {h['last'][0]} {h['last'][1]:.2f}x")


if __name__ == "__main__":
    main()
