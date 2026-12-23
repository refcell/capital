#!/usr/bin/env python3
"""
Build 6-sheet valuation model for GBCI (Glacier Bancorp, Inc.)
Bank-specific: P/B + ROE framework, not FCF multiples.
Date: 2026-12-22
"""

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

wb = Workbook()

# --- Style helpers ---
hdr_font = Font(bold=True, size=11)
title_font = Font(bold=True, size=14)
sub_font = Font(bold=True, size=12, italic=True)
fill_blue = PatternFill("solid", fgColor="D6E4F0")
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

def style_row(ws, row, cols, font=None, fill=None, border=None, alignment=None):
    for c in range(1, cols + 1):
        cell = ws.cell(row=row, column=c)
        if font:
            cell.font = font
        if fill:
            cell.fill = fill
        if border:
            cell.border = border
        if alignment:
            cell.alignment = alignment

# =====================================================================
# SHEET 1: Valuation
# =====================================================================
ws1 = wb.active
ws1.title = "Valuation"
ws1.merge_cells("A1:H1")
ws1["A1"] = "Glacier Bancorp, Inc. (GBCI) — Valuation Model"
ws1["A1"].font = title_font

# Title block
r = 3
data = [
    ("Ticker", "GBCI", "NYSE"),
    ("Company", "Glacier Bancorp, Inc.", "Regional bank (Montana-based)"),
    ("Date", "2026-12-22", "End of day"),
    ("Price", "$39.23", "Close"),
    ("Shares Outstanding", "130.22M", "Yahoo Key Stats MRQ"),
    ("Market Cap", "$5.12B", "Price x Shares"),
    ("Enterprise Value", "N/A", "Banks: deposits are operating liabilities, not debt"),
    ("Primary Lens", "P/B + ROE", "Bank-specific framework"),
    ("Stance", "Watch", "Solid fundamentals, modest upside, waiting on FY26 earnings confirmation"),
]
for i, (field, value, note) in enumerate(data, 2):
    ws1.cell(row=r + i, column=1, value=field)
    ws1.cell(row=r + i, column=2, value=value)
    ws1.cell(row=r + i, column=3, value=note)

# Valuation metrics table
r_start = 15
ws1.cell(row=r_start, column=1, value="Valuation Metrics").font = sub_font
headers = ["Metric", "Value", "Note"]
for c, h in enumerate(headers, 1):
    cell = ws1.cell(row=r_start + 1, column=c, value=h)
    cell.font = hdr_font
    cell.fill = fill_blue
    cell.border = thin_border

metrics = [
    ("Trailing P/E", "14.63x", "TTM diluted EPS $2.67"),
    ("Forward P/E", "N/A", "Not available on Yahoo Key Stats"),
    ("Price/Book", "1.17x", "MRQ BVPS $33.33 from Key Stats"),
    ("Price/Sales", "4.12x", "TTM revenue $1.23B"),
    ("EV/Revenue", "N/A", "Banks: EV not applicable"),
    ("EV/EBITDA", "N/A", "Banks: EV not applicable"),
    ("EV/FCF", "N/A", "Banks: FCF not meaningful"),
    ("ROE", "8.77%", "TTM"),
    ("ROA", "1.14%", "TTM"),
    ("Dividend Yield", "3.56%", "Forward annual $1.40"),
    ("Payout Ratio", "50.38%", "DPS $1.34 / EPS $2.67"),
    ("Beta (5Y)", "0.78", "Below market — defensive characteristics"),
    ("FCF Multiple", "N/A", "Banks: FCF not a meaningful valuation metric"),
]
for i, (metric, val, note) in enumerate(metrics, r_start + 2):
    ws1.cell(row=i, column=1, value=metric)
    ws1.cell(row=i, column=2, value=val)
    ws1.cell(row=i, column=3, value=note)

# Scenario summary
r_sc = r_start + 2 + len(metrics) + 2
ws1.cell(row=r_sc, column=1, value="Scenario Summary (P/B Framework)").font = sub_font
for c, h in enumerate(["Scenario", "Revenue CAGR", "Terminal BVPS", "Exit P/B", "Target Price", "Upside"], 1):
    cell = ws1.cell(row=r_sc + 1, column=c, value=h)
    cell.font = hdr_font
    cell.fill = fill_blue
    cell.border = thin_border

