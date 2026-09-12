# Generator PDF z ciekawostkami (pod KDP)

## 1. Cel

Skrypt tworzy jeden plik PDF z wieloma stronami ciekawostek (fakt PL + fakt EN +
obrazek). Format strony to kwadrat 8.5x8.5 cala - popularny rozmiar
"fact book" / "coloring book" na Amazon KDP.

## 2. Struktura folderów

```
pdf-facts-generator/
├── generator.py       # główny skrypt
├── facts.csv          # lista faktów (edytujesz tutaj swoje treści)
├── requirements.txt    # zależności do zainstalowania
└── obrazki/            # tu wrzucasz obrazki, np. strona_01.png, strona_02.png...
```

## 3. Jak uruchomić

1. Zainstaluj bibliotekę (raz, w terminalu):
   ```
   pip install -r requirements.txt
   ```
2. Wrzuć swoje obrazki do folderu `obrazki/` (nazwy takie, jak w `facts.csv`,
   kolumna `obrazek`).
3. Uzupełnij `facts.csv` swoimi faktami (możesz otworzyć go w Excelu/Google Sheets).
4. Uruchom generator:
   ```
   python generator.py
   ```
5. Gotowy plik pojawi się jako `ksiazka_faktow.pdf` w tym samym folderze.

Możesz też podać własne nazwy plików:
```
python generator.py moje_fakty.csv moj_output.pdf
```

## 4. Jak to działa (prostym językiem)

- `facts.csv` to tabela: każdy wiersz to jedna strona książki (fakt PL, fakt EN,
  ścieżka do obrazka).
- Skrypt czyta ten plik wiersz po wierszu (`csv.DictReader`) i dla każdego
  wiersza rysuje jedną stronę PDF-a (`dodaj_strone`), a potem woła
  `c.showPage()`, żeby przejść do kolejnej, czystej strony w **tym samym**
  pliku PDF (to jest kluczowa różnica względem oryginalnego kodu - tam
  powstawał osobny plik na każdy fakt, tutaj cała książka trafia do jednego
  pliku, tak jak wymaga tego KDP).
- Jeśli obrazek nie istnieje (np. jeszcze go nie wgrałeś), skrypt nie wywali
  się błędem - narysuje szary placeholder z napisem `[ brak obrazka ]`, żebyś
  mógł sprawdzić układ tekstu zanim dorobisz grafiki.
- Długie zdania są automatycznie zawijane (`textwrap.wrap`), żeby nie
  wyjeżdżały poza margines strony.

## 5. Co dalej / małe ćwiczenie

- Dodaj do `facts.csv` swoje 5 ulubionych ciekawostek (temat dowolny - koty,
  kosmos, historia) i wygeneruj PDF bez żadnych obrazków - sprawdź, jak wygląda
  placeholder.
- Ćwiczenie: dodaj do `generator.py` numerację stron w prawym dolnym rogu
  (podpowiedź: `c.drawRightString(...)` wywołane przed `c.showPage()`, z
  licznikiem stron, który zwiększasz w pętli w `generuj_pdf_z_csv`).
