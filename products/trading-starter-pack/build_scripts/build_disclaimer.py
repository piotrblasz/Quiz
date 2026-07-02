"""Builds Financial_Disclaimer.pdf"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reportlab.platypus import Spacer, HRFlowable
from pdf_common import build_document_pdf, h2, h3, body, bullets, NAVY, BOX_BORDER

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "pdf", "Financial_Disclaimer.pdf")


def story(styles):
    f = []
    f.append(body(
        "Please read this disclaimer carefully before using the Trading Starter Pack for Beginners "
        "(the 'Product'), including the Excel Trading Dashboard, Excel Trading Journal, printable "
        "checklists, and this guide.", styles))

    f.append(h2("Educational Purpose Only", styles))
    f.append(body(
        "This Product is designed for <b>educational and organizational purposes only</b>. It is a set "
        "of templates and reference materials intended to help you record, organize and reflect on your "
        "own trading activity. It does not constitute, and should not be interpreted as, financial, "
        "investment, legal, or tax advice of any kind.", styles))

    f.append(h2("Not Financial Advice", styles))
    f.append(body(
        "The creator of this Product is not a licensed financial advisor, broker, or investment "
        "professional (unless separately and explicitly stated to you in writing). Nothing in this "
        "Product should be treated as a recommendation to buy, sell, or hold any financial instrument, "
        "including but not limited to Forex, cryptocurrency, gold, stocks, or indices.", styles))

    f.append(h2("No Guarantee of Profits", styles))
    f.append(body(
        "This Product does not promise, guarantee, or imply any specific trading result, profit, or "
        "level of performance. Any formulas, statistics, or examples included are for illustrative and "
        "organizational purposes only and are not predictions of future performance.", styles))

    f.append(h2("Trading Involves Risk", styles))
    f.append(body(
        "Trading Forex, cryptocurrency, gold, stocks, indices, and other financial instruments involves "
        "substantial risk of loss and is not suitable for every individual. Prices can be volatile and "
        "unpredictable, and it is possible to lose some or all of your invested capital. You should "
        "carefully consider whether trading is appropriate for you in light of your financial situation, "
        "experience, and risk tolerance.", styles))

    f.append(h2("Past Performance", styles))
    f.append(body(
        "Past performance — whether your own historical results, backtests, or any example shown in "
        "this Product — does not guarantee or reliably predict future results.", styles))

    f.append(h2("Your Responsibility", styles))
    f.append(body(
        "You are solely responsible for your own trading and investment decisions, including any use of "
        "this Product to inform those decisions. Before trading, consider seeking advice from a licensed "
        "and qualified financial professional. By using this Product, you acknowledge and agree that the "
        "creator is not liable for any losses, damages, or outcomes — financial or otherwise — that "
        "result from your use of this Product or your trading activity.", styles))

    f.append(h2("Digital Product / No Refunds on Delivered Files", styles))
    f.append(body(
        "This Product is a digital, downloadable good delivered electronically. As with most digital "
        "products, all sales are generally final once files have been downloaded, in line with Etsy's "
        "policies for digital items — please check the shop's specific policy page for details.", styles))

    f.append(Spacer(1, 8))
    f.append(HRFlowable(width="100%", thickness=0.6, color=BOX_BORDER, spaceAfter=10))
    f.append(body(
        "By downloading, opening, or using any file included in the Trading Starter Pack for Beginners, "
        "you confirm that you have read, understood, and agreed to this disclaimer.", styles))
    return f


build_document_pdf(
    OUT_PATH, "PLEASE READ BEFORE USE", "Financial Disclaimer",
    "Educational product notice — not financial advice.", story, accent=NAVY)
print("Saved:", OUT_PATH)
