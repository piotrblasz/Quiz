# Gold Trading Performance Dashboard — Basic Edition

A premium, black-and-gold Excel/Google Sheets dashboard for beginner gold traders, built for Etsy.

## File

- `Gold_Trading_Performance_Dashboard_Basic_Edition.xlsx` — the full workbook. Opens natively in Excel (2016+) and imports cleanly into Google Sheets (File > Import > Upload).

## What's inside

| Tab | Purpose |
|---|---|
| **Dashboard** | Home screen: 6 live KPI cards (Total Trades, Win Rate, Avg R:R, This Month P/L, Profit Factor, Current Balance), an equity curve line chart, a Win/Loss pie chart, and a Monthly Net P/L bar chart. |
| **Cover** | Title page. |
| **User Guide** | Step-by-step instructions, column definitions, gold-trading basics, and Excel vs. Google Sheets notes. |
| **Settings** | Starting balance, statistics year, default instrument, risk target, trader name — every formula in the workbook reads from here. |
| **Trade Journal** | 200-row trade log. Type only in the white input cells; Risk $, Reward $, Planned R:R, Gross/Net P/L, Result, and Running Balance all calculate automatically. |
| **Statistics** | Win rate, profit factor, expectancy, largest win/loss, and a 12-month performance breakdown table. |

## Design notes

- Palette: black (`#0D0D0D`), charcoal (`#1A1A1A`), gold (`#C9A227`), cream/white — a modern luxury look.
- Font: Arial throughout for consistent rendering across Excel and Google Sheets.
- Color-coded cells: soft-gold fill = editable input, light gray fill = calculated/helper (do not edit).
- All formulas use Excel-2007-era functions (`SUMIFS`, `COUNTIFS`, `INDEX/MATCH`-safe patterns) — no volatile array-spill functions — so they evaluate identically in Excel, Google Sheets, and LibreOffice.
- Two hidden helper columns on the Trade Journal (`T`: chart-ready running balance, `U`: month-start date) keep the visible journal clean while powering the equity curve and monthly statistics without introducing `#N/A`/`#VALUE!` errors.
- Verified with a full recalculation pass: 2,269 formulas, zero errors.

## Customizing before selling

- Replace `[Your Shop Name]` and `yourshop.etsy.com` on the Cover sheet.
- Replace the example trade row (Trade Journal, row 6) or leave it as a sample.
- Adjust the palette hex codes at the top of the build script if you want a different accent color for a variant listing.
