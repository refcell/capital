#!/usr/bin/env python3
"""Sonos (SONO) - 6-sheet valuation model.
Data: Yahoo Finance, 2026-12-21 close $20.88.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

wb = Workbook()

header_font = Font(bold=True, underline="single", size=11)
title_font = Font(bold=True, size=14)
subtitle_font = Font(italic=True, size=10)
header_fill = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)

def c(ws, row, col, value, font=None, border=False, fill=False):
    cell = ws.cell(row=row, column=col, value=value)
    if font:
        cell.font = font
    if border:
        cell.border = thin_border
    if fill:
        cell.fill = header_fill
    return cell

def write_table(ws, data, start_row, header_row=None):
    """Write table data starting at start_row. If header_row provided, write that first."""
    if header_row:
        for i, v in enumerate(header_row, 1):
            c(ws, start_row, i, v, font=header_font, fill=True, border=True)
        r = start_row + 1
    else:
        r = start_row
    for row_data in data:
        for i, v in enumerate(row_data, 1):
            c(ws, r, i, v, border=True)
        r += 1
    return r


# ==================== SHEET 1: Valuation ====================
ws1 = wb.active
ws1.title = "Valuation"
ws1.merge_cells("A1:D1")
c(ws1, 1, 1, "Sonos, Inc. (SONO) - Valuation", font=title_font)

c(ws1, 2, 1, "Date: 2026-12-21 | NasdaqGS - Consumer Electronics", font=subtitle_font)
c(ws1, 3, 1, "Wireless, portable, and home audio products and services", font=subtitle_font)
c(ws1, 4, 1, "Primary lens: Forward P/E on analyst consensus (single analyst, thin coverage)", font=subtitle_font)
c(ws1, 5, 1, "Stance: Watch - turnaround confirmed but analyst coverage minimal and only 1 analyst", font=subtitle_font)

val_data = [
    ("Field", "Value", "Comment"),
    ("Price (close)", "$20.88", "As of 2026-12-19 close"),
    ("Shares Outstanding", "117.64M", "Yahoo Key Stats, MRQ"),
    ("Market Cap", "$2.28B", "Price * shares"),
    ("Total Cash", "$227.14M", "MRQ, Yahoo Key Stats Total Cash"),
    ("Total Debt", "$57.65M", "Operating lease obligation, MRQ"),
    ("Enterprise Value", "$2.12B", "MC + Debt - Cash"),
    ("Net Cash Position", "$169.49M", "Cash exceeds debt by comfortable margin"),
    ("Trailing P/E", "26.60x", "GAP EPS $0.75 TTM (normalized $1.23)"),
    ("Forward P/E", "N/A", "Not available - only 1 analyst covering"),
    ("P/S (TTM)", "1.54x", "Revenue $1.55B TTM"),
    ("P/FCF (TTM)", "32.6x", "Levered FCF $69.89M TTM"),
    ("EV/Revenue", "1.37x", "EV $2.12B / rev $1.55B"),
    ("EV/EBITDA", "15.65x", "GAP EBITDA $135.1M TTM"),
    ("EV/Norm EBITDA", "11.5x", "Norm EBITDA $183.8M TTM"),
    ("P/B", "5.93x", "BVPS $3.30, equity $387.6M"),
    ("Beta (5Y Monthly)", "1.88", "High beta - consumer electronics cyclicality"),
    ("TTM Gross Margin", "47.0%", "Growth improving from ~40% in FY2023"),
    ("Quarterly Rev Growth", "+19.60% YoY", "Strongest YoY growth in 4 years"),
    ("ROE (TTM)", "24.12%", "Significant improvement from turnaround"),
    ("ROA (TTM)", "5.08%", "Reflects improving profitability"),
    ("Profit Margin (TTM)", "5.79%", "GAP; normalized margin ~9.7%"),
]

for i, (field, value, comment) in enumerate(val_data, 2):
    c(ws1, i, 1, field, font=header_font if i == 2 else None, border=True, fill=i == 2)
    c(ws1, i, 2, value, border=True)
    c(ws1, i, 3, comment, border=True)

for col in range(1, 4):
    ws1.column_dimensions[get_column_letter(col)].width = 25 if col == 1 else 35

print("Sheet 1 done")


# ==================== SHEET 2: WACC ====================
ws2 = wb.create_sheet("WACC")
ws2.merge_cells("A1:C1")
c(ws2, 1, 1, "WACC - CAPM Components", font=title_font)

rfr = 5.016  # 10Y US Treasury, CNBC 2026-12-21
erp = 5.0    # Standard equity risk premium
beta = 1.88  # 5Y monthly beta, Yahoo Key Stats
cost_of_equity = rfr + beta * erp  # 5.016 + 1.88 * 5.0 = 14.42%
# Cost of debt: approximate from low debt level. Operating lease rate ~4-5%
cost_of_debt = 4.5
# Tax rate: 0.06 in FY2026, but historically 0.26. Use 26% for forward.
tax_rate = 0.26
# Market weights
market_cap = 2280  # $M
total_debt = 57.7  # $M
total_cap = market_cap + total_debt
eq_weight = market_cap / total_cap  # 0.975
debt_weight = total_debt / total_cap  # 0.025
wacc = eq_weight * cost_of_equity + debt_weight * cost_of_debt * (1 - tax_rate)

wacc_data = [
    ("Component", "Value", "Comment"),
    ("Risk-Free Rate (10Y US)", f"{rfr:.2f}%", "CNBC, 2026-12-21"),
    ("Equity Risk Premium", f"{erp:.1f}%", "Standard assumption"),
    ("Beta (Levered, 5Y Monthly)", f"{beta:.2f}", "Yahoo Key Stats"),
    ("Cost of Equity (Ke)", f"{cost_of_equity:.2f}%", f"Rf + Beta * ERP = {rfr} + {beta} * {erp} = {cost_of_equity:.2f}"),
    ("Cost of Debt (Kd)", f"{cost_of_debt:.1f}%", "Estimate - operating lease rate proxy"),
    ("Tax Rate", f"{tax_rate*100:.0f}%", "Historical rate (FY24-FY25); FY26 anomalously low at 6%"),
    ("", "", ""),
    ("Market Cap ($M)", f"{market_cap:.0f}", ""),
    ("Total Debt ($M)", f"{total_debt:.1f}", "Operating lease obligation"),
    ("Total Capital ($M)", f"{total_cap:.1f}", ""),
    ("Equity Weight", f"{eq_weight:.4f}", ""),
    ("Debt Weight", f"{debt_weight:.4f}", ""),
    ("", "", ""),
    ("WACC", f"{wacc:.2f}%", f"Weighted: {eq_weight:.4f}*{cost_of_equity:.2f} + {debt_weight:.4f}*{cost_of_debt:.1f}*(1-{tax_rate*100}%) = {wacc:.2f}%"),
]

for i, (comp, val, comment) in enumerate(wacc_data, 2):
    c(ws2, i, 1, comp, font=header_font if i == 2 else None, border=True, fill=i == 2)
    c(ws2, i, 2, val, border=True)
    c(ws2, i, 3, comment, border=True)

for col in range(1, 4):
    ws2.column_dimensions[get_column_letter(col)].width = 30

print(f"WACC: {wacc:.2f}%")


# ==================== SHEET 3: Scenarios ====================
ws3 = wb.create_sheet("Scenarios")
ws3.merge_cells("A1:G1")
c(ws3, 1, 1, "Scenario Projections - Forward P/E Framework", font=title_font)
c(ws3, 2, 1, "SONO is a turned-profitable consumer electronics company. Forward P/E on analyst consensus is the primary framework.", font=subtitle_font)
c(ws3, 3, 1, "FCA: 1 analyst covering FY27 $0.81 / FY28 $1.98 normalized EPS. Thin coverage - all projections carry extrapolation uncertainty.", font=subtitle_font)

# Scenario framework using Forward P/E
# Current price: $20.88
# FY27 EPS consensus: $0.81 (only 1 analyst)
# FY28 EPS consensus: $1.98 (only 1 analyst - aggressive 144% growth)
# Revenue growth: +7.96% FY27, +5.72% FY28
# Analyst 1Y PT: $19.62 (BELOW current price - bearish)
# Zacks Rating: Bearish; earnings misses in 2 of last 4 quarters
#
# Recalibration: base case target should align with analyst consensus PT (~$19.62)
# Bear MUST be below current price. Bull aligns with upside catalyst.

shares_mm = 117.64  # millions (current)
current_price = 20.88
mc_mm = 2280  # $M
net_cash_mm = 169.5  # $M (net cash = cash - debt)

# Bear: earnings decelerate, multiple compression
bear_term_eps = 0.70   # Below FY27 consensus - profitability challenges persist
bear_exit_multiple = 12.0  # Compressed - single-analyst thin coverage discount
bear_target = bear_term_eps * bear_exit_multiple  # $8.40
bear_fcf_cagr = 0.0   # Essentially no revenue growth
bear_term_rev = 1546.9 * (1 + 0.00) ** 5  # ~$1547M
bear_adj_fcf_margin = 2.0  # %
bear_target_price = bear_target
bear_weight = 0.25

# Base: near consensus, slight upside
base_term_eps = 0.81   # FY27 consensus as is
base_exit_multiple = 17.0  # Reasonable for turned profitable consumer electronics
base_target = base_term_eps * base_exit_multiple  # $13.77
base_fcf_cagr = 3.0
base_term_rev = 1546.9 * (1 + 0.03) ** 5  # ~$1792M
base_adj_fcf_margin = 3.5
base_target_price = base_target
base_weight = 0.50

# Bull: analyst FY28 EPS materializes, earnings inflection confirmed
bull_term_eps = 1.50   # Conservative take of analyst $1.98 FY28 (40% below)
bull_exit_multiple = 22.0  # Expansion if growth proven
bull_target = bull_term_eps * bull_exit_multiple  # $33.00
bull_fcf_cagr = 7.0
bull_term_rev = 1546.9 * (1 + 0.07) ** 5  # ~$2167M
bull_adj_fcf_margin = 5.0
bull_target_price = bull_target
bull_weight = 0.25

# Check bear < current price
assert bear_target_price < current_price, f"Bear ${bear_target_price} must be < ${current_price}"

# Weighted FV
weighted_fv = (bear_target_price * bear_weight +
               base_target_price * base_weight +
               bull_target_price * bull_weight)

# Upside calculations
bear_upside = (bear_target_price - current_price) / current_price * 100
base_upside = (base_target_price - current_price) / current_price * 100
bull_upside = (bull_target_price - current_price) / current_price * 100
weighted_upside = (weighted_fv - current_price) / current_price * 100

scenario_data = [
    ("Scenario", "Revenue 5Y CAGR", "Terminal Revenue ($M)", "Adj FCF Margin", "Terminal EPS", "Exit P/E", "Target Price", "Upside"),
    ("Bear", f"{bear_fcf_cagr:.1f}%", f"{bear_term_rev:.0f}", f"{bear_adj_fcf_margin:.1f}%", f"${bear_term_eps:.2f}", f"{bear_exit_multiple:.0f}x", f"${bear_target_price:.2f}", f"{bear_upside:+.1f}%"),
    ("Base", f"{base_fcf_cagr:.1f}%", f"{base_term_rev:.0f}", f"{base_adj_fcf_margin:.1f}%", f"${base_term_eps:.2f}", f"{base_exit_multiple:.0f}x", f"${base_target_price:.2f}", f"{base_upside:+.1f}%"),
    ("Bull", f"{bull_fcf_cagr:.1f}%", f"{bull_term_rev:.0f}", f"{bull_adj_fcf_margin:.1f}%", f"${bull_term_eps:.2f}", f"{bull_exit_multiple:.0f}x", f"${bull_target_price:.2f}", f"{bull_upside:+.1f}%"),
    ("", "", "", "", "", "", "", ""),
    ("Weight", "25%", "50%", "25%", "", "", "", ""),
    ("Probability-Weighted FV", "", "", "", "", "", f"${weighted_fv:.2f}", f"{weighted_upside:+.1f}%"),
    ("Current Price", "", "", "", "", "", f"${current_price:.2f}", ""),
    ("", "", "", "", "", "", "", ""),
    ("Framework Note", "Forward P/E on analyst consensus. Only 1 analyst covering.", "", "FCA FY27 EPS $0.81, FY28 $1.98.", "", "", "Thin coverage = all forward assumptions carry significant uncertainty.", ""),
]

for i, row in enumerate(scenario_data, 2):
    for j, v in enumerate(row, 1):
        c(ws3, i, j, v, font=header_font if i == 2 else None, border=True, fill=i == 2)

for col in range(1, 9):
    ws3.column_dimensions[get_column_letter(col)].width = 20

print(f"Bear: ${bear_target_price:.2f} ({bear_upside:+.1f}%)")
print(f"Base: ${base_target_price:.2f} ({base_upside:+.1f}%)")
print(f"Bull: ${bull_target_price:.2f} ({bull_upside:+.1f}%)")
print(f"Weighted FV: ${weighted_fv:.2f} ({weighted_upside:+.1f}%)")


# ==================== SHEET 4: Actuals Source Audit ====================
ws4 = wb.create_sheet("Actuals Source Audit")
ws4.merge_cells("A1:D1")
c(ws4, 1, 1, "Actuals Source Audit", font=title_font)

audit_data = [
    ("Data Point", "Source URL", "Date", "Notes"),
    ("Stock Price", "finance.yahoo.com/quote/SONO/", "2026-12-19 close", "$20.88 regular close"),
    ("After Hours Price", "finance.yahoo.com/quote/SONO/", "2026-12-19 AH", "$20.94"),
    ("Market Cap", "finance.yahoo.com/quote/SONO/key-statistics/", "2026-12-19", "$2.28B"),
    ("Enterprise Value", "finance.yahoo.com/quote/SONO/key-statistics/", "2026-12-19", "$2.12B"),
    ("Shares Outstanding", "finance.yahoo.com/quote/SONO/key-statistics/", "MRQ", "117.64M"),
    ("Total Cash", "finance.yahoo.com/quote/SONO/key-statistics/", "MRQ", "$227.14M"),
    ("Total Debt", "finance.yahoo.com/quote/SONO/key-statistics/", "MRQ", "$57.65M operating lease"),
    ("TTM Revenue", "finance.yahoo.com/quote/SONO/financials/", "TTM", "$1,546.89M"),
    ("TTM Gross Profit", "finance.yahoo.com/quote/SONO/financials/", "TTM", "$726.15M, 47.0% margin"),
    ("TTM Net Income", "finance.yahoo.com/quote/SONO/financials/", "TTM", "$89.60M GAP; $150.45M normalized"),
    ("TTM Diluted EPS", "finance.yahoo.com/quote/SONO/financials/", "TTM", "$0.73 GAP; $1.23 normalized"),
    ("TTM Operating CF", "finance.yahoo.com/quote/SONO/cash-flow/", "TTM", "$144.67M"),
    ("TTM CapEx", "finance.yahoo.com/quote/SONO/cash-flow/", "TTM", "$21.77M"),
    ("TTM Levered FCF", "finance.yahoo.com/quote/SONO/key-statistics/", "TTM", "$69.89M"),
    ("Share Repurchases TTM", "finance.yahoo.com/quote/SONO/cash-flow/", "TTM", "$156.81M"),
    ("FY2026 Revenue", "finance.yahoo.com/quote/SONO/financials/", "9/30/2026", "$1,546.89M"),
    ("FY2025 Revenue", "finance.yahoo.com/quote/SONO/financials/", "9/30/2025", "$1,443.28M"),
    ("FY2024 Revenue", "finance.yahoo.com/quote/SONO/financials/", "9/30/2024", "$1,518.06M"),
    ("FY2023 Revenue", "finance.yahoo.com/quote/SONO/financials/", "9/30/2023", "$1,655.26M"),
    ("FY2026 Net Income", "finance.yahoo.com/quote/SONO/financials/", "9/30/2026", "$89.60M - first profitable year since IPO"),
    ("FY2025 Net Income", "finance.yahoo.com/quote/SONO/financials/", "9/30/2025", "-$61.14M"),
    ("FY2024 Net Income", "finance.yahoo.com/quote/SONO/financials/", "9/30/2024", "-$38.15M"),
    ("Total Assets", "finance.yahoo.com/quote/SONO/balance-sheet/", "9/30/2026", "$937.29M"),
    ("Total Liabilities", "finance.yahoo.com/quote/SONO/balance-sheet/", "9/30/2026", "$549.71M"),
    ("Total Equity", "finance.yahoo.com/quote/SONO/balance-sheet/", "9/30/2026", "$387.58M"),
    ("Beta (5Y Monthly)", "finance.yahoo.com/quote/SONO/key-statistics/", "MRQ", "1.88"),
    ("P/B Ratio", "finance.yahoo.com/quote/SONO/key-statistics/", "Current", "5.93x"),
    ("P/S Ratio", "finance.yahoo.com/quote/SONO/key-statistics/", "Current", "1.54x"),
    ("Trailing P/E", "finance.yahoo.com/quote/SONO/key-statistics/", "Current", "26.60x"),
    ("Analyst Estimates Revenue FY27", "finance.yahoo.com/quote/SONO/analysis/", "2026-12-21", "$1.67B avg, 1 analyst"),
    ("Analyst Estimates Revenue FY28", "finance.yahoo.com/quote/SONO/analysis/", "2026-12-21", "$1.77B avg, 1 analyst"),
    ("Analyst EPS Normalized FY27", "finance.yahoo.com/quote/SONO/analysis/", "2026-12-21", "$0.81, 1 analyst"),
    ("Analyst EPS Normalized FY28", "finance.yahoo.com/quote/SONO/analysis/", "2026-12-21", "$1.98, 1 analyst"),
    ("Earnings Date (Next)", "finance.yahoo.com/quote/SONO/", "Est.", "Feb 2, 2027"),
    ("1Y Target Estimate", "finance.yahoo.com/quote/SONO/", "Current", "$19.62"),
    ("10Y Treasury Yield", "www.cnbc.com/quotes/US10Y", "2026-12-21", "5.016%"),
]

for i, (dp, src, dt, notes) in enumerate(audit_data, 2):
    c(ws4, i, 1, dp, font=header_font if i == 2 else None, border=True, fill=i == 2)
    c(ws4, i, 2, src, border=True)
    c(ws4, i, 3, dt, border=True)
    c(ws4, i, 4, notes, border=True)

for col in range(1, 5):
    ws4.column_dimensions[get_column_letter(col)].width = 35


# ==================== SHEET 5: Questions ====================
ws5 = wb.create_sheet("Questions")
ws5.merge_cells("A1:B1")
c(ws5, 1, 1, "Open Questions", font=title_font)

questions = [
    ("#", "Question"),
    ("1", "Total unusual items are $69.5M TTM ($101.4M in FY25). What constitutes these unusual items? Stock-based compensation, restructuring, acquisition amortization? Understanding the bridge from GAP to normalized earnings is central to the valuation."),
    ("2", "Why is the FY2026 effective tax rate only 6% vs. 26% in FY24-FY25? Is this a one-time benefit (loss carryforward utilization, state tax credits) or structural change? Forward projections should use 26% rate."),
    ("3", "Revenue has been essentially flat for 4 years ($1.55-1.65B) despite a $2.28B market cap implying growth. What catalysts drive the +8-9% growth expected by FY28? New product categories (headphones), geographic expansion, or share gains against Bose/Sony?"),
    ("4", "Share repurchases of $156.8M TTM on $144.7M operating cash flow means buybacks exceed operating cash generation. Is this sustainable? What drives the aggressive buyback program - management confidence in undervaluation, or limited organic growth options?"),
    ("5", "Only 1 analyst covers SONO. Thin sell-side coverage means forward estimates carry significant uncertainty. The FY28 EPS of $1.98 (vs FY27 $0.81) implies 144% growth - is this one-analyst consensus credible?"),
    ("6", "Normalized EPS ($1.23 TTM) vs GAP EPS ($0.73 TTM): a $0.50/share spread. How much of this is stock-based compensation vs. restructuring costs? If SBC is the main driver, it is a real economic cost."),
    ("7", "Q3 FY26 EPS missed estimates (-20%) after Q2 beat (+35%). Is profitability sustainable quarter-to-quarter, or does the business still have cost discipline issues?"),
    ("8", "Sonos went public via IPO in January 2021 at $17 per share. Current price of $20.88 represents only 23% gain over 6 years vs. S&P 500 +300%+. What has changed to justify the current valuation relative to the IPO?"),
    ("9", "The company competes with Bose, Sony, Samsung, Apple (HomePod), and Amazon (Echo) - all massive companies with distribution advantages. What is Sonos's competitive moat beyond brand recognition among audiophiles?"),
    ("10", "Quarterly revenue growth of +19.6% YoY is the fastest in 4 years. Is this a reacceleration or base effect from FY25 revenue of $1.44B (lowest in 4 years)?"),
]

for i, (qnum, qtext) in enumerate(questions, 2):
    c(ws5, i, 1, qnum, font=header_font if i == 2 else None, border=True, fill=i == 2)
    c(ws5, i, 2, qtext, border=True)

ws5.column_dimensions["A"].width = 5
ws5.column_dimensions["B"].width = 100

print("Sheets 1-5 done")


# ==================== SHEET 6: Sources ====================
ws6 = wb.create_sheet("Sources")
ws6.merge_cells("A1:B1")
c(ws6, 1, 1, "Data Sources", font=title_font)

sources = [
    ("#", "Source"),
    ("1", "Yahoo Finance Key Statistics: finance.yahoo.com/quote/SONO/key-statistics/"),
    ("2", "Yahoo Finance Income Statement: finance.yahoo.com/quote/SONO/financials/"),
    ("3", "Yahoo Finance Balance Sheet: finance.yahoo.com/quote/SONO/balance-sheet/"),
    ("4", "Yahoo Finance Cash Flow: finance.yahoo.com/quote/SONO/cash-flow/"),
    ("5", "Yahoo Finance Analysis/Estimates: finance.yahoo.com/quote/SONO/analysis/"),
    ("6", "Yahoo Finance Summary (price, beta, earnings date): finance.yahoo.com/quote/SONO/"),
    ("7", "CNBC 10Y Treasury Yield: www.cnbc.com/quotes/US10Y (5.016%, 2026-12-21)"),
    ("8", "Note: StockAnalysis returned Cloudflare challenge for SONO. All data sourced from Yahoo Finance."),
]

for i, (snum, stxt) in enumerate(sources, 2):
    c(ws6, i, 1, snum, font=header_font if i == 2 else None, border=True, fill=i == 2)
    c(ws6, i, 2, stxt, border=True)

ws6.column_dimensions["A"].width = 5
ws6.column_dimensions["B"].width = 100

# ==================== Save ====================
import os
outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-21 Sonos Model.xlsx")
wb.save(outpath)
print(f"\nSaved: {outpath}")

# Verify
from openpyxl import load_workbook as lw
vwb = lw(outpath)
print(f"Sheets: {vwb.sheetnames}")
vwb.close()
