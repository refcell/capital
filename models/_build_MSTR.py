#!/usr/bin/env python3
"""MSTR 2026-12-03 scenario values and projection tables.

Reads nothing from the network. Inputs are the figures recorded in
data/MSTR/2026-12-03/inputs.json (Q3 2026 10-Q and release, the weekly 8-Ks
through November 29, 2026, and the December 3 closes for MSTR and bitcoin).
Prints the bear/base/bull values that go into call.json and the projection
tables in projections/MSTR.md. The workbook itself is rendered by
`python3 -m capital.workbook MSTR 2026-12-03`.

Method: value per share at December 31, 2029 = net asset value (NAV) per
diluted share times a price/NAV multiple. NAV is bitcoin held x the bitcoin
price, plus USD assets (USD Reserve plus USD Cash), plus the software business
at a multiple of revenue, less convertible notes at face and preferred stock
at notional. Undiscounted.

The NAV moves year by year with the case's bitcoin price and its capital
policy:
- Carry: preferred dividends (11.0% blended on notional; 12% STRC, 10% STRF,
  STRE and STRD, 8% STRK) plus interest on the convertible notes (0.5%
  blended), less 3.5% interest earned on USD assets and the software segment's
  operating result. Carry is paid from USD assets first.
- Convertible notes: every series is far out of the money at $70.96 (the lowest
  conversion price is $149.77), so holders are assumed to put or be repaid at
  each first put date: $1.01B in 2027, $4.904B in 2028 and $0.80B in 2029.
  Bear repays them in cash; base refinances them into preferred stock at 11%;
  bull refinances them at the old cost.
- Once USD assets are gone, the bear sells bitcoin at the year's average price
  and the base and bull sell class A shares at the year's price/NAV multiple.
- Bull raises new equity and preferred at a premium to NAV in 2028-2029 and buys
  bitcoin with it.
- Stock awards add 0.5% to diluted shares a year.
Rows after 2029 extrapolate: bitcoin grows at the case's long-run rate and the
price/NAV multiple moves to the case's terminal anchor by 2031.
"""

PRICE = 70.96  # MSTR close 2026-12-03
BTC_PRICE0 = 52_100.0  # bitcoin about 4 p.m. ET 2026-12-03 (Coin Metrics $52,124; Yahoo $52,041 at 22:03 ET)
BTC0 = 852_500  # held at 2026-11-29
USD0 = 4_520.0  # USD Reserve 3,710 + USD Cash 810.6 at 2026-11-29, $M
DEBT0 = 6_713.7  # convertible notes at face, $M
PREF0 = 12_300.0  # preferred notional, $M (STRF 1,284 + STRC 7,314 + STRE ~899 + STRK 1,402 + STRD 1,402)
SHARES0 = 432.7  # diluted, M: 402.71 class A at Oct 25 + 7.50 ATM through Nov 29 + 19.64 class B + ~2.9 options and units
SW_REV0 = 500.0  # 2026 software revenue, $M (StockAnalysis consensus 500.17)
PREF_RATE = 0.11
DEBT_RATE = 0.005
USD_YIELD = 0.035
SBC = 0.005
PUTS = {2027: 1_010.0, 2028: 4_904.0, 2029: 800.0}
YEARS = list(range(2027, 2037))
HORIZON = 2029

CASES = {
    "bear": dict(btc=[45_000, 40_000, 35_000], g_btc=0.04, mnav=[0.85, 0.80, 0.75], mnav_term=0.75,
                 sw_g=0.0, sw_m=-0.05, sw_mult=1.0, puts="cash", raise_eq={}, raise_pref={}, weight=0.35,
                 when_dry="sell_btc"),
    "base": dict(btc=[60_000, 65_000, 70_000], g_btc=0.07, mnav=[1.0, 1.0, 1.0], mnav_term=1.0,
                 sw_g=0.03, sw_m=0.0, sw_mult=1.5, puts="pref", raise_eq={}, raise_pref={}, weight=0.45,
                 when_dry="issue_equity"),
    "bull": dict(btc=[80_000, 110_000, 130_000], g_btc=0.10, mnav=[1.1, 1.4, 1.3], mnav_term=1.2,
                 sw_g=0.04, sw_m=0.03, sw_mult=2.0, puts="same", raise_eq={2028: 5_000.0, 2029: 3_000.0},
                 raise_pref={2028: 2_000.0, 2029: 1_000.0}, weight=0.20, when_dry="issue_equity"),
}


def nav(s, btc_price, sw_value):
    return s["btc"] * btc_price / 1e6 + s["usd"] + sw_value - s["debt"] - s["pref"]


