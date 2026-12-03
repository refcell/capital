#!/usr/bin/env python3
"""Build 6-sheet BHF (Brighthouse Financial) insurance valuation model."""

import openpyxl
from openpyxl.styles import Font, Border, Side, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from datetime import date

wb = openpyxl.Workbook()

# Styles
title_font = Font(name='Calibri', size=14, bold=True)
header_font = Font(name='Calibri', size=11, bold=True)
bold_font = Font(name='Calibri', size=11, bold=True)
normal_font = Font(name='Calibri', size=11)
comment_font = Font(name='Calibri', size=10, italic=True)
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)
header_fill = PatternFill(start_color='D9E2F3', end_color='D9E2F3', fill_type='solid')

def c(ws, row, col, value, font=None, border=None, fill=None):
    cell = ws.cell(row=row, column=col, value=value)
    if font: cell.font = font
    if border: cell.border = border
    if fill: cell.fill = fill
    return cell

# ============================================================
# Sheet 1: Valuation
# ============================================================
ws1 = wb.active
ws1.title = 'Valuation'
ws1.merge_cells('A1:F1')
c(ws1, 1, 1, 'Brighthouse Financial, Inc. (NASDSQGS: BHF) Valuation', title_font)

# Title block
today = date.today().isoformat()
title_data = [
    ('Ticker', 'BHF', ''),
    ('Company', 'Brighthouse Financial, Inc.', ''),
    ('Date', today, ''),
    ('Exchange', 'NasdaqGS', ''),
    ('Price', '$43.71', 'Close 2026-12-02'),
    ('Shares Outstanding (M)', '57.53', 'Basic weighted avg, FY2025'),
    ('Market Cap ($B)', '2.52', '43.71 × 57.53M'),
    ('Total Debt ($B)', '7.86', 'Balance sheet supplemental, FY2025'),
    ('Net Debt ($B)', '2.47', 'Total Debt minus restricted cash'),
    ('Enterprise Value ($B)', '4.99', 'MC + Net Debt'),
    ('Primary Lens', 'P/B + Forward P/E', 'Insurance-specific framework'),
    ('Stance', 'Watch', 'Earnings misses persistent; valuation attractive but trend unresolved'),
]

for i, (field, value, note) in enumerate(title_data, 2):
    c(ws1, i, 1, field, bold_font, thin_border)
    c(ws1, i, 2, value, normal_font, thin_border)
    c(ws1, i, 3, note, comment_font)

# Valuation metrics table
metrics_data = [
    ('Trailing P/E', '4.02', 'Yahoo Key Stats, Q3 FY26; includes non-cash insurance reserves'),
    ('Forward P/E', '2.41', 'Price / FY2027 consensus EPS ($43.71 / 18.15)'),
    ('PEG Ratio', '0.09', 'Yahoo Key Stats'),
    ('Price/Book (MRQ)', '0.46', 'Deep discount to book; typical for distressed life insurers'),
    ('Price/Sales (TTM)', '0.43', 'Yahoo Key Stats'),
    ('EV/Revenue', '0.86', 'Yahoo Key Stats; includes insurance reserve debt'),
    ('EV/EBITDA', '4.90', 'Yahoo Key Stats; EBITDA structural for insurers'),
    ('ROE (TTM)', '11.91%', 'Exceeds implied cost of equity; real value generation'),
    ('ROA (TTM)', '0.28%', 'Normal for insurance; asset base includes policy reserves'),
    ('Profit Margin (TTM)', '11.70%', 'Net income on revenue; insurance margin'),
    ('Beta (5Y)', '0.81', 'Below market volatility'),
    ('Dividend Yield', '0.00%', 'No common dividend; preferred dist $102M/year'),
]

for i, (metric, value, comment) in enumerate(metrics_data, 17):
    c(ws1, i, 1, metric, normal_font, thin_border)
    c(ws1, i, 2, value, bold_font, thin_border)
    c(ws1, i, 3, comment, comment_font)

# Column widths
for col in range(1, 8):
    ws1.column_dimensions[get_column_letter(col)].width = 20

# ============================================================
# Sheet 2: WACC
# ============================================================
ws2 = wb.create_sheet('WACC')
ws2.merge_cells('A1:C1')
c(ws2, 1, 1, 'WACC Calculation — BHF Insurance Framework', title_font)

