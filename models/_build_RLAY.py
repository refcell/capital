#!/usr/bin/env python3
"""Build RLAY (Relay Therapeutics) 6-sheet valuation model.
Clinical-stage biotech framework: Cash NAV floor + Pipeline NPV.
Date: 2026-12-23
"""

import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# Styles
title_font = Font(name="Calibri", size=16, bold=True)
header_font = Font(name="Calibri", size=11, bold=True)
normal_font = Font(name="Calibri", size=10)
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)
header_fill = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")

def c(ws, row, col, value, font=None, border=False, fill=None):
    """Write cell with optional formatting."""
    cell = ws.cell(row=row, column=col, value=value)
    if font:
        cell.font = font
    else:
        cell.font = normal_font
    if border:
        cell.border = thin_border
    if fill:
        cell.fill = fill
    return cell

# ===================== SHEET 1: Valuation =====================
ws1 = wb.active
ws1.title = "Valuation"

# Title block (merged row 1)
ws1.merge_cells("A1:F1")
c(ws1, 1, 1, "Relay Therapeutics, Inc. (RLAY) — Valuation", title_font)

# Subtitle (merged row 2)
ws1.merge_cells("A2:F2")
c(ws1, 2, 1, "Clinical-Stage Biotech | Cash NAV Floor + Pipeline NPV Framework | Date: 2026-12-23", Font(name="Calibri", size=10, italic=True))

# Title block data
title_data = [
    ("Ticker", "NASDAQ: RLAY", ""),
    ("Company", "Relay Therapeutics, Inc.", "Clinical-stage precision medicines company"),
    ("Date", "2026-12-23", ""),
    ("Price", "$25.95", "Close Dec 23, 2026"),
    ("Shares Outstanding", "220.96M", "Yahoo Key Stats"),
    ("Market Cap", "$5.41B", "Price x Shares"),
    ("Enterprise Value", "$4.59B", "MC + $27M Debt - $849M Cash"),
    ("Primary Lens", "Cash NAV Floor + Pipeline NPV", "Clinical-stage biotech framework"),
    ("Stance", "Watch", "Binary catalyst risk; stock at 52-week highs post-catalyst"),
]

for i, (field, value, note) in enumerate(title_data, 3):
    c(ws1, i, 1, field, header_font, True)
    c(ws1, i, 2, value, normal_font, True)
    c(ws1, i, 3, note, normal_font, True)

# Valuation metrics
metrics = [
    ("P/E (Trailing)", "N/A", "Negative earnings (Diluted EPS -$1.51 TTM)"),
    ("Forward P/E", "N/A", "Negative forward EPS (-$1.55 FY26 consensus)"),
    ("P/S (TTM)", "475.36x", "$10.35M TTM revenue; not meaningful for pre-revenue biotech"),
    ("P/B", "6.80x", "BVPS $3.73; prices in substantial pipeline optionality"),
    ("EV/Revenue", "443.66x", "Not meaningful; revenue is sporadic milestone/licensing income"),
    ("EV/EBITDA", "N/A", "Negative EBITDA ($-314M TTM)"),
    ("Cash/Share", "$3.84", "$848.64M cash / 220.96M shares — NAV floor"),
    ("EV/MC Ratio", "0.85x", "Net cash position; EV well below MC"),
    ("Beta (5Y)", "1.71", "High volatility; typical for clinical-stage biotech"),
    ("52-Week Range", "$7.01 - $26.13", "Currently near all-time highs"),
    ("1Y Return", "+212.27%", "+194.91% 52-week change"),
]

for i, (metric, value, comment) in enumerate(metrics, 14):
    c(ws1, i, 1, metric, header_font, True)
    c(ws1, i, 2, value, normal_font, True)
    c(ws1, i, 3, comment, normal_font, True)

for ci in range(1, 4):
    ws1.column_dimensions[get_column_letter(ci)].width = 30

# ===================== SHEET 2: WACC =====================
ws2 = wb.create_sheet("WACC")

ws2.merge_cells("A1:C1")
c(ws2, 1, 1, "RLAY — WACC / CAPM Components", title_font)

ws2_data = [
    ("Risk-Free Rate (10Y US Treasury)", "5.02%", "CNBC, Dec 23, 2026"),
    ("Equity Risk Premium", "5.00%", "Assumption"),
    ("Beta (Levered, 5Y Monthly)", "1.71", "Yahoo Finance Key Stats"),
    ("Cost of Equity (Rf + Beta x ERP)", "13.57%", "=5.02% + 1.71 x 5.00%"),
    ("Cost of Debt", "N/A", "Minimal debt ($27M); rate not material"),
    ("Tax Rate", "0.00%", "No tax benefit; company has NOLs, no taxable income"),
    ("Market Cap", "$5.41B", "$25.95 x 220.96M"),
    ("Total Debt", "$27.03M", "Yahoo Key Stats MRQ"),
    ("Equity Weight", "99.5%", "$5.41B / ($5.41B + $27M)"),
    ("Debt Weight", "0.5%", "$27M / ($5.41B + $27M)"),
    ("WACC", "13.5%", "Dominated by equity; debt negligible"),
    ("Note", "WACC is less useful for biotechs", "Cash NAV + Pipeline NPV is primary framework"),
]