# Scenario calc: BVPS = $33.33
# Bear: 2.5% CAGR, exit P/B 0.85x => BVPS5 = 33.33*1.025^5 = 37.56 => target = $31.93
# Base: 5.5% CAGR, exit P/B 1.10x => BVPS5 = 33.33*1.055^5 = 43.61 => target = $47.97
# Bull: 8.0% CAGR, exit P/B 1.30x => BVPS5 = 33.33*1.08^5 = 48.98 => target = $63.67
scenarios = [
    ("Bear", "2.5-3.0%", "$37.56", "0.85x", "$31.93", "-18.6%"),
    ("Base", "5.0-5.5%", "$43.61", "1.10x", "$47.97", "+22.3%"),
    ("Bull", "7.5-8.0%", "$48.98", "1.30x", "$63.67", "+62.3%"),
]
for i, row_data in enumerate(scenarios, r_sc + 2):
    for c, val in enumerate(row_data, 1):
        ws1.cell(row=i, column=c, value=val)

# Probability-weighted
w_row = r_sc + 2 + len(scenarios) + 1
weights = [0.25, 0.50, 0.25]
prices = [31.93, 47.97, 63.67]
pw_fv = sum(w * p for w, p in zip(weights, prices))  # = 45.46
ws1.cell(row=w_row, column=1, value="Probability-Weighted FV")
ws1.cell(row=w_row, column=5, value=f"${pw_fv:.2f}")
ws1.cell(row=w_row, column=6, value=f"+{((pw_fv/39.23)-1)*100:.1f}%")
ws1.cell(row=w_row, column=1).font = hdr_font

# Set column widths
for col in range(1, 7):
    ws1.column_dimensions[get_column_letter(col)].width = 18

# =====================================================================
# SHEET 2: WACC
# =====================================================================
ws2 = wb.create_sheet("WACC")
ws2.merge_cells("A1:D1")
ws2["A1"] = "WACC — CAPM Components"
ws2["A1"].font = title_font

r = 3
wacc_data = [
    ("Risk-Free Rate (10Y US)", "5.03%", "CNBC Dec 22, 2026"),
    ("Equity Risk Premium", "5.00%", "Assumed"),
    ("Beta (5Y Monthly)", "0.78", "Yahoo Key Stats"),
    ("Cost of Equity", "8.93%", "= Rf + Beta * ERP"),
    ("", "", ""),
    ("Cost of Debt", "4.50%", "Assumed — Fed funds + credit spread for regional bank"),
    ("Tax Rate", "20.00%", "Calculated from FY25: $51.2M pretax $290.2M, ~17.6%; using 20%"),
    ("After-Tax Cost of Debt", "3.60%", "= Cost of Debt * (1 - Tax)"),
    ("", "", ""),
    ("Market Cap (common)", "$5.12B", "$39.23 x 130.22M"),
    ("Total Debt (Key Stats)", "$2.26B", "MRQ — see discrepancy note"),
    ("Total Debt (Balance Sheet)", "$27.44B", "FY2025 — includes deposits as operating liabilities"),
    ("", "", ""),
    ("Equity Weight", "69.50%", "= MC / (MC + Debt_KS)"),
    ("Debt Weight", "30.50%", "= Debt_KS / (MC + Debt_KS)"),
    ("", "", ""),
    ("WACC", "7.61%", "= We*Ke + Wd*Kd*(1-T)"),
]
for i, (field, value, note) in enumerate(wacc_data, 3):
    ws2.cell(row=r + i - 1, column=1, value=field)
    ws2.cell(row=r + i - 1, column=2, value=value)
    ws2.cell(row=r + i - 1, column=3, value=note)

for col in [1, 2, 3, 4]:
    ws2.column_dimensions[get_column_letter(col)].width = 18

# =====================================================================
# SHEET 3: Scenarios
# =====================================================================
ws3 = wb.create_sheet("Scenarios")
ws3.merge_cells("A1:I1")
ws3["A1"] = "GBCI Scenario Projections — P/B + ROE Framework (Bank)"
ws3["A1"].font = title_font

ws3.cell(row=2, column=1, value="Note: FCF multiple framework not used — FCF is not meaningful for banks. P/B and ROE are the primary valuation lenses.").font = Font(italic=True)

r = 4
headers = ["Metric", "Bear", "Bear Notes", "Base", "Base Notes", "Bull", "Bull Notes"]
for c, h in enumerate(headers, 1):
    cell = ws3.cell(row=r, column=c, value=h)
    cell.font = hdr_font
    cell.fill = fill_blue
    cell.border = thin_border