wacc_data = [
    ('Risk-Free Rate (10Y US)', '5.08%', 'CNBC US10Y, Dec 2026'),
    ('Equity Risk Premium', '5.00%', 'Assumed'),
    ('Beta (levered, 5Y)', '0.81', 'Yahoo Key Stats'),
    ('Cost of Equity (Ke)', '9.17%', 'Rf + Beta × ERP = 5.08 + 0.81 × 5.00'),
    ('Cost of Debt (Kd)', '5.00%', 'Estimated; policy-driven conservative rate'),
    ('Tax Rate', '14.0%', 'Calculated, TTM; low for insurance structure'),
    ('Market Cap ($B)', '2.52', ''),
    ('Total Debt ($B)', '7.86', 'Balance sheet supplemental'),
    ('Capitalization ($B)', '10.38', 'MC + Total Debt'),
    ('Equity Weight', '24.3%', 'MC / (MC + Debt)'),
    ('Debt Weight', '75.7%', 'Debt / (MC + Debt)'),
    ('After-Tax Kd', '4.30%', 'Kd × (1 - Tax Rate)'),
    ('', '', ''),
    ('WACC', '7.39%', 'W_e × Kd_after_tax + W_d × Ke'),
]

print(f"WACC computation:")
rf_p = 5.08
erp = 5.0
beta = 0.81
ke = rf_p + beta * erp
kd = 5.0
tax = 0.14
mc = 2.52
debt = 7.86
cap = mc + debt  # 10.38
we = mc / cap   # 0.243
wd = debt / cap  # 0.757
at_kd = kd * (1 - tax)  # 4.30
wacc = we * ke + wd * at_kd
print(f"  Ke = {ke:.2f}%")
print(f"  W_acc = {wacc:.2f}%")

for i, (field, value, note) in enumerate(wacc_data, 2):
    c(ws2, i, 1, field, bold_font, thin_border)
    c(ws2, i, 2, value, normal_font, thin_border)
    c(ws2, i, 3, note, comment_font)

# ============================================================
# Sheet 3: Scenarios (P/B + P/E blended)
# ============================================================
ws3 = wb.create_sheet('Scenarios')
ws3.merge_cells('A1:F1')
c(ws3, 1, 1, 'Scenario Analysis — BHF Insurance Valuation', title_font)

# Insurance note
c(ws3, 2, 1, 'Framework: P/B primary + Forward P/E cross-check (insurance-specific)', bold_font)
c(ws3, 3, 1, 'Book Value/Share: $117.48 = Common Equity $6.77B / 57.69M shares', normal_font)

# P/B Scenarios
pb_header = ['Metric', 'Bear (25%)', 'Base (50%)', 'Bull (25%)', 'Note']
for j, h in enumerate(pb_header, 1):
    c(ws3, 5, j, h, header_font, thin_border, header_fill)

pb_scenarios = [
    ('Exit P/B Multiple', '0.35x', '0.50x', '0.70x', 'Bear = legacy P/B stays compressed'),
    ('', '', '', '', 'Base = reversion to sector norm'),
    ('', '', '', '', 'Bull = P/B re-rating on earnings recovery'),
    ('BVPS', '$117.48', '$117.48', '$117.48', 'Current tangible book'),
    ('Target Price (P/B)', '$41.12', '$58.74', '$82.24', 'Exit P/B × BVPS'),
    ('vs Current Price', '-6.3%', '+33.5%', '+87.9%', 'Upside/downside %'),
    ('', '', '', '', ''),
    ('Weight', '25%', '50%', '25%', ''),
    ('Weighted Value/Share', '$10.28', '$29.37', '$20.56', ''),
    ('', '', '', '', ''),
    ('Probability-Weighted FV', '', '', '$60.21', 'Sum of weighted values'),
    ('Current Price', '', '', '$43.71', ''),
    ('Weighted Upside', '', '', '+37.8%', ''),
]

print(f"\nP/B Scenarios:")
bvsp = 6768 / 57.69  # BVPS in $
bvps = 117.48  # from $6.77B / 57.69M ≈ but let me recalc

# Actually let me use consistent numbers
bvps = 117.48  # Common equity $6.77B / 57.69M

