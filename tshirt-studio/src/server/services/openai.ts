import OpenAI from "openai";
import type { DesignBrief, GeneratedDesign, GenerateRequestBody } from "../types.js";

let client: OpenAI | null = null;

function getClient(): OpenAI {
  if (!process.env.OPENAI_API_KEY) {
    throw new Error(
      "Brak OPENAI_API_KEY w zmiennych środowiskowych. Ustaw go w pliku .env."
    );
  }
  if (!client) {
    client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });
  }
  return client;
}

const TEXT_MODEL = process.env.OPENAI_TEXT_MODEL || "gpt-4o-mini";
const IMAGE_MODEL = process.env.OPENAI_IMAGE_MODEL || "gpt-image-1";

const SYSTEM_PROMPT = `Jesteś ekspertem od projektowania grafik na koszulki (print-on-demand) i marketingu e-commerce.
Na podstawie tematu podanego przez użytkownika przygotowujesz komplet materiałów do publikacji produktu w sklepie.
Odpowiadasz WYŁĄCZNIE w formacie JSON, bez dodatkowego tekstu, o strukturze:
{
  "title": "krótki, chwytliwy tytuł produktu (max 70 znaków, pod SEO)",
  "description": "opis produktu 3-5 zdań, korzyści + emocje, gotowy do wklejenia w sklep",
  "keywords": ["10-15 fraz kluczowych SEO, pojedyncze słowa i long-tail, po polsku i angielsku jeśli nisza jest międzynarodowa"],
  "niches": ["5 konkretnych nisz/person, gdzie ten design się sprzeda, np. 'miłośnicy górskich wypraw', 'programiści backendowi'"],
  "imagePrompt": "szczegółowy prompt (po angielsku) do generatora obrazu AI opisujący SAMĄ GRAFIKĘ na koszulkę: styl (np. vector, line art, retro), kompozycję, kolorystykę, BEZ tekstu na grafice, na czystym białym/transparentnym tle, wysoki kontrast, gotowe do druku DTG"
}`;

export async function generateDesignBrief(
  body: GenerateRequestBody
): Promise<DesignBrief> {
  const openai = getClient();

  const userPrompt = [
    `Temat/nisza: ${body.topic}`,
    body.style ? `Preferowany styl graficzny: ${body.style}` : null,
    body.audience ? `Grupa docelowa: ${body.audience}` : null,
  ]
    .filter(Boolean)
    .join("\n");

  const completion = await openai.chat.completions.create({
    model: TEXT_MODEL,
    response_format: { type: "json_object" },
    temperature: 0.9,
    messages: [
      { role: "system", content: SYSTEM_PROMPT },
      { role: "user", content: userPrompt },
    ],
  });

  const raw = completion.choices[0]?.message?.content;
  if (!raw) {
    throw new Error("OpenAI nie zwróciło treści dla briefu produktu.");
  }

  const parsed = JSON.parse(raw) as DesignBrief;

  if (!parsed.title || !parsed.imagePrompt) {
    throw new Error("Odpowiedź OpenAI nie zawiera wymaganych pól.");
  }

  return {
    title: parsed.title,
    description: parsed.description,
    keywords: parsed.keywords ?? [],
    niches: parsed.niches ?? [],
    imagePrompt: parsed.imagePrompt,
  };
}

export async function generateDesignImage(imagePrompt: string): Promise<string> {
  const openai = getClient();

  const result = await openai.images.generate({
    model: IMAGE_MODEL,
    prompt: `${imagePrompt}. T-shirt print design, isolated on plain white background, no mockup, no text, high resolution, print-ready.`,
    size: "1024x1024",
    n: 1,
  });

  const b64 = result.data?.[0]?.b64_json;
  if (!b64) {
    throw new Error("OpenAI nie zwróciło danych obrazu (b64_json).");
  }
  return b64;
}

export async function generateFullDesign(
  body: GenerateRequestBody
): Promise<GeneratedDesign> {
  const brief = await generateDesignBrief(body);
  const imageBase64 = await generateDesignImage(brief.imagePrompt);
  return { ...brief, imageBase64 };
}