def path(c):
    s = dict(btc=float(BTC0), usd=USD0, debt=DEBT0, pref=PREF0, shares=SHARES0)
    sw_rev, prev_btc = SW_REV0, BTC_PRICE0
    rows = []
    for i, y in enumerate(YEARS):
        if i < 3:
            btc_price, mnav = c["btc"][i], c["mnav"][i]
        else:
            btc_price = prev_btc * (1 + c["g_btc"])
            mnav = c["mnav"][2] + (c["mnav_term"] - c["mnav"][2]) * min(1.0, (y - HORIZON) / 2)
        avg_btc = (prev_btc + btc_price) / 2
        sw_rev *= 1 + c["sw_g"]
        sw_op = sw_rev * c["sw_m"]
        sw_value = sw_rev * c["sw_mult"]
        carry = s["pref"] * PREF_RATE + s["debt"] * DEBT_RATE - s["usd"] * USD_YIELD - sw_op
        need = carry
        put = PUTS.get(y, 0.0)
        if put:
            if c["puts"] == "cash":
                s["debt"] -= put
                need += put
            elif c["puts"] == "pref":
                s["debt"] -= put
                s["pref"] += put
        # capital raised at a premium buys bitcoin (bull)
        start_navps = nav(s, avg_btc, sw_value) / s["shares"]
        eq = c["raise_eq"].get(y, 0.0)
        if eq:
            s["shares"] += eq / (mnav * start_navps)
        pref_new = c["raise_pref"].get(y, 0.0)
        s["pref"] += pref_new
        s["btc"] += (eq + pref_new) / avg_btc * 1e6
        # fund carry and puts: USD first, then the case's fallback
        from_usd = min(need, s["usd"])
        s["usd"] -= from_usd
        short = need - from_usd
        sold_btc = 0.0
        if short > 0:
            if c["when_dry"] == "sell_btc":
                sold_btc = short / avg_btc * 1e6
                s["btc"] -= sold_btc
            else:
                navps = nav(s, avg_btc, sw_value) / s["shares"]
                s["shares"] += short / (mnav * navps)
        s["shares"] *= 1 + SBC
        n = nav(s, btc_price, sw_value)
        navps = n / s["shares"]
        price = navps * mnav
        rows.append(dict(year=y, btc_price=btc_price, btc=s["btc"], usd=s["usd"], debt=s["debt"], pref=s["pref"],
                         shares=s["shares"], sw_rev=sw_rev, sw_op=sw_op, carry=carry, nav=n, navps=navps,
                         mnav=mnav, price=price, sold_btc=sold_btc))
        prev_btc = btc_price
    return rows


def main():
    print(f"Start: NAV/share at ${BTC_PRICE0:,.0f} bitcoin = "
          f"${(BTC0 * BTC_PRICE0 / 1e6 + USD0 + SW_REV0 * 1.5 - DEBT0 - PREF0) / SHARES0:.2f}; "
          f"price/NAV {PRICE / ((BTC0 * BTC_PRICE0 / 1e6 + USD0 + SW_REV0 * 1.5 - DEBT0 - PREF0) / SHARES0):.2f}x")
    zero = (DEBT0 + PREF0 - USD0 - SW_REV0 * 1.5) / BTC0 * 1e6
    print(f"Bitcoin price at which today's common NAV is zero: ${zero:,.0f}")
    total = 0.0
    for name, c in CASES.items():
        rows = path(c)
        h = next(r for r in rows if r["year"] == HORIZON)
        total += c["weight"] * h["price"]
        cagr = (h["price"] / PRICE) ** (1 / 3) - 1
        print(f"\n{name}: 2029 value ${h['price']:.2f} (NAV/share ${h['navps']:.2f} x {h['mnav']:.2f}), weight {c['weight']:.0%}, "
              f"{cagr:+.1%}/yr; BTC {h['btc']:,.0f}, USD {h['usd']:,.0f}, debt {h['debt']:,.0f}, pref {h['pref']:,.0f}, "
              f"shares {h['shares']:.1f}M")
        print("| Years Out | Year | Software Revenue ($M) | Revenue Growth YoY | Software Operating Income ($M) | "
              "Carry Net Of Interest Income ($M) | Bitcoin Price | Bitcoin Held | NAV / Share | FCF Yield | "
              "Stock Price | Price / NAV | CAGR From Current |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        prev_rev = SW_REV0
        for r in rows:
            out = r["year"] - 2026
            growth = r["sw_rev"] / prev_rev - 1
            prev_rev = r["sw_rev"]
            if out not in (1, 2, 3, 5, 10):
                continue
            fcf_yield = -r["carry"] / (r["price"] * r["shares"]) if r["price"] > 0 else float("nan")
            cg = (r["price"] / PRICE) ** (1 / out) - 1
            print(f"| {out} | {r['year']} | {r['sw_rev']:,.0f} | {growth:+.1%} | {r['sw_op']:,.0f} | {-r['carry']:,.0f} | "
                  f"${r['btc_price']:,.0f} | {r['btc']:,.0f} | ${r['navps']:.2f} | {fcf_yield:.1%} | ${r['price']:.2f} | "
                  f"{r['mnav']:.2f}x | {cg:+.1%} |")
    print(f"\nProbability-weighted 2029 value: ${total:.2f}; {(total / PRICE) ** (1 / 3) - 1:+.1%}/yr over 3 years, "
          f"{(total / PRICE) ** (1 / 3.08) - 1:+.1%}/yr over 3.08 years")
    for btc in (40_000, 52_100, 70_000, 100_000):
        base = dict(CASES["base"], btc=[btc] * 3)
        h = next(r for r in path(base) if r["year"] == HORIZON)
        print(f"Base mechanics with bitcoin flat at ${btc:,.0f}: 2029 value ${h['price']:.2f}")


if __name__ == "__main__":
    main()
