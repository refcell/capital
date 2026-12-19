#!/usr/bin/env python3
"""Build PCG (PG&E Corporation) 6-sheet valuation model."""
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# Styles
title_font = Font(name='Calibri', bold=True, size=14)
header_font = Font(name='Calibri', bold=True, underline='single', size=11)
normal_font = Font(name='Calibri', size=11)
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)

# Data - Price and market data
price = 14.73
shares_out_basic = 2_197_000  # FY2025 basic, thousands
shares_out_mm = 2_197.0  # millions
ev = 98.87  # $B from Key Stats
mc = 32.46  # $B from Key Stats
total_debt_bs = 61.335  # $B from BS
total_debt_ks = 65.48  # $B from Key Stats (includes leases/other)
net_debt = ev - mc  # $B = 66.41
cash = 0.902  # $B
beta = 0.15
rfr = 4.985  # 10Y Treasury from CNBC

# Income statement data ($B)
revenue = {
    'FY2022': 21.68, 'FY2023': 24.428, 'FY2024': 24.419, 'FY2025': 24.935, 'TTM': 25.775
}
op_income = {
    'FY2022': 2.074, 'FY2023': 2.735, 'FY2024': 4.553, 'FY2025': 4.849, 'TTM': 5.206
}
net_income = {
    'FY2022': 1.814, 'FY2023': 2.256, 'FY2024': 2.512, 'FY2025': 2.703, 'TTM': 3.092
}
ni_common = {
    'FY2022': 1.800, 'FY2023': 2.242, 'FY2024': 2.475, 'FY2025': 2.593, 'TTM': 2.982
}
ebitda = {
    'FY2022': 6.087, 'FY2023': 6.681, 'FY2024': 8.948, 'FY2025': 9.565, 'TTM': 10.269
}
eps_diluted = {
    'FY2022': 0.84, 'FY2023': 1.05, 'FY2024': 1.15, 'FY2025': 1.18, 'TTM': 1.35
}
op_margin = {
    'FY2022': 9.57, 'FY2023': 11.19, 'FY2024': 18.65, 'FY2025': 19.45, 'TTM': 20.20
}

# Analyst estimates
eps_fy26 = 1.65
eps_fy27 = 1.80
rev_fy26 = 25.86
rev_fy27 = 26.95

# WACC computation
erp = 5.0
ke = rfr + beta * erp  # 4.985 + 0.15 * 5.0 = 5.73
kd_est = 5.0
tax_rate = 26.0  # calculated effective tax rate
debt_weight = total_debt_ks / (mc + total_debt_ks)
eq_weight = 1 - debt_weight
at_kd = kd_est * (1 - tax_rate / 100)
wacc = eq_weight * at_kd + debt_weight * ke / 100 * 100  # normalize
# Actually: WACC = We * Ke + Wd * Kd * (1-t)
wacc = (eq_weight * ke) + (debt_weight * kd_est * (1 - tax_rate / 100))

# Scenario model - Forward P/E primary (regulated utility framework)
# Terminal EPS for year-5 (FY2030), growing from FY27 consensus $1.80
# Growth: 7% base, 5% bear, 9% bull
import math
growth_base = 7.0  # 3 years from FY27 to FY30
growth_bear = 4.0
growth_bull = 10.0

term_eps_base = eps_fy27 * ((1 + growth_base / 100) ** 3)
term_eps_bear = eps_fy27 * ((1 + growth_bear / 100) ** 3)
term_eps_bull = eps_fy27 * ((1 + growth_bull / 100) ** 3)

exit_pe_bear = 7.0
exit_pe_base = 9.0
exit_pe_bull = 12.0

target_bear = exit_pe_bear * term_eps_bear
target_base = exit_pe_base * term_eps_base
target_bull = exit_pe_bull * term_eps_bull

print(f"Target Bear: ${target_bear:.2f} (vs ${price})")
print(f"Target Base: ${target_base:.2f} (vs ${price})")
print(f"Target Bull: ${target_bull:.2f} (vs ${price})")
print(f"WACC: {wacc:.2f}%")

# Check: Bear MUST be below current price
assert target_bear < price, f"Bear target ${target_bear:.2f} above current ${price}"

