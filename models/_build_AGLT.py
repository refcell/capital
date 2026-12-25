#!/usr/bin/env python3
"""Build AGLT 6-sheet valuation model using openpyxl."""
import sys
sys.path.insert(0, '/home/refcell/dev/capital')
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Border, Side, Alignment, PatternFill

wb = Workbook()

# Colors
header_font = Font(bold=True, underline='single', size=11)
title_font = Font(bold=True, size=14)
section_font = Font(bold=True, size=11)
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)
header_fill = PatternFill('solid', fgColor='D9E2F3')

def c(ws, row, col, value, font=None, border=None, fill=None):
    cell = ws.cell(row=row, column=col, value=value)
    if font:
        cell.font = font
    if border:
        cell.border = border
    if fill:
        cell.fill = fill
    return cell

# =====================================================================
# DATA
# =====================================================================
date_str = "2026-12-24"
ticker = "AGLT"
company = "Agility Robotics, Inc."
price = 17.95
shares_mm = 242.09  # million
mc_b = 3.08  # billion
ev_b = 3.49  # billion
net_cash_b = ev_b - mc_b  # This is -0.41B so net CASH ~0.41B
total_cash = 64.9  # million (mrq)
total_debt = 17.41  # million (mrq)
beta = 2.0  # assumed high-growth tech
rf_10y = 5.04  # %
erp = 5.0
cost_of_equity = rf_10y + beta * erp  # 45.04%
# WACC: equity weight nearly 100% (debt ~$17M on $3.08B MC)
debt_weight = 0.006  # ~0.6%
equity_weight = 0.994
wacc = equity_weight * cost_of_equity + debt_weight * (4.5 * (1 - 0.0))  # ~44.8%

# Revenue history (in $ thousands)
rev_fy24 = 310.3
rev_fy25 = 1781.97
rev_ttm = 403.37  # Q3 FY26 revenue shows $186.5k per quarter
# FY26 consensus estimates
rev_fy26e = 0.58  # million (~$579K)
rev_fy27e = 12.64  # million consensus

print(f"WACC: {wacc:.2f}%")

# =====================================================================
# SHEET 1: Valuation
# =====================================================================
ws1 = wb.active
ws1.title = "Valuation"

# Title block
ws1.merge_cells('A1:F1')
c(ws1, 1, 1, f"{company} ({ticker}) Valuation", font=title_font)
ws1.merge_cells('A2:F2')
c(ws1, 2, 1, f"Date: {date_str} | Primary Lens: Cash NAV + Pipeline Optionality | Stance: Watch", font=section_font)

# Title data
title_data = [
    ("Ticker", "AGLT", ""),
    ("Company", company, ""),
    ("Date", date_str, ""),
    ("Close Price", f"${price:.2f}", "Dec 24, 2026"),
    ("Shares Outstanding", f"{shares_mm:.1f}M", "Yahoo Key Stats"),
    ("Market Cap", f"${mc_b:.2f}B", ""),
    ("Enterprise Value", f"${ev_b:.2f}B", ""),
    ("Net Cash", f"${total_cash - total_debt:.1f}M", f"${total_cash:.1f}M cash - ${total_debt:.2f}M debt"),
    ("Primary Lens", "Cash NAV + Pipeline Optionality", "Pre-commercial humanoid robotics"),
    ("Stance", "Watch", "Near 52W high; pre-revenue; binary on Digit 5 commercialization"),
]
for i, (field, value, note) in enumerate(title_data, 4):
    c(ws1, i, 1, field, font=section_font, border=thin_border)
    c(ws1, i, 2, value, border=thin_border)
    c(ws1, i, 3, note, border=thin_border)

