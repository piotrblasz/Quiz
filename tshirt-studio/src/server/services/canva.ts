import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const AUTH_URL = "https://www.canva.com/api/oauth/authorize";
const TOKEN_URL = "https://api.canva.com/rest/v1/oauth/token";
const API_BASE = "https://api.canva.com/rest/v1";

const DATA_DIR = path.resolve(process.cwd(), ".data");
const TOKEN_FILE = path.join(DATA_DIR, "canva-tokens.json");

interface TokenSet {
  access_token: string;
  refresh_token: string;
  expires_at: number; // epoch ms
}

interface PendingAuth {
  codeVerifier: string;
  createdAt: number;
}

// Prosty magazyn "jednej sesji" – to narzędzie jest przeznaczone dla jednego
// użytkownika (Twojego konta), więc nie ma potrzeby pełnej obsługi wielu sesji.
const pendingAuthByState = new Map<string, PendingAuth>();
let cachedTokens: TokenSet | null = null;

function requireEnv(name: string): string {
  const value = process.env[name];
  if (!value) {
    throw new Error(`Brak zmiennej środowiskowej ${name}. Uzupełnij plik .env.`);
  }
  return value;
}

function base64url(input: Buffer): string {
  return input
    .toString("base64")
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
}

function loadTokensFromDisk(): TokenSet | null {
  if (cachedTokens) return cachedTokens;
  try {
    const raw = fs.readFileSync(TOKEN_FILE, "utf-8");
    cachedTokens = JSON.parse(raw) as TokenSet;
    return cachedTokens;
  } catch {
    return null;
  }
}

function saveTokensToDisk(tokens: TokenSet): void {
  fs.mkdirSync(DATA_DIR, { recursive: true });
  fs.writeFileSync(TOKEN_FILE, JSON.stringify(tokens, null, 2), "utf-8");
  cachedTokens = tokens;
}

export function isCanvaConnected(): boolean {
  return loadTokensFromDisk() !== null;
}

export function buildAuthorizationUrl(redirectUri: string): string {
  const clientId = requireEnv("CANVA_CLIENT_ID");

  const codeVerifier = base64url(crypto.randomBytes(64));
  const codeChallenge = base64url(
    crypto.createHash("sha256").update(codeVerifier).digest()
  );
  const state = base64url(crypto.randomBytes(16));

  pendingAuthByState.set(state, { codeVerifier, createdAt: Date.now() });

  const url = new URL(AUTH_URL);
  url.searchParams.set("code_challenge", codeChallenge);
  url.searchParams.set("code_challenge_method", "s256");
  url.searchParams.set("response_type", "code");
  url.searchParams.set("client_id", clientId);
  url.searchParams.set("redirect_uri", redirectUri);
  url.searchParams.set("scope", "asset:write asset:read design:content:write app:write");
  url.searchParams.set("state", state);

  return url.toString();
}

export async function handleOAuthCallback(
  code: string,
  state: string,
  redirectUri: string
): Promise<void> {
  const pending = pendingAuthByState.get(state);
  if (!pending) {
    throw new Error("Nieznany lub wygasły stan OAuth (state). Spróbuj połączyć się z Canva ponownie.");
  }
  pendingAuthByState.delete(state);

  const clientId = requireEnv("CANVA_CLIENT_ID");
  const clientSecret = requireEnv("CANVA_CLIENT_SECRET");

  const body = new URLSearchParams({
    grant_type: "authorization_code",
    code,
    code_verifier: pending.codeVerifier,
    redirect_uri: redirectUri,
  });

  const basicAuth = Buffer.from(`${clientId}:${clientSecret}`).toString("base64");

  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
      Authorization: `Basic ${basicAuth}`,
    },
    body,
  });

  if (!res.ok) {
    throw new Error(`Canva OAuth token exchange failed: ${res.status} ${await res.text()}`);
  }

  const json = (await res.json()) as {
    access_token: string;
    refresh_token: string;
    expires_in: number;
  };

  saveTokensToDisk({
    access_token: json.access_token,
    refresh_token: json.refresh_token,
    expires_at: Date.now() + json.expires_in * 1000 - 60_000,
  });
}

