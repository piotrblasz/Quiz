import "dotenv/config";
import express from "express";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { generateRouter } from "./routes/generate.js";
import { canvaRouter } from "./routes/canva.js";
import { printfulRouter } from "./routes/printful.js";
import { getImage } from "./store.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_DIR = path.resolve(__dirname, "../../public");

const app = express();
app.use(express.json({ limit: "1mb" }));

app.get("/api/images/:id", (req, res) => {
  const buffer = getImage(req.params.id);
  if (!buffer) {
    res.status(404).send("Obraz nie znaleziony lub wygasł.");
    return;
  }
  res.setHeader("Content-Type", "image/png");
  res.send(buffer);
});

app.use(generateRouter);
app.use(canvaRouter);
app.use(printfulRouter);

app.use(express.static(PUBLIC_DIR));

const PORT = Number(process.env.PORT) || 3000;
app.listen(PORT, () => {
  console.log(`tshirt-studio nasłuchuje na http://localhost:${PORT}`);
});
