"""Builds Trading_Journal.xlsx - the qualitative trading journal product."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from styles import *

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "excel", "Trading_Journal.xlsx")

EMOTIONS = ["Calm", "Confident", "Anxious", "Fearful", "Greedy", "FOMO", "Impatient",
            "Bored", "Frustrated", "Neutral", "Disciplined", "Overconfident"]
YES_NO_PARTIAL = ["Yes", "No", "Partially"]
RATINGS = [str(i) for i in range(1, 11)]

wb = Workbook()

# =====================================================================
# SHEET 1: START HERE
# =====================================================================
ws = wb.active
ws.title = "Start Here"
ws.sheet_view.showGridLines = False
ws.sheet_properties.tabColor = NAVY
set_col_widths(ws, {"A": 3, "B": 92})

ws.merge_cells("A1:B1")
ws.row_dimensions[1].height = 46
style_title(ws["A1"], "  Trading Starter Pack for Beginners", size=20)
ws.merge_cells("A2:B2")
ws.row_dimensions[2].height = 24
style_subtitle(ws["A2"], "  Trading Journal — Start Here")

r = 4
def para(row, text, bold=False, size=11, color=NAVY_DARK):
    ws.row_dimensions[row].height = 18 if not bold else 22
    ws.merge_cells(f"A{row}:B{row}")
    c = ws[f"A{row}"]
    c.value = text
    c.font = Font(name=FONT_NAME, size=size, bold=bold, color=color)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    return row + 1

r = para(r, "WHY KEEP A TRADING JOURNAL", bold=True, size=13, color=TEAL)
r = para(r, "Your Trade Log (in the Dashboard file) tracks the numbers. This Journal tracks the "
             "thinking and emotions behind each trade — the part that actually decides whether you "
             "grow as a trader. Numbers tell you WHAT happened. This journal tells you WHY.")
r += 1

r = para(r, "HOW TO USE THIS WORKBOOK", bold=True, size=13, color=TEAL)
r = para(r, "This file has two ways to journal — use whichever fits you, or both:")
r = para(r, "1.  'Journal Log' — a fast, spreadsheet-style table. One row per trade. Best for "
             "quick daily journaling and for spotting patterns over time (filter/sort by rating, "
             "emotion, mistake, etc.).")
r = para(r, "2.  'Journal Entry Form' — a single full-page reflection form. Right-click the sheet "
             "tab → 'Move or Copy' → tick 'Create a copy' to duplicate it for a deeper write-up on "
             "important trades, then rename the tab to the trade ID or date.")
r += 1

r = para(r, "WHEN TO JOURNAL", bold=True, size=13, color=TEAL)
r = para(r, "•  Fill in the Journal Log the same day you close a trade, while it's fresh in your mind.")
r = para(r, "•  Use the Journal Entry Form for your biggest wins, biggest losses, and any trade that "
             "broke your rules — these teach you the most.")
r = para(r, "•  Re-read your last 10–20 entries once a week. Look for repeated mistakes and emotional "
             "patterns, and bring what you find into your Monthly Review on the Dashboard.")
r += 1

r = para(r, "WHAT CELLS TO EDIT", bold=True, size=13, color=TEAL)
r = para(r, "Yellow cells with a gold border are editable input cells. All other cells are labels or "
             "formatting and should not need to be changed.")
r += 1

r = para(r, "DISCLAIMER", bold=True, size=13, color=RED_TEXT)
r = para(r, "This journal is an educational and organizational tool only. It is not financial advice "
             "and does not guarantee profits. Trading involves substantial risk of loss. See the "
             "'Financial_Disclaimer' PDF included in this pack for the full disclaimer.")

# =====================================================================
# SHEET 2: JOURNAL LOG (tabular, one row per trade)
# =====================================================================
ws2 = wb.create_sheet("Journal Log")
ws2.sheet_view.showGridLines = False
ws2.sheet_properties.tabColor = TEAL

headers = [
    ("Trade ID", 9), ("Date", 12), ("Market", 10), ("Symbol", 10),
    ("Trade Idea", 24), ("Market Context", 24), ("Higher Timeframe Trend", 20),
    ("Key Support / Resistance", 22), ("Entry Reason", 22), ("Confirmation Signals", 22),
    ("Risk/Reward Ratio", 14), ("Emotion Before", 15), ("Emotion During", 15),
    ("Emotion After", 15), ("Followed My Plan?", 15), ("What I Did Well", 22),
    ("Mistake Made", 22), ("What I'll Improve", 22), ("Rating (1-10)", 12),
]
ws2.row_dimensions[1].height = 34
for i, (name, width) in enumerate(headers):
    col = get_column_letter(i + 1)
    style_table_header(ws2[f"{col}1"], name)
    ws2.column_dimensions[col].width = width

N_ROWS = 150
for row in range(2, N_ROWS + 2):
    ws2.row_dimensions[row].height = 18
    style_formula(ws2[f"A{row}"], f'=IF(B{row}="","",ROW()-1)', number_format="000", align="center")
    style_input(ws2[f"B{row}"], number_format="yyyy-mm-dd")
    for col in "CDEFGHIJ":
        style_input(ws2[f"{col}{row}"])
    style_input(ws2[f"K{row}"])
    for col in "LMN":
        style_input(ws2[f"{col}{row}"])
    style_input(ws2[f"O{row}"])
    for col in "PQR":
        style_input(ws2[f"{col}{row}"])
    style_input(ws2[f"S{row}"], number_format="0")

add_dropdown(ws2, f"C2:C{N_ROWS+1}", ["Forex", "Crypto", "Gold", "Stocks", "Indices"])
for col in ("L", "M", "N"):
    add_dropdown(ws2, f"{col}2:{col}{N_ROWS+1}", EMOTIONS)
add_dropdown(ws2, f"O2:O{N_ROWS+1}", YES_NO_PARTIAL)
add_dropdown(ws2, f"S2:S{N_ROWS+1}", RATINGS)

ws2.conditional_formatting.add(
    f"O2:O{N_ROWS+1}",
    CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor=GREEN_FILL),
               font=Font(color=GREEN_TEXT, bold=True)))
ws2.conditional_formatting.add(
    f"O2:O{N_ROWS+1}",
    CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor=RED_FILL),
               font=Font(color=RED_TEXT, bold=True)))
ws2.conditional_formatting.add(
    f"S2:S{N_ROWS+1}",
    CellIsRule(operator="lessThanOrEqual", formula=["4"], fill=PatternFill("solid", fgColor=RED_FILL)))
ws2.conditional_formatting.add(
    f"S2:S{N_ROWS+1}",
    CellIsRule(operator="greaterThanOrEqual", formula=["8"], fill=PatternFill("solid", fgColor=GREEN_FILL)))

freeze_and_filter(ws2, "C2", f"A1:S{N_ROWS+1}")

# =====================================================================
# SHEET 3: JOURNAL ENTRY FORM (single trade, printable, duplicate-friendly)
# =====================================================================
ws3 = wb.create_sheet("Journal Entry Form")
ws3.sheet_view.showGridLines = False
ws3.sheet_properties.tabColor = GOLD
set_col_widths(ws3, {"A": 3, "B": 30, "C": 30, "D": 30, "E": 3})

ws3.merge_cells("A1:D1")
ws3.row_dimensions[1].height = 40
style_title(ws3["A1"], "  Trade Journal Entry")
ws3.merge_cells("A2:D2")
ws3.row_dimensions[2].height = 18
c = ws3["A2"]
c.value = "  Tip: duplicate this sheet for every trade you want to reflect on deeply."
c.font = Font(name=FONT_NAME, size=10, italic=True, color=GRAY_TEXT)
c.alignment = Alignment(indent=1)

r = 4
ws3.merge_cells(f"B{r}:D{r}")
style_section_header(ws3[f"B{r}"], "  Trade Snapshot")
ws3.row_dimensions[r].height = 22
r += 1
snap_fields = [("Trade ID", "yyyy" ), ("Date", "yyyy-mm-dd"), ("Market", None), ("Symbol", None)]
for label, fmt in snap_fields:
    style_label(ws3[f"B{r}"], label)
    ws3.row_dimensions[r].height = 20
    style_input(ws3[f"C{r}"], number_format=fmt if fmt != "yyyy" else None)
    ws3.merge_cells(f"C{r}:D{r}")
    r += 1
add_dropdown(ws3, f"C6", ["Forex", "Crypto", "Gold", "Stocks", "Indices"])

def long_field(row, label, height=4):
    ws3.merge_cells(f"B{row}:D{row}")
    style_label(ws3[f"B{row}"], label)
    ws3.row_dimensions[row].height = 18
    row += 1
    ws3.merge_cells(f"B{row}:D{row+height-1}")
    cell = ws3[f"B{row}"]
    cell.font = Font(name=FONT_NAME, size=11, color=NAVY_DARK)
    cell.fill = PatternFill("solid", fgColor=INPUT_FILL)
    cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True, indent=1)
    thin_gold = Side(style="thin", color=INPUT_BORDER)
    for rr in range(row, row + height):
        for col in "BCD":
            ws3[f"{col}{rr}"].border = Border(left=thin_gold, right=thin_gold, top=thin_gold, bottom=thin_gold)
            ws3[f"{col}{rr}"].fill = PatternFill("solid", fgColor=INPUT_FILL)
        ws3.row_dimensions[rr].height = 18
    return row + height + 1

r += 1
ws3.merge_cells(f"B{r}:D{r}")
style_section_header(ws3[f"B{r}"], "  Market Analysis")
ws3.row_dimensions[r].height = 22
r += 1
r = long_field(r, "Trade Idea — what is the setup and why?")
r = long_field(r, "Market Context — overall conditions (trend, news, volatility)")
r = long_field(r, "Higher Timeframe Trend")
r = long_field(r, "Key Support & Resistance Levels")

ws3.merge_cells(f"B{r}:D{r}")
style_section_header(ws3[f"B{r}"], "  Trade Execution")
ws3.row_dimensions[r].height = 22
r += 1
r = long_field(r, "Entry Reason")
r = long_field(r, "Confirmation Signals")
style_label(ws3[f"B{r}"], "Risk/Reward Ratio (e.g. 1:2)")
ws3.row_dimensions[r].height = 20
style_input(ws3[f"C{r}"])
ws3.merge_cells(f"C{r}:D{r}")
r += 2

ws3.merge_cells(f"B{r}:D{r}")
style_section_header(ws3[f"B{r}"], "  Psychology")
ws3.row_dimensions[r].height = 22
r += 1
for label, cell_ref in [("Emotional State BEFORE Entering", None),
                         ("Emotional State DURING the Trade", None),
                         ("Emotional State AFTER Closing", None)]:
    style_label(ws3[f"B{r}"], label)
    ws3.row_dimensions[r].height = 20
    style_input(ws3[f"C{r}"])
    ws3.merge_cells(f"C{r}:D{r}")
    add_dropdown(ws3, f"C{r}", EMOTIONS)
    r += 1
r += 1

ws3.merge_cells(f"B{r}:D{r}")
style_section_header(ws3[f"B{r}"], "  Review & Lessons")
ws3.row_dimensions[r].height = 22
r += 1
style_label(ws3[f"B{r}"], "Did I follow my plan?")
ws3.row_dimensions[r].height = 20
style_input(ws3[f"C{r}"])
ws3.merge_cells(f"C{r}:D{r}")
add_dropdown(ws3, f"C{r}", YES_NO_PARTIAL)
r += 2
r = long_field(r, "What did I do well?")
r = long_field(r, "What mistake did I make?")
r = long_field(r, "What will I improve next time?")

style_label(ws3[f"B{r}"], "Trade Rating (1-10)")
ws3.row_dimensions[r].height = 20
style_input(ws3[f"C{r}"])
ws3.merge_cells(f"C{r}:D{r}")
add_dropdown(ws3, f"C{r}", RATINGS)

ws3.print_area = f"A1:D{r}"

wb.save(OUT_PATH)
print("Saved:", OUT_PATH)