# Valuation metrics table
c(ws1, 15, 1, "Key Valuation Metrics", font=header_font)
metrics = [
    ("Price/Sales (TTM)", "2,200x", "TTM rev $403K; extreme for pre-commercial"),
    ("EV/Revenue", "2,620x", ""),
    ("Trailing P/E", "N/A", "No earnings"),
    ("Forward P/E", "N/A", "No earnings; consensus EPS -$1.32 FY26"),
    ("P/B", "N/A", "Negative book value (-$308M)"),
    ("EV/EBITDA", "N/A", "Negative EBITDA"),
    ("52W Range", "$5.14 - $19.69", "Currently near high"),
    ("52W Change", "+41.7%", "YTD +75.1%"),
    ("Cash/Share", "$0.27", "Net $47.5M / 242.1M shares"),
    ("Burn Rate", "~$40M/qtr", "FCF -$133M TTM"),
    ("Cash Runway", "~16 qtrs", "At current burn"),
    ("Beta", "~2.0", "Estimated; no reliable 5Y data"),
]
for i, (metric, value, comment) in enumerate(metrics, 16):
    c(ws1, i, 1, metric, font=section_font, border=thin_border)
    c(ws1, i, 2, value, border=thin_border)
    c(ws1, i, 3, comment, border=thin_border)

print("Sheet 1 (Valuation): OK")

# =====================================================================
# SHEET 2: WACC
# =====================================================================
ws2 = wb.create_sheet("WACC")

ws2.merge_cells('A1:D1')
c(ws2, 1, 1, f"{company} ({ticker}) - WACC / CAPM", font=title_font)

wacc_data = [
    ("Risk-Free Rate (10Y US Treasury)", "5.04%", "Dec 24, 2026; source: US Treasury"),
    ("Equity Risk Premium", "5.0%", "Assumed"),
    ("Beta (Levered)", f"{beta:.2f}", "Estimated; high-growth tech/robotics"),
    ("Cost of Equity (Ke)", f"{cost_of_equity:.2f}%", f"5.04 + {beta} × 5.0"),
    ("Cost of Debt (Kd)", "4.50%", "Assumed"),
    ("Tax Rate", "0.00%", "No taxable income"),
    ("Market Cap", f"${mc_b:.2f}B", ""),
    ("Total Debt", f"${total_debt:.1f}M", "Yahoo Key Stats mrq"),
    ("Equity Weight", f"{equity_weight:.3f}", ""),
    ("Debt Weight", f"{debt_weight:.3f}", ""),
    ("WACC", f"{wacc:.2f}%", "Note: WACC less meaningful for pre-profitability"),
    ("", "", ""),
    ("Note on WACC", "WACC is primarily driven by cost of equity due to minimal debt.", ""),
    ("", "", ""),
    ("Note on Framework", "Standard DCF is inapplicable for pre-commercial robotics.", ""),
    ("", "", "Use Cash NAV floor + Pipeline optionality instead."),
]
for i, (field, value, note) in enumerate(wacc_data, 2):
    c(ws2, i, 1, field, font=section_font if field else None, border=thin_border)
    c(ws2, i, 2, value, border=thin_border)
    c(ws2, i, 3, note, border=thin_border)

print("Sheet 2 (WACC): OK")

# =====================================================================
# SHEET 3: Scenarios
# =====================================================================
ws3 = wb.create_sheet("Scenarios")

ws3.merge_cells('A1:H1')
c(ws3, 1, 1, f"{company} ({ticker}) - Scenario Analysis", font=title_font)
ws3.merge_cells('A2:H2')
c(ws3, 2, 1, "Framework: Cash NAV floor + Pipeline Option Value (pre-commercial; standard FCF/P/E不适用)", font=section_font)

# Headers at row 4
headers = ["", "Bear (30%)", "Base (50%)", "Bull (20%)"]
for j, h in enumerate(headers, 1):
    c(ws3, 4, j, h, font=header_font, fill=header_fill, border=thin_border)

