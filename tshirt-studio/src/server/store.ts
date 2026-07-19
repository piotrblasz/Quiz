import crypto from "node:crypto";

interface StoredImage {
  buffer: Buffer;
  createdAt: number;
}

const images = new Map<string, StoredImage>();
const MAX_AGE_MS = 60 * 60 * 1000; // 1h – wystarczy na podgląd i publikację

function cleanup(): void {
  const now = Date.now();
  for (const [id, image] of images) {
    if (now - image.createdAt > MAX_AGE_MS) images.delete(id);
  }
}

export function saveImage(base64: string): string {
  cleanup();
  const id = crypto.randomUUID();
  images.set(id, { buffer: Buffer.from(base64, "base64"), createdAt: Date.now() });
  return id;
}

export function getImage(id: string): Buffer | undefined {
  return images.get(id)?.buffer;
}