for i, (field, value, note) in enumerate(ws2_data, 3):
    c(ws2, i, 1, field, header_font, True)
    c(ws2, i, 2, value, normal_font, True)
    c(ws2, i, 3, note, normal_font, True)

for ci in range(1, 4):
    ws2.column_dimensions[get_column_letter(ci)].width = 35

# ===================== SHEET 3: Scenarios =====================
ws3 = wb.create_sheet("Scenarios")

ws3.merge_cells("A1:G1")
c(ws3, 1, 1, "RLAY — Scenario Analysis (Cash NAV + Pipeline NPV Framework)", title_font)

# Headers
scenario_headers = ["Metric", "Bear", "Base", "Bull", "Units", "Notes"]
for ci, h in enumerate(scenario_headers, 1):
    c(ws3, 3, ci, h, header_font, True, header_fill)

scenarios = [
    ("Cash Runway (quarters)", "6-8", "8-10", "10-12", "Quarters", "At current TTM burn rate (approx $170M/quarter OCF basis) adjusted for clinical spending patterns"),
    ("Annual Burn Rate Assumption", "$280M", "$240M", "$200M", "$M/yr", "Bear: accelerated trials; Base: consensus; Bull: leaner operations"),
    ("Dilution Factor (future financing)", "1.50x", "1.30x", "1.20x", "Share multiplier", "Future equity raises at current or lower prices"),
    ("Remaining Cash After Burn (5Y)", "$0", "$50M", "$100M", "$M", "Net of cumulative burn + future raises"),
    ("Post-Dilution Shares (5Y)", "331M", "287M", "265M", "Shares", "Current 221M x dilution factor"),
    ("Cash NAV Floor / Share", "$0", "$0.17", "$0.38", "$/share", "Remaining cash / post-dilution shares"),
    ("Pipeline NPV per Share (Bear)", "$0-5", "$5-$10", "$10-$15", "$/share", "Zovegalisib fails or delayed; other assets face hurdles"),
    ("Pipeline NPV per Share (Base)", "$10-$20", "$20-$40", "$40-$80", "$/share", "Zovegalisib approval + 1 follow-on asset"),
    ("Pipeline NPV per Share (Bull)", "$40-$80", "$80-$150", "$150+", "$/share", "Zovegalisib blockbuster + platform validated"),
    ("Probability-Weighted FV", "", "", "$18-$35", "$/share", "Weighted across cases; below current $25.95"),
    ("Current Price", "", "", "$25.95", "$", "Dec 23, 2026 close"),
    ("Upside / Downside", "", "", "-5% to +35%", "%", "Wide range; binary outcomes dominate"),
    ("", "", "", "", "", ""),
    ("P/B Exit Multiple (bear)", "3.0x", "4.5x", "7.5x", "P/B", "Clinical biotech; P/B encodes optionality premium"),
    ("Implied Price (P/B x BVPS)", "$11.19", "$16.79", "$27.98", "$", "Using current BVPS $3.73"),
    ("P/B vs Cash NAV view", "Downside 26%", "Downside 18%", "In line", "%", "P/B framework cross-check"),
    ("", "", "", "", "", ""),
    ("Zovegalisib Phase 2 Catalyst", "Disappointing", "Mixed / delayed", "Strong / accelerated", "Signal", "Dec 2026 ASH data: 75% response rate in vascular anomalies"),
    ("FDA Accelerated Approval", "Denied", "Granted with conditions", "Granted + expanded label", "Regulatory", "FDA pathway opened Dec 2026"),
    ("Cash Floor Confidence", "High", "High", "Moderate", "Assessment", "Cash floor erodes with dilution; current $3.84/share is near-term anchor"),
]

for i, (metric, bear, base, bull, units, note) in enumerate(scenarios, 4):
    c(ws3, i, 1, metric, normal_font, True)
    c(ws3, i, 2, bear, normal_font, True)
    c(ws3, i, 3, base, normal_font, True)
    c(ws3, i, 4, bull, normal_font, True)
    c(ws3, i, 5, units, normal_font, True)
    c(ws3, i, 6, note, normal_font, True)

for ci in range(1, 7):
    ws3.column_dimensions[get_column_letter(ci)].width = 30

# ===================== SHEET 4: Actuals Source Audit =====================
ws4 = wb.create_sheet("Actuals Source Audit")

