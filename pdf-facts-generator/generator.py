"""
Generator PDF z ciekawostkami (format pod KDP - kwadratowa strona 8.5x8.5 cala).

Instalacja:
    pip install reportlab

Uzycie (z domyslnymi plikami facts.csv -> ksiazka_faktow.pdf):
    python generator.py

Uzycie z wlasnymi plikami:
    python generator.py moje_fakty.csv moj_output.pdf

Plik CSV musi miec kolumny: fakt_pl, fakt_en, obrazek
(obrazek to sciezka do pliku PNG/JPG, np. obrazki/strona_01.png)
"""
import csv
import os
import sys
import textwrap

from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

# Rozmiar strony 8.5x8.5 cala - popularny kwadratowy format ksiazek KDP
PAGE_SIZE = (8.5 * inch, 8.5 * inch)

# Domyslne sciezki - mozna je nadpisac argumentami z linii polecen
DOMYSLNY_CSV = "facts.csv"
DOMYSLNY_PDF = "ksiazka_faktow.pdf"


def zawijaj_tekst(tekst, szerokosc_znakow=60):
    """Dzieli dlugi tekst na krotsze linie, zeby zmiescil sie na stronie."""
    return textwrap.wrap(tekst, width=szerokosc_znakow)


def rysuj_placeholder(c, x, y, szerokosc, wysokosc):
    """Rysuje szary prostokat, gdy brakuje pliku z obrazkiem (np. w wersji roboczej)."""
    c.setFillGray(0.85)
    c.rect(x, y, szerokosc, wysokosc, fill=1, stroke=0)
    c.setFillGray(0.4)
    c.setFont("Helvetica", 10)
    c.drawCentredString(x + szerokosc / 2, y + wysokosc / 2, "[ brak obrazka ]")
    c.setFillGray(0)  # wracamy do czarnego koloru tekstu


def dodaj_strone(c, fakt_pl, fakt_en, obrazek_path):
    """Rysuje jedna strone ksiazki: obrazek na gorze, fakt PL i EN pod spodem."""
    szerokosc, wysokosc = PAGE_SIZE

    obszar_x = 0.5 * inch
    obszar_szerokosc = szerokosc - inch
    obszar_y = wysokosc / 2
    obszar_wysokosc = wysokosc / 2 - inch

    if obrazek_path and os.path.exists(obrazek_path):
        c.drawImage(
            obrazek_path,
            obszar_x,
            obszar_y,
            width=obszar_szerokosc,
            height=obszar_wysokosc,
            preserveAspectRatio=True,
            anchor="c",
        )
    else:
        rysuj_placeholder(c, obszar_x, obszar_y, obszar_szerokosc, obszar_wysokosc)

    # Tekst faktu po polsku (z zawijaniem dlugich zdan, zeby nie wyjezdzal za strone)
    c.setFont("Helvetica", 14)
    y_tekst = wysokosc / 2 - 40
    for linia in zawijaj_tekst(fakt_pl, 55):
        c.drawString(0.5 * inch, y_tekst, linia)
        y_tekst -= 18

    # Tekst faktu po angielsku (kursywa, mniejsza czcionka)
    c.setFont("Helvetica-Oblique", 11)
    y_tekst -= 6
    for linia in zawijaj_tekst(fakt_en, 65):
        c.drawString(0.5 * inch, y_tekst, linia)
        y_tekst -= 15

    c.showPage()  # konczy biezaca strone i zaczyna nowa, czysta strone


def generuj_pdf_z_csv(csv_path, output_path):
    """Wczytuje fakty z pliku CSV i generuje z nich JEDEN plik PDF (cala ksiazke)."""
    c = canvas.Canvas(output_path, pagesize=PAGE_SIZE)

    with open(csv_path, newline="", encoding="utf-8") as plik_csv:
        czytnik = csv.DictReader(plik_csv)
        liczba_stron = 0
        for wiersz in czytnik:
            dodaj_strone(
                c,
                wiersz["fakt_pl"].strip(),
                wiersz["fakt_en"].strip(),
                wiersz.get("obrazek", "").strip(),
            )
            liczba_stron += 1

    c.save()
    print(f"Gotowe! Zapisano {liczba_stron} stron do pliku: {output_path}")


if __name__ == "__main__":
    csv_path = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY_CSV
    output_path = sys.argv[2] if len(sys.argv) > 2 else DOMYSLNY_PDF
    generuj_pdf_z_csv(csv_path, output_path)