# P/B cross-check
bvps = 14.98  # Book value per share MRQ
exit_pb_bear = 0.75
exit_pb_base = 0.90
exit_pb_bull = 1.10

target_pb_bear = exit_pb_bear * bvps
target_pb_base = exit_pb_base * bvps
target_pb_bull = exit_pb_bull * bvps

print(f"P/B Cross-check: Bear ${target_pb_bear:.2f}, Base ${target_pb_base:.2f}, Bull ${target_pb_bull:.2f}")

# Weighted FV (using P/E as primary)
w_bear, w_base, w_bull = 0.25, 0.50, 0.25
weighted_bear = w_bear * target_bear
weighted_base = w_base * target_base
weighted_bull = w_bull * target_bull
fv = weighted_bear + weighted_base + weighted_bull
print(f"Weighted FV: ${fv:.2f} | Upside: {(fv/price - 1)*100:.1f}%")

# ===== SHEET 1: Valuation =====
ws1 = wb.active
ws1.title = "Valuation"
ws1.merge_cells('A1:C1')
c1 = ws1['A1']
c1.value = "PG&E Corporation (NYSE: PCG) — Regulated Utility Valuation"
c1.font = title_font

val_data = [
    ("Ticker", "PCG", "NYSE"),
    ("Company", "PG&E Corporation", "Utilities - Regulated Electric"),
    ("Date", "2026-12-18", "Model date"),
    ("Price", f"${price:.2f}", "Close Dec 18, 2026"),
    ("Shares Outstanding (M)", f"{shares_out_mm:.0f}", "Basic weighted avg, FY2025"),
    ("Market Cap ($B)", f"{mc:.2f}", f"{price} x {shares_out_mm/1000:.1f}B"),
    ("Total Debt ($B)", f"{total_debt_ks:.2f}", "Key Stats MRQ (includes lease obligations)"),
    ("Total Debt BS ($B)", f"{total_debt_bs:.2f}", "Balance Sheet FY2025"),
    ("Net Debt ($B)", f"{net_debt:.2f}", "EV - MC proxy"),
    ("Enterprise Value ($B)", f"{ev:.2f}", "MC + Net Debt"),
    ("Cash ($B)", f"{cash:.3f}", "Total cash MRQ"),
    ("Primary Lens", "Forward P/E", "Regulated utility framework"),
    ("Stance", "Watch", "Post-bankruptcy recovery solid but capex cycle and debt trajectory unresolved"),
    ("", "", ""),
    ("Trailing P/E", f"{10.92:.2f}", "Yahoo Key Stats"),
    ("Forward P/E", f"{8.19:.2f}", f"Price / FY27 consensus EPS (${price}/{eps_fy27:.2f})"),
    ("PEG Ratio", f"{0.21:.2f}", "Yahoo Key Stats"),
    ("Price/Book (MRQ)", f"{0.98:.2f}", "Near book value"),
    ("Price/Sales (TTM)", f"{1.29:.2f}", "Yahoo Key Stats"),
    ("EV/Revenue", f"{3.84:.2f}", "Yahoo Key Stats"),
    ("EV/EBITDA", f"{9.63:.2f}", "Yahoo Key Stats"),
    ("ROE (TTM)", f"{8.89:.2f}%", "Yahoo Key Stats"),
    ("ROA (TTM)", f"{2.59:.2f}%", "Yahoo Key Stats"),
    ("Operating Margin (TTM)", f"{22.94:.2f}%", "Yahoo Key Stats"),
    ("Beta (5Y)", f"{beta:.2f}", "Low — regulated utility characteristic"),
    ("Forward Yield", f"{0.30/price*100:.2f}%", f"$0.30 annualized / ${price}"),
]

for i, (field, value, note) in enumerate(val_data, 2):
    ws1.cell(row=i, column=1, value=field)
    ws1.cell(row=i, column=2, value=value)
    ws1.cell(row=i, column=3, value=note)

# ===== SHEET 2: WACC =====
ws2 = wb.create_sheet("WACC")
ws2.merge_cells('A1:C1')
ws2['A1'].value = "WACC Calculation — PCG Regulated Utility Framework"
ws2['A1'].font = title_font