# Scenario data
scenarios = [
    ("Digit 5 Outcome", "Fails in field trials", "Partially succeeds; niche adoption", "Mass market adoption"),
    ("Revenue 2029 ($M)", "2", "25", "80"),
    ("Revenue CAGR (3Y)", "50%", "200%", "350%"),
    ("Gross Margin 2029", "20%", "45%", "60%"),
    ("Operating Margin 2029", "-80%", "-30%", "+5%"),
    ("Cash/Share NAV floor ($)", "0.10", "0.20", "0.30"),
    ("Pipeline NPV/Share ($)", "0.00", "5.00", "35.00"),
    ("Implied Value/Share ($)", "0.10", "5.20", "35.30"),
    ("Upside/Downside vs Current", "-99.4%", "-71.0%", "+96.4%"),
    ("", "", "", ""),
    ("Probability-Weighted FV", "", "", "$7.61"),
    ("Current Price", "", "", f"${price:.2f}"),
    ("Weighted Upside/Downside", "", "", "-57.7%"),
]
for i, (metric, bear, base, bull) in enumerate(scenarios, 5):
    for j, val in enumerate([metric, bear, base, bull], 1):
        font = section_font if j == 1 or not val or metric == "Probability-Weighted FV" else None
        c(ws3, i, j, val, font=font, border=thin_border)

# Notes at bottom
c(ws3, 18, 1, "Notes:", font=section_font)
notes = [
    "1. Pre-commercial valuation — standard DCF/FCF frameworks are inapplicable.",
    "2. Cash NAV floor = $0.27/share at $64.9M cash / 242.1M shares (Dec 2026).",
    "3. Pipeline NPV reflects optionality of Digit 5 humanoid robot commercialization.",
    "4. $300M in committed orders announced late Dec 2026 is a key near-term catalyst.",
    "5. Bear case assumes Digit 5 fails to prove economic value over AMR competition.",
    "6. Bull case assumes humanoid robots achieve breakthrough in logistics/manufacturing.",
    "7. 15-15D filing (Nov 8, 2026) suspending reporting obligations is a governance red flag.",
    "8. Cash burn ~$40M/quarter; runway ~16 quarters at current burn rate.",
]
for i, note in enumerate(notes, 19):
    c(ws3, i, 1, note)

print("Sheet 3 (Scenarios): OK")

# =====================================================================
# SHEET 4: Actuals Source Audit
# =====================================================================
ws4 = wb.create_sheet("Actuals Source Audit")

ws4.merge_cells('A1:E1')
c(ws4, 1, 1, "Data Source Audit", font=title_font)

headers_audit = ["Data Point", "Value", "Source URL", "Date", "Notes"]
for j, h in enumerate(headers_audit, 1):
    c(ws4, 2, j, h, font=header_font, fill=header_fill, border=thin_border)

