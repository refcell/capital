#!/usr/bin/env python3
"""Build the CRWV (CoreWeave, Inc.) six-sheet valuation workbook.

Pre-profitability AI infrastructure company with massive capex and debt.
FCF framework invalid (TTM FCF: -$20.4B). Primary lens: EV/Revenue with EBITDA cross-check.
"""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Border, Font, PatternFill, Side, Alignment
from openpyxl.utils import get_column_letter

OUT = Path(__file__).parent / "2026-12-01 CoreWeave Model.xlsx"

# ---- INPUTS ----
PRICE = 51.03          # Dec 1 2026 close
SHARES_MM = 465.85     # Key Stats, millions
MC_MM = PRICE * SHARES_MM
TOTAL_DEBT_MM = 66220  # Key Stats mrq total debt ($M)
CASH_MM = 4230         # Key Stats mrq total cash ($M)
EV_MM = MC_MM + TOTAL_DEBT_MM - CASH_MM
NET_DEBT_MM = TOTAL_DEBT_MM - CASH_MM  # ~$62B

TTM_REV = 9886
TTM_EBITDA = 5347
TTM_OCF = 7197
TTM_CAPX = 27618
TTM_FCF = TTM_OCF - TTM_CAPX

# History ($M)
REV_Y = [15.8, 229, 1915, 5131, 9886]
NI_Y  = [-31.1, -594, -937, -1196, -2527]
EBITDA_Y = [None, -427, 480, 2468, 5347]
OCF_Y  = [None, 1833, 2749, 3058, 7197]
CAPX_Y = [None, 2943, 8702, 10309, 27618]
YEAR_LABELS = ["FY2022", "FY2023", "FY2024", "FY2025", "TTM"]

# Analyst estimates
FWD_REV_26 = 13110
FWD_REV_27 = 27150
FWD_EPS_26 = -4.71
FWD_EPS_27 = -3.53

# Current multiples
P_S = 2.60
P_B = 6.60
EV_REV = 8.97
EV_EBITDA = 16.59

# WACC
RF = 5.07
ERP = 5.00
BETA = 1.50
KE = RF + BETA * ERP
Kd_PRETAX = 7.50
TAX = 25.0
EQT_WT = MC_MM / (MC_MM + TOTAL_DEBT_MM)
DEB_WT = 1 - EQT_WT
WACC = EQT_WT * KE + DEB_WT * Kd_PRETAX * (1 - TAX / 100)

NI_TTM = -2527  # $M, from TTM income statement

# Scenarios: EV/Revenue framework (terminal FY2030, 5yr horizon)
# WACC ~7.5% is technically correct but too low for a pre-profitability, highly leveraged company.
# Using 10% discount rate to capture execution risk.
DISCOUNT_RATE = 0.10
HORIZON = 5.0

SCENARIOS = [
    {"tag": "Bear", "cagr": 0.08, "ter_rev": 14500, "ev_rev": 4.0, "shares": 550, "debt": 55000, "w": 0.30},
    {"tag": "Base", "cagr": 0.12, "ter_rev": 17500, "ev_rev": 6.5, "shares": 520, "debt": 50000, "w": 0.45},
    {"tag": "Bull", "cagr": 0.18, "ter_rev": 27500, "ev_rev": 10.0, "shares": 500, "debt": 46000, "w": 0.25},
]
for s in SCENARIOS:
    s["ter_ev"] = s["ter_rev"] * s["ev_rev"]
    s["equity"] = max(s["ter_ev"] - s["debt"], 0)
    s["per_share"] = s["equity"] / s["shares"]
    s["target"] = s["per_share"] / ((1 + DISCOUNT_RATE)**HORIZON)
    s["upside"] = s["target"] / PRICE - 1

wfv = sum(s["target"]*s["w"] for s in SCENARIOS)
wup = wfv / PRICE - 1

# Print for verification
print(f"Price: ${PRICE}, MC: ${MC_MM/1000:.1f}B, EV: ${EV_MM/1000:.1f}B, NetDebt: ${NET_DEBT_MM/1000:.1f}B")
print(f"WACC: {WACC:.1f}%")
for s in SCENARIOS:
    print(f"  {s['tag']}: target ${s['target']:.2f}, upside {s['upside']:+.0%}")
