"""Builds Trading_Dashboard.xlsx - the core Excel Trading Dashboard product."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import LineChart, BarChart, PieChart, Reference
from openpyxl.chart.axis import DateAxis
from openpyxl.workbook.defined_name import DefinedName
from styles import *

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "excel", "Trading_Dashboard.xlsx")

N_ROWS = 300  # pre-built formula rows in Trade Log
LAST_ROW = N_ROWS + 1

wb = Workbook()

# =====================================================================
# SHEET 1: START HERE
# =====================================================================
ws = wb.active
ws.title = "Start Here"
ws.sheet_view.showGridLines = False
ws.sheet_properties.tabColor = NAVY
set_col_widths(ws, {"A": 3, "B": 90})

ws.merge_cells("A1:B1")
ws.row_dimensions[1].height = 46
style_title(ws["A1"], "  Trading Starter Pack for Beginners", size=20)

ws.merge_cells("A2:B2")
ws.row_dimensions[2].height = 24
style_subtitle(ws["A2"], "  Excel Trading Dashboard — Start Here")

r = 4
def para(row, text, bold=False, size=11, color=NAVY_DARK, top_pad=0):
    ws.row_dimensions[row].height = 18 if not bold else 22
    ws.merge_cells(f"A{row}:B{row}")
    c = ws[f"A{row}"]
    c.value = text
    c.font = Font(name=FONT_NAME, size=size, bold=bold, color=color)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    return row + 1

r = para(r, "WELCOME", bold=True, size=13, color=TEAL)
r = para(r, "This workbook is your all-in-one Trading Dashboard. It logs every trade you take, "
             "calculates your risk automatically, and turns your trade history into clear performance "
             "statistics — so you can see what is actually working.")
r += 1

r = para(r, "HOW TO USE THIS DASHBOARD", bold=True, size=13, color=TEAL)
r = para(r, "1.  Go to the 'Account Settings' sheet and fill in your starting balance, currency, "
             "default risk per trade, trading style and the markets you trade.")
r = para(r, "2.  Open the 'Trade Log' sheet and add one row per trade. Fill in only the yellow "
             "(editable) cells — prices, dates, market, direction, position size, etc.")
r = para(r, "3.  All grey cells (Risk Amount, Profit/Loss, R Multiple, Trade Result...) calculate "
             "automatically. Do not type into grey cells.")
r = para(r, "4.  Open the 'Dashboard' sheet to see your live statistics, equity curve and "
             "performance breakdowns update automatically as you log trades.")
r = para(r, "5.  At the end of each month, fill in the 'Monthly Review' sheet to reflect on your "
             "results and set a goal for the next month.")
r += 1

r = para(r, "WHAT CELLS TO EDIT", bold=True, size=13, color=TEAL)
r = para(r, "•  Yellow cells with a gold border = editable input cells. These are the only cells "
             "you should type into.")
r = para(r, "•  Grey cells = automatic formulas. They are intentionally locked to protect the "
             "calculations. If a formula looks wrong, check that all input cells for that row are filled in.")
r = para(r, "•  Sheet protection is OFF by default so you can customize the file freely (add rows, "
             "change colors, add your own notes). Edit grey cells at your own risk — you can always "
             "re-download a fresh copy of the template.")
r += 1

r = para(r, "GOOD HABITS", bold=True, size=13, color=TEAL)
r = para(r, "•  Log every trade the same day you close it — don't rely on memory.")
r = para(r, "•  Keep your 'Default Risk per Trade %' realistic (most beginners use 0.5%–2%).")
r = para(r, "•  Review your Dashboard and Monthly Review sheets weekly, not just when things go wrong.")
r += 1

r = para(r, "DISCLAIMER", bold=True, size=13, color=RED_TEXT)
r = para(r, "This dashboard is an educational and organizational tool only. It is not financial advice "
             "and does not guarantee profits. Trading involves substantial risk of loss. See the "
             "'Financial_Disclaimer' PDF included in this pack for the full disclaimer.")
r += 2
ws.merge_cells(f"A{r}:B{r}")
ws.row_dimensions[r].height = 20
c = ws[f"A{r}"]
c.value = "Trading Starter Pack for Beginners  •  Thank you for your purchase!"
c.font = Font(name=FONT_NAME, size=10, italic=True, color=GRAY_TEXT)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)

# =====================================================================
# SHEET 2: ACCOUNT SETTINGS
# =====================================================================
ws2 = wb.create_sheet("Account Settings")
ws2.sheet_view.showGridLines = False
ws2.sheet_properties.tabColor = TEAL
set_col_widths(ws2, {"A": 32, "B": 24, "C": 3, "D": 46})

ws2.merge_cells("A1:D1")
ws2.row_dimensions[1].height = 40
style_title(ws2["A1"], "  Account Settings")

ws2.row_dimensions[3].height = 4
ws2.merge_cells("A4:B4")
style_section_header(ws2["A4"], "  Account Basics")
ws2.row_dimensions[4].height = 22

rows = [
    ("Starting Balance", 10000, '#,##0.00'),
    ("Account Currency", "USD", None),
    ("Default Risk per Trade (%)", 1, '0.00"%"'),
    ("Trading Style", "Day Trading", None),
]
row_i = 5
for label, default, fmt in rows:
    style_label(ws2[f"A{row_i}"], label)
    ws2.row_dimensions[row_i].height = 20
    style_input(ws2[f"B{row_i}"], default, fmt)
    row_i += 1

add_dropdown(ws2, "B7", ["USD", "EUR", "GBP", "CHF", "JPY", "AUD", "CAD", "Other"],
             prompt="Choose your account currency")
add_dropdown(ws2, "B8", ["Scalping", "Day Trading", "Swing Trading"],
             prompt="Choose your main trading style")

ws2.row_dimensions[row_i].height = 6
row_i += 1
ws2.merge_cells(f"A{row_i}:B{row_i}")
style_section_header(ws2[f"A{row_i}"], "  Main Markets Traded")
ws2.row_dimensions[row_i].height = 22
row_i += 1
markets = ["Forex", "Crypto", "Gold", "Stocks", "Indices"]
market_start = row_i
for m in markets:
    style_label(ws2[f"A{row_i}"], m, bold=False)
    ws2.row_dimensions[row_i].height = 20
    style_input(ws2[f"B{row_i}"], "Yes" if m in ("Forex", "Gold") else "No")
    add_dropdown(ws2, f"B{row_i}", ["Yes", "No"])
    row_i += 1

row_i += 1
ws2.merge_cells(f"A{row_i}:D{row_i}")
note = ws2[f"A{row_i}"]
note.value = ("Tip: 'Starting Balance' and 'Default Risk per Trade %' feed the Risk Amount and Risk % "
              "formulas in the Trade Log and Dashboard sheets — keep them up to date.")
note.font = Font(name=FONT_NAME, size=10, italic=True, color=GRAY_TEXT)
note.alignment = Alignment(wrap_text=True, vertical="top")
ws2.row_dimensions[row_i].height = 34

# =====================================================================
# SHEET 3: TRADE LOG
# =====================================================================
ws3 = wb.create_sheet("Trade Log")
ws3.sheet_view.showGridLines = False
ws3.sheet_properties.tabColor = GOLD

headers = [
    ("A", "Trade ID", 10),
    ("B", "Date Opened", 13),
    ("C", "Date Closed", 13),
    ("D", "Market", 11),
    ("E", "Symbol", 11),
    ("F", "Session", 12),
    ("G", "Direction", 11),
    ("H", "Setup Name", 16),
    ("I", "Entry Price", 12),
    ("J", "Stop Loss", 12),
    ("K", "Take Profit", 12),
    ("L", "Position Size", 13),
    ("M", "Risk %", 10),
    ("N", "Risk Amount", 12),
    ("O", "Exit Price", 12),
    ("P", "Profit / Loss", 13),
    ("Q", "Profit / Loss %", 14),
    ("R", "R Multiple", 11),
    ("S", "Fees / Commissions", 14),
    ("T", "Trade Result", 12),
    ("U", "Screenshot Link", 16),
    ("V", "Notes", 28),
    ("W", "Running Balance (auto)", 16),
    ("X", "Peak Balance (auto)", 16),
    ("Y", "Drawdown % (auto)", 15),
]

ws3.row_dimensions[1].height = 32
for col, name, width in headers:
    style_table_header(ws3[f"{col}1"], name)
    ws3.column_dimensions[col].width = width

EDITABLE_COLS = set("BCDEFGHIJKLMS") | {"U", "V"}
FORMULA_COLS = set("ANPQRTWXY")

for row in range(2, LAST_ROW + 1):
    ws3.row_dimensions[row].height = 18
    # Trade ID (auto sequence, editable override allowed but default formula)
    style_formula(ws3[f"A{row}"], f'=IF(B{row}="","",ROW()-1)', number_format="000", align="center")
    for col in "BC":
        style_input(ws3[f"{col}{row}"], number_format="yyyy-mm-dd")
    style_input(ws3[f"D{row}"])
    style_input(ws3[f"E{row}"])
    style_input(ws3[f"F{row}"])
    style_input(ws3[f"G{row}"])
    style_input(ws3[f"H{row}"])
    for col in "IJKO":
        style_input(ws3[f"{col}{row}"], number_format="#,##0.0000")
    style_input(ws3[f"L{row}"], number_format="#,##0.00")
    style_input(ws3[f"S{row}"], number_format="#,##0.00")
    style_input(ws3[f"U{row}"])
    style_input(ws3[f"V{row}"])

    # Risk amount = |Entry-Stop| * position size
    style_formula(ws3[f"N{row}"],
                  f'=IF(OR(I{row}="",J{row}="",L{row}=""),"",ROUND(ABS(I{row}-J{row})*L{row},2))',
                  number_format="#,##0.00")
    # Risk % = risk amount / starting balance (raw fraction -> true percent format)
    style_formula(ws3[f"M{row}"],
                  f'=IFERROR(N{row}/\'Account Settings\'!$B$5,"")',
                  number_format='0.00%')
    # Profit / Loss
    style_formula(ws3[f"P{row}"],
                  f'=IF(O{row}="","",IF(G{row}="Short",(I{row}-O{row})*L{row},(O{row}-I{row})*L{row})-N(S{row}))',
                  number_format="#,##0.00")
    # Profit / Loss % (raw fraction -> true percent format)
    style_formula(ws3[f"Q{row}"],
                  f'=IFERROR(P{row}/(I{row}*L{row}),"")', number_format='0.00%')
    # R multiple
    style_formula(ws3[f"R{row}"],
                  f'=IFERROR(P{row}/N{row},"")', number_format='0.00"R"')
    # Trade result
    style_formula(ws3[f"T{row}"],
                  f'=IF(P{row}="","",IF(P{row}>0,"Win",IF(P{row}<0,"Loss","Breakeven")))')
    # Running balance (auto equity curve helper)
    style_formula(ws3[f"W{row}"],
                  f"='Account Settings'!$B$5+SUM($P$2:P{row})", number_format="#,##0.00")
    # Peak balance to date
    style_formula(ws3[f"X{row}"], f"=MAX($W$2:W{row})", number_format="#,##0.00")
    # Drawdown %
    style_formula(ws3[f"Y{row}"], f'=IFERROR((X{row}-W{row})/X{row},0)', number_format="0.00%")

add_dropdown(ws3, f"D2:D{LAST_ROW}", ["Forex", "Crypto", "Gold", "Stocks", "Indices"])
add_dropdown(ws3, f"F2:F{LAST_ROW}", ["Asia", "London", "New York"])
add_dropdown(ws3, f"G2:G{LAST_ROW}", ["Long", "Short"])

# Conditional formatting on Trade Result + P/L
ws3.conditional_formatting.add(
    f"T2:T{LAST_ROW}",
    CellIsRule(operator="equal", formula=['"Win"'], fill=PatternFill("solid", fgColor=GREEN_FILL),
               font=Font(color=GREEN_TEXT, bold=True)))
ws3.conditional_formatting.add(
    f"T2:T{LAST_ROW}",
    CellIsRule(operator="equal", formula=['"Loss"'], fill=PatternFill("solid", fgColor=RED_FILL),
               font=Font(color=RED_TEXT, bold=True)))
ws3.conditional_formatting.add(
    f"T2:T{LAST_ROW}",
    CellIsRule(operator="equal", formula=['"Breakeven"'], fill=PatternFill("solid", fgColor=AMBER_FILL),
               font=Font(color=AMBER_TEXT, bold=True)))
ws3.conditional_formatting.add(
    f"P2:P{LAST_ROW}",
    CellIsRule(operator="lessThan", formula=["0"], font=Font(color=RED_TEXT, bold=True)))
ws3.conditional_formatting.add(
    f"P2:P{LAST_ROW}",
    CellIsRule(operator="greaterThan", formula=["0"], font=Font(color=GREEN_TEXT, bold=True)))

freeze_and_filter(ws3, "C2", f"A1:V{LAST_ROW}")

# Hide helper columns W:X (keep Y visible? hide all three, dashboard references them)
for col in ("W", "X"):
    ws3.column_dimensions[col].hidden = True
ws3.column_dimensions["Y"].hidden = True

# =====================================================================
# SHEET 4: DASHBOARD
# =====================================================================
ws4 = wb.create_sheet("Dashboard")
ws4.sheet_view.showGridLines = False
ws4.sheet_properties.tabColor = NAVY
set_col_widths(ws4, {"A": 24, "B": 16, "C": 16, "D": 16, "E": 16, "F": 3,
                      "G": 20, "H": 14, "I": 14, "J": 14, "K": 3, "L": 18, "M": 14})

ws4.merge_cells("A1:M1")
ws4.row_dimensions[1].height = 40
style_title(ws4["A1"], "  Performance Dashboard")

TL = "'Trade Log'"

def kpi(cell_label, cell_value, label, formula, fmt="#,##0.00"):
    style_kpi_label(ws4[cell_label], label)
    style_kpi_value(ws4[cell_value], formula, fmt)

ws4.row_dimensions[3].height = 6
ws4.merge_cells("A4:E4")
style_section_header(ws4["A4"], "  Key Performance Indicators")
ws4.row_dimensions[4].height = 22

r0 = 5
lab_cols = ["A", "C", "E"]

def kpi_pos(index):
    row = r0 + (index // 3) * 3
    col = lab_cols[index % 3]
    return f"{col}{row + 1}"

WIN_IDX, LOSS_IDX, TOTALPL_IDX = 1, 2, 5

kpi_defs = [
    ("Total Trades", lambda: f'=COUNTIF({TL}!T2:T{LAST_ROW},"Win")+COUNTIF({TL}!T2:T{LAST_ROW},"Loss")+COUNTIF({TL}!T2:T{LAST_ROW},"Breakeven")', "0"),
    ("Winning Trades", lambda: f'=COUNTIF({TL}!T2:T{LAST_ROW},"Win")', "0"),
    ("Losing Trades", lambda: f'=COUNTIF({TL}!T2:T{LAST_ROW},"Loss")', "0"),
    ("Breakeven Trades", lambda: f'=COUNTIF({TL}!T2:T{LAST_ROW},"Breakeven")', "0"),
    ("Win Rate", lambda: f'=IFERROR({kpi_pos(WIN_IDX)}/{kpi_pos(0)},0)', "0.0%"),
    ("Total Profit / Loss", lambda: f'=SUM({TL}!P2:P{LAST_ROW})', "#,##0.00"),
    ("Net Profit (after fees)", lambda: f'={kpi_pos(TOTALPL_IDX)}', "#,##0.00"),
    ("Average Win", lambda: f'=IFERROR(AVERAGEIF({TL}!T2:T{LAST_ROW},"Win",{TL}!P2:P{LAST_ROW}),0)', "#,##0.00"),
    ("Average Loss", lambda: f'=IFERROR(AVERAGEIF({TL}!T2:T{LAST_ROW},"Loss",{TL}!P2:P{LAST_ROW}),0)', "#,##0.00"),
    ("Best Trade", lambda: f'=IFERROR(MAX({TL}!P2:P{LAST_ROW}),0)', "#,##0.00"),
    ("Worst Trade", lambda: f'=IFERROR(MIN({TL}!P2:P{LAST_ROW}),0)', "#,##0.00"),
    ("Profit Factor", lambda: f'=IFERROR(SUMIF({TL}!T2:T{LAST_ROW},"Win",{TL}!P2:P{LAST_ROW})/ABS(SUMIF({TL}!T2:T{LAST_ROW},"Loss",{TL}!P2:P{LAST_ROW})),0)', "0.00"),
    ("Average R Multiple", lambda: f'=IFERROR(AVERAGE({TL}!R2:R{LAST_ROW}),0)', '0.00"R"'),
    ("Max Drawdown", lambda: f'=MAX({TL}!Y2:Y{LAST_ROW})', "0.00%"),
    ("Current Balance", lambda: f"='Account Settings'!$B$5+{kpi_pos(TOTALPL_IDX)}", "#,##0.00"),
]
# lay out KPIs in a 5x3 grid starting row 5
for i, (label, formula_fn, fmt) in enumerate(kpi_defs):
    row = r0 + (i // 3) * 3
    lab_col = lab_cols[i % 3]
    ws4.row_dimensions[row].height = 16
    ws4.row_dimensions[row + 1].height = 26
    style_kpi_label(ws4[f"{lab_col}{row}"], label)
    val_cell = ws4[f"{lab_col}{row+1}"]
    val_cell.value = formula_fn()
    val_cell.font = Font(name=FONT_NAME, size=15, bold=True, color=NAVY)
    val_cell.number_format = fmt
    val_cell.alignment = Alignment(horizontal="left", vertical="center")

kpi_block_end = r0 + ((len(kpi_defs) - 1) // 3) * 3 + 2

r = kpi_block_end + 2
ws4.merge_cells(f"A{r}:E{r}")
style_section_header(ws4[f"A{r}"], "  Equity Curve")
ws4.row_dimensions[r].height = 22
equity_chart_top = r + 1

line = LineChart()
line.title = "Equity Curve (Running Account Balance)"
line.style = 2
line.y_axis.title = "Balance"
line.x_axis.title = "Trade Sequence"
line.height = 8
line.width = 24
data = Reference(ws3, min_col=23, min_row=1, max_row=LAST_ROW)  # column W
line.add_data(data, titles_from_data=True)
line.series[0].graphicalProperties.line.width = 20000
line.series[0].graphicalProperties.line.solidFill = "1F8A70"
line.series[0].smooth = False
ws4.add_chart(line, f"A{equity_chart_top}")

r = equity_chart_top + 17
ws4.merge_cells(f"A{r}:E{r}")
style_section_header(ws4[f"A{r}"], "  Monthly Performance")
ws4.row_dimensions[r].height = 22
r += 1
style_label(ws4[f"A{r}"], "Report Year")
style_input(ws4[f"B{r}"], "=YEAR(TODAY())", number_format="0")
report_year_cell = f"B{r}"
r += 1
monthly_header_row = r
for i, h in enumerate(["Month", "Net P/L", "Trades", "Win Rate"]):
    style_table_header(ws4.cell(row=r, column=1 + i), h)
ws4.row_dimensions[r].height = 18
r += 1
monthly_start = r
for m in range(12):
    row = r + m
    ws4.row_dimensions[row].height = 16
    style_formula(ws4[f"A{row}"], f'=TEXT(DATE({report_year_cell},{m+1},1),"mmm-yy")', align="left")
    style_formula(ws4[f"B{row}"],
                  f'=SUMPRODUCT((TEXT({TL}!$C$2:$C${LAST_ROW},"mmm-yy")=$A{row})*({TL}!$P$2:$P${LAST_ROW}))',
                  number_format="#,##0.00")
    style_formula(ws4[f"C{row}"],
                  f'=SUMPRODUCT((TEXT({TL}!$C$2:$C${LAST_ROW},"mmm-yy")=$A{row})*({TL}!$T$2:$T${LAST_ROW}<>""))',
                  number_format="0")
    style_formula(ws4[f"D{row}"],
                  f'=IFERROR(SUMPRODUCT((TEXT({TL}!$C$2:$C${LAST_ROW},"mmm-yy")=$A{row})*({TL}!$T$2:$T${LAST_ROW}="Win"))/C{row},0)',
                  number_format="0.0%")
monthly_end = r + 11

bar = BarChart()
bar.type = "col"
bar.title = "Monthly Net Profit / Loss"
bar.style = 10
bar.height = 8
bar.width = 24
data = Reference(ws4, min_col=2, min_row=monthly_header_row, max_row=monthly_end)
cats = Reference(ws4, min_col=1, min_row=monthly_start, max_row=monthly_end)
bar.add_data(data, titles_from_data=True)
bar.set_categories(cats)
bar.series[0].graphicalProperties.solidFill = "1B2A4A"
ws4.add_chart(bar, f"G{monthly_header_row}")

# ---- Market performance breakdown ----
r = monthly_end + 3
ws4.merge_cells(f"A{r}:E{r}")
style_section_header(ws4[f"A{r}"], "  Market Performance Breakdown")
ws4.row_dimensions[r].height = 22
r += 1
mkt_header = r
for i, h in enumerate(["Market", "Trades", "Win Rate", "Net P/L", "Avg R"]):
    style_table_header(ws4.cell(row=r, column=1 + i), h)
r += 1
mkt_start = r
for m in ["Forex", "Crypto", "Gold", "Stocks", "Indices"]:
    style_formula(ws4[f"A{r}"], m, align="left")
    style_formula(ws4[f"B{r}"], f'=COUNTIF({TL}!$D$2:$D${LAST_ROW},$A{r})', number_format="0")
    style_formula(ws4[f"C{r}"],
                  f'=IFERROR(COUNTIFS({TL}!$D$2:$D${LAST_ROW},$A{r},{TL}!$T$2:$T${LAST_ROW},"Win")/B{r},0)',
                  number_format="0.0%")
    style_formula(ws4[f"D{r}"], f'=SUMIF({TL}!$D$2:$D${LAST_ROW},$A{r},{TL}!$P$2:$P${LAST_ROW})',
                  number_format="#,##0.00")
    style_formula(ws4[f"E{r}"],
                  f'=IFERROR(AVERAGEIF({TL}!$D$2:$D${LAST_ROW},$A{r},{TL}!$R$2:$R${LAST_ROW}),0)',
                  number_format='0.00"R"')
    r += 1
mkt_end = r - 1

pie = PieChart()
pie.title = "Net P/L by Market"
pie.height = 8
pie.width = 12
data = Reference(ws4, min_col=4, min_row=mkt_header, max_row=mkt_end)
cats = Reference(ws4, min_col=1, min_row=mkt_start, max_row=mkt_end)
pie.add_data(data, titles_from_data=True)
pie.set_categories(cats)
ws4.add_chart(pie, f"G{mkt_header}")

# ---- Long vs Short ----
r = mkt_end + 3
ws4.merge_cells(f"A{r}:E{r}")
style_section_header(ws4[f"A{r}"], "  Long vs Short Performance")
ws4.row_dimensions[r].height = 22
r += 1
ls_header = r
for i, h in enumerate(["Direction", "Trades", "Win Rate", "Net P/L", "Avg R"]):
    style_table_header(ws4.cell(row=r, column=1 + i), h)
r += 1
ls_start = r
for d in ["Long", "Short"]:
    style_formula(ws4[f"A{r}"], d, align="left")
    style_formula(ws4[f"B{r}"], f'=COUNTIF({TL}!$G$2:$G${LAST_ROW},$A{r})', number_format="0")
    style_formula(ws4[f"C{r}"],
                  f'=IFERROR(COUNTIFS({TL}!$G$2:$G${LAST_ROW},$A{r},{TL}!$T$2:$T${LAST_ROW},"Win")/B{r},0)',
                  number_format="0.0%")
    style_formula(ws4[f"D{r}"], f'=SUMIF({TL}!$G$2:$G${LAST_ROW},$A{r},{TL}!$P$2:$P${LAST_ROW})',
                  number_format="#,##0.00")
    style_formula(ws4[f"E{r}"],
                  f'=IFERROR(AVERAGEIF({TL}!$G$2:$G${LAST_ROW},$A{r},{TL}!$R$2:$R${LAST_ROW}),0)',
                  number_format='0.00"R"')
    r += 1
ls_end = r - 1

# ---- Setup performance (manual setup names, auto stats) ----
r = ls_end + 3
ws4.merge_cells(f"A{r}:E{r}")
style_section_header(ws4[f"A{r}"], "  Setup Performance (type your setup names below)")
ws4.row_dimensions[r].height = 22
r += 1
setup_header = r
for i, h in enumerate(["Setup Name", "Trades", "Win Rate", "Net P/L", "Avg R"]):
    style_table_header(ws4.cell(row=r, column=1 + i), h)
r += 1
setup_start = r
for i in range(10):
    style_input(ws4[f"A{r}"])
    style_formula(ws4[f"B{r}"], f'=IF($A{r}="","",COUNTIF({TL}!$H$2:$H${LAST_ROW},$A{r}))', number_format="0")
    style_formula(ws4[f"C{r}"],
                  f'=IF($A{r}="","",IFERROR(COUNTIFS({TL}!$H$2:$H${LAST_ROW},$A{r},{TL}!$T$2:$T${LAST_ROW},"Win")/B{r},0))',
                  number_format="0.0%")
    style_formula(ws4[f"D{r}"],
                  f'=IF($A{r}="","",SUMIF({TL}!$H$2:$H${LAST_ROW},$A{r},{TL}!$P$2:$P${LAST_ROW}))',
                  number_format="#,##0.00")
    style_formula(ws4[f"E{r}"],
                  f'=IF($A{r}="","",IFERROR(AVERAGEIF({TL}!$H$2:$H${LAST_ROW},$A{r},{TL}!$R$2:$R${LAST_ROW}),0))',
                  number_format='0.00"R"')
    r += 1

ws4.freeze_panes = "A5"

# =====================================================================
# SHEET 5: MONTHLY REVIEW
# =====================================================================
ws5 = wb.create_sheet("Monthly Review")
ws5.sheet_view.showGridLines = False
ws5.sheet_properties.tabColor = GOLD
set_col_widths(ws5, {"A": 14, "B": 16, "C": 16, "D": 13, "E": 11, "F": 15,
                      "G": 18, "H": 18, "I": 26, "J": 26, "K": 26})

ws5.merge_cells("A1:K1")
ws5.row_dimensions[1].height = 40
style_title(ws5["A1"], "  Monthly Review")

headers5 = ["Month", "Starting Balance", "Ending Balance", "# Trades", "Win Rate",
            "Net Profit/Loss", "Best Setup", "Worst Setup", "Biggest Mistake",
            "Main Lesson", "Goal for Next Month"]
ws5.row_dimensions[3].height = 30
for i, h in enumerate(headers5):
    style_table_header(ws5.cell(row=3, column=1 + i), h)

for i in range(24):
    row = 4 + i
    ws5.row_dimensions[row].height = 18
    style_input(ws5[f"A{row}"], number_format="mmm-yyyy")
    style_input(ws5[f"B{row}"], number_format="#,##0.00")
    style_input(ws5[f"C{row}"], number_format="#,##0.00")
    style_input(ws5[f"D{row}"], number_format="0")
    style_input(ws5[f"E{row}"], number_format="0.0%")
    style_formula(ws5[f"F{row}"], f'=IF(OR(B{row}="",C{row}=""),"",C{row}-B{row})',
                  number_format="#,##0.00")
    for col in "GHIJK":
        style_input(ws5[f"{col}{row}"])

freeze_and_filter(ws5, "A4", f"A3:K27")

# =====================================================================
wb.save(OUT_PATH)
print("Saved:", OUT_PATH)