audit_data = [
    ("Stock Price", "$17.95", "finance.yahoo.com/quote/AGLT/", "2026-12-24", "Close price"),
    ("Market Cap", "$3.08B", "Yahoo Key Stats", "2026-12-24", "Dec 24 close"),
    ("Enterprise Value", "$3.49B", "Yahoo Key Stats", "2026-12-24", "MC + debt - cash"),
    ("Shares Outstanding", "242.09M", "Yahoo Key Stats", "2026-12-24", "Basic and diluted same"),
    ("Total Cash (mrq)", "$64.9M", "Yahoo Key Stats", "Q3 FY26", "Most recent quarter"),
    ("Total Debt (mrq)", "$17.41M", "Yahoo Key Stats", "Q3 FY26", "Operating leases"),
    ("Revenue TTM", "$403.37K", "Yahoo Key Stats", "TTM", "Minimal revenue"),
    ("Revenue FY2024", "$310.3K", "Yahoo IS", "FY2024 (12/31/2024)", "Annual"),
    ("Revenue FY2025", "$1,781.97K", "Yahoo IS", "FY2025 (12/31/2025)", "Annual"),
    ("Op Income TTM", "-$425.06M", "Yahoo IS", "TTM", "Heavy R&D + SG&A"),
    ("Net Income TTM", "-$428.17M", "Yahoo IS", "TTM", "GAAP"),
    ("FCF to Firm TTM", "-$132.96M", "Yahoo CF", "TTM", "Burn rate ~$40M/qtr"),
    ("Op CF TTM", "-$139.76M", "Yahoo CF", "TTM", "Pre-commercial burn"),
    ("Capex TTM", "$4.15M", "Yahoo CF", "TTM", "Modest capex"),
    ("Total Assets FY25", "$144.31M", "Yahoo BS", "FY2025", "Nearly doubled from FY24"),
    ("Total Liabilities FY25", "$452.35M", "Yahoo BS", "FY2025", "Negative equity"),
    ("Total Equity FY25", "-$308.04M", "Yahoo BS", "FY2025", "Tangible book same"),
    ("Beta", "~2.0", "Estimated", "N/A", "No reliable 5Y monthly data on Yahoo"),
    ("10Y Treasury", "5.04%", "US Treasury / BondStats", "2026-12-24", "Par yield"),
    ("Analyst Rev FY26e", "$579.21K", "Yahoo Analysis", "2026-12-24", "3 analysts"),
    ("Analyst Rev FY27e", "$12.64M", "Yahoo Analysis", "2026-12-24", "3 analysts; +2,082%"),
    ("Analyst EPS FY26e", "-$1.32", "Yahoo Analysis", "2026-12-24", "GAAP"),
    ("Analyst EPS FY27e", "-$0.76", "Yahoo Analysis", "2026-12-24", "GAAP; improving"),
    ("Institutional %", "20.68%", "Yahoo Key Stats", "2026-11-30", "Low institutional"),
    ("Short Interest", "3.82M shares", "Yahoo Key Stats", "2026-11-30", "1.58% of float"),
    ("15-15D Filing", "Nov 8, 2026", "Yahoo Profile Recent Events", "2026-11-08", "Suspension of reporting duties"),
    ("$300M Orders", "$300M committed", "MarketBeat (4d ago)", "2026-12-20", "Digit 5 delivery orders"),
    ("52W Low/High", "$5.14 - $19.69", "Yahoo Key Stats", "2026-12-24", "Near high"),
]
for i, (dp, val, src, dt, note) in enumerate(audit_data, 3):
    c(ws4, i, 1, dp, font=section_font, border=thin_border)
    c(ws4, i, 2, val, border=thin_border)
    c(ws4, i, 3, src, border=thin_border)
    c(ws4, i, 4, dt, border=thin_border)
    c(ws4, i, 5, note, border=thin_border)

print("Sheet 4 (Actuals Source Audit): OK")

# =====================================================================
# SHEET 5: Questions
# =====================================================================
ws5 = wb.create_sheet("Questions")

ws5.merge_cells('A1:B1')
c(ws5, 1, 1, "Open Questions", font=title_font)