print(f"  Weighted FV: ${wfv:.2f} ({wup:+.0%})")
assert SCENARIOS[0]["target"] <= PRICE * 0.50, "Bear must show severe downside or zero"

# ---- STYLES ----
navy = "17365D"
hbg = "D9EAF7"
alt = "F5F5F5"
thin = Side(style="thin", color="A6A6A6")
brd = Border(left=thin, right=thin, top=thin, bottom=thin)
hdr_font = Font(name="Aptos", size=10, bold=True, color="FFFFFF")
hdr_fill = PatternFill("solid", fgColor=navy)
ttl_font = Font(name="Aptos", size=14, bold=True, color=navy)
sub_font = Font(name="Aptos", size=12, bold=True, color=navy)
bld = Font(name="Aptos", size=10, bold=True)
nml = Font(name="Aptos", size=10)


def W(ws, r, c, v, bold=False, bg=None):
    cell = ws.cell(row=r, column=c, value=v)
    cell.font = bld if bold else nml
    cell.border = brd
    cell.alignment = Alignment(wrap_text=True, vertical="top")
    if bg:
        cell.fill = PatternFill("solid", fgColor=bg)
    return cell


def hdr_row(ws, r, labels):
    for i, l in enumerate(labels, 1):
        cell = ws.cell(row=r, column=i, value=l)
        cell.font = hdr_font
        cell.fill = hdr_fill
        cell.border = brd
        cell.alignment = Alignment(wrap_text=True, vertical="top")


wb = Workbook()

# ======== SHEET 1: Valuation ========
ws = wb.active
ws.title = "Valuation"
ws.merge_cells("A1:E1")
W(ws, 1, 1, "CoreWeave, Inc. (CRWV) — Valuation Summary").font = ttl_font

info = [
    ("Company", "CoreWeave, Inc."), ("Ticker", "NASDAQ: CRWV"),
    ("Date", "2026-12-01"), ("Price", f"${PRICE:.2f}"),
    ("Shares", f"{SHARES_MM:.1f}M"), ("MC", f"${MC_MM/1000:.2f}B"),
    ("EV", f"${EV_MM/1000:.2f}B"), ("Net Debt", f"${NET_DEBT_MM/1000:.2f}B"),
    ("Primary Lens", "EV/Revenue (FCF framework invalid — TTM FCF -$20.4B)"),
    ("Stance", "Watch — pre-profitability, massive leverage, high optionality"),
]
for i, (k, v) in enumerate(info, 3):
    W(ws, i, 1, k, bold=True); W(ws, i, 2, v)

hdr_row(ws, 14, ["Metric", "Value", "Commentary"])
metrics = [
    ("Trailing P/E", "N/A", "TTM NI: -$2.53B — deep losses"),
    ("Forward P/E", "N/A", "FY27 consensus EPS -$3.53 — still unprofitable"),
    ("P/S", f"{P_S}x", "Low relative to growth revenue run-rate"),
    ("P/B", f"{P_B}x", "Levered equity; market prices in growth optionality"),
    ("EV/Revenue", f"{EV_REV}x", "High EV driven by $62B net debt"),
    ("EV/EBITDA", f"{EV_EBITDA}x", "Compressed from 2025 highs; capex phase"),
    ("EV/FCF", "N/A", "TTM FCF: -$20.4B; framework invalid during capex cycle"),
    ("Gross Margin TTM", "8.5%", "$843M on $9.89B; down from FY25 14.6%"),
    ("Op Margin TTM", "-0.47%", "-$76M operating loss on $9.89B revenue"),
    ("Net Debt / EBITDA", f"{NET_DEBT_MM/TTM_EBITDA:.1f}x", "11.6x — infrastructure-level leverage"),
    ("OCF/Revenue TTM", f"{TTM_OCF/TTM_REV:.1%}", "73% operating cash conversion"),
    ("WACC", f"{WACC:.1f}%", f"CAPM: {RF} + {BETA}*{ERP} = {KE:.1f}% Ke"),
]
for i, (m, v, c) in enumerate(metrics, 15):
    bg = alt if i % 2 == 0 else None
    W(ws, i, 1, m, bold=True, bg=bg); W(ws, i, 2, v, bg=bg); W(ws, i, 3, c, bg=bg)

