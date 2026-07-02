"""Shared styling constants/helpers for the Trading Starter Pack workbooks."""
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
from openpyxl.chart import LineChart, BarChart, PieChart, Reference

# ---- Palette ----
NAVY = "1B2A4A"
NAVY_DARK = "121F38"
TEAL = "1F8A70"
TEAL_LIGHT = "E4F3EF"
GOLD = "C99A3B"
GOLD_LIGHT = "FBF1DC"
GRAY_BG = "F4F6F8"
GRAY_MID = "E4E8EC"
GRAY_TEXT = "5B6472"
WHITE = "FFFFFF"
GREEN_FILL = "D9F2E6"
GREEN_TEXT = "13703F"
RED_FILL = "FBE2E1"
RED_TEXT = "AA1F23"
AMBER_FILL = "FCF0D2"
AMBER_TEXT = "8A6100"
INPUT_FILL = "FFF6DC"
INPUT_BORDER = "C99A3B"
LOCK_FILL = "F1F3F5"
LOCK_TEXT = "6B7280"

FONT_NAME = "Calibri"

thin = Side(style="thin", color="D0D5DB")
BORDER_THIN = Border(left=thin, right=thin, top=thin, bottom=thin)
BORDER_NONE = Border()


def style_title(cell, text, size=18, color=WHITE, fill=NAVY):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=size, bold=True, color=color)
    cell.fill = PatternFill("solid", fgColor=fill)
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)


def style_subtitle(cell, text, size=11, color=GRAY_TEXT, italic=True):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=size, italic=italic, color=color)
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)


def style_section_header(cell, text, fill=NAVY, color=WHITE, size=12):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=size, bold=True, color=color)
    cell.fill = PatternFill("solid", fgColor=fill)
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)


def style_table_header(cell, text, fill=NAVY, color=WHITE, size=10, wrap=True):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=size, bold=True, color=color)
    cell.fill = PatternFill("solid", fgColor=fill)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=wrap)
    cell.border = BORDER_THIN


def style_label(cell, text, bold=True, size=11, color=NAVY):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=size, bold=bold, color=color)
    cell.alignment = Alignment(horizontal="left", vertical="center")


def style_input(cell, value=None, number_format=None, size=11):
    if value is not None:
        cell.value = value
    cell.font = Font(name=FONT_NAME, size=size, bold=False, color=NAVY_DARK)
    cell.fill = PatternFill("solid", fgColor=INPUT_FILL)
    cell.border = Border(left=Side(style="thin", color=INPUT_BORDER),
                          right=Side(style="thin", color=INPUT_BORDER),
                          top=Side(style="thin", color=INPUT_BORDER),
                          bottom=Side(style="thin", color=INPUT_BORDER))
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    if number_format:
        cell.number_format = number_format


def style_formula(cell, formula=None, number_format=None, size=11, bold=False, align="center"):
    if formula is not None:
        cell.value = formula
    cell.font = Font(name=FONT_NAME, size=size, bold=bold, color=LOCK_TEXT)
    cell.fill = PatternFill("solid", fgColor=LOCK_FILL)
    cell.border = BORDER_THIN
    cell.alignment = Alignment(horizontal=align, vertical="center")
    if number_format:
        cell.number_format = number_format


def style_kpi_label(cell, text):
    cell.value = text
    cell.font = Font(name=FONT_NAME, size=10.5, bold=True, color=GRAY_TEXT)
    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)


def style_kpi_value(cell, formula, number_format="#,##0.00"):
    cell.value = formula
    cell.font = Font(name=FONT_NAME, size=16, bold=True, color=NAVY)
    cell.number_format = number_format
    cell.alignment = Alignment(horizontal="left", vertical="center")


def add_dropdown(ws, cell_range, options, allow_blank=True, prompt=None):
    formula = '"{}"'.format(",".join(options))
    dv = DataValidation(type="list", formula1=formula, allow_blank=allow_blank,
                         showDropDown=False, showInputMessage=True, showErrorMessage=True)
    dv.error = "Please choose a value from the dropdown list."
    dv.errorTitle = "Invalid entry"
    if prompt:
        dv.prompt = prompt
        dv.promptTitle = "Select a value"
    ws.add_data_validation(dv)
    dv.add(cell_range)
    return dv


def set_col_widths(ws, widths):
    for col, width in widths.items():
        ws.column_dimensions[col].width = width


def freeze_and_filter(ws, freeze_cell, filter_range):
    ws.freeze_panes = freeze_cell
    ws.auto_filter.ref = filter_range