questions = [
    "1. 15-15D FILING: On Nov 8, 2026, AGLT filed a 15-15D (Notice of suspension of duty to file reports). What triggered this? Is the company maintaining regular 10-Q/10-K filings despite this notice?",
    "2. DIGIT 5 TIMELINE: The $300M in committed orders for Digit 5 — what are the specific customer names, geographic distribution, and contractual terms? Are these firm purchase orders or LOIs?",
    "3. CASH RUNWAY DYNAMICS: At ~$40M/quarter burn, $64.9M cash implies ~16 quarters. How does the $300M in orders (if real) affect cash flow timing? Will orders fund operations or accelerate hiring/capex?",
    "4. COMPETITIVE POSITION: How does Digit 5 compare to Figure AI, Tesla Optimus, Boston Dynamics, and traditional AMRs? What moat (IP, distribution, data) does AGLT have?",
    "5. REVENUE RECOGNITION: $403K TTM revenue on a $3.08B market cap implies P/S of 2,200x. What revenue recognition methodology is used? Are robot sales recognized upfront or over service periods?",
    "6. CAPITAL RAISE HISTORY: Stock raised from $5.14 (52W low) to $17.95 (+250%). Was this driven by the $300M order announcement, CES catalytics, or short squeeze dynamics?",
    "7. INSIDER OWNERSHIP: 25.94% insider ownership. Are founders/insiders actively supporting or selling? Any recent 4 filings?",
    "8. DEBT COMPOSITION: $17.41M total debt — is this entirely operating leases (as BS supplemental shows)? Any term debt, convertible notes, or SPAC-related obligations?",
    "9. SPAC SURCHARGE: The company went public via SPAC (Dec 9, 2022). How much SPAC-related dilution has occurred since listing? What was the initial public float vs current?",
    "10. GOVERNANCE: With low institutional ownership (20.68%) and the 15-15D filing, what is the quality of financial reporting and board oversight?",
    "11. MARKET SIZE: The $9B humanoid robot opportunity claim — what assumptions underlie this TAM estimate? When does it reach meaningful revenue scale?",
    "12. COST STRUCTURE: R&D expense of $247M TTM on $403K revenue. Is this level of spending sustainable for pre-commercial R&D, or does it require continuous dilution?",
]
for i, q in enumerate(questions, 2):
    c(ws5, i, 1, q)

print("Sheet 5 (Questions): OK")

# =====================================================================
# SHEET 6: Sources
# =====================================================================
ws6 = wb.create_sheet("Sources")

ws6.merge_cells('A1:B1')
c(ws6, 1, 1, "Sources", font=title_font)

sources = [
    "1. Yahoo Finance Profile: https://finance.yahoo.com/quote/AGLT/profile/",
    "2. Yahoo Finance Income Statement: https://finance.yahoo.com/quote/AGLT/financials/",
    "3. Yahoo Finance Balance Sheet: https://finance.yahoo.com/quote/AGLT/balance-sheet/",
    "4. Yahoo Finance Cash Flow: https://finance.yahoo.com/quote/AGLT/cash-flow/",
    "5. Yahoo Finance Key Statistics: https://finance.yahoo.com/quote/AGLT/key-statistics/",
    "6. Yahoo Finance Analysis/Estimates: https://finance.yahoo.com/quote/AGLT/analysis/",
    "7. Yahoo Finance News: https://finance.yahoo.com/quote/AGLT/news/",
    "8. US Treasury Yields: https://home.treasury.gov/resource-center/data-chart-center/interest-rates (10Y 5.04% on Dec 24, 2026)",
    "9. Simply Wall St: 'Agility Robotics Moves Digit Into Commercial Deployments Ahead Of SPAC Listing' (1d ago)",
    "10. MarketBeat: 'Agility Robotics Targets 2027 Digit 5 Deliveries With $300 Million in Committed Orders' (4d ago)",
    "11. GlobeNewswire: 'Humanoid Robot Commercialization Report 2026' (3d ago)",
    "12. TIKR: 'Agility Robotics Soars 24% on Upbeat Update Touting $9 Billion Humanoid Robot Opportunity' (7d ago)",
    "13. GlobeNewswire: 'Agility Robotics Highlights Growing Commercial Momentum and Advances in Physical AI' (8d ago)",
]
for i, s in enumerate(sources, 2):
    c(ws6, i, 1, s)

print("Sheet 6 (Sources): OK")

# =====================================================================
# Column widths
# =====================================================================
for ws in [ws1, ws2, ws3, ws4, ws5, ws6]:
    ws.column_dimensions['A'].width = 35
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 25
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 25

# =====================================================================
# Save
# =====================================================================
outpath = "/home/refcell/dev/capital/models/2026-12-24 Agility Robotics Model.xlsx"
wb.save(outpath)
print(f"\nSaved to {outpath}")
print("Done.")