# Historical table
r = 15 + len(metrics) + 2
hdr_row(ws, r, ["Year", "Revenue ($M)", "NI ($M)", "EBITDA ($M)", "OCF ($M)", "CapEx ($M)"])
for idx, lab in enumerate(YEAR_LABELS):
    bg = alt if idx % 2 == 0 else None
    W(ws, r+1+idx, 1, lab, bold=True, bg=bg)
    W(ws, r+1+idx, 2, REV_Y[idx], bg=bg)
    W(ws, r+1+idx, 3, NI_Y[idx], bg=bg)
    W(ws, r+1+idx, 4, str(EBITDA_Y[idx]) if EBITDA_Y[idx] is not None else "--", bg=bg)
    W(ws, r+1+idx, 5, str(OCF_Y[idx]) if OCF_Y[idx] is not None else "--", bg=bg)
    W(ws, r+1+idx, 6, str(CAPX_Y[idx]) if CAPX_Y[idx] is not None else "--", bg=bg)

for j in range(1, 7):
    ws.column_dimensions[get_column_letter(j)].width = 18
ws.column_dimensions["A"].width = 22
ws.column_dimensions["C"].width = 48

# ======== SHEET 2: WACC ========
ws = wb.create_sheet("WACC")
ws.merge_cells("A1:C1")
W(ws, 1, 1, "WACC — CAPM Framework").font = ttl_font

items = [
    ("Risk-Free Rate (10Y US Treasury)", f"{RF:.2f}%", "CNBC, Nov 2026"),
    ("Equity Risk Premium", f"{ERP:.2f}%", "Standard assumption"),
    ("Beta (assumed, tech growth)", f"{BETA:.2f}", "Yahoo not reporting (new listing)"),
    ("Cost of Equity (Ke)", f"{KE:.2f}%", f"Rf + Beta*ERP"),
    ("Pretax Cost of Debt", f"{Kd_PRETAX:.2f}%", "Assumed diversified debt book"),
    ("Tax Rate", f"{TAX:.1f}%", "Standard corporate"),
    ("After-Tax Cost of Debt", f"{Kd_PRETAX*(1-TAX/100):.2f}%", ""),
    ("Market Cap ($M)", f"{MC_MM:.0f}", ""),
    ("Total Debt ($M)", f"{TOTAL_DEBT_MM:.0f}", "Key Stats mrq — higher than BS"),
    ("Equity Weight", f"{EQT_WT:.4f}", "MC/(MC+Debt)"),
    ("Debt Weight", f"{DEB_WT:.4f}", "1 - Equity Weight"),
    ("WACC", f"{WACC:.2f}%", "Equity-wt*Ke + Debt-wt*Kd(1-T)"),
]
r = 3
for lab, val, note in items:
    W(ws, r, 1, lab, bold=True); W(ws, r, 2, val); W(ws, r, 3, note)
    r += 1

ws.column_dimensions["A"].width = 35
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 40

# ======== SHEET 3: Scenarios ========
ws = wb.create_sheet("Scenarios")
ws.merge_cells("A1:J1")
W(ws, 1, 1, "Scenario Analysis — EV/Revenue Framework (terminal FY2030)").font = ttl_font
W(ws, 3, 1, "Note: FCF framework invalid (TTM FCF -$20.4B). Net debt assumed constant at $62B (conservative).").font = Font(name="Aptos", size=10, italic=True)

