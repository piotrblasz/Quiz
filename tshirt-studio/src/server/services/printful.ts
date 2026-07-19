const API_BASE = "https://api.printful.com";

function requireEnv(name: string): string {
  const value = process.env[name];
  if (!value) {
    throw new Error(`Brak zmiennej środowiskowej ${name}. Uzupełnij plik .env.`);
  }
  return value;
}

function authHeaders(): Record<string, string> {
  const headers: Record<string, string> = {
    Authorization: `Bearer ${requireEnv("PRINTFUL_API_KEY")}`,
    "Content-Type": "application/json",
  };
  if (process.env.PRINTFUL_STORE_ID) {
    headers["X-PF-Store-Id"] = process.env.PRINTFUL_STORE_ID;
  }
  return headers;
}

export interface CreateProductInput {
  title: string;
  description: string;
  imageUrl: string;
  variantIds: number[];
  retailPrice?: string;
}

export interface CreateProductResult {
  syncProductId: number;
  dashboardUrl: string;
}

/**
 * Tworzy nowy (roboczy/draft) produkt w Twoim sklepie Printful, podpinając
 * wygenerowaną grafikę pod wskazane warianty (rozmiary/kolory koszulki).
 * Warianty musisz najpierw sprawdzić w katalogu Printful – patrz
 * `listProductVariants` albo GET /products/{id} w dokumentacji Printful.
 */
export async function createProductFromDesign(
  input: CreateProductInput
): Promise<CreateProductResult> {
  if (input.variantIds.length === 0) {
    throw new Error(
      "Brak variantIds – ustaw PRINTFUL_VARIANT_IDS w .env (lista ID wariantów koszulki z katalogu Printful)."
    );
  }

  const res = await fetch(`${API_BASE}/store/products`, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify({
      sync_product: {
        name: input.title,
      },
      sync_variants: input.variantIds.map((variantId) => ({
        variant_id: variantId,
        retail_price: input.retailPrice ?? "29.99",
        files: [{ url: input.imageUrl }],
      })),
    }),
  });

  if (!res.ok) {
    throw new Error(`Printful create product failed: ${res.status} ${await res.text()}`);
  }

  const json = (await res.json()) as { result: { id: number } };

  return {
    syncProductId: json.result.id,
    dashboardUrl: `https://www.printful.com/dashboard/default/products`,
  };
}

/** Pomocniczo: lista wariantów (rozmiar/kolor) dla danego produktu z katalogu Printful. */
export async function listProductVariants(catalogProductId: number): Promise<unknown> {
  const res = await fetch(`${API_BASE}/products/${catalogProductId}`, {
    headers: authHeaders(),
  });
  if (!res.ok) {
    throw new Error(`Printful catalog lookup failed: ${res.status} ${await res.text()}`);
  }
  const json = (await res.json()) as { result: unknown };
  return json.result;
}