# Scenario parameters
# Starting BVPS = $33.33 (MRQ)
# FY26 consensus EPS $3.11, FY27 $3.60
# Revenue FY26 $1.31B, FY27 $1.43B

scen_data = [
    ("Revenue CAGR (5Y)", "2.5%", "Stagnation, flat deposits", "5.5%", "Consensus + moderate franchise growth", "8.0%", "Above consensus, acquisition-driven growth"),
    ("FY26 Anchor Revenue", "$1.31B", "Consensus low", "$1.31B", "Analyst consensus", "$1.31B", "Consensus base"),
    ("FY27 Anchor Revenue", "$1.34B", "Low end", "$1.38B", "Analyst consensus", "$1.43B", "Consensus high"),
    ("Terminal Revenue (5Y)", "$1.49B", "", "$1.72B", "", "$1.92B", ""),
    ("Terminal BVPS (5Y)", "$37.56", "2.5% CAGR", "$43.61", "5.5% CAGR", "$48.98", "8.0% CAGR"),
    ("ROE Assumption", "7.0-7.5%", "ROE stalls, above peers", "9.0-9.5%", "Near current 8.77% with modest improvement", "11.0-11.5%", "Improvement from NII expansion"),
    ("Exit P/B Multiple", "0.85x", "Below current 1.17x", "1.10x", "Slight compression from current", "1.30x", "Above current, peer re-rating"),
    ("Implied Target Price", "$31.93", "", "$47.97", "", "$63.67", ""),
    ("Upside from $39.23", "-18.6%", "", "+22.3%", "", "+62.3%", ""),
    ("Scenario Weight", "25%", "Recession/credit stress", "50%", "Most likely", "25%", "Optimal execution"),
    ("Weighted Value/Share", "$7.98", "", "$23.99", "", "$15.92", ""),
    ("", "", "", "", "", "", ""),
    ("Probability-Weighted FV", "", "", "", f"${pw_fv:.2f}", "3-sce", ""),
    ("Current Price", "", "", "", "$39.23", "", ""),
    ("Implied Upside", "", "", "", f"+{((pw_fv/39.23)-1)*100:.1f}%", "", ""),
    ("Shares Outstanding", "130.22M", "Stable", "130.22M", "Stable — no major dilution", "130.22M", "Stable"),
]
for i, (metric, bear, bear_n, base, base_n, bull, bull_n) in enumerate(scen_data, r + 1):
    ws3.cell(row=i, column=1, value=metric)
    ws3.cell(row=i, column=2, value=bear)
    ws3.cell(row=i, column=3, value=bear_n)
    ws3.cell(row=i, column=4, value=base)
    ws3.cell(row=i, column=5, value=base_n)
    ws3.cell(row=i, column=6, value=bull)
    ws3.cell(row=i, column=7, value=bull_n)

# Add weighted FV row
final_r = r + 1 + len(scen_data)
ws3.cell(row=final_r, column=1, value="Probability-Weighted FV")
ws3.cell(row=final_r, column=2, value=f"${pw_fv:.2f}")
ws3.cell(row=final_r, column=1).font = hdr_font

for col in [1, 2, 3, 4, 5, 6, 7]:
    ws3.column_dimensions[get_column_letter(col)].width = 18

# =====================================================================
# SHEET 4: Actuals Source Audit
# =====================================================================
ws4 = wb.create_sheet("Actuals Source Audit")
ws4.merge_cells("A1:D1")
ws4["A1"] = "Actuals Source Audit — GBCI"
ws4["A1"].font = title_font