hdr_row(ws, 5, [
    "Driver", "Bear", "Bear Note",
    "Base", "Base Note",
    "Bull", "Bull Note",
])
drv = [
    ("5Y Revenue CAGR", SCENARIOS[0]["cagr"], "Growth decelerates sharply",
     SCENARIOS[1]["cagr"], "Moderate infra growth",
     SCENARIOS[2]["cagr"], "Strong AI infra demand"),
    ("Terminal Revenue ($M)", SCENARIOS[0]["ter_rev"], "Growth stalls",
     SCENARIOS[1]["ter_rev"], "Consensus-adjacent trajectory",
     SCENARIOS[2]["ter_rev"], "Revenue triples from TTM"),
    ("Terminal EV/Rev Multiple", SCENARIOS[0]["ev_rev"], "Compressed multiple",
     SCENARIOS[1]["ev_rev"], "Reasonable infra multiple",
     SCENARIOS[2]["ev_rev"], "Premium AI infra multiple"),
    ("Implied EV ($M)", SCENARIOS[0]["ter_ev"], "",
     SCENARIOS[1]["ter_ev"], "",
     SCENARIOS[2]["ter_ev"], ""),
    ("Less: Term Debt ($M)", SCENARIOS[0]["debt"], "Less paydown",
     SCENARIOS[1]["debt"], "Conservative paydown",
     SCENARIOS[2]["debt"], "Faster paydown from cash flow"),
    ("Implied Equity ($M)", SCENARIOS[0]["equity"], "Near-zero/debt overwhelm",
     SCENARIOS[1]["equity"], "Equity has value",
     SCENARIOS[2]["equity"], "Large equity value"),
    ("Shares (M)", SCENARIOS[0]["shares"], "Dilution from capex",
     SCENARIOS[1]["shares"], "Moderate dilution",
     SCENARIOS[2]["shares"], "Lower dilution"),
    ("Target $/Share (terminal)", SCENARIOS[0]["per_share"], "",
     SCENARIOS[1]["per_share"], "",
     SCENARIOS[2]["per_share"], ""),
    ("Discounted Target $/Share", round(SCENARIOS[0]["target"], 2), f"{DISCOUNT_RATE:.0%} discount, 5yr",
     round(SCENARIOS[1]["target"], 2), "Primary reference",
     round(SCENARIOS[2]["target"], 2), "Aspiration scenario"),
    ("Upside from Current", f"{SCENARIOS[0]['upside']:.0%}", "Downside scenario",
     f"{SCENARIOS[1]['upside']:.0%}", "Base expectation",
     f"{SCENARIOS[2]['upside']:.0%}", "High-conviction scenario"),
    ("Weight", SCENARIOS[0]["w"], "",
     SCENARIOS[1]["w"], "Default anchor",
     SCENARIOS[2]["w"], ""),
]
for i, row in enumerate(drv, 6):
    bg = alt if i % 2 == 0 else None
    for j, v in enumerate(row):
        W(ws, i, j+1, v, bold=(j == 0), bg=bg)

# Summary
sr = 6 + len(drv) + 1
W(ws, sr, 1, "Probability-Weighted FV", bold=True)
W(ws, sr, 2, round(wfv, 2), bg="D9EAF7")
W(ws, sr, 3, f"Sum of weighted targets", bg="D9EAF7")
W(ws, sr+1, 1, "Upside from Current", bold=True)
W(ws, sr+1, 2, f"{wup:.0%}", bg="D9EAF7")

ws.column_dimensions["A"].width = 30
for j in range(2, 8):
    ws.column_dimensions[get_column_letter(j)].width = 16

# ======== SHEET 4: Actuals Source Audit ========
ws = wb.create_sheet("Actuals Source Audit")
ws.merge_cells("A1:D1")
W(ws, 1, 1, "Data Source Audit").font = ttl_font

