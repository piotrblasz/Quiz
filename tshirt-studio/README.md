# T-shirt Studio — ChatGPT + Canva + Printful

Narzędzie webowe: wpisujesz temat/niszę → dostajesz gotową grafikę na koszulkę,
tytuł produktu, opis, słowa kluczowe SEO i sugerowane nisze do sprzedaży.
Jednym kliknięciem wysyłasz wynik do Canva (dogranie layoutu na szablonie)
i/lub publikujesz produkt w swoim sklepie Printful.

To osobna, samodzielna aplikacja (nie ma nic wspólnego z grą trivia w tym repo)
— żyje w katalogu `tshirt-studio/` z własnym `package.json`.

## Jak to działa

1. **ChatGPT (OpenAI)** — na podstawie tematu generuje: tytuł, opis produktu,
   10-15 słów kluczowych SEO, 5 sugerowanych nisz oraz prompt do generatora
   obrazu. Tym samym kluczem OpenAI generowana jest też sama grafika
   (`gpt-image-1`), bez tła i tekstu, gotowa do druku.
2. **Canva** — opcjonalnie: wygenerowany obraz jest wgrywany jako asset i
   automatycznie wklejany w Twój **Brand Template** w Canva (autofill), dzięki
   czemu możesz doszlifować layout/branding zanim wyślesz dalej.
3. **Printful** — tworzy **roboczy (draft) produkt** w Twoim sklepie z
   podpiętą grafiką na wybrane warianty (rozmiary/kolory koszulki). Produkt
   nie jest automatycznie publikowany w Twoim sklepie internetowym — trafia
   do panelu Printful, gdzie możesz go sprawdzić i opublikować ręcznie.

> **Ważne ograniczenie Canvy:** publiczne API Canva (Connect API) nie generuje
> obrazów AI od zera — pozwala tylko wypełniać gotowe szablony ("Brand
> Templates") Twoimi zasobami. Dlatego prawdziwe generowanie obrazu robi
> OpenAI, a Canva służy do złożenia/brandingu finalnego designu.

## Wymagania wstępne

- Node.js 20+
- Konto OpenAI z dostępem do API (płatne, generowanie obrazów kosztuje kredyty)
- Konto Printful + sklep (może być "Manual order platform / API")
- (Opcjonalnie) Konto Canva z planem, który obsługuje Brand Templates + Connect API

## Konfiguracja kluczy API

Skopiuj plik `.env.example` do `.env` i uzupełnij:

```bash
cp .env.example .env
```

### 1. OpenAI

1. Wejdź na https://platform.openai.com/api-keys i utwórz nowy klucz.
2. Wklej go jako `OPENAI_API_KEY`.
3. Upewnij się, że na koncie jest aktywny billing (generowanie obrazów wymaga
   płatnego dostępu).

### 2. Printful

1. Zaloguj się w Printful → **Settings → API** → wygeneruj **Personal Access
   Token**.
2. Wklej go jako `PRINTFUL_API_KEY`.
3. Jeśli masz więcej niż jeden sklep na koncie, ustaw `PRINTFUL_STORE_ID`
   (widoczne w URL panelu albo przez `GET /stores` API).
4. Znajdź ID wariantów koszulki, które chcesz publikować, np. dla
   Bella+Canvas 3001 (popularna koszulka unisex):
   ```bash
   curl -H "Authorization: Bearer TWOJ_KLUCZ" https://api.printful.com/products/71
   ```
   Wybierz interesujące Cię `variant_id` (rozmiar/kolor) i wpisz je jako listę
   po przecinku w `PRINTFUL_VARIANT_IDS`, np. `4012,4013,4014`.

### 3. Canva (opcjonalnie, jeśli chcesz etap "dogrania" layoutu)

1. Wejdź na https://www.canva.com/developers/apps i utwórz nową aplikację (integrację).
2. W ustawieniach aplikacji dodaj **Redirect URI**:
   `http://localhost:3000/api/canva/callback` (podmień host/port, jeśli inny).
3. Skopiuj **Client ID** i **Client Secret** do `CANVA_CLIENT_ID` /
   `CANVA_CLIENT_SECRET`.
4. W Canva stwórz **Brand Template** koszulki z dwoma polami:
   - polem obrazu o nazwie `image` (tu wklei się wygenerowana grafika),
   - polem tekstowym o nazwie `title` (tu wklei się tytuł produktu).
   Jeśli nazwiesz pola inaczej, dopasuj `CANVA_FIELD_IMAGE` / `CANVA_FIELD_TITLE`.
5. Skopiuj ID szablonu (widoczne w linku do Brand Template) do
   `CANVA_BRAND_TEMPLATE_ID`.
6. Po uruchomieniu aplikacji wejdź raz na `/api/canva/auth`, zaloguj się i
   zaakceptuj dostęp — token zapisze się lokalnie w `.data/canva-tokens.json`
   (plik jest w `.gitignore`, nie trafi do repo).

## Uruchomienie

```bash
cd tshirt-studio
npm install
npm run dev
```

Aplikacja wystartuje na `http://localhost:3000`.

## Publikacja do Printful wymaga publicznego URL

Printful pobiera plik grafiki spod URL-a, który mu podajemy
(`/api/images/:id`) — więc **serwer musi być dostępny z internetu**, żeby to
zadziałało. Lokalnie najprościej użyć tunelu, np.:

```bash
npx ngrok http 3000
```

i tymczasowo ustawić `PORT`/traktować adres ngrok jako host (aplikacja sama
buduje URL na podstawie nagłówków requestu, więc wystarczy wejść na appkę
przez adres ngrok). Docelowo najlepiej wdrożyć aplikację na serwer z
publicznym HTTPS (np. Railway, Render, Fly.io, VPS).

## Struktura projektu

```
tshirt-studio/
  src/server/
    index.ts            # serwer Express, serwuje frontend + API
    routes/              # /api/generate, /api/canva/*, /api/printful/*
    services/             # integracje: openai.ts, canva.ts, printful.ts
    store.ts               # tymczasowy magazyn wygenerowanych obrazów (RAM)
  public/                    # prosty frontend (HTML/CSS/JS, bez build stepu)
  .env.example
```

## Bezpieczeństwo i prywatność

- Wszystkie klucze API trzymane są wyłącznie w `.env` (nieużywanym w repo).
- Wygenerowane obrazy trzymane są tymczasowo w pamięci serwera (do 1h) tylko
  po to, by Printful/Canva mogły je pobrać — nie są nigdzie archiwizowane.
- Token Canva (po autoryzacji OAuth) zapisywany jest lokalnie w
  `.data/canva-tokens.json` — nie commituj tego pliku i nie udostępniaj go.