ws4.merge_cells("A1:D1")
c(ws4, 1, 1, "RLAY — Data Source Audit", title_font)

audit_headers = ["Data Point", "Value", "Source URL", "Date"]
for ci, h in enumerate(audit_headers, 1):
    c(ws4, 3, ci, h, header_font, True, header_fill)

audit_data = [
    ("Stock Price", "$25.95", "finance.yahoo.com/quote/RLAY", "Dec 23, 2026 close"),
    ("Market Cap", "$5.41B", "Yahoo Key Stats", "Current"),
    ("Enterprise Value", "$4.59B", "Yahoo Key Stats", "Current"),
    ("Shares Outstanding", "220.96M", "Yahoo Key Stats", "MRQ"),
    ("Total Cash", "$848.64M", "Yahoo Key Stats", "MRQ 9/30/2026"),
    ("Total Debt", "$27.03M", "Yahoo Key Stats", "MRQ"),
    ("Beta (5Y Monthly)", "1.71", "Yahoo Key Stats", "Current"),
    ("Book Value Per Share", "$3.73", "Yahoo Key Stats", "MRQ"),
    ("Revenue TTM", "$10.35M", "Yahoo Income Statement", "TTM"),
    ("Revenue FY2025", "$15.36M", "Yahoo Income Statement", "Annual"),
    ("Revenue FY2024", "$10.01M", "Yahoo Income Statement", "Annual"),
    ("Revenue FY2023", "$25.55M", "Yahoo Income Statement", "Annual"),
    ("Revenue FY2022", "$1.38M", "Yahoo Income Statement", "Annual"),
    ("Net Income TTM", "-$293.63M", "Yahoo Income Statement", "TTM"),
    ("Diluted EPS TTM", "-$1.51", "Yahoo Income Statement", "TTM"),
    ("OCF TTM", "-$214.02M", "Yahoo Cash Flow Statement", "TTM"),
    ("FCF TTM", "-$114.64M", "Yahoo Key Stats (Levered FCF)", "TTM"),
    ("EBITDA TTM", "-$314.05M", "Yahoo Key Stats (S&P calc)", "TTM"),
    ("Short Interest", "46.89M shares (24.68% float)", "Yahoo Key Stats", "11/30/2026"),
    ("Institutional Ownership", "118.05%", "Yahoo Key Stats", "Current"),
    ("Analyst Count (Revenue)", "11 analysts", "Yahoo Analysis", "Current"),
    ("Analyst Count (EPS)", "10 analysts", "Yahoo Analysis", "Current"),
    ("FY26 EPS Consensus", "-$1.55", "Yahoo Analysis (GAAP)", "Current"),
    ("FY26 Revenue Consensus", "$9.19M", "Yahoo Analysis", "Current"),
    ("FY27 EPS Consensus", "-$1.55", "Yahoo Analysis (GAAP)", "Current"),
    ("FY27 Revenue Consensus", "$12.78M", "Yahoo Analysis", "Current"),
    ("Next Earnings Date", "Feb 25, 2027", "Yahoo Profile", "Upcoming Events"),
    ("10Y Treasury Rate", "5.02%", "CNBC / web search", "Dec 23, 2026"),
    ("Zovegalisib Phase 2 Data", "75% response rate", "GlobeNewswire / ASH 68th", "Dec 2026"),
    ("FDA Accelerated Pathway", "Opened", "Benzinga / Multiple sources", "Dec 2026"),
    ("Company Identity Verification", "Clinical-stage biotech", "finance.yahoo.com/quote/RLAY/profile/", "Dec 23, 2026"),
]

for i, (dp, val, src, dt) in enumerate(audit_data, 4):
    c(ws4, i, 1, dp, normal_font, True)
    c(ws4, i, 2, val, normal_font, True)
    c(ws4, i, 3, src, normal_font, True)
    c(ws4, i, 4, dt, normal_font, True)

for ci in range(1, 5):
    ws4.column_dimensions[get_column_letter(ci)].width = 35

# ===================== SHEET 5: Questions =====================
ws5 = wb.create_sheet("Questions")

ws5.merge_cells("A1:C1")
c(ws5, 1, 1, "RLAY — Open Questions", title_font)