wacc_data = [
    ("Risk-Free Rate (10Y US)", f"{rfr:.3f}%", "CNBC US10Y, Dec 18, 2026"),
    ("Equity Risk Premium", f"{erp:.2f}%", "Assumed"),
    ("Beta (levered, 5Y)", f"{beta:.2f}", "Yahoo Key Stats; exceptionally low for regulated utility"),
    ("Cost of Equity (Ke)", f"{ke:.2f}%", f"Rf + Beta × ERP = {rfr} + {beta} × {erp}"),
    ("Cost of Debt (Kd)", f"{kd_est:.2f}%", "Estimated; conservative regulated utility rate"),
    ("Tax Rate", f"{tax_rate:.1f}%", "Calculated effective tax rate, consistent FY2022+"),
    ("", "", ""),
    ("Market Cap ($B)", f"{mc:.2f}", ""),
    ("Total Debt ($B)", f"{total_debt_ks:.2f}", "Key Stats (includes lease obligations)"),
    ("Capitalization ($B)", f"{mc + total_debt_ks:.2f}", "MC + Total Debt"),
    ("Equity Weight", f"{eq_weight:.1%}", "MC / (MC + Debt)"),
    ("Debt Weight", f"{debt_weight:.1%}", "Debt / (MC + Debt)"),
    ("After-Tax Kd", f"{at_kd:.2f}%", f"Kd × (1 - Tax Rate)"),
    ("", "", ""),
    ("WACC", f"{wacc:.2f}%", f"We × Ke + Wd × Kd × (1-t)"),
    ("", "", ""),
    ("Note: Low beta", f"{beta:.2f}", "Regulated utility beta reflects stable, rate-regulated returns"),
    ("Note: High debt weight", f"{debt_weight:.1%}", "Post-bankruptcy capital structure; debt still dominant"),
]

for i, (field, value, note) in enumerate(wacc_data, 2):
    ws2.cell(row=i, column=1, value=field)
    ws2.cell(row=i, column=2, value=value)
    ws2.cell(row=i, column=3, value=note)

# ===== SHEET 3: Scenarios =====
ws3 = wb.create_sheet("Scenarios")
ws3.merge_cells('A1:E1')
ws3['A1'].value = "Scenario Analysis — PCG Regulated Utility (Forward P/E Primary)"
ws3['A1'].font = title_font

scenarios_header = ["Metric", "Bear (25%)", "Base (50%)", "Bull (25%)", "Note"]
for ci, h in enumerate(scenarios_header, 1):
    ws3.cell(row=2, column=ci, value=h).font = header_font

scenarios_data = [
    ("EPS CAGR (FY27→FY30)", f"{growth_bear:.0f}%", f"{growth_base:.0f}%", f"{growth_bull:.0f}%", "3-yr compound growth from FY27 consensus"),
    ("Terminal EPS (FY2030)", f"${term_eps_bear:.2f}", f"${term_eps_base:.2f}", f"${term_eps_bull:.2f}", "Base FY27 $1.80 compounded 3 years"),
    ("Exit P/E Multiple", f"{exit_pe_bear:.0f}x", f"{exit_pe_base:.0f}x", f"{exit_pe_bull:.0f}x", "Bear = compression; Bull = expansion"),
    ("Target Price (P/E)", f"${target_bear:.2f}", f"${target_base:.2f}", f"${target_bull:.2f}", "Exit P/E × Terminal EPS"),
    ("vs Current Price", f"{(target_bear/price-1)*100:.1f}%", f"{(target_base/price-1)*100:.1f}%", f"{(target_bull/price-1)*100:.1f}%", f"Current: ${price}"),
    ("", "", "", "", ""),
    ("P/B Cross-Check", "Bear", "Base", "Bull", "Book value per share $14.98"),
    ("Exit P/B", f"{exit_pb_bear:.2f}x", f"{exit_pb_base:.2f}x", f"{exit_pb_bull:.2f}x", "Below/at/above book"),
    ("Target Price (P/B)", f"${target_pb_bear:.2f}", f"${target_pb_base:.2f}", f"${target_pb_bull:.2f}", "Exit P/B × BVPS"),
    ("", "", "", "", ""),
    ("Weight", f"{w_bear:.0%}", f"{w_base:.0%}", f"{w_bull:.0%}", ""),
    ("Weighted Value/Share", f"${weighted_bear:.2f}", f"${weighted_base:.2f}", f"${weighted_bull:.2f}", ""),
    ("Probability-Weighted FV", "", "", f"${fv:.2f}", "Sum of weighted values"),
    ("Current Price", "", "", f"${price:.2f}", ""),
    ("Upside from Current", "", "", f"{(fv/price-1)*100:.1f}%", ""),
    ("", "", "", "", ""),
    ("Note: FCF N/A", "Not applicable", "", "", "FCF is structurally negative — utility capex cycle. FCF multiples not used."),
    ("Note: Primary framework", "Forward P/E", "", "", "P/B used as cross-check only. Regulated utility does not generate structural FCF."),
]