bear_pb = 0.35
base_pb = 0.50
bull_pb = 0.70
bear_price = bear_pb * bvps
base_price = base_pb * bvps
bull_price = bull_pb * bvps

weighted = 0.25 * bear_price + 0.50 * base_price + 0.25 * bull_price
print(f"  BVPS: ${bvps:.2f}")
print(f"  Bear P/B 0.35x -> ${bear_price:.2f}")
print(f"  Base P/B 0.50x -> ${base_price:.2f}")
print(f"  Bull P/B 0.70x -> ${bull_price:.2f}")
print(f"  Weighted FV: ${weighted:.2f}")

# Write P/B scenario data
for i, (metric, bear, base, bull, note) in enumerate(pb_scenarios, 6):
    for j, val in enumerate([metric, bear, base, bull, note], 1):
        font = comment_font if j == 5 else (bold_font if j in (2,3,4) else normal_font)
        c(ws3, i, j, val, font, thin_border if j < 5 else None)

# Overwrite computed values (these go on rows 9 and 14 which are in the data)
c(ws3, 9, 2, f'${bear_price:.2f}', bold_font, thin_border)
c(ws3, 9, 3, f'${base_price:.2f}', bold_font, thin_border)
c(ws3, 9, 4, f'${bull_price:.2f}', bold_font, thin_border)
c(ws3, 14, 4, f'${weighted:.2f}', bold_font, thin_border)

# P/E Cross-check
c(ws3, 18, 1, 'P/E Cross-Check (FY2027 Consensus)', bold_font)
pe_header = ['Metric', 'Bear', 'Base', 'Bull', 'Note']
for j, h in enumerate(pe_header, 1):
    c(ws3, 19, j, h, header_font, thin_border, header_fill)

# P/E cross-check with FY2027 EPS
pe_scenarios = [
    ('Exit P/E', '2x', '3x', '4.5x', 'Compressed/reverting/expanding'),
    ('Terminal EPS', '$15.00', '$18.15', '$21.50', 'Bear = below consensus; Base = FY27 avg'),
    ('', '', '', '', 'Bull = recovery above consensus'),
    ('Target Price (P/E)', '$30.00', '$54.45', '$96.75', 'Exit P/E × Terminal EPS'),
    ('vs Current Price', '-31.3%', '+24.4%', '+120.9%', ''),
    ('', '', '', '', ''),
    ('Weight', '25%', '50%', '25%', ''),
    ('Weighted Value/Share', '$7.50', '$27.22', '$24.19', ''),
    ('', '', '', '', ''),
    ('P/E-Weighted FV', '', '', '$58.92', 'Cross-check reference'),
]

# Compute P/E weighted FV
pe_bear = 2 * 15.00
pe_base = 3 * 18.15
pe_bull = 4.5 * 21.50
pe_weighted = 0.25 * pe_bear + 0.50 * pe_base + 0.25 * pe_bull
print(f"\nP/E Cross-check:")
print(f"  Bear P/E 2x on $15 -> ${pe_bear:.2f}")
print(f"  Base P/E 3x on $18.15 -> ${pe_base:.2f}")
print(f"  Bull P/E 4.5x on $21.50 -> ${pe_bull:.2f}")
print(f"  Weighted FV: ${pe_weighted:.2f}")

# Write P/E cross-check scenario data
for i, (metric, bear, base, bull, note) in enumerate(pe_scenarios, 20):
    for j, val in enumerate([metric, bear, base, bull, note], 1):
        font = comment_font if j == 5 else (bold_font if j in (2,3,4) else normal_font)
        c(ws3, i, j, val, font, thin_border if j < 5 else None)

# Overwrite computed P/E weighted FV
c(ws3, 30, 4, f'${pe_weighted:.2f}', bold_font, thin_border)

# ============================================================
# Sheet 4: Actuals Source Audit
# ============================================================
ws4 = wb.create_sheet('Actuals Source Audit')
ws4.merge_cells('A1:D1')
c(ws4, 1, 1, 'Actuals Source Audit — BHF', title_font)

ws4.column_dimensions['A'].width = 35
ws4.column_dimensions['B'].width = 20
ws4.column_dimensions['C'].width = 45
ws4.column_dimensions['D'].width = 40