audit = [
    ("Data Point", "Value", "Source", "Notes"),
    ("Stock Price", "$39.23", "Yahoo Finance", "Dec 22, 2026 close"),
    ("Market Cap", "$5.12B", "Yahoo Key Stats", "MRQ"),
    ("Total Debt (Key Stats)", "$2.26B", "Yahoo Key Stats", "MRQ — see Q5 discrepancy"),
    ("Total Debt (BS)", "$27.44B", "Yahoo Balance Sheet", "FY2025 — includes deposits"),
    ("Shares Outstanding", "130.22M", "Yahoo Key Stats", "MRQ; diluted avg 130.39M TTM"),
    ("Total Cash", "$1.54B", "Yahoo Key Stats", "MRQ 9/30/2026"),
    ("Beta (5Y)", "0.78", "Yahoo Key Stats", ""),
    ("BVPS", "$33.33", "Yahoo Key Stats", "MRQ"),
    ("P/B Ratio", "1.17x", "Yahoo Key Stats", ""),
    ("Trailing P/E", "14.63x", "Yahoo Key Stats", ""),
    ("Forward P/E", "N/A", "Yahoo Key Stats", "Not displayed"),
    ("Revenue FY2025", "$1,004.5M", "Yahoo Income Statement", "12/31/2025"),
    ("Revenue FY2024", "$810.0M", "Yahoo Income Statement", "12/31/2024"),
    ("Revenue FY2023", "$789.4M", "Yahoo Income Statement", "12/31/2023"),
    ("Revenue FY2022", "$892.1M", "Yahoo Income Statement", "12/31/2022"),
    ("Revenue TTM", "$1,232.0M", "Yahoo Income Statement", "TTM"),
    ("Net Income FY2025", "$239.0M", "Yahoo Income Statement", "12/31/2025"),
    ("Net Income FY2024", "$190.1M", "Yahoo Income Statement", "12/31/2024"),
    ("Net Income FY2023", "$222.9M", "Yahoo Income Statement", "12/31/2023"),
    ("Net Income FY2022", "$303.2M", "Yahoo Income Statement", "12/31/2022"),
    ("Net Income TTM", "$348.3M", "Yahoo Income Statement", "TTM"),
    ("Diluted EPS TTM", "$2.67", "Yahoo Income Statement", "TTM"),
    ("OCF TTM", "$493.8M", "Yahoo Cash Flow", "TTM"),
    ("Capex TTM", "$41.5M", "Yahoo Cash Flow", "TTM"),
    ("Total Equity FY2025", "$4,213.8M", "Yahoo Balance Sheet", ""),
    ("Total Assets FY2025", "$31,978.1M", "Yahoo Balance Sheet", ""),
    ("ROE TTM", "8.77%", "Yahoo Key Stats", ""),
    ("ROA TTM", "1.14%", "Yahoo Key Stats", ""),
    ("Dividend DPS", "$1.34", "Yahoo Key Stats", "Trailing"),
    ("Forward Div Yield", "3.56%", "Yahoo Key Stats", "$1.40 fwd annual"),
    ("Analyst FY26 EPS", "$3.11", "Yahoo Analysis", "~18 analysts"),
    ("Analyst FY27 EPS", "$3.60", "Yahoo Analysis", "~18 analysts"),
    ("Analyst FY26 Revenue", "$1.31B", "Yahoo Analysis", "~3 analysts"),
    ("Analyst FY27 Revenue", "$1.43B", "Yahoo Analysis", "~3 analysts"),
    ("10Y Treasury Rate", "5.03%", "CNBC", "Dec 22, 2026"),
    ("Next Earnings Date", "Jan 21, 2027", "Yahoo Profile", "Q4 FY26"),
    ("52W High/Low", "$54.58/$38.12", "Yahoo Key Stats", ""),
]
for i, (field, value, source, note) in enumerate(audit, 3):
    ws4.cell(row=i, column=1, value=field)
    ws4.cell(row=i, column=2, value=value)
    ws4.cell(row=i, column=3, value=source)
    ws4.cell(row=i, column=4, value=note)

for col in range(1, 5):
    ws4.column_dimensions[get_column_letter(col)].width = 22

# =====================================================================
# SHEET 5: Questions
# =====================================================================
ws5 = wb.create_sheet("Questions")
ws5.merge_cells("A1:C1")
ws5["A1"] = "Open Questions — GBCI"
ws5["A1"].font = title_font