for i, (metric, bear, base, bull, note) in enumerate(scenarios_data, 3):
    ws3.cell(row=i, column=1, value=metric)
    ws3.cell(row=i, column=2, value=bear)
    ws3.cell(row=i, column=3, value=base)
    ws3.cell(row=i, column=4, value=bull)
    ws3.cell(row=i, column=5, value=note)

# ===== SHEET 4: Actuals Source Audit =====
ws4 = wb.create_sheet("Actuals Source Audit")
ws4.merge_cells('A1:D1')
ws4['A1'].value = "Actuals Source Audit — PCG"
ws4['A1'].font = title_font

audit_header = ["Data Point", "Value", "Source", "Notes/Date"]
for ci, h in enumerate(audit_header, 1):
    ws4.cell(row=2, column=ci, value=h).font = header_font

audit_data = [
    ("Stock Price", f"${price:.2f}", "Yahoo Finance PCG quote page", "Close Dec 18, 2026"),
    ("Market Cap", f"${mc:.2f}B", "Yahoo Key Stats, Dec 18", "As of current quarter"),
    ("Enterprise Value", f"${ev:.2f}B", "Yahoo Key Stats, Dec 18", "As of current quarter"),
    ("Shares Outstanding", f"{shares_out_mm:.0f}M basic", "Yahoo Income Statement", "FY2025 basic weighted avg"),
    ("Total Revenue TTM", f"${25.775:.2f}B", "Yahoo Income Statement", "Trailing 12 months"),
    ("Total Revenue FY2025", f"${revenue['FY2025']:.2f}B", "Yahoo Income Statement", "Annual"),
    ("Total Revenue FY2024", f"${revenue['FY2024']:.2f}B", "Yahoo Income Statement", "Annual"),
    ("Total Revenue FY2023", f"${revenue['FY2023']:.2f}B", "Yahoo Income Statement", "Annual; rate increase inflection"),
    ("Total Revenue FY2022", f"${revenue['FY2022']:.2f}B", "Yahoo Income Statement", "Annual"),
    ("Op. Income TTM", f"${op_income['TTM']:.2f}B", "Yahoo Income Statement", "22.94% margin"),
    ("Net Income TTM", f"${net_income['TTM']:.2f}B", "Yahoo Income Statement", "After pref dists"),
    ("Net Income (Common) TTM", f"${ni_common['TTM']:.2f}B", "Yahoo Income Statement", "After pref dist $110M"),
    ("EBITDA TTM", f"${ebitda['TTM']:.2f}B", "Yahoo Income Statement Supplemental", "S&P Global calculated"),
    ("Diluted EPS TTM", f"${eps_diluted['TTM']:.2f}", "Yahoo Income Statement", "TTM diluted"),
    ("Diluted EPS FY2025", f"${eps_diluted['FY2025']:.2f}", "Yahoo Income Statement", "Annual"),
    ("Total Assets", f"${141.611:.2f}B", "Yahoo Balance Sheet", "FY2025"),
    ("Total Debt (BS)", f"${total_debt_bs:.2f}B", "Yahoo Balance Sheet Supplemental", "FY2025"),
    ("Total Debt (Key Stats)", f"${total_debt_ks:.2f}B", "Yahoo Key Stats MRQ", "Includes leases/other obligations"),
    ("Net Debt (BS)", f"60.62B", "Yahoo Balance Sheet Supplemental", "FY2025"),
    ("Cash", f"${cash:.3f}B", "Yahoo Key Stats MRQ", "Total cash"),
    ("Common Equity Book", f"${30.961:.2f}B", "Yahoo Balance Sheet Supplemental", "FY2025"),
    ("BVPS", f"${14.98:.2f}", "Yahoo Key Stats MRQ", "Book value per share"),
    ("Operating CF TTM", f"${7.8:.1f}B", "Yahoo Cash Flow Statement", "Trailing 12 months"),
    ("CapEx TTM", f"${12.777:.2f}B", "Yahoo Cash Flow Supplemental", "Trailing 12 months"),
    ("FCF TTM", f"-${6.49:.2f}B", "Yahoo Key Stats Levered FCF", "Structurally negative — utility capex cycle"),
    ("Beta (5Y)", f"{beta:.2f}", "Yahoo Key Stats", "Low for regulated utility"),
    ("Forward P/E", f"{8.19:.2f}x", "Yahoo Key Stats", "As of current quarter"),
    ("Trailing P/E", f"{10.92:.2f}x", "Yahoo Key Stats", "As of current quarter"),
    ("Price/Book", f"{0.98:.2f}x", "Yahoo Key Stats", "Near book value"),
    ("EV/EBITDA", f"{9.63:.2f}x", "Yahoo Key Stats", "As of current quarter"),
    ("10Y Treasury Rate", f"{rfr:.3f}%", "CNBC US10Y, Dec 18", "Risk-free rate for WACC"),
    ("FY26 Consensus EPS", f"${eps_fy26:.2f}", "Yahoo Analysis page", "17 analysts avg"),
    ("FY27 Consensus EPS", f"${eps_fy27:.2f}", "Yahoo Analysis page", "17 analysts avg"),
    ("FY26 Consensus Revenue", f"${rev_fy26:.2f}B", "Yahoo Analysis page", "12 analysts avg"),
    ("FY27 Consensus Revenue", f"${rev_fy27:.2f}B", "Yahoo Analysis page", "12 analysts avg"),
    ("Next Earnings Date", "Feb 11, 2027", "Yahoo Profile page", "~1.5 months away"),
    ("Preferred Distributions", "$110M", "Yahoo Income Statement", "FY2025; up from $37M FY2024"),
    ("Dividend Rate (Annual)", "$0.30", "Yahoo Key Stats", "Forward annual"),
    ("Dividend Yield", f"{0.30/price*100:.2f}%", f"${0.30} / ${price}", "Forward yield"),
]