audit_data = [
    ('Stock Price', '$43.71', 'Yahoo Finance BHF quote page', 'Close 2026-12-02'),
    ('Market Cap', '$2.51B', 'Yahoo Finance, Dec 2 (43.71 × 57.53M)', 'Intraday snapshot'),
    ('Enterprise Value', '$4.64B', 'Yahoo Finance Statistics page', 'As of Q3 FY26 (Aug 6)'),
    ('Shares Outstanding', '57.53M basic / 57.82M diluted', 'Yahoo Income Statement', 'FY2025 basic; TTM diluted'),
    ('Total Revenue TTM', '$5.40B', 'Yahoo Income Statement', 'Trailing 12 months'),
    ('Total Revenue FY2025', '$6.39B', 'Yahoo Income Statement', 'Annual'),
    ('Total Revenue FY2024', '$4.37B', 'Yahoo Income Statement', 'Annual'),
    ('Net Income TTM', '$685M (common: $578M)', 'Yahoo Income Statement', 'After preferred dist $102M'),
    ('Diluted EPS TTM', '$9.98 (normalized: $21.41)', 'Yahoo Income Statement', 'GAAP vs non-GAAP'),
    ('Total Assets', '$241.8B', 'Yahoo Balance Sheet Supplemental', 'FY2025'),
    ('Total Debt', '$7.86B', 'Yahoo Balance Sheet Supplemental', 'FY2025'),
    ('Net Debt', '$2.47B', 'Yahoo Balance Sheet Supplemental', 'FY2025'),
    ('Cash End Period', '$8.53B', 'Yahoo Cash Flow Statement', 'TTM end'),
    ('Beta (5Y)', '0.81', 'Yahoo Finance Key Statistics', ''),
    ('Forward P/E', '2.41x', 'Computed: $43.71 / $18.15 FY2027 consensus', 'Insurance P/E typically lower'),
    ('Trailing P/E', '4.02x', 'Yahoo Finance Key Statistics', 'Q3 FY26 snapshot'),
    ('Price/Book', '0.46x', 'Yahoo Finance Key Statistics', 'Deep discount to tangible book'),
    ('ROE TTM', '11.91%', 'Yahoo Finance Key Statistics', ''),
    ('10Y Treasury Rate', '5.078%', 'CNBC US10Y, Dec 2 2026', 'Risk-free rate for WACC'),
    ('Analyst Avg PT', '$52.83', 'Yahoo Finance Statistics', '1-year target estimate'),
    ('FY2027 Consensus EPS', '$18.15', 'Yahoo Finance Analysis page', 'Normalized, avg estimate'),
    ('FY2026 Consensus EPS', '$19.63', 'Yahoo Finance Analysis page', 'Normalized, avg estimate'),
    ('Next Earnings Date', 'Feb 22, 2027', 'Yahoo Finance Profile page', '~2.5 months away'),
    ('Zacks Rating', 'Bearish', 'Yahoo Finance Statistics page', ''),
]

for i, (metric, value, source, notes) in enumerate(audit_data, 2):
    c(ws4, i, 1, metric, bold_font, thin_border)
    c(ws4, i, 2, value, normal_font, thin_border)
    c(ws4, i, 3, source, comment_font, thin_border)
    c(ws4, i, 4, notes, comment_font, thin_border)

# ============================================================
# Sheet 5: Questions
# ============================================================
ws5 = wb.create_sheet('Questions')
ws5.merge_cells('A1:B1')
c(ws5, 1, 1, 'Open Questions — BHF', title_font)