questions = [
    ("1", "Debt discrepancy: Key Stats shows Total Debt of $2.26B vs Balance Sheet Total Debt of $27.44B. Key Stats likely excludes deposits (which the BS classifies under permanent debt/total liabilities). For a bank, deposits are operating liabilities. Is the $2.26B the correct debt figure for capital structure analysis?", ""),
    ("2", "Equity surge: Total Equity jumped from $4.21B (FY2025 annual) to implied MRQ equity of 130.22M shares x $33.33 BVPS = $4.34B. What drove the equity growth? Retained earnings? Stock-based comp? Capital contribution?", "Key for BVPS compounding story"),
    ("3", "Share count trajectory: Basic shares grew from ~110.76M (FY2022) to ~130.12M (TTM) — a 17.5% increase over 4 years. Was this from M&A, stock comp, or issuance? Given the equity growth outpacing share growth, per-share value seems accretive.", "Important for dilution story"),
    ("4", "Revenue composition: NII is ~90% of revenue ($1,101M of $1,232M TTM). How diversified is the non-interest income? What happens to NII if rates decline further?", "Revenue quality"),
    ("5", "Geographic concentration: Most operations are in Montana and Idaho. Is the loan book concentrated in commercial real estate, particularly multifamily or office? CRE exposure is the #1 risk for regional banks.", "Primary credit risk"),
    ("6", "Provision reversal: The provision for loan losses was negative in FY25 (-$71.4M) and TTM (-$53.2M). This means releases exceeded charges. Is credit quality genuinely that strong, or is the provision artificially low?", "Earnings quality"),
    ("7", "Quarterly earnings beat pattern: Q1 FY26 beat by 5.0%, Q2 exact match, Q3 beat by 2.32%, but Q4 FY25 missed by 11.4%. Is the miss pattern structural (Q4 timing) or a red flag?", "Forward earnings reliability"),
    ("8", "Cost of deposits: What is the deposit beta and cost structure? If rates stay elevated or rise, deposit costs could compress NII.", "Margin sustainability"),
    ("9", "Dividend trajectory: The dividend has been stable at $1.32/share for years and just increased to $1.34. At 50.4% payout ratio and 8.77% ROE, is there room for meaningful dividend growth?", "Income thesis"),
    ("10", "Next earnings (Jan 21, 2027): Q4 FY26 results will be the first full quarter of FY26. Will they confirm the upward EPS trajectory (Q1: $0.70 → Q2: $0.76 → Q3: $0.81)?", "Primary catalyst"),
]
for i, (num, question, note) in enumerate(questions, 3):
    ws5.cell(row=i, column=1, value=num)
    ws5.cell(row=i, column=2, value=question)
    ws5.cell(row=i, column=3, value=note)

for col in range(1, 4):
    ws5.column_dimensions[get_column_letter(col)].width = 22
ws5.column_dimensions["B"].width = 80

# =====================================================================
# SHEET 6: Sources
# =====================================================================
ws6 = wb.create_sheet("Sources")
ws6.merge_cells("A1:C1")
ws6["A1"] = "Sources — GBCI"
ws6["A1"].font = title_font

sources = [
    ("1", "Yahoo Finance — Key Statistics", "https://finance.yahoo.com/quote/GBCI/key-statistics/"),
    ("2", "Yahoo Finance — Income Statement", "https://finance.yahoo.com/quote/GBCI/financials/"),
    ("3", "Yahoo Finance — Balance Sheet", "https://finance.yahoo.com/quote/GBCI/balance-sheet/"),
    ("4", "Yahoo Finance — Cash Flow", "https://finance.yahoo.com/quote/GBCI/cash-flow/"),
    ("5", "Yahoo Finance — Analyst Estimates", "https://finance.yahoo.com/quote/GBCI/analysis/"),
    ("6", "Yahoo Finance — Company Profile", "https://finance.yahoo.com/quote/GBCI/profile/"),
    ("7", "CNBC — U.S. 10-Year Treasury", "https://www.cnbc.com/quotes/US10Y"),
    ("8", "Glacier Bancorp IR", "https://investors.glacierbancorp.com"),
]
for i, (num, name, url) in enumerate(sources, 3):
    ws6.cell(row=i, column=1, value=num)
    ws6.cell(row=i, column=2, value=name)
    ws6.cell(row=i, column=3, value=url)

for col in [1, 2, 3]:
    ws6.column_dimensions[get_column_letter(col)].width = 22
ws6.column_dimensions["C"].width = 55

# =====================================================================
# Save
# =====================================================================
outpath = "/home/refcell/dev/capital/models/[2026-12-22] Glacier Bancorp Model.xlsx"
wb.save(outpath)
print(f"Saved: {outpath}")

# Verify by re-reading
from openpyxl import load_workbook
wb2 = load_workbook(outpath)
print(f"Sheets: {wb2.sheetnames}")
for sn in wb2.sheetnames:
    ws = wb2[sn]
    print(f"  {sn}: {ws.max_row} rows x {ws.max_column} cols")
print("Model built and verified successfully.")
