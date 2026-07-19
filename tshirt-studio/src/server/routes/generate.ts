import { Router, type Request } from "express";
import { generateFullDesign } from "../services/openai.js";
import { saveImage } from "../store.js";
import type { GenerateRequestBody } from "../types.js";

export const generateRouter = Router();

function publicUrl(req: Request, path: string): string {
  return `${req.protocol}://${req.get("host")}${path}`;
}

generateRouter.post("/api/generate", async (req, res) => {
  const body = req.body as GenerateRequestBody;

  if (!body?.topic || typeof body.topic !== "string" || !body.topic.trim()) {
    res.status(400).json({ error: "Pole 'topic' jest wymagane (temat/nisza koszulki)." });
    return;
  }

  try {
    const design = await generateFullDesign(body);
    const imageId = saveImage(design.imageBase64);

    res.json({
      imageId,
      imageUrl: publicUrl(req, `/api/images/${imageId}`),
      imageDataUrl: `data:image/png;base64,${design.imageBase64}`,
      title: design.title,
      description: design.description,
      keywords: design.keywords,
      niches: design.niches,
      imagePrompt: design.imagePrompt,
    });
  } catch (err) {
    res.status(500).json({ error: (err as Error).message });
  }
});
