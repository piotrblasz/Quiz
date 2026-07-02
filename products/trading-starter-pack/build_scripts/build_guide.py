"""Builds Quick_Start_Guide.pdf"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reportlab.platypus import Spacer, HRFlowable
from reportlab.lib.units import inch
from pdf_common import build_document_pdf, h2, h3, body, bullets, numbered, NAVY, TEAL, BOX_BORDER

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "pdf", "Quick_Start_Guide.pdf")


def story(styles):
    f = []
    f.append(body(
        "Thank you for downloading the <b>Trading Starter Pack for Beginners</b>. This guide gets you "
        "up and running in a few minutes — no spreadsheet experience required.", styles))
    f.append(Spacer(1, 4))

    f.append(h2("1. What Files Are Included", styles))
    f.extend(bullets([
        "<b>Trading_Dashboard.xlsx</b> — Excel workbook: Start Here, Account Settings, Trade Log, "
        "Dashboard and Monthly Review tabs.",
        "<b>Trading_Journal.xlsx</b> — Excel workbook: Start Here, Journal Log and Journal Entry Form tabs.",
        "<b>8 Printable PDF Checklists</b> — Pre-Trade, Risk Management, Daily Routine, Weekly Review, "
        "Emotional Control, Gold Trading, Crypto Trading, Beginner Mistakes.",
        "<b>Quick_Start_Guide.pdf</b> — this guide.",
        "<b>Financial_Disclaimer.pdf</b> — please read before using this pack.",
    ], styles))

    f.append(h2("2. How to Open the Excel Dashboard", styles))
    f.extend(bullets([
        "Works in Microsoft Excel 2016+ and Microsoft 365. Also opens in Google Sheets and LibreOffice "
        "Calc (some colors/validation may look slightly different outside Excel).",
        "Your download from Etsy is a .zip file — unzip it first, then open the .xlsx files normally.",
        "If Excel shows a yellow 'Protected View' bar, click <b>Enable Editing</b> — this is normal for "
        "downloaded files, not a sign anything is wrong.",
        "Start on the <b>Start Here</b> tab, then fill in <b>Account Settings</b> before logging trades.",
    ], styles))

    f.append(h2("3. How to Enter a Trade", styles))
    f.extend(numbered([
        "Open the <b>Trade Log</b> tab in Trading_Dashboard.xlsx.",
        "Go to the next empty row.",
        "Fill in only the <b>yellow</b> cells: date opened, market, symbol, session, direction, setup "
        "name, entry price, stop loss, take profit, position size, fees and notes.",
        "Leave the <b>grey</b> cells alone — Risk Amount, Risk %, Profit/Loss, R Multiple and Trade "
        "Result calculate automatically.",
        "When the trade closes, come back and fill in <b>Date Closed</b> and <b>Exit Price</b> — every "
        "other value updates instantly.",
    ], styles))

    f.append(h2("4. How to Review Your Performance", styles))
    f.extend(bullets([
        "Open the <b>Dashboard</b> tab any time to see live win rate, profit factor, average R, equity "
        "curve, and breakdowns by market, direction and setup.",
        "Use the <b>Monthly Review</b> tab at the end of each month to summarize results and set one "
        "clear goal for next month.",
        "Judge yourself on trends across many trades, not on any single win or loss.",
    ], styles))

    f.append(h2("5. How Often to Complete the Journal", styles))
    f.extend(bullets([
        "Fill in the <b>Journal Log</b> the same day you close a trade, while it's still fresh.",
        "Use the longer <b>Journal Entry Form</b> for your biggest wins, biggest losses, or any trade "
        "where you broke your own rules — these teach you the most.",
        "Re-read your recent entries every weekend using the Weekly Trading Review checklist.",
    ], styles))

    f.append(h2("6. How to Print the Checklists", styles))
    f.extend(bullets([
        "Each checklist is a ready-to-print, single Letter-size (8.5\" x 11\") PDF page.",
        "Open the PDF and print at <b>Actual Size / 100% scale</b> for the cleanest result.",
        "Printing on A4 paper also works — choose <b>Fit to Page</b> in your print dialog.",
        "Keep your Pre-Trade and Risk Management checklists near your desk, or pin them above your "
        "monitor for quick reference before every trade.",
    ], styles))

    f.append(h2("7. How to Make a Backup Copy", styles))
    f.extend(bullets([
        "Before logging any trades, make one copy of both .xlsx files and store the copy in a second "
        "location (cloud drive, USB drive, or emailed to yourself).",
        "Rename your working copy (e.g. Trading_Dashboard_2026.xlsx) so the original template stays clean.",
        "Save a fresh backup at the end of every month.",
        "In Google Sheets: File → Import → Upload (keep 'Convert Excel files' checked so formulas still "
        "work), then periodically use File → Download to save a local backup.",
    ], styles))

    f.append(Spacer(1, 10))
    f.append(HRFlowable(width="100%", thickness=0.6, color=BOX_BORDER, spaceAfter=10))
    f.append(body(
        "<b>Need help?</b> If a formula ever looks wrong, check that every input cell in that row is "
        "filled in — most issues come from an empty entry or exit price. You can always start fresh "
        "from a clean copy of the template.", styles))
    f.append(body(
        "This guide and the full Trading Starter Pack are educational and organizational tools only. "
        "See Financial_Disclaimer.pdf for full details.", styles))
    return f


build_document_pdf(
    OUT_PATH, "GET STARTED IN MINUTES", "Quick Start Guide",
    "Everything you need to set up your Trading Starter Pack.", story, accent=NAVY)
print("Saved:", OUT_PATH)
