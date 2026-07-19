import { Router, type Request } from "express";
import {
  autofillBrandTemplate,
  buildAuthorizationUrl,
  handleOAuthCallback,
  isCanvaConnected,
  uploadImageAsset,
} from "../services/canva.js";
import { getImage } from "../store.js";

export const canvaRouter = Router();

function callbackUrl(req: Request): string {
  return `${req.protocol}://${req.get("host")}/api/canva/callback`;
}

canvaRouter.get("/api/canva/status", (_req, res) => {
  res.json({ connected: isCanvaConnected() });
});

canvaRouter.get("/api/canva/auth", (req, res) => {
  try {
    const url = buildAuthorizationUrl(callbackUrl(req));
    res.redirect(url);
  } catch (err) {
    res.status(500).send((err as Error).message);
  }
});

canvaRouter.get("/api/canva/callback", async (req, res) => {
  const { code, state } = req.query;
  if (typeof code !== "string" || typeof state !== "string") {
    res.status(400).send("Brakuje parametru code/state w odpowiedzi Canva.");
    return;
  }
  try {
    await handleOAuthCallback(code, state, callbackUrl(req));
    res.send(
      "<html><body style='font-family:sans-serif'>Połączono z Canva ✅ Możesz zamknąć tę kartę i wrócić do aplikacji.</body></html>"
    );
  } catch (err) {
    res.status(500).send(`Błąd autoryzacji Canva: ${(err as Error).message}`);
  }
});

canvaRouter.post("/api/canva/autofill", async (req, res) => {
  const { imageId, title, templateId } = req.body as {
    imageId?: string;
    title?: string;
    templateId?: string;
  };

  if (!imageId) {
    res.status(400).json({ error: "Pole 'imageId' jest wymagane." });
    return;
  }

  const buffer = getImage(imageId);
  if (!buffer) {
    res.status(404).json({ error: "Nie znaleziono wygenerowanego obrazu (mógł wygasnąć)." });
    return;
  }

  const resolvedTemplateId = templateId || process.env.CANVA_BRAND_TEMPLATE_ID;
  if (!resolvedTemplateId) {
    res.status(400).json({
      error:
        "Brak ID szablonu Canva. Ustaw CANVA_BRAND_TEMPLATE_ID w .env lub przekaż 'templateId'.",
    });
    return;
  }

  try {
    const assetId = await uploadImageAsset(buffer.toString("base64"), `${title || "design"}.png`);

    const imageField = process.env.CANVA_FIELD_IMAGE || "image";
    const titleField = process.env.CANVA_FIELD_TITLE || "title";

    const fields: Record<string, { type: "image"; assetId: string } | { type: "text"; text: string }> = {
      [imageField]: { type: "image", assetId },
    };
    if (title) fields[titleField] = { type: "text", text: title };

    const result = await autofillBrandTemplate(resolvedTemplateId, fields);
    res.json(result);
  } catch (err) {
    res.status(500).json({ error: (err as Error).message });
  }
});
