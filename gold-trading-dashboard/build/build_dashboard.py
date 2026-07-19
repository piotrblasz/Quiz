#!/usr/bin/env python3
"""Build the Gold Trading Performance Dashboard (Basic Edition) workbook.

Requires openpyxl. After running, recalculate with LibreOffice so formula
results are cached (see the xlsx skill's scripts/recalc.py), e.g.:
    python3 build_dashboard.py
    python3 recalc.py Gold_Trading_Performance_Dashboard_Basic_Edition.xlsx
"""
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import LineChart, BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.marker import Marker
from openpyxl.drawing.line import LineProperties
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import RichTextProperties, Paragraph, ParagraphProperties, CharacterProperties
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.comments import Comment

# ---------------------------------------------------------------------------
# PALETTE
# ---------------------------------------------------------------------------
BLACK = "0D0D0D"
CHARCOAL = "1A1A1A"
GOLD = "C9A227"
GOLD_LIGHT = "E8C766"
WHITE = "FFFFFF"
CREAM = "FAF7F0"
GRAY = "6B6B6B"
LIGHT_GRAY = "E9E5DA"
GREEN = "1E7B34"
RED = "B3261E"
INPUT_FILL = "FFF6DD"
HELPER_FILL = "F2F2F2"

FONT_NAME = "Arial"

f_title = Font(name=FONT_NAME, size=22, bold=True, color=GOLD)
f_subtitle = Font(name=FONT_NAME, size=11, italic=True, color=GOLD_LIGHT)
f_section = Font(name=FONT_NAME, size=13, bold=True, color=GOLD)
f_header = Font(name=FONT_NAME, size=10, bold=True, color=GOLD)
f_label = Font(name=FONT_NAME, size=10, bold=True, color=BLACK)
f_value = Font(name=FONT_NAME, size=10, color=BLACK)
f_kpi_label = Font(name=FONT_NAME, size=9, bold=True, color=WHITE)
f_kpi_value = Font(name=FONT_NAME, size=18, bold=True, color=GOLD)
f_body = Font(name=FONT_NAME, size=10, color=BLACK)
f_body_bold = Font(name=FONT_NAME, size=10, bold=True, color=BLACK)
f_note = Font(name=FONT_NAME, size=9, italic=True, color=GRAY)
f_h1 = Font(name=FONT_NAME, size=16, bold=True, color=BLACK)
f_h2 = Font(name=FONT_NAME, size=12, bold=True, color=GOLD)

fill_black = PatternFill("solid", fgColor=BLACK)
fill_charcoal = PatternFill("solid", fgColor=CHARCOAL)
fill_gold = PatternFill("solid", fgColor=GOLD)
fill_white = PatternFill("solid", fgColor=WHITE)
fill_cream = PatternFill("solid", fgColor=CREAM)
fill_input = PatternFill("solid", fgColor=INPUT_FILL)
fill_helper = PatternFill("solid", fgColor=HELPER_FILL)
fill_lightgray = PatternFill("solid", fgColor=LIGHT_GRAY)

thin_gold = Side(style="thin", color=GOLD)
thin_gray = Side(style="thin", color="CCCCCC")
border_gold_box = Border(left=thin_gold, right=thin_gold, top=thin_gold, bottom=thin_gold)
border_thin_box = Border(left=thin_gray, right=thin_gray, top=thin_gray, bottom=thin_gray)

center = Alignment(horizontal="center", vertical="center")
left = Alignment(horizontal="left", vertical="center")
left_wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)
left_wrap_top = Alignment(horizontal="left", vertical="top", wrap_text=True)
right = Alignment(horizontal="right", vertical="center")

CUR_FMT = '$#,##0.00;[RED]-$#,##0.00'
CUR_FMT0 = '$#,##0;[RED]-$#,##0'
PCT_FMT = '0.0%'
NUM2_FMT = '0.00'
RR_FMT = '0.00"R"'
DATE_FMT = 'mm/dd/yyyy'

wb = Workbook()
wb.remove(wb.active)

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def banner(ws, text, subtitle, last_col_letter, title_rows=2):
    last_col = openpyxl.utils.column_index_from_string(last_col_letter)
    ws.merge_cells(start_row=1, start_column=1, end_row=title_rows, end_column=last_col)
    c = ws.cell(row=1, column=1, value=text)
    c.font = f_title
    c.alignment = Alignment(horizontal="left", vertical="center", indent=2)
    for r in range(1, title_rows + 2):
        for col in range(1, last_col + 1):
            ws.cell(row=r, column=col).fill = fill_black
    ws.row_dimensions[1].height = 30
    if title_rows >= 2:
        ws.row_dimensions[2].height = 16
    srow = title_rows + 1
    ws.merge_cells(start_row=srow, start_column=1, end_row=srow, end_column=last_col)
    sc = ws.cell(row=srow, column=1, value=subtitle)
    sc.font = f_subtitle
    sc.alignment = Alignment(horizontal="left", vertical="center", indent=2)
    ws.row_dimensions[srow].height = 20
    return srow


def section_header(ws, row, col, text, last_col_letter, height=22):
    last_col = openpyxl.utils.column_index_from_string(last_col_letter)
    ws.merge_cells(start_row=row, start_column=col, end_row=row, end_column=last_col)
    c = ws.cell(row=row, column=col, value=text.upper())
    c.font = f_section
    c.fill = fill_charcoal
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = height
    return row