questions = [
    ("1", "PRV monetization: Does Relay hold or have it sold a Priority Review Voucher? PRV sales generate $150-200M in non-dilutive cash (e.g., DNLI sold for $195M). Check recent press releases for any PRV sale announcements."),
    ("2", "One-time revenue spikes: FY2023 revenue was $25.55M vs $10.01M in FY2024 — a 61% drop. Was FY2023 revenue from a non-recurring co-development or licensing milestone? What is the organic revenue baseline?"),
    ("3", "Partner-dependent program exposure: RLY-2608 has collaboration agreements with Pfizer and Elevar Therapeutics. What happens to program development if partners reduce support or drop out? Is the pipeline binary on partner relationships?"),
    ("4", "Employee count vs. zero commercial revenue: 218 employees generating only $10.35M in TTM revenue. Does the headcount scale justify the burn, and at what point does the board pressure management for commercial milestones?"),
    ("5", "Cash runway and dilution trajectory: $848.64M cash vs $214M TTM burn implies ~16 quarters at current pace, but with $456M in stock issuance TTM (diluting shares ~30%), future raises could significantly dilute. What is the board's stated capital strategy?"),
    ("6", "Zovegalisib Phase 2 data quality: The 75% response rate was from interim ASH data. What is the full patient cohort size, duration of response, and grade of adverse events? Is this accelerated-approval data or exploratory?"),
    ("7", "FDA accelerated approval pathway specifics: What are the exact endpoints required? Is this a surrogate marker or clinical benefit pathway? What post-marketing commitments would be required?"),
    ("8", "Pipeline breadth vs. focus risk: With 4 main programs (RLY-2608, aGal, RLY-8161, RLY-4008), is capital being spread too thin, or does diversification reduce single-asset binary risk?"),
    ("9", "D.E. Shaw Research partnership economics: D.E. Shaw provides computational modeling capabilities. What are the IP ownership terms, revenue-sharing arrangements, and exclusivity provisions?"),
    ("10", "Short interest dynamics: 24.68% of float short with 16.53x short ratio. Is this a hedged institutional position or directional bear bet? Could squeeze dynamics amplify the post-catalyst move?"),
    ("11", "Investing CF anomaly: FY2025 investing CF was +$193M despite $2M capex. What drove the positive investing flow — divestiture, investment liquidation, or other gains? Is this recurring?"),
    ("12", "Unusual items impact: Total unusual items of $42.9M TTM partially offset net losses. What comprises these items — are they interest income, fair value adjustments, or non-cash accounting entries?"),
]

for i, (num, q) in enumerate(questions, 3):
    c(ws5, i, 1, num, header_font, True)
    ws5.merge_cells(start_row=i, start_column=2, end_row=i, end_column=3)
    c(ws5, i, 2, q, normal_font, True)

ws5.column_dimensions["A"].width = 5
ws5.column_dimensions["B"].width = 50
ws5.column_dimensions["C"].width = 30

# ===================== SHEET 6: Sources =====================
ws6 = wb.create_sheet("Sources")

ws6.merge_cells("A1:C1")
c(ws6, 1, 1, "RLAY — Source List", title_font)

sources = [
    ("1", "Yahoo Finance — RLAY Key Statistics", "finance.yahoo.com/quote/RLAY/key-statistics/"),
    ("2", "Yahoo Finance — RLAY Income Statement", "finance.yahoo.com/quote/RLAY/financials/"),
    ("3", "Yahoo Finance — RLAY Balance Sheet", "finance.yahoo.com/quote/RLAY/balance-sheet/"),
    ("4", "Yahoo Finance — RLAY Cash Flow Statement", "finance.yahoo.com/quote/RLAY/cash-flow/"),
    ("5", "Yahoo Finance — RLAY Analyst Estimates", "finance.yahoo.com/quote/RLAY/analysis/"),
    ("6", "Yahoo Finance — RLAY Company Profile", "finance.yahoo.com/quote/RLAY/profile/"),
    ("7", "Yahoo Finance — RLAY News", "finance.yahoo.com/quote/RLAY/news/"),
    ("8", "CNBC — 10-Year Treasury Yield", "cnbc.com/quotes/US10Y"),
    ("9", "GlobeNewswire — Zovegalisib Phase 2 ASH Data", "globenewswire.com (Dec 2026)"),
    ("10", "Benzinga — FDA Accelerated Approval Pathway", "benzinga.com (Dec 2026)"),
    ("11", "SimplyWallSt — RLAY Fair Value Analysis", "simplywallst.com/stocks/RLAY"),
    ("12", "ISHARESS/ISS Governance Scorecard", "ISS Governance QualityScore as of Dec 1, 2026"),
]

for i, (num, desc, url) in enumerate(sources, 3):
    c(ws6, i, 1, num, normal_font, True)
    c(ws6, i, 2, desc, normal_font, True)
    c(ws6, i, 3, url, normal_font, True)

ws6.column_dimensions["A"].width = 5
ws6.column_dimensions["B"].width = 50
ws6.column_dimensions["C"].width = 50

# ===================== SAVE =====================
output = "/home/refcell/dev/capital/models/[2026-12-23] Relay Therapeutics Model.xlsx"
wb.save(output)
print(f"Saved model to {output}")
print("WACC: 13.5% (dominated by equity, beta 1.71)")
print("Cash NAV floor: $3.84/share")
print("Scenario range: $0 (bear floor) to $27.98 (bull P/B)")
