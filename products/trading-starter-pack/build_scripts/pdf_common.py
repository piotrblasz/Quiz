"""Shared ReportLab helpers for the printable PDF deliverables."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, Flowable
from reportlab.pdfgen import canvas as pdfcanvas

NAVY = colors.HexColor("#1B2A4A")
TEAL = colors.HexColor("#1F8A70")
GOLD = colors.HexColor("#C99A3B")
GRAY_TEXT = colors.HexColor("#5B6472")
LIGHT_BG = colors.HexColor("#F4F6F8")
BOX_BORDER = colors.HexColor("#C7CDD4")

PAGE_W, PAGE_H = letter
MARGIN = 0.75 * inch

BRAND = "Trading Starter Pack for Beginners"


class BrandedCanvas(pdfcanvas.Canvas):
    """Adds a footer brand strip + page number to every page."""

    def __init__(self, *args, accent=NAVY, **kwargs):
        super().__init__(*args, **kwargs)
        self.accent = accent
        self._page_number = 0

    def showPage(self):
        self._draw_footer()
        super().showPage()

    def _draw_footer(self):
        self.saveState()
        self.setStrokeColor(BOX_BORDER)
        self.setLineWidth(0.6)
        self.line(MARGIN, 0.55 * inch, PAGE_W - MARGIN, 0.55 * inch)
        self.setFont("Helvetica", 8)
        self.setFillColor(GRAY_TEXT)
        self.drawString(MARGIN, 0.38 * inch, BRAND)
        self.drawRightString(PAGE_W - MARGIN, 0.38 * inch, "For educational purposes only. Not financial advice.")
        self.restoreState()


def make_canvas(accent=NAVY):
    def _factory(*args, **kwargs):
        return BrandedCanvas(*args, accent=accent, **kwargs)
    return _factory


def base_styles():
    styles = {}
    styles["title"] = ParagraphStyle(
        "title", fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=colors.white)
    styles["subtitle"] = ParagraphStyle(
        "subtitle", fontName="Helvetica", fontSize=11, leading=14, textColor=colors.white)
    styles["kicker"] = ParagraphStyle(
        "kicker", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=GOLD, spaceAfter=2)
    styles["intro"] = ParagraphStyle(
        "intro", fontName="Helvetica-Oblique", fontSize=10, leading=14, textColor=GRAY_TEXT,
        spaceAfter=10)
    styles["item"] = ParagraphStyle(
        "item", fontName="Helvetica", fontSize=11.3, leading=15, textColor=NAVY)
    styles["section"] = ParagraphStyle(
        "section", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=TEAL,
        spaceBefore=12, spaceAfter=4)
    styles["footer_note"] = ParagraphStyle(
        "footer_note", fontName="Helvetica-Oblique", fontSize=8.5, leading=12, textColor=GRAY_TEXT)
    styles["h2"] = ParagraphStyle(
        "h2", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=NAVY,
        spaceBefore=16, spaceAfter=6)
    styles["h3"] = ParagraphStyle(
        "h3", fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=TEAL,
        spaceBefore=10, spaceAfter=4)
    styles["body"] = ParagraphStyle(
        "body", fontName="Helvetica", fontSize=10.3, leading=15, textColor=colors.HexColor("#2B3646"),
        spaceAfter=6)
    styles["bullet"] = ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=10.3, leading=15, textColor=colors.HexColor("#2B3646"),
        leftIndent=14, spaceAfter=4, bulletIndent=0)
    styles["number"] = ParagraphStyle(
        "number", fontName="Helvetica", fontSize=10.3, leading=15, textColor=colors.HexColor("#2B3646"),
        leftIndent=16, spaceAfter=4)
    return styles


def h2(text, styles):
    return Paragraph(text, styles["h2"])


def h3(text, styles):
    return Paragraph(text, styles["h3"])


def body(text, styles):
    return Paragraph(text, styles["body"])


def bullets(items, styles, accent=NAVY):
    out = []
    for it in items:
        out.append(Paragraph(f'<bullet>&#8226;</bullet>{it}', styles["bullet"]))
    return out


def numbered(items, styles):
    out = []
    for i, it in enumerate(items, 1):
        out.append(Paragraph(f'<b>{i}.</b>&nbsp;&nbsp;{it}', styles["number"]))
    return out


def build_document_pdf(path, kicker, title, subtitle, story_builder, accent=NAVY):
    """Generic multi-page branded document (guide / disclaimer)."""
    doc = SimpleDocTemplate(path, pagesize=letter,
                             leftMargin=MARGIN, rightMargin=MARGIN,
                             topMargin=0.6 * inch, bottomMargin=0.75 * inch,
                             title=title, author=BRAND)
    styles = base_styles()
    flow = [header_flowable(title, subtitle, kicker=kicker, accent=accent), Spacer(1, 16)]
    flow.extend(story_builder(styles))
    doc.build(flow, canvasmaker=make_canvas(accent=accent))


def header_flowable(title, subtitle, kicker=None, accent=NAVY):
    styles = base_styles()
    kicker_style = ParagraphStyle("kicker_on_accent", parent=styles["kicker"], textColor=GOLD)
    rows = []
    if kicker:
        rows.append([Paragraph(kicker.upper(), kicker_style)])
    rows.append([Paragraph(title, styles["title"])])
    rows.append([Paragraph(subtitle, styles["subtitle"])])
    t = Table(rows, colWidths=[PAGE_W - 2 * MARGIN])
    n = len(rows)
    style = [
        ("BACKGROUND", (0, 0), (-1, -1), accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (0, 0), 14),
        ("BOTTOMPADDING", (0, n - 1), (0, n - 1), 14),
    ]
    for i in range(n):
        style.append(("TOPPADDING", (0, i), (0, i), 2 if i > 0 else 14))
        style.append(("BOTTOMPADDING", (0, i), (0, i), 2 if i < n - 1 else 14))
    t.setStyle(TableStyle(style))
    return t


class CheckboxFlowable(Flowable):
    """Draws an empty checkbox square (avoids unreliable unicode glyph fallback)."""

    def __init__(self, size=11, color=NAVY):
        super().__init__()
        self.size = size
        self.color = color
        self.width = size
        self.height = size

    def draw(self):
        c = self.canv
        c.setStrokeColor(self.color)
        c.setLineWidth(1.1)
        c.roundRect(0, 1, self.size, self.size, 1.5, stroke=1, fill=0)


def checklist_table(items, accent=NAVY):
    styles = base_styles()
    rows = []
    for it in items:
        rows.append([CheckboxFlowable(size=12, color=accent), Paragraph(it, styles["item"])])
    t = Table(rows, colWidths=[0.34 * inch, PAGE_W - 2 * MARGIN - 0.34 * inch])
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (0, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, BOX_BORDER),
    ]
    t.setStyle(TableStyle(style))
    return t


def build_checklist_pdf(path, kicker, title, subtitle, intro, items, accent=NAVY):
    styles = base_styles()
    doc = SimpleDocTemplate(path, pagesize=letter,
                             leftMargin=MARGIN, rightMargin=MARGIN,
                             topMargin=0.6 * inch, bottomMargin=0.75 * inch,
                             title=title, author=BRAND)
    flow = []
    flow.append(header_flowable(title, subtitle, kicker=kicker, accent=accent))
    flow.append(Spacer(1, 14))
    if intro:
        flow.append(Paragraph(intro, styles["intro"]))
    flow.append(checklist_table(items, accent=accent))
    flow.append(Spacer(1, 14))
    flow.append(Paragraph(
        "Tip: print this page and check items off by hand, or use a PDF annotator to check boxes "
        "digitally before every trading session.", styles["footer_note"]))
    doc.build(flow, canvasmaker=make_canvas(accent=accent))