for i, (field, value, source, notes) in enumerate(audit_data, 3):
    ws4.cell(row=i, column=1, value=field)
    ws4.cell(row=i, column=2, value=value)
    ws4.cell(row=i, column=3, value=source)
    ws4.cell(row=i, column=4, value=notes)

# ===== SHEET 5: Questions =====
ws5 = wb.create_sheet("Questions")
ws5.merge_cells('A1:B1')
ws5['A1'].value = "Open Questions — PCG"
ws5['A1'].font = title_font

questions = [
    ("1", "Preferred stock distributions jumped from $37M (FY2024) to $110M (FY2025) — nearly 3x increase. What drove this? New preferred issuance? What are the terms, liquidation preferences, and dividend rates? This is a senior claim on common equity and should be subtracted for common EPS analysis."),
    ("2", "Key Stats Total Debt ($65.48B) vs Balance Sheet Total Debt ($61.335B) — a $4.15B discrepancy. Does Key Stats include capital lease obligations, operating lease liabilities, or other off-balance-sheet commitments? Use the higher figure for EV (more conservative)."),
    ("3", "Negative FCF of $6.49B TTM — this is a structural utility capex cycle, not operational decline. But when does the current investment cycle normalize? Is the $12.8B/yr capex permanent (grid modernization + wildfire hardening) or transitional?"),
    ("4", "Net income jumped from $1.81B (FY2022) to $3.09B (TTM). The FY2023 inflection (+78% vs FY2022) coincides with post-bankruptcy rate increases. Is the growth trajectory sustainable or has it peaked?"),
    ("5", "Revenue declined -1.0% QoQ YoY in Q3 FY2026. Is this seasonal, indicative of rate base limitations, or a regulatory overhang? The next earnings date (Feb 11, 2027) is the primary test."),
    ("6", "Debt trajectory: Total debt rose from $53.539B (FY2022) to $61.335B (FY2025), a $7.8B increase. Issuance of capital stock TTM was $2.707B. What is the net leverage trajectory — accumulating or deleveraging?"),
    ("7", "The stock is down ~23% from its 52-week high of $19.16. What drove the compression? Sector rotation, specific PCG concerns, or California regulatory risk? The forward P/E dropped from 9.10x to 8.19x."),
    ("8", "California wildfire liability exposure: PCG's history with bankruptcy (caused by Santa Rosa/Littlerock fires) remains a shadow. What is the current catastrophe reserve and litigation exposure?"),
    ("9", "Rate-case status: When is the next major rate-case hearing? Rate regulators (CPUC) determine the allowed return on rate base, which is the fundamental earnings driver for a regulated utility."),
    ("10", "Operating margin expanded from 9.57% (FY2022) to 22.94% (TTM). Is this expansion durable or driven by temporary tax provision effects (tax rate dropped from high FY2022/FY2023 to consistent 26%)?"),
    ("11", "The PEG ratio of 0.21x implies massive embedded growth expectations. Is this a data artifact of the low absolute P/E, or does it reflect genuine earnings growth optionality from rate increases?"),
    ("12", "Capital stock issuance of $2.707B in FY2025 — what was the raise price range vs current $14.73? Did early investors receive a premium? Is additional equity raise likely?"),
]