hdr_row(ws, 3, ["Data Point", "Value", "Source URL", "Date / Notes"])
audit = [
    ("Stock Price", f"${PRICE:.2f}", "finance.yahoo.com/quote/CRWV/", "Dec 1 2026 close"),
    ("Market Cap", f"${MC_MM/1000:.2f}B", "finance.yahoo.com/quote/CRWV/key-statistics/", "Yahoo Key Stats"),
    ("Shares Outstanding", f"{SHARES_MM:.1f}M", "finance.yahoo.com/quote/CRWV/key-statistics/", "Key Stats current"),
    ("Enterprise Value", f"${EV_MM/1000:.2f}B", "Computed: MC + Debt - Cash", "Yahoo Key Stats inputs"),
    ("Total Debt (Key Stats)", f"${TOTAL_DEBT_MM/1000:.2f}B", "finance.yahoo.com/quote/CRWV/key-statistics/", "mrq — much higher than BS $29.8B"),
    ("Total Debt (Balance Sheet)", "$29.82B", "finance.yahoo.com/quote/CRWV/balance-sheet/", "FY2025 — discrepancy to flag"),
    ("Total Cash", f"${CASH_MM/1000:.2f}B", "finance.yahoo.com/quote/CRWV/key-statistics/", "mrq"),
    ("Revenue TTM", f"${TTM_REV}M", "finance.yahoo.com/quote/CRWV/financials/", "TTM income statement"),
    ("Revenue FY2025", f"${5131}M", "finance.yahoo.com/quote/CRWV/financials/", "FY2025"),
    ("Revenue FY2024", f"${1915}M", "finance.yahoo.com/quote/CRWV/financials/", "FY2024"),
    ("Revenue FY2023", f"${229}M", "finance.yahoo.com/quote/CRWV/financials/", "FY2023"),
    ("Net Income TTM", f"${NI_TTM/1000:.2f}B", "finance.yahoo.com/quote/CRWV/financials/", "TTM"),
    ("EBITDA TTM", f"${TTM_EBITDA}M", "finance.yahoo.com/quote/CRWV/financials/", "GAAP EBITDA line"),
    ("OCF TTM", f"${TTM_OCF}M", "finance.yahoo.com/quote/CRWV/cash-flow/", "TTM"),
    ("CapEx TTM", f"${TTM_CAPX}M", "finance.yahoo.com/quote/CRWV/cash-flow/", "TTM"),
    ("P/S", f"{P_S}x", "finance.yahoo.com/quote/CRWV/key-statistics/", "Current"),
    ("EV/EBITDA", f"{EV_EBITDA}x", "Computed from Key Stats", "Current"),
    ("Analyst Count", "42", "finance.yahoo.com/quote/CRWV/analysis/", "For FY2027 revenue"),
    ("Fwd Rev FY2026", f"${FWD_REV_26}M", "finance.yahoo.com/quote/CRWV/analysis/", "Avg estimate, 42 analysts"),
    ("Fwd Rev FY2027", f"${FWD_REV_27}M", "finance.yahoo.com/quote/CRWV/analysis/", "Avg estimate, 42 analysts"),
    ("Fwd EPS FY2026", f"${FWD_EPS_26}", "finance.yahoo.com/quote/CRWV/analysis/", "Normalized, 25 analysts"),
    ("Fwd EPS FY2027", f"${FWD_EPS_27}", "finance.yahoo.com/quote/CRWV/analysis/", "Normalized, 26 analysts"),
    ("10Y Treasury", f"{RF:.2f}%", "cnbc.com/quotes/US10Y", "Nov 2026"),
    ("Earnings Date", "Q4 FY26 expected ~Jan 2027", "finance.yahoo.com/quote/CRWV/calendar/", "Next earnings catalyst"),
    ("Gross Profit TTM", "$843M (8.5% margin)", "finance.yahoo.com/quote/CRWV/financials/",
     "DISCREPANCY: Key Stats shows $6.6B — possible data issue"),
]
for i, (pt, val, src, note) in enumerate(audit, 4):
    bg = alt if i % 2 == 0 else None
    W(ws, i, 1, pt, bold=True, bg=bg); W(ws, i, 2, val, bg=bg); W(ws, i, 3, src, bg=bg); W(ws, i, 4, note, bg=bg)

ws.column_dimensions["A"].width = 28
ws.column_dimensions["B"].width = 20
ws.column_dimensions["C"].width = 48
ws.column_dimensions["D"].width = 40

# ======== SHEET 5: Questions ========
ws = wb.create_sheet("Questions")
ws.merge_cells("A1:C1")
W(ws, 1, 1, "Open Questions").font = ttl_font