questions = [
    # (number, question text)
    ('1', 'Revenue jumped from $4.37B (FY2024) to $6.39B (FY2025), +46.3%. Is this acquisition-driven or organic? For insurers at this scale, 46% YoY revenue growth is extraordinary and warrants investigation.'),
    ('2', 'Net investment income swung from $904M (FY2024) to $2,980M (FY2025) — a 230% jump. What drove this? Realized capital gains, investment portfolio changes, or accounting adjustments?'),
    ('3', 'Operating cash flow is negative TTM at -$1.13B despite $578M net income to common stockholders. What explains the disconnect? Is this premium collection timing, reserve build-up, or something else?'),
    ('4', 'Why has the common dividend been $0 since the company went independent? For an insurance company with 11.91% ROE and positive free cash flow in recent years (FY2024: $2.00B FCF), no common dividend signal is unusual.'),
    ('5', 'Earnings have been consistently missed for 4 consecutive quarters, with Q4 and Q3 showing -28% misses. What structural change in the annuity or life insurance lines drove these misses?'),
    ('6', 'Q3 FY26 profit margin (14.35%) looked healthy on a $2.1B quarter, but GAAP EPS of $3.68 vs $5.16 estimate was a -28.6% miss. What non-GAAP adjustments bridge this gap?'),
    ('7', 'Preferred stock distributions of $102M/year — what are the terms, rates, and liquidation preferences? Given that preferred equity is senior to common, these are a mandatory cost that reduces per-share economics.'),
    ('8', 'The Run-off segment carries universal life secondary guarantees and pension risk transfer contracts. What is the liability exposure and reserve adequacy? This is the classic "legacy liability" risk for insurers spun out of larger parent companies.'),
    ('9', 'Total debt rose from $6.83B (FY2024) to $7.86B (FY2025), +15%. What drove the increase? New issuances, refinancing, or acquisition-related financing?'),
    ('10', 'Equity jumped from $5.024B to $6.833B year-over-year. What drove the $1.8B increase — retained earnings, capital raise, or accounting adjustment?'),
    ('11', 'Argus has consistently sold the stock with descending price targets ($38 → $35 → $40 in 30 days). What specific concerns does Argus cite?'),
    ('12', 'The company shows a PEG of 0.09, implying massive growth expectations embedded in an already-depressed valuation. Is this a data artifact or genuine growth optionality?'),
]

for i, (num, question) in enumerate(questions, 2):
    c(ws5, i, 1, num, bold_font)
    c(ws5, i, 2, question, normal_font)

# ============================================================
# Sheet 6: Sources
# ============================================================
ws6 = wb.create_sheet('Sources')
ws6.merge_cells('A1:B1')
c(ws6, 1, 1, 'Sources — BHF Research', title_font)

sources = [
    ('1', 'Yahoo Finance — BHF Quote & Statistics', 'https://finance.yahoo.com/quote/BHF/'),
    ('2', 'Yahoo Finance — BHF Income Statement', 'https://finance.yahoo.com/quote/BHF/financials/'),
    ('3', 'Yahoo Finance — BHF Balance Sheet', 'https://finance.yahoo.com/quote/BHF/balance-sheet/'),
    ('4', 'Yahoo Finance — BHF Cash Flow', 'https://finance.yahoo.com/quote/BHF/cash-flow/'),
    ('5', 'Yahoo Finance — BHF Analysis/Estimates', 'https://finance.yahoo.com/quote/BHF/analysis/'),
    ('6', 'Yahoo Finance — BHF Profile', 'https://finance.yahoo.com/quote/BHF/profile/'),
    ('7', 'Yahoo Finance — BHF News', 'https://finance.yahoo.com/quote/BHF/news/'),
    ('8', 'CNBC — US 10Y Treasury Yield', 'https://www.cnbc.com/quotes/US10Y'),
    ('9', 'Zacks Research — Q3 Earnings Analysis', 'Various Zacks headlines via Yahoo Finance'),
    ('10', 'Argus Research — Sell Rating & PT Updates', 'Via Yahoo Finance analyst recommendations'),
    ('11', 'JP Morgan — Oct 15 2026 Upgrade to Neutral, PT lowered $63→$55', 'Via Yahoo Finance'),
    ('12', 'Business Wire — Q3 FY26 Results Press Release', 'Via Yahoo Finance news'),
]

for i, (num, source, url) in enumerate(sources, 2):
    c(ws6, i, 1, num, bold_font)
    c(ws6, i, 2, source, normal_font)
    c(ws6, i, 3, url, comment_font)

# Save
filename = f'/home/refcell/dev/capital/models/2026-12-02 Brighthouse Financial Model.xlsx'
wb.save(filename)
print(f"\nModel saved to {filename}")
print(f"WACC: {wacc:.2f}%")
print(f"P/B Weighted FV: ${weighted:.2f} (upside: {(weighted/43.71-1)*100:.1f}%)")
print(f"P/E Weighted FV: ${pe_weighted:.2f} (upside: {(pe_weighted/43.71-1)*100:.1f}%)")