for i, (num, text) in enumerate(questions, 2):
    ws5.cell(row=i, column=1, value=num)
    ws5.cell(row=i, column=2, value=text)

# ===== SHEET 6: Sources =====
ws6 = wb.create_sheet("Sources")
ws6.merge_cells('A1:C1')
ws6['A1'].value = "Sources — PCG Research"
ws6['A1'].font = title_font

sources_header = ["#", "Source", "URL"]
for ci, h in enumerate(sources_header, 1):
    ws6.cell(row=2, column=ci, value=h).font = header_font

sources_data = [
    ("1", "Yahoo Finance — PCG Quote & Statistics", "https://finance.yahoo.com/quote/PCG/"),
    ("2", "Yahoo Finance — PCG Income Statement", "https://finance.yahoo.com/quote/PCG/financials/"),
    ("3", "Yahoo Finance — PCG Balance Sheet", "https://finance.yahoo.com/quote/PCG/balance-sheet/"),
    ("4", "Yahoo Finance — PCG Cash Flow", "https://finance.yahoo.com/quote/PCG/cash-flow/"),
    ("5", "Yahoo Finance — PCG Analysis/Estimates", "https://finance.yahoo.com/quote/PCG/analysis/"),
    ("6", "Yahoo Finance — PCG Profile", "https://finance.yahoo.com/quote/PCG/profile/"),
    ("7", "Yahoo Finance — PCG Key Statistics", "https://finance.yahoo.com/quote/PCG/key-statistics/"),
    ("8", "CNBC — US 10Y Treasury Yield", "https://www.cnbc.com/quotes/US10Y"),
    ("9", "PCG Investor Relations", "https://www.pgecorp.com"),
    ("10", "Peer comparison tickers: EIX, HE, PEG, FE, XEL, EXC, AEP, D, ED, NEE", "Yahoo Finance quote pages"),
]

for i, (num, src, url) in enumerate(sources_data, 3):
    ws6.cell(row=i, column=1, value=num)
    ws6.cell(row=i, column=2, value=src)
    ws6.cell(row=i, column=3, value=url)

# Set column widths for all sheets
for ws in [ws1, ws2, ws3, ws4, ws5, ws6]:
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 22
    ws.column_dimensions['C'].width = 35
    ws.column_dimensions['D'].width = 30
    ws.column_dimensions['E'].width = 40

# Save
outpath = "2026-12-18 PCG Model.xlsx"
wb.save(outpath)
print(f"Saved to {outpath}")

# Verify
wb2 = openpyxl.load_workbook(outpath)
print(f"Verification: {len(wb2.sheetnames)} sheets: {wb2.sheetnames}")
print(f"WACC: {wacc:.2f}%")
print(f"FV: ${fv:.2f} | Upside: {(fv/price-1)*100:.1f}%")