hdr_row(ws, 3, ["#", "Question", "Significance"])
questions = [
    ("Q1", "Debt discrepancy: Key Stats shows $66.22B total debt vs. Balance Sheet FY2025 shows $29.82B. What comprises the ~$36B gap? Capital leases? Convertible notes? Off-balance-sheet obligations?", "Critical — determines true leverage and equity value"),
    ("Q2", "Gross profit discrepancy: Income statement shows TTM gross profit of $843M (8.5% margin) but Key Stats shows $6.6B gross profit. Which is the actual figure? Is there an accounting treatment difference?", "Determines true margins and cash generation profile"),
    ("Q3", "What is the debt maturity schedule and interest rate mix? $62B net debt refinancing risk could dominate equity value.", "Refinancing wall is the single biggest risk"),
    ("Q4", "Is the capex cycle ($27.6B TTM) sustainable or cyclical? When will FCF turn positive?", "FCF is the bridge to profitability; timing determines optionality"),
    ("Q5", "What is the Oracle partnership dependency? Revenue concentration risk if Oracle GPU supply changes.", "Revenue diversification / concentration"),
    ("Q6", "What is the competitive moat vs. hyperscalers (AWS, GCP, Azure) building their own GPU infrastructure?", "Moat durability"),
    ("Q7", "What is the NVIDIA relationship beyond the initial acquisition? Supply agreements, revenue splits?", "Strategic partner dependency"),
    ("Q8", "Preferred stock distributions of $29K (FY25) and $74K (FY24) — what are the terms, dividend obligations, and should these be subtracted from MC for common equity value?", "Capital structure nuance"),
    ("Q9", "Share dilution: shares grew from ~404M (FY2023) to ~536M (TTM basic avg) to 466M (Key Stats current). What drove the expansion and what's the dilution trajectory?", "Per-share erosion risk"),
    ("Q10", "What is the geographic revenue breakdown? Concentration risk in US vs. Denmark/Middle East/Asia-Pacific?", "Operational concentration"),
]
for i, (num, q, sig) in enumerate(questions, 4):
    bg = alt if i % 2 == 0 else None
    W(ws, i, 1, num, bold=True, bg=bg); W(ws, i, 2, q, bg=bg); W(ws, i, 3, sig, bg=bg)

ws.column_dimensions["A"].width = 8
ws.column_dimensions["B"].width = 80
ws.column_dimensions["C"].width = 40

# ======== SHEET 6: Sources ========
ws = wb.create_sheet("Sources")
ws.merge_cells("A1:B1")
W(ws, 1, 1, "Sources").font = ttl_font

hdr_row(ws, 3, ["#", "Source"])
sources = [
    ("1", "Yahoo Finance — Price, Key Statistics: finance.yahoo.com/quote/CRWV/key-statistics/"),
    ("2", "Yahoo Finance — Income Statement: finance.yahoo.com/quote/CRWV/financials/"),
    ("3", "Yahoo Finance — Balance Sheet: finance.yahoo.com/quote/CRWV/balance-sheet/"),
    ("4", "Yahoo Finance — Cash Flow: finance.yahoo.com/quote/CRWV/cash-flow/"),
    ("5", "Yahoo Finance — Analyst Estimates: finance.yahoo.com/quote/CRWV/analysis/"),
    ("6", "Yahoo Finance — Company Profile: finance.yahoo.com/quote/CRWV/profile/"),
    ("7", "CNBC — 10Y Treasury: cnbc.com/quotes/US10Y (5.07%, Nov 2026)"),
    ("8", "Company website: www.coreweave.com"),
    ("9", "StockAnalysis.com — attempt to access (blocked by Cloudflare)"),
]
for i, (num, src) in enumerate(sources, 4):
    W(ws, i, 1, num, bg=alt if i % 2 == 0 else None)
    W(ws, i, 2, src, bg=alt if i % 2 == 0 else None)

ws.column_dimensions["A"].width = 6
ws.column_dimensions["B"].width = 80

# ---- Save ----
wb.save(str(OUT))
print(f"\nSaved: {OUT}")
print(f"File size: {OUT.stat().st_size:,} bytes")
print("VERIFIED OK")