async function refreshAccessToken(refreshToken: string): Promise<TokenSet> {
  const clientId = requireEnv("CANVA_CLIENT_ID");
  const clientSecret = requireEnv("CANVA_CLIENT_SECRET");
  const basicAuth = Buffer.from(`${clientId}:${clientSecret}`).toString("base64");

  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
      Authorization: `Basic ${basicAuth}`,
    },
    body: new URLSearchParams({
      grant_type: "refresh_token",
      refresh_token: refreshToken,
    }),
  });

  if (!res.ok) {
    throw new Error(`Canva token refresh failed: ${res.status} ${await res.text()}`);
  }

  const json = (await res.json()) as {
    access_token: string;
    refresh_token: string;
    expires_in: number;
  };

  const tokens: TokenSet = {
    access_token: json.access_token,
    refresh_token: json.refresh_token ?? refreshToken,
    expires_at: Date.now() + json.expires_in * 1000 - 60_000,
  };
  saveTokensToDisk(tokens);
  return tokens;
}

async function getValidAccessToken(): Promise<string> {
  let tokens = loadTokensFromDisk();
  if (!tokens) {
    throw new Error(
      "Konto Canva nie jest połączone. Przejdź na /api/canva/auth, aby autoryzować dostęp."
    );
  }
  if (Date.now() >= tokens.expires_at) {
    tokens = await refreshAccessToken(tokens.refresh_token);
  }
  return tokens.access_token;
}

async function canvaFetch(pathname: string, init: RequestInit = {}): Promise<Response> {
  const token = await getValidAccessToken();
  const res = await fetch(`${API_BASE}${pathname}`, {
    ...init,
    headers: {
      ...init.headers,
      Authorization: `Bearer ${token}`,
    },
  });
  return res;
}

async function pollJob<T>(
  path: string,
  extract: (json: any) => { status: string; result?: T; error?: string }
): Promise<T> {
  const maxAttempts = 20;
  for (let attempt = 0; attempt < maxAttempts; attempt++) {
    const res = await canvaFetch(path);
    if (!res.ok) {
      throw new Error(`Canva job polling failed: ${res.status} ${await res.text()}`);
    }
    const json = await res.json();
    const { status, result, error } = extract(json);
    if (status === "success" && result) return result;
    if (status === "failed") throw new Error(`Canva job failed: ${error ?? "nieznany błąd"}`);
    await new Promise((r) => setTimeout(r, 1500));
  }
  throw new Error("Canva job nie zakończył się w oczekiwanym czasie.");
}

/** Wgrywa obraz (base64 PNG) jako asset w Canva i zwraca jego asset ID. */
export async function uploadImageAsset(imageBase64: string, name: string): Promise<string> {
  const buffer = Buffer.from(imageBase64, "base64");

  const res = await canvaFetch("/asset-uploads", {
    method: "POST",
    headers: {
      "Content-Type": "application/octet-stream",
      "Asset-Upload-Metadata": JSON.stringify({ name_base64: base64url(Buffer.from(name)) }),
    },
    body: buffer,
  });

  if (!res.ok) {
    throw new Error(`Canva asset upload failed: ${res.status} ${await res.text()}`);
  }

  const json = (await res.json()) as { job: { id: string } };

  const asset = await pollJob<{ asset: { id: string } }>(
    `/asset-uploads/${json.job.id}`,
    (j) => ({ status: j.job?.status, result: j.job, error: j.job?.error?.message })
  );

  return asset.asset.id;
}

/** Wypełnia brand template w Canva podanym obrazem/tekstem i zwraca link do gotowego designu. */
export async function autofillBrandTemplate(
  templateId: string,
  fields: Record<string, { type: "image"; assetId: string } | { type: "text"; text: string }>
): Promise<{ designId: string; editUrl: string }> {
  const data: Record<string, unknown> = {};
  for (const [key, field] of Object.entries(fields)) {
    data[key] =
      field.type === "image"
        ? { type: "image", asset_id: field.assetId }
        : { type: "text", text: field.text };
  }

  const res = await canvaFetch("/autofills", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ brand_template_id: templateId, data }),
  });

  if (!res.ok) {
    throw new Error(`Canva autofill failed: ${res.status} ${await res.text()}`);
  }

  const json = (await res.json()) as { job: { id: string } };

  const result = await pollJob<{
    design: { id: string; url: string; urls?: { edit_url?: string } };
  }>(`/autofills/${json.job.id}`, (j) => ({
    status: j.job?.status,
    result: j.job,
    error: j.job?.error?.message,
  }));

  return {
    designId: result.design.id,
    editUrl: result.design.urls?.edit_url ?? result.design.url,
  };
}
