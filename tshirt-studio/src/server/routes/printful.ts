import { Router, type Request } from "express";
import { createProductFromDesign, listProductVariants } from "../services/printful.js";
import { getImage } from "../store.js";

export const printfulRouter = Router();

function publicUrl(req: Request, path: string): string {
  return `${req.protocol}://${req.get("host")}${path}`;
}

function defaultVariantIds(): number[] {
  const raw = process.env.PRINTFUL_VARIANT_IDS;
  if (!raw) return [];
  return raw
    .split(",")
    .map((v) => Number(v.trim()))
    .filter((v) => Number.isFinite(v));
}

printfulRouter.post("/api/printful/create-product", async (req, res) => {
  const { imageId, title, description, variantIds, retailPrice } = req.body as {
    imageId?: string;
    title?: string;
    description?: string;
    variantIds?: number[];
    retailPrice?: string;
  };

  if (!imageId || !title) {
    res.status(400).json({ error: "Pola 'imageId' i 'title' są wymagane." });
    return;
  }

  const buffer = getImage(imageId);
  if (!buffer) {
    res.status(404).json({ error: "Nie znaleziono wygenerowanego obrazu (mógł wygasnąć)." });
    return;
  }

  try {
    const result = await createProductFromDesign({
      title,
      description: description ?? "",
      imageUrl: publicUrl(req, `/api/images/${imageId}`),
      variantIds: variantIds && variantIds.length > 0 ? variantIds : defaultVariantIds(),
      retailPrice,
    });
    res.json(result);
  } catch (err) {
    res.status(500).json({ error: (err as Error).message });
  }
});

printfulRouter.get("/api/printful/catalog/:productId", async (req, res) => {
  try {
    const result = await listProductVariants(Number(req.params.productId));
    res.json(result);
  } catch (err) {
    res.status(500).json({ error: (err as Error).message });
  }
});