def set_col_widths(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


def freeze(ws, cell):
    ws.freeze_panes = cell


def no_gridlines(ws):
    ws.sheet_view.showGridLines = False

print("helpers ready")

# ---------------------------------------------------------------------------
# SHEET 1: COVER
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Cover")
no_gridlines(ws)
set_col_widths(ws, {c: 12 for c in "ABCDEFGHIJ"})
ws.sheet_view.zoomScale = 100

for r in range(1, 42):
    for c in range(1, 11):
        ws.cell(row=r, column=c).fill = fill_black

ws.merge_cells("B4:I4")
ws["B4"] = "✦  G O L D   T R A D I N G  ✦"
ws["B4"].font = Font(name=FONT_NAME, size=13, bold=True, color=GOLD_LIGHT)
ws["B4"].alignment = Alignment(horizontal="center", vertical="center")

ws.merge_cells("B6:I8")
ws["B6"] = "PERFORMANCE DASHBOARD"
ws["B6"].font = Font(name=FONT_NAME, size=30, bold=True, color=GOLD)
ws["B6"].alignment = Alignment(horizontal="center", vertical="center")

ws.merge_cells("B10:I10")
ws["B10"] = "BASIC EDITION"
ws["B10"].font = Font(name=FONT_NAME, size=13, color=WHITE)
ws["B10"].alignment = Alignment(horizontal="center", vertical="center")

ws.merge_cells("B12:I12")
ws["B12"] = "Track every trade. Measure your edge. Trade gold with discipline."
ws["B12"].font = Font(name=FONT_NAME, size=11, italic=True, color=GOLD_LIGHT)
ws["B12"].alignment = Alignment(horizontal="center", vertical="center")

# divider
ws.merge_cells("C15:H15")
ws["C15"].border = Border(bottom=Side(style="thin", color=GOLD))

feat_row = 17
ws.merge_cells(f"B{feat_row}:I{feat_row}")
ws[f"B{feat_row}"] = "WHAT'S INSIDE"
ws[f"B{feat_row}"].font = Font(name=FONT_NAME, size=11, bold=True, color=GOLD)
ws[f"B{feat_row}"].alignment = Alignment(horizontal="center")

features = [
    "Dashboard  –  Live KPIs, equity curve & performance charts",
    "Trade Journal  –  200-row log with automatic P/L & R:R calculations",
    "Statistics  –  Win rate, profit factor, expectancy & monthly breakdown",
    "Settings  –  One place to set your starting balance & preferences",
    "User Guide  –  Step-by-step instructions for beginners",
]
r = feat_row + 2
for feat in features:
    ws.merge_cells(f"C{r}:H{r}")
    cell = ws[f"C{r}"]
    cell.value = "♦  " + feat
    cell.font = Font(name=FONT_NAME, size=10, color=WHITE)
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    r += 1

ws.merge_cells(f"C{r+1}:H{r+1}")
ws[f"C{r+1}"].border = Border(bottom=Side(style="thin", color=GOLD))

r += 3
ws.merge_cells(f"B{r}:I{r}")
ws[f"B{r}"] = "Works in Microsoft Excel (2016+) and Google Sheets"
ws[f"B{r}"].font = Font(name=FONT_NAME, size=10, bold=True, color=GOLD_LIGHT)
ws[f"B{r}"].alignment = Alignment(horizontal="center")

r += 2
ws.merge_cells(f"B{r}:I{r}")
ws[f"B{r}"] = "New here? Open the “User Guide” tab first →"
ws[f"B{r}"].font = Font(name=FONT_NAME, size=10, italic=True, color=WHITE)
ws[f"B{r}"].alignment = Alignment(horizontal="center")

r += 3
ws.merge_cells(f"B{r}:I{r}")
ws[f"B{r}"] = "© Created by [Your Shop Name] on Etsy  •  yourshop.etsy.com"
ws[f"B{r}"].font = Font(name=FONT_NAME, size=9, color=GRAY)
ws[f"B{r}"].alignment = Alignment(horizontal="center")

r += 1
ws.merge_cells(f"B{r}:I{r}")
ws[f"B{r}"] = "For education and personal record-keeping only — not financial advice."
ws[f"B{r}"].font = Font(name=FONT_NAME, size=8, italic=True, color=GRAY)
ws[f"B{r}"].alignment = Alignment(horizontal="center")

for row_h in range(1, 42):
    ws.row_dimensions[row_h].height = 16
ws.row_dimensions[6].height = 40

print("Cover sheet done")

# ---------------------------------------------------------------------------
# SHEET 2: SETTINGS
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Settings")
no_gridlines(ws)
set_col_widths(ws, {"A": 3, "B": 32, "C": 4, "D": 20, "E": 3, "F": 46})
banner(ws, "SETTINGS", "Set these once — every formula in this workbook reads from here", "F")

row = 5
section_header(ws, row, 2, "Account & Preferences", "F")
row += 2

settings_rows = [
    ("Starting Account Balance ($)", 10000, CUR_FMT0, "The balance in your trading account before your first logged trade."),
    ("Statistics / Chart Year", 2026, "0", "The year shown in the Monthly Performance table and charts."),
    ("Default Gold Instrument", "XAU/USD", "@", "Your most common instrument, for reference — pick any option from the Trade Journal's Instrument dropdown."),
    ("Risk Target per Trade (%)", 0.01, PCT_FMT, "Your planned risk per trade, for reference only (not enforced)."),
    ("Trader Name", "Your Name", "@", "Optional — appears only as a personal label."),
]
setting_cell_refs = {}
labels_keys = ["StartBalance", "StatYear", "DefaultInstrument", "RiskTarget", "TraderName"]
for key, (label, val, fmt, note) in zip(labels_keys, settings_rows):
    ws.cell(row=row, column=2, value=label).font = f_label
    ws.cell(row=row, column=2).alignment = left
    vcell = ws.cell(row=row, column=4, value=val)
    vcell.font = Font(name=FONT_NAME, size=11, bold=True, color=BLACK)
    vcell.fill = fill_input
    vcell.border = border_gold_box
    vcell.number_format = fmt
    vcell.alignment = center
    ncell = ws.cell(row=row, column=6, value=note)
    ncell.font = f_note
    ncell.alignment = left_wrap
    setting_cell_refs[key] = f"Settings!$D${row}"
    row += 1

row += 1
ws.merge_cells(f"B{row}:F{row}")
ws[f"B{row}"] = "Yellow cells are the only cells you need to edit on this tab."
ws[f"B{row}"].font = f_note
row += 2

section_header(ws, row, 2, "Color Legend (used across the workbook)", "F")
row += 2
legend = [
    (INPUT_FILL, "Editable input cell — safe to type over"),
    (HELPER_FILL, "Helper / calculated cell — do not edit"),
    (None, "Black & gold headers — navigation & structure only"),
]
for color, text in legend:
    if color:
        sw = ws.cell(row=row, column=2)
        sw.fill = PatternFill("solid", fgColor=color)
        sw.border = border_thin_box
    ws.cell(row=row, column=4, value=text).font = f_body
    row += 1

for r in range(1, row + 3):
    ws.row_dimensions[r].height = 18
ws.row_dimensions[1].height = 30

# Named ranges (defined names) used across the workbook
def add_name(name, ref):
    wb.defined_names[name] = DefinedName(name, attr_text=ref)

add_name("StartBalance", setting_cell_refs["StartBalance"])
add_name("StatYear", setting_cell_refs["StatYear"])
add_name("DefaultInstrument", setting_cell_refs["DefaultInstrument"])
add_name("RiskTarget", setting_cell_refs["RiskTarget"])

print("Settings sheet done, named ranges:", dict(wb.defined_names))

# ---------------------------------------------------------------------------
# SHEET 3: USER GUIDE
# ---------------------------------------------------------------------------
ws = wb.create_sheet("User Guide")
no_gridlines(ws)
set_col_widths(ws, {"A": 3, "B": 94})
banner(ws, "USER GUIDE", "Everything you need to get started — no spreadsheet experience required", "B")

row = 5

def guide_h2(row, text):
    ws.cell(row=row, column=2, value=text).font = f_h2
    ws.row_dimensions[row].height = 20
    return row + 1

def guide_body(row, text, bold_lead=None):
    ws.cell(row=row, column=2, value=text).font = f_body
    ws.cell(row=row, column=2).alignment = left_wrap_top
    ws.row_dimensions[row].height = max(16, 15 * (len(text) // 105 + 1))
    return row + 1

def guide_bullet(row, text):
    ws.cell(row=row, column=2, value="•  " + text).font = f_body
    ws.cell(row=row, column=2).alignment = left_wrap_top
    ws.row_dimensions[row].height = max(16, 15 * (len(text) // 100 + 1))
    return row + 1

def guide_gap(row, h=8):
    ws.row_dimensions[row].height = h
    return row + 1

row = guide_h2(row, "1. Welcome")
row = guide_body(row, "This workbook helps beginner gold traders build the habit of logging every trade, "
                       "then turns that log into the numbers that actually matter: win rate, risk:reward, "
                       "profit factor, and monthly progress. Fill in the Trade Journal — everything else "
                       "updates automatically.")
row = guide_gap(row)

row = guide_h2(row, "2. How This Workbook Is Organized")
for b in [
    "Cover — title page.",
    "User Guide (this tab) — instructions, definitions, and tips.",
    "Settings — set your starting balance, stats year, and preferences once.",
    "Dashboard — your home screen: key metrics, equity curve, and charts.",
    "Trade Journal — log every trade here; all other tabs read from it.",
    "Statistics — detailed performance numbers and a monthly breakdown table.",
]:
    row = guide_bullet(row, b)
row = guide_gap(row)

row = guide_h2(row, "3. Getting Started in 3 Steps")
row = guide_body(row, "Step 1 — Go to Settings and enter your starting account balance and the year you "
                       "want your statistics calculated for.")
row = guide_body(row, "Step 2 — Go to Trade Journal and log your trades, one row per trade. Type only in "
                       "the white cells (Date, Instrument, Direction, Entry, Stop Loss, Take Profit, Exit, "
                       "Position Size, Fees, Notes). Every other column calculates itself.")
row = guide_body(row, "Step 3 — Open Dashboard to see your results update live: total trades, win rate, "
                       "average risk:reward, monthly profit, your equity curve, and more.")
row = guide_gap(row)

row = guide_h2(row, "4. Trade Journal Column Guide")
col_guide = [
    ("Date", "The date you entered the trade."),
    ("Instrument", "The gold market you traded, e.g. XAU/USD, Gold Futures (GC), Gold ETF (GLD)."),
    ("Direction", "Long (you expect price to rise) or Short (you expect price to fall)."),
    ("Entry Price", "The price you opened the trade at."),
    ("Stop Loss", "The price that closes the trade if it moves against you."),
    ("Take Profit", "The price target if the trade moves in your favor."),
    ("Exit Price", "The price you actually closed the trade at. Leave blank while the trade is still open."),
    ("Position Size (oz)", "The size of your position in troy ounces (or contracts/lots — just be consistent)."),
    ("Fees $", "Spread, commission, or swap costs for the trade."),
    ("Risk $ / Reward $", "Calculated automatically from your Entry, Stop Loss and Take Profit."),
    ("Planned R:R", "Reward ÷ Risk — how much you stood to make versus what you risked."),
    ("Net P/L $ / %", "Your actual profit or loss after fees, calculated once Exit Price is filled in."),
    ("Result", "Win, Loss, or Breakeven — set automatically from Net P/L."),
    ("Running Balance", "Your account balance after each trade, used to draw the equity curve."),
]
for label, desc in col_guide:
    row = guide_bullet(row, f"{label} — {desc}")
row = guide_gap(row)

row = guide_h2(row, "5. Understanding Your Statistics")
stat_guide = [
    ("Win Rate", "The percentage of closed trades that were profitable (Wins ÷ Closed Trades)."),
    ("Average R:R", "Your average planned reward-to-risk ratio across all trades."),
    ("Profit Factor", "Total dollars won ÷ total dollars lost. Above 1.0 means you're net profitable; "
                       "most consistent traders aim for 1.5 or higher."),
    ("Expectancy", "The average dollar amount you can expect to win or lose per trade over time."),
    ("Equity Curve", "A line chart of your Running Balance after every trade — the fastest way to see "
                      "if your account is trending up or down."),
]
for label, desc in stat_guide:
    row = guide_bullet(row, f"{label} — {desc}")
row = guide_gap(row)

row = guide_h2(row, "6. Gold Trading Basics for Beginners")
for b in [
    "Gold is most commonly quoted as XAU/USD — the price of one troy ounce of gold in US dollars.",
    "A move of $1.00 in XAU/USD on a 1 oz position equals a $1.00 profit or loss — always know your "
    "position size before you trade.",
    "Always set a Stop Loss before entering a trade. It defines your risk in dollars, which is what "
    "the Risk $ and R:R columns are built on.",
    "Aim for trades where your potential Reward is at least as large as your Risk (an R:R of 1.0 or higher).",
    "Gold can be volatile around US economic data releases and Federal Reserve announcements — beginners "
    "often do better sizing down around major news events.",
]:
    row = guide_bullet(row, b)
row = guide_gap(row)

row = guide_h2(row, "7. Using This File in Excel vs. Google Sheets")
row = guide_body(row, "Excel — everything works natively. Just enable editing if the file opens in Protected View.")
row = guide_body(row, "Google Sheets — go to File > Import > Upload, choose 'Insert new sheet(s)', and select "
                       "this file. Formulas, formatting, and dropdown lists carry over automatically. If a chart "
                       "doesn't render exactly right after import, select the chart's data range shown on the "
                       "Dashboard and Statistics tabs and re-insert it via Insert > Chart — it takes seconds.")
row = guide_gap(row)

row = guide_h2(row, "8. Tips & Best Practices")
for b in [
    "Log every trade the same day you take it — accuracy fades fast from memory.",
    "Use the Notes column to record your strategy or setup so you can spot patterns later.",
    "Review your Statistics tab weekly, not after every single trade.",
    "Don't edit gray/helper cells or formula cells — only type in the white input cells.",
]:
    row = guide_bullet(row, b)
row = guide_gap(row)

row = guide_h2(row, "9. Support & Disclaimer")
row = guide_body(row, "This workbook is a record-keeping and educational tool. It does not provide financial, "
                       "investment, or trading advice, and past performance shown in this sheet does not "
                       "guarantee future results. Trade at your own risk.")
row = guide_body(row, "Questions about the template? Message the shop through your Etsy order for support.")

print("User Guide sheet done")

# ---------------------------------------------------------------------------
# SHEET 4: TRADE JOURNAL
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Trade Journal")
no_gridlines(ws)
TJ_LAST_COL = "U"   # A..S visible, T/U hidden helpers (chart balance, month-start)
TJ_SEED_ROW = 5
TJ_FIRST_DATA = 6
TJ_LAST_DATA = 205   # 200 data rows

col_widths = {
    "A": 6, "B": 12, "C": 14, "D": 9, "E": 11, "F": 11, "G": 11, "H": 11,
    "I": 10, "J": 8, "K": 10, "L": 11, "M": 9, "N": 11, "O": 11, "P": 9,
    "Q": 10, "R": 13, "S": 26, "T": 4, "U": 4,
}
set_col_widths(ws, col_widths)

banner(ws, "TRADE JOURNAL", "Log one row per trade — type only in the white cells, everything else calculates itself", TJ_LAST_COL)

headers = [
    ("A", "Trade #"), ("B", "Date"), ("C", "Instrument"), ("D", "Direction"),
    ("E", "Entry\nPrice"), ("F", "Stop\nLoss"), ("G", "Take\nProfit"), ("H", "Exit\nPrice"),
    ("I", "Position\nSize (oz)"), ("J", "Fees $"), ("K", "Risk $"), ("L", "Reward $\n(Planned)"),
    ("M", "Planned\nR:R"), ("N", "Gross\nP/L $"), ("O", "Net\nP/L $"), ("P", "Net\nP/L %"),
    ("Q", "Result"), ("R", "Running\nBalance"), ("S", "Notes / Strategy"), ("T", ""), ("U", ""),
]
HEADER_ROW = 4
for col, text in headers:
    c = ws[f"{col}{HEADER_ROW}"]
    c.value = text
    c.font = f_header
    c.fill = fill_black
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
ws.row_dimensions[HEADER_ROW].height = 30

INPUT_COLS = set("BCDEFGHIJS")
FORMULA_COLS = set("AKLMNOPQR")

# Seed row (row 4) — starting point for the equity curve
ws[f"A{TJ_SEED_ROW}"] = 0
ws[f"B{TJ_SEED_ROW}"] = "START"
ws[f"R{TJ_SEED_ROW}"] = "=StartBalance"
ws[f"T{TJ_SEED_ROW}"] = f"=R{TJ_SEED_ROW}"
for col in "A B C D E F G H I J K L M N O P Q R".split():
    ws[f"{col}{TJ_SEED_ROW}"].fill = fill_charcoal
    ws[f"{col}{TJ_SEED_ROW}"].font = Font(name=FONT_NAME, size=9, italic=True, color=GOLD_LIGHT)
    ws[f"{col}{TJ_SEED_ROW}"].alignment = center
ws[f"R{TJ_SEED_ROW}"].number_format = CUR_FMT
ws.row_dimensions[TJ_SEED_ROW].height = 16

for row in range(TJ_FIRST_DATA, TJ_LAST_DATA + 1):
    prev = row - 1
    ws[f"A{row}"] = f'=IF($B{row}="","",COUNT($B${TJ_FIRST_DATA}:B{row}))'
    ws[f"K{row}"] = f'=IF(OR($E{row}="",$F{row}="",$I{row}=""),"",ABS($E{row}-$F{row})*$I{row})'
    ws[f"L{row}"] = f'=IF(OR($E{row}="",$G{row}="",$I{row}=""),"",ABS($G{row}-$E{row})*$I{row})'
    ws[f"M{row}"] = f'=IF(OR($K{row}="",$K{row}=0),"",$L{row}/$K{row})'
    ws[f"N{row}"] = f'=IF($H{row}="","",($H{row}-$E{row})*$I{row}*IF($D{row}="Short",-1,1))'
    ws[f"O{row}"] = f'=IF($N{row}="","",$N{row}-$J{row})'
    ws[f"P{row}"] = f'=IF($O{row}="","",$O{row}/$R{prev})'
    ws[f"Q{row}"] = f'=IF($H{row}="","",IF($O{row}>0,"Win",IF($O{row}<0,"Loss","Breakeven")))'
    ws[f"R{row}"] = f'=IF($B{row}="","",$R{prev}+IF($O{row}="",0,$O{row}))'
    ws[f"T{row}"] = f'=IF($R{row}="",$T{prev},$R{row})'
    ws[f"U{row}"] = f'=IF($B{row}="","",DATE(YEAR($B{row}),MONTH($B{row}),1))'

    # number formats
    ws[f"B{row}"].number_format = DATE_FMT
    for col in "EFGH":
        ws[f"{col}{row}"].number_format = NUM2_FMT
    ws[f"I{row}"].number_format = "0.00"
    for col in "JKLNO":
        ws[f"{col}{row}"].number_format = CUR_FMT
    ws[f"M{row}"].number_format = RR_FMT
    ws[f"P{row}"].number_format = PCT_FMT
    ws[f"R{row}"].number_format = CUR_FMT

    for col in "ABCDEFGHIJKLMNOPQRS":
        cell = ws[f"{col}{row}"]
        cell.alignment = center if col not in "CS" else left_wrap
        cell.border = Border(bottom=Side(style="hair", color="DDDDDD"))
        if col in INPUT_COLS:
            cell.fill = fill_input if row % 2 == 0 else PatternFill("solid", fgColor="FFFCEF")
            cell.font = f_value
        else:
            cell.fill = fill_white if row % 2 == 0 else fill_cream
            cell.font = f_value

# Data validation dropdowns
dv_dir = DataValidation(type="list", formula1='"Long,Short"', allow_blank=True, showDropDown=False)
ws.add_data_validation(dv_dir)
dv_dir.add(f"D{TJ_FIRST_DATA}:D{TJ_LAST_DATA}")

dv_instr = DataValidation(type="list",
                           formula1='"XAU/USD,Gold Futures (GC),Gold ETF (GLD),Gold CFD,Gold Micro Futures (MGC),Other"',
                           allow_blank=True, showDropDown=False)
ws.add_data_validation(dv_instr)
dv_instr.add(f"C{TJ_FIRST_DATA}:C{TJ_LAST_DATA}")

# Conditional formatting on Result + Net P/L
ws.conditional_formatting.add(
    f"Q{TJ_FIRST_DATA}:Q{TJ_LAST_DATA}",
    FormulaRule(formula=[f'$Q{TJ_FIRST_DATA}="Win"'], fill=PatternFill("solid", fgColor="D9EAD3"), font=Font(color=GREEN, bold=True)),
)
ws.conditional_formatting.add(
    f"Q{TJ_FIRST_DATA}:Q{TJ_LAST_DATA}",
    FormulaRule(formula=[f'$Q{TJ_FIRST_DATA}="Loss"'], fill=PatternFill("solid", fgColor="F4CCCC"), font=Font(color=RED, bold=True)),
)
ws.conditional_formatting.add(
    f"O{TJ_FIRST_DATA}:O{TJ_LAST_DATA}",
    CellIsRule(operator="lessThan", formula=["0"], font=Font(color=RED)),
)
ws.conditional_formatting.add(
    f"O{TJ_FIRST_DATA}:O{TJ_LAST_DATA}",
    CellIsRule(operator="greaterThan", formula=["0"], font=Font(color=GREEN)),
)

# Example row (row 5) — realistic sample trade
ex = TJ_FIRST_DATA
import datetime
ws[f"B{ex}"] = datetime.date(2026, 1, 5)
ws[f"C{ex}"] = "XAU/USD"
ws[f"D{ex}"] = "Long"
ws[f"E{ex}"] = 2050.50
ws[f"F{ex}"] = 2045.00
ws[f"G{ex}"] = 2065.00
ws[f"H{ex}"] = 2063.20
ws[f"I{ex}"] = 0.50
ws[f"J{ex}"] = 5.00
ws[f"S{ex}"] = "Example trade — edit or delete. Breakout above resistance, London session."

# Hide helper columns T (chart balance) and U (month-start, used by Statistics)
ws.column_dimensions["T"].hidden = True
ws.column_dimensions["U"].hidden = True

freeze(ws, f"B{TJ_FIRST_DATA}")
ws.sheet_view.zoomScale = 100

print("Trade Journal sheet done")

# ---------------------------------------------------------------------------
# SHEET 5: STATISTICS
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Statistics")
no_gridlines(ws)
set_col_widths(ws, {"A": 3, "B": 30, "C": 3, "D": 16, "E": 3, "F": 12, "G": 12, "H": 12, "I": 12, "J": 3})
STAT_LAST_COL = "I"
banner(ws, "STATISTICS", "Your trading performance, calculated automatically from the Trade Journal", STAT_LAST_COL)

TJ = "'Trade Journal'!"
B_RNG = f"{TJ}$B${TJ_FIRST_DATA}:$B${TJ_LAST_DATA}"
O_RNG = f"{TJ}$O${TJ_FIRST_DATA}:$O${TJ_LAST_DATA}"
M_RNG = f"{TJ}$M${TJ_FIRST_DATA}:$M${TJ_LAST_DATA}"
Q_RNG = f"{TJ}$Q${TJ_FIRST_DATA}:$Q${TJ_LAST_DATA}"
U_RNG = f"{TJ}$U${TJ_FIRST_DATA}:$U${TJ_LAST_DATA}"

row = 5
section_header(ws, row, 2, "Performance Summary", STAT_LAST_COL)
row += 2
SUM_START = row

def stat_row(row, label, formula, fmt, bold=False):
    lbl = ws.cell(row=row, column=2, value=label)
    lbl.font = f_body_bold if bold else f_body
    lbl.alignment = left
    val = ws.cell(row=row, column=4, value=formula)
    val.font = Font(name=FONT_NAME, size=10, bold=True, color=BLACK)
    val.number_format = fmt
    val.alignment = right
    val.fill = fill_helper
    val.border = border_thin_box
    ws.row_dimensions[row].height = 17
    return row + 1

r = row
r_total_trades = r; row = stat_row(row, "Total Trades Logged", f"=COUNT({B_RNG})", "0")
r_closed = row; row = stat_row(row, "Closed Trades", f'=COUNTIF({Q_RNG},"Win")+COUNTIF({Q_RNG},"Loss")+COUNTIF({Q_RNG},"Breakeven")', "0")
row = stat_row(row, "Open Trades", f"=D{r_total_trades}-D{r_closed}", "0")
r_wins = row; row = stat_row(row, "Wins", f'=COUNTIF({Q_RNG},"Win")', "0")
r_losses = row; row = stat_row(row, "Losses", f'=COUNTIF({Q_RNG},"Loss")', "0")
row = stat_row(row, "Breakeven", f'=COUNTIF({Q_RNG},"Breakeven")', "0")
r_winrate = row; row = stat_row(row, "Win Rate", f"=IFERROR(D{r_wins}/D{r_closed},0)", PCT_FMT, bold=True)
row = stat_row(row, "Loss Rate", f"=IFERROR(D{r_losses}/D{r_closed},0)", PCT_FMT)
row = stat_row(row, "Average Win ($)", f'=IFERROR(AVERAGEIF({Q_RNG},"Win",{O_RNG}),0)', CUR_FMT)
row = stat_row(row, "Average Loss ($)", f'=IFERROR(AVERAGEIF({Q_RNG},"Loss",{O_RNG}),0)', CUR_FMT)
r_avgrr = row; row = stat_row(row, "Average Planned R:R", f"=IFERROR(AVERAGE({M_RNG}),0)", RR_FMT, bold=True)
row = stat_row(row, "Largest Win ($)", f"=IFERROR(MAX({O_RNG}),0)", CUR_FMT)
row = stat_row(row, "Largest Loss ($)", f"=IFERROR(MIN({O_RNG}),0)", CUR_FMT)
pf_formula = (f'=IF(SUMIF({Q_RNG},"Loss",{O_RNG})=0,'
              f'IF(SUMIF({Q_RNG},"Win",{O_RNG})>0,"No losses yet","–"),'
              f'TEXT(SUMIF({Q_RNG},"Win",{O_RNG})/ABS(SUMIF({Q_RNG},"Loss",{O_RNG})),"0.00")&"x")')
r_pf = row; row = stat_row(row, "Profit Factor", pf_formula, "General", bold=True)
ws.cell(row=r_pf, column=4).alignment = right
r_netprofit = row; row = stat_row(row, "Net Profit ($)", f"=SUM({O_RNG})", CUR_FMT, bold=True)
row = stat_row(row, "Expectancy per Trade ($)", f"=IFERROR(D{r_netprofit}/D{r_closed},0)", CUR_FMT)
row = stat_row(row, "Return on Starting Balance", f"=IFERROR(D{r_netprofit}/StartBalance,0)", PCT_FMT)
row = stat_row(row, "Starting Balance ($)", "=StartBalance", CUR_FMT0)
r_curbal = row; row = stat_row(row, "Current Balance ($)", f"=StartBalance+D{r_netprofit}", CUR_FMT0, bold=True)

row += 1
section_header(ws, row, 2, "Win / Loss Breakdown (chart source)", STAT_LAST_COL)
row += 2
r_wl_start = row
ws.cell(row=row, column=2, value="Wins").font = f_body
ws.cell(row=row, column=4, value=f"=D{r_wins}").number_format = "0"
row += 1
ws.cell(row=row, column=2, value="Losses").font = f_body
ws.cell(row=row, column=4, value=f"=D{r_losses}").number_format = "0"
row += 1
ws.cell(row=row, column=2, value="Breakeven").font = f_body
ws.cell(row=row, column=4, value=f"=D{r_wins+2}").number_format = "0"
for rr in range(r_wl_start, row + 1):
    ws.cell(row=rr, column=4).fill = fill_helper
    ws.cell(row=rr, column=4).border = border_thin_box
    ws.cell(row=rr, column=4).alignment = right
    ws.row_dimensions[rr].height = 17
row += 2

section_header(ws, row, 2, f"Monthly Performance", STAT_LAST_COL)
row += 1
ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=3)
yc = ws.cell(row=row, column=2, value="Year shown:")
yc.font = f_note
yv = ws.cell(row=row, column=4, value="=StatYear")
yv.font = f_note
yv.alignment = left
row += 2

mheaders = ["Month", "Trades", "Net P/L ($)", "Win Rate"]
mcol_letters = ["B", "E", "G", "I"]
MONTH_HEADER_ROW = row
for col, text in zip(["B", "D", "F", "H"], mheaders):
    idx = openpyxl.utils.column_index_from_string(col)
    ws.merge_cells(start_row=row, start_column=idx, end_row=row, end_column=idx + 1)
    c = ws.cell(row=row, column=idx, value=text)
    c.font = f_header
    c.fill = fill_charcoal
    c.font = Font(name=FONT_NAME, size=10, bold=True, color=GOLD)
    c.alignment = center
ws.row_dimensions[row].height = 18
row += 1

months = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
MONTH_FIRST_ROW = row
for i, mname in enumerate(months, start=1):
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=3)
    mc = ws.cell(row=row, column=2, value=mname)
    mc.font = f_body
    mc.alignment = left
    ws.merge_cells(start_row=row, start_column=4, end_row=row, end_column=5)
    tc = ws.cell(row=row, column=4, value=f"=COUNTIFS({U_RNG},DATE(StatYear,{i},1))")
    tc.number_format = "0"
    tc.alignment = center
    ws.merge_cells(start_row=row, start_column=6, end_row=row, end_column=7)
    pc = ws.cell(row=row, column=6, value=f"=SUMIFS({O_RNG},{U_RNG},DATE(StatYear,{i},1))")
    pc.number_format = CUR_FMT
    pc.alignment = right
    ws.merge_cells(start_row=row, start_column=8, end_row=row, end_column=9)
    wins_i = f'COUNTIFS({U_RNG},DATE(StatYear,{i},1),{Q_RNG},"Win")'
    closed_i = (f'(COUNTIFS({U_RNG},DATE(StatYear,{i},1),{Q_RNG},"Win")'
                f'+COUNTIFS({U_RNG},DATE(StatYear,{i},1),{Q_RNG},"Loss")'
                f'+COUNTIFS({U_RNG},DATE(StatYear,{i},1),{Q_RNG},"Breakeven"))')
    wr = ws.cell(row=row, column=8, value=f"=IFERROR({wins_i}/{closed_i},0)")
    wr.number_format = PCT_FMT
    wr.alignment = center
    for cc in (mc, tc, pc, wr):
        cc.fill = fill_white if i % 2 == 0 else fill_cream
        cc.border = Border(bottom=Side(style="hair", color="DDDDDD"))
    ws.row_dimensions[row].height = 16
    row += 1
MONTH_LAST_ROW = row - 1

# Total row
ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=3)
tot_lbl = ws.cell(row=row, column=2, value="Total")
tot_lbl.font = f_body_bold
ws.merge_cells(start_row=row, start_column=4, end_row=row, end_column=5)
tot_trades = ws.cell(row=row, column=4, value=f"=SUM(D{MONTH_FIRST_ROW}:D{MONTH_LAST_ROW})")
tot_trades.number_format = "0"
tot_trades.font = f_body_bold
tot_trades.alignment = center
ws.merge_cells(start_row=row, start_column=6, end_row=row, end_column=7)
tot_pl = ws.cell(row=row, column=6, value=f"=SUM(F{MONTH_FIRST_ROW}:F{MONTH_LAST_ROW})")
tot_pl.number_format = CUR_FMT
tot_pl.font = f_body_bold
tot_pl.alignment = right
for cc in (tot_lbl, tot_trades, tot_pl):
    cc.border = Border(top=Side(style="thin", color=GOLD))
ws.row_dimensions[row].height = 18

# expose key cell locations for Dashboard sheet formulas
STAT_CELLS = dict(
    total_trades=f"Statistics!$D${r_total_trades}",
    win_rate=f"Statistics!$D${r_winrate}",
    avg_rr=f"Statistics!$D${r_avgrr}",
    profit_factor=f"Statistics!$D${r_pf}",
    net_profit=f"Statistics!$D${r_netprofit}",
    current_balance=f"Statistics!$D${r_curbal}",
    wl_wins=f"Statistics!$D${r_wl_start}",
    wl_losses=f"Statistics!$D${r_wl_start+1}",
    wl_breakeven=f"Statistics!$D${r_wl_start+2}",
    wl_label_first=f"Statistics!$B${r_wl_start}",
    wl_label_last=f"Statistics!$B${r_wl_start+2}",
    wl_val_first=f"Statistics!$D${r_wl_start}",
    wl_val_last=f"Statistics!$D${r_wl_start+2}",
    month_label_col="B", month_header_row=MONTH_HEADER_ROW,
    month_first_row=MONTH_FIRST_ROW, month_last_row=MONTH_LAST_ROW,
    month_trades_col="D", month_pl_col="F", month_winrate_col="H",
)

freeze(ws, "B5")
print("Statistics sheet done:", STAT_CELLS)

# ---------------------------------------------------------------------------
# SHEET 6: DASHBOARD  (built after Statistics/Trade Journal so it can wire
# up KPI cards and charts against real cell locations)
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Dashboard", 0)   # move to front as the "home" tab
no_gridlines(ws)
DB_LAST_COL = "M"
set_col_widths(ws, {c: 8.5 for c in "BCDEFGHIJKLM"})
ws.column_dimensions["A"].width = 2
banner(ws, "GOLD TRADING PERFORMANCE DASHBOARD", "Basic Edition  |  Track your trades. Master your edge.", DB_LAST_COL)

KPI_LABEL_ROW = 5
KPI_VALUE_ROW = 6
KPI_VALUE_ROW2 = 7

this_month_formula = (f"=SUMIFS({O_RNG},{U_RNG},DATE(YEAR(TODAY()),MONTH(TODAY()),1))")

kpi_cards = [
    ("B", "C", "TOTAL TRADES", f"={STAT_CELLS['total_trades']}", "0"),
    ("D", "E", "WIN RATE", f"={STAT_CELLS['win_rate']}", PCT_FMT),
    ("F", "G", "AVG RISK:REWARD", f"={STAT_CELLS['avg_rr']}", RR_FMT),
    ("H", "I", "THIS MONTH P/L", this_month_formula, CUR_FMT),
    ("J", "K", "PROFIT FACTOR", f"={STAT_CELLS['profit_factor']}", "General"),
    ("L", "M", "CURRENT BALANCE", f"={STAT_CELLS['current_balance']}", CUR_FMT0),
]

for c1, c2, label, formula, fmt in kpi_cards:
    idx1 = openpyxl.utils.column_index_from_string(c1)
    idx2 = openpyxl.utils.column_index_from_string(c2)
    ws.merge_cells(start_row=KPI_LABEL_ROW, start_column=idx1, end_row=KPI_LABEL_ROW, end_column=idx2)
    lc = ws.cell(row=KPI_LABEL_ROW, column=idx1, value=label)
    lc.font = f_kpi_label
    lc.fill = fill_black
    lc.alignment = Alignment(horizontal="center", vertical="center")
    ws.merge_cells(start_row=KPI_VALUE_ROW, start_column=idx1, end_row=KPI_VALUE_ROW2, end_column=idx2)
    vc = ws.cell(row=KPI_VALUE_ROW, column=idx1, value=formula)
    vc.font = f_kpi_value
    vc.fill = fill_charcoal
    vc.number_format = fmt
    vc.alignment = Alignment(horizontal="center", vertical="center")
    for rr in (KPI_LABEL_ROW, KPI_VALUE_ROW, KPI_VALUE_ROW2):
        for cc in (idx1, idx2):
            ws.cell(row=rr, column=cc).border = Border(
                left=Side(style="thin", color=GOLD) if cc == idx1 else None,
                right=Side(style="thin", color=GOLD) if cc == idx2 else None,
            )

ws.row_dimensions[KPI_LABEL_ROW].height = 20
ws.row_dimensions[KPI_VALUE_ROW].height = 24
ws.row_dimensions[KPI_VALUE_ROW2].height = 24

row = 9
section_header(ws, row, 2, "Equity Curve", DB_LAST_COL)
row += 1
EQUITY_CHART_TOP = row

line = LineChart()
line.title = "Account Balance Over Time"
line.style = 2
line.y_axis.title = "Balance ($)"
line.x_axis.title = "Trade #"
line.height = 8.5
line.width = 30
line.x_axis.delete = False
line.y_axis.delete = False
line.visible_cells_only = False   # column T (chart helper) is a hidden column

cats = Reference(wb["Trade Journal"], min_col=1, min_row=TJ_SEED_ROW, max_row=TJ_LAST_DATA)
vals = Reference(wb["Trade Journal"], min_col=20, min_row=TJ_SEED_ROW, max_row=TJ_LAST_DATA)  # col T = chart-balance helper
line.add_data(vals, titles_from_data=False)
line.series[0].tx = None
line.set_categories(cats)
s = line.series[0]
s.graphicalProperties.line.solidFill = GOLD
s.graphicalProperties.line.width = 22000
s.smooth = False
s.marker = Marker(symbol="none")
line.legend = None

ws.add_chart(line, f"B{EQUITY_CHART_TOP}")
row = EQUITY_CHART_TOP + 17

section_header(ws, row, 2, "Performance Charts", DB_LAST_COL)
row += 1
CHARTS_ROW2 = row

pie = PieChart()
pie.visible_cells_only = False
pie.title = "Win / Loss Breakdown"
pie.height = 8.2
pie.width = 14.5
wl_start_row = int(STAT_CELLS['wl_val_first'].split("$")[-1])
wl_end_row = int(STAT_CELLS['wl_val_last'].split("$")[-1])
pie_labels = Reference(wb["Statistics"], min_col=2, min_row=wl_start_row, max_row=wl_end_row)
pie_data = Reference(wb["Statistics"], min_col=4, min_row=wl_start_row, max_row=wl_end_row)
pie.add_data(pie_data, titles_from_data=False)
pie.set_categories(pie_labels)
from openpyxl.chart.marker import DataPoint
slice_colors = [GOLD, BLACK, "9C9C9C"]
for i, color in enumerate(slice_colors):
    pt = DataPoint(idx=i)
    pt.graphicalProperties.solidFill = color
    pie.series[0].data_points.append(pt)
pie.dataLabels = DataLabelList()
pie.dataLabels.showVal = True
pie.dataLabels.showPercent = False
pie.dataLabels.showCatName = False
pie.dataLabels.showSerName = False
pie.dataLabels.showLegendKey = False
pie.dataLabels.showBubbleSize = False

ws.add_chart(pie, f"B{CHARTS_ROW2}")

bar = BarChart()
bar.visible_cells_only = False
bar.type = "col"
bar.title = "Monthly Net P/L"
bar.style = 10
bar.height = 8.2
bar.width = 18
bar.y_axis.title = "Net P/L ($)"
mfr = STAT_CELLS['month_first_row']
mlr = STAT_CELLS['month_last_row']
bar_cats = Reference(wb["Statistics"], min_col=2, min_row=mfr, max_row=mlr)
bar_data = Reference(wb["Statistics"], min_col=6, min_row=mfr, max_row=mlr)
bar.add_data(bar_data, titles_from_data=False)
bar.set_categories(bar_cats)
bar.series[0].graphicalProperties.solidFill = GOLD
bar.series[0].graphicalProperties.line.solidFill = BLACK
bar.legend = None

ws.add_chart(bar, f"H{CHARTS_ROW2}")

row = CHARTS_ROW2 + 17
ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=13)
tip = ws.cell(row=row, column=2,
              value="Tip: log every trade in the Trade Journal tab — this dashboard updates automatically. "
                    "See the User Guide tab for definitions and step-by-step instructions.")
tip.font = f_note
tip.alignment = left_wrap

freeze(ws, "B8")
ws.sheet_view.zoomScale = 90
print("Dashboard sheet done")

# reorder tabs: Dashboard, Cover, User Guide, Settings, Trade Journal, Statistics
wb._sheets = [wb["Dashboard"], wb["Cover"], wb["User Guide"], wb["Settings"], wb["Trade Journal"], wb["Statistics"]]
wb.active = 0

# ---------------------------------------------------------------------------
# Print setup — landscape, fit to page width, on every sheet
# ---------------------------------------------------------------------------
for sh in wb.worksheets:
    sh.page_setup.orientation = "landscape"
    sh.page_setup.fitToWidth = 1
    sh.page_setup.fitToHeight = 0
    sh.sheet_properties.pageSetUpPr.fitToPage = True
    sh.page_margins.left = 0.3
    sh.page_margins.right = 0.3
    sh.page_margins.top = 0.4
    sh.page_margins.bottom = 0.4

# Tab colors for quick visual navigation
tab_colors = {
    "Dashboard": "C9A227", "Cover": "0D0D0D", "User Guide": "6B6B6B",
    "Settings": "6B6B6B", "Trade Journal": "C9A227", "Statistics": "C9A227",
}
for name, color in tab_colors.items():
    wb[name].sheet_properties.tabColor = color

# === SAVE_POINT ===

OUTPUT_NAME = "Gold_Trading_Performance_Dashboard_Basic_Edition.xlsx"
wb.save(OUTPUT_NAME)
print("SAVED OK:", OUTPUT_NAME)
